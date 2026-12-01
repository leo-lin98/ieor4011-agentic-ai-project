"""One batch run: retrieval results in, audit, rejected, match store and T2 out (D1, D7, D12, D14, D16, D18, D20)."""
import asyncio
import logging
from dataclasses import dataclass
from pathlib import Path

from collector.util import now_ms
from proposer import adapter, config
from proposer.audit import AuditRecord, RejectedRecord, TopKEntry, append_record
from proposer.contract import Candidate, Event, Platform, RetrievalMetadata, RetrievalResult
from proposer.llm import ProposerClient
from proposer.propose import Accepted, RejectionKind, propose_pair
from proposer.response import ProposedMatch, match_id
from proposer.store import MatchRecord, MatchStore
from proposer.t2 import write_to_t2
from proposer.tracing import ProposerTracing

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class RunSummary:
    """Counts for one run. Matches includes baskets."""

    query_events: int
    pairs_sent: int
    matches: int
    rejected: int
    query_platform: Platform = 'KALSHI'

    @property
    def kalshi_events(self) -> int:
        """Count Kalshi queries for legacy callers."""
        return self.query_events if self.query_platform == 'KALSHI' else 0


@dataclass(frozen=True)
class _Pair:
    """One venue-ordered event pair with its retrieval rank and score."""

    kalshi_event: Event
    polyus_event: Event
    candidate: Candidate


@dataclass
class _Output:
    """Where one run writes. Only the event loop's thread touches it, and never across an await."""

    run_id: str
    run_dir: Path
    store: MatchStore
    query_events: int = 0
    pairs_sent: int = 0
    matches: int = 0
    rejected: int = 0

    def audit(self, record: AuditRecord) -> None:
        """Append the audit line for one query event."""
        append_record(self.run_dir / 'audit.jsonl', record)
        self.query_events += 1

    def reject(self, record: RejectedRecord) -> None:
        """Append a rejected-pair or rejected-record line."""
        append_record(self.run_dir / 'rejected.jsonl', record)
        self.rejected += 1

    def store_match(self, record: MatchRecord) -> None:
        """Upsert one match into the store."""
        self.store.upsert(record)
        self.matches += 1


async def run(
    client: ProposerClient, candidates_path: Path, proposals_dir: Path, run_id: str, concurrency: int,
    *, candidate_limit: int = config.CANDIDATES_SENT, tracing: ProposerTracing | None = None,
) -> RunSummary:
    """Run the proposer over every query in the candidates file. The run directory must not exist."""
    if concurrency < 1:
        raise ValueError(f'concurrency must be at least 1, got {concurrency}')
    if candidate_limit < 1:
        raise ValueError(f'candidate_limit must be at least 1, got {candidate_limit}')
    metadata = adapter.read_metadata(candidates_path)
    proposals_dir.mkdir(parents=True, exist_ok=True)
    run_dir = proposals_dir / run_id
    run_dir.mkdir()
    with MatchStore(proposals_dir / 'matches.sqlite3') as store:
        output = _Output(run_id, run_dir, store)
        queue: asyncio.Queue[_Pair] = asyncio.Queue(maxsize=concurrency)
        workers = [asyncio.create_task(_worker(client, queue, output, tracing)) for _ in range(concurrency)]
        feeder = asyncio.create_task(_feed(candidates_path, metadata, queue, output, candidate_limit))
        tasks = [feeder, *workers]
        try:
            finished, _ = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
            for task in finished:
                task.result()
        except BaseException:
            await _stop(tasks)
            try:
                write_to_t2(store.matches_for_run(run_id), now_ms())
            except Exception as t2_error:  # any T2 failure must not replace the original error
                logger.exception('T2 write failed during abort', extra={
                    'run_id': run_id, 'error_type': type(t2_error).__name__})
            raise
        await _stop(tasks)
        write_to_t2(store.matches_for_run(run_id), now_ms())
    return RunSummary(output.query_events, output.pairs_sent, output.matches, output.rejected, metadata.query_platform)


async def _stop(tasks: list[asyncio.Task[None]]) -> None:
    """Cancel the tasks and wait for them to finish, discarding their outcomes."""
    for task in tasks:
        task.cancel()
    await asyncio.gather(*tasks, return_exceptions=True)


async def _feed(
    candidates_path: Path, metadata: RetrievalMetadata, queue: asyncio.Queue[_Pair], output: _Output,
    candidate_limit: int,
) -> None:
    """Produce every pair, then wait until the workers have processed all of them."""
    await _produce(candidates_path, metadata, queue, output, candidate_limit)
    await queue.join()


async def _produce(
    candidates_path: Path, metadata: RetrievalMetadata, queue: asyncio.Queue[_Pair], output: _Output,
    candidate_limit: int,
) -> None:
    """Stream retrieval results, audit each query and enqueue its selected pairs."""
    for record in adapter.iter_retrieval_results(candidates_path):
        if isinstance(record, adapter.InvalidRecord):
            output.reject(RejectedRecord(
                run_id=output.run_id, kalshi_event_uid=record.kalshi_event_uid,
                polyus_event_uid=record.query_event_uid if record.query_platform == 'POLYUS' else None, rank=None,
                kind=RejectionKind.invalid_input, reason=record.reason))
            continue
        selected = record.candidates[:candidate_limit]
        output.audit(_audit_record(output.run_id, metadata, record, selected))
        for candidate in selected:
            if record.query_platform == 'KALSHI':
                kalshi, polyus = record.query_event, candidate.event
            else:
                kalshi, polyus = candidate.event, record.query_event
            await queue.put(_Pair(kalshi, polyus, candidate))


async def _worker(
    client: ProposerClient, queue: asyncio.Queue[_Pair], output: _Output, tracing: ProposerTracing | None,
) -> None:
    """Propose pairs from the queue until cancelled, recording each outcome."""
    while True:
        pair = await queue.get()
        output.pairs_sent += 1
        if tracing is None:
            outcome = await propose_pair(client, pair.kalshi_event, pair.polyus_event)
        else:
            outcome = await tracing.propose(client, pair.kalshi_event, pair.polyus_event,
                                            rank=pair.candidate.rank, score=pair.candidate.score)
        if isinstance(outcome, Accepted):
            for proposed in outcome.matches:
                output.store_match(_match_record(output.run_id, pair, proposed))
        else:
            output.reject(RejectedRecord(
                run_id=output.run_id, kalshi_event_uid=pair.kalshi_event.event_uid,
                polyus_event_uid=pair.polyus_event.event_uid, rank=pair.candidate.rank,
                kind=outcome.kind, reason=outcome.reason))
        queue.task_done()


def _audit_record(
    run_id: str, metadata: RetrievalMetadata, result: RetrievalResult, selected: tuple[Candidate, ...]
) -> AuditRecord:
    """Record all ranked candidates and the ones selected for the proposer."""
    return AuditRecord(
        run_id=run_id, query_event_uid=result.query_event.event_uid, query_platform=result.query_platform,
        kalshi_event_uid=result.query_event.event_uid if result.query_platform == 'KALSHI' else None,
        model=metadata.model,
        resolved_revision=metadata.resolved_revision, mapping_sha256=metadata.mapping_sha256,
        top_k=[TopKEntry(event_uid=c.event.event_uid, rank=c.rank, score=c.score) for c in result.candidates],
        sent=[c.event.event_uid for c in selected])


def _match_record(run_id: str, pair: _Pair, proposed: ProposedMatch) -> MatchRecord:
    """Build the stored record for one proposed match, carrying the legs' rules hashes (R10)."""
    hashes = {m.market_uid: m.rules_hash for event in (pair.kalshi_event, pair.polyus_event) for m in event.markets}
    legs = [*proposed.kalshi_legs, *proposed.polyus_legs]
    return MatchRecord(
        match_id=match_id(proposed.relationship, proposed.kalshi_legs, proposed.polyus_legs),
        relationship=proposed.relationship, kalshi_legs=tuple(proposed.kalshi_legs),
        polyus_legs=tuple(proposed.polyus_legs), explanation=proposed.explanation, run_id=run_id,
        kalshi_event_uid=pair.kalshi_event.event_uid, polyus_event_uid=pair.polyus_event.event_uid,
        candidate_rank=pair.candidate.rank, candidate_score=pair.candidate.score,
        rules_hashes={uid: hashes[uid] for uid in legs}, proposed_ms=now_ms())
