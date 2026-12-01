"""Opt-in local observations and cost reconciliation for the proposer."""
import json
import logging
import os
import sqlite3
from collections import defaultdict
from collections.abc import Iterator
from contextlib import ExitStack, closing, contextmanager
from contextvars import ContextVar
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlsplit

import httpx
import httpx2
from langfuse import Langfuse, propagate_attributes
from langfuse._client.span import LangfuseChain, LangfuseGeneration
from opentelemetry.sdk.trace import TracerProvider

from collector.config import ROOT
from proposer.contract import Event
from proposer.prompt import Message
from proposer.propose import Accepted, Rejected, propose_pair
from proposer.llm import ProposerClient
from proposer.response import match_id

logger = logging.getLogger(__name__)
PUBLIC_KEY = 'pk-lf-local'
SECRET_KEY = 'sk-lf-local'


@dataclass(frozen=True)
class LiteSettings:
    url: str
    database: Path

    @classmethod
    def from_environment(cls) -> 'LiteSettings | None':
        try:
            url = urlsplit(os.environ.get('LANGFUSE_BASE_URL', ''))
            if (url.scheme != 'http' or url.hostname not in {'localhost', '127.0.0.1', '::1'}
                    or url.username is not None or url.path not in ('', '/')
                    or url.query or url.fragment):
                return None
            port = f':{url.port}' if url.port is not None else ''
        except ValueError:
            return None
        if (os.environ.get('LANGFUSE_PUBLIC_KEY'), os.environ.get('LANGFUSE_SECRET_KEY')) != (PUBLIC_KEY, SECRET_KEY):
            return None
        host = '[::1]' if url.hostname == '::1' else url.hostname
        database = Path(os.environ.get('LANGFUSE_LITE_DB') or ROOT / '.langfuse' / 'lite.db')
        return cls(f'http://{host}{port}', database.absolute())

    def check_health(self) -> None:
        with httpx.Client(timeout=2, trust_env=False) as client:
            client.get(f'{self.url}/api/public/health').raise_for_status()

    def client(self) -> Langfuse:
        return Langfuse(
            public_key=PUBLIC_KEY, secret_key=SECRET_KEY, base_url=self.url,
            timeout=3, tracer_provider=TracerProvider(),
        )


def decision(outcome: Accepted | Rejected) -> dict:
    """The comparable outcome, independent of leg order and explanation wording."""
    if isinstance(outcome, Rejected):
        return {'outcome': 'rejected', 'kind': outcome.kind.value}
    ids = sorted({match_id(m.relationship, m.kalshi_legs, m.polyus_legs) for m in outcome.matches})
    return {'outcome': 'accepted' if ids else 'empty', 'match_ids': ids}


@dataclass
class _PairTrace:
    id: str | None = None
    attempts: int = 0
    generation_ids: set[str] = field(default_factory=set)


class ProposerTracing:
    def __init__(self, sdk: Langfuse, run_id: str, *, capture_content: bool = False):
        self.sdk = sdk
        self.run_id = run_id
        self.capture_content = capture_content
        self.pairs: list[_PairTrace] = []
        self._current_pair: ContextVar[_PairTrace | None] = ContextVar('proposer_pair', default=None)

    async def propose(
        self, client: ProposerClient, kalshi: Event, polyus: Event, *,
        rank: int | None = None, score: float | None = None, system_prompt: str | None = None,
    ) -> Accepted | Rejected:
        pair = _PairTrace()
        self.pairs.append(pair)
        token = self._current_pair.set(pair)
        stack = ExitStack()
        span = None
        try:
            try:
                stack.enter_context(propagate_attributes(session_id=self.run_id, trace_name='propose-pair'))
                span = stack.enter_context(self.sdk.start_as_current_observation(
                    as_type='chain', name='propose-pair', input={
                        'kalshi_event_uid': kalshi.event_uid, 'polyus_event_uid': polyus.event_uid,
                        'candidate_rank': rank, 'candidate_score': score,
                    },
                ))
                pair.id = span.id
            except Exception:
                logger.warning('Could not start proposer pair observation')
            outcome = await propose_pair(client, kalshi, polyus, system_prompt=system_prompt)
            if span is not None:
                self._update_pair(span, outcome, pair.attempts)
            return outcome
        except BaseException as exc:
            if span is not None:
                try:
                    span.update(level='ERROR', status_message=type(exc).__name__,
                                output={'outcome': 'interrupted', 'attempts': pair.attempts})
                except Exception:
                    logger.warning('Could not record interrupted proposer pair')
            raise
        finally:
            try:
                # Close without passing the exception to OpenTelemetry, which can serialize its text.
                stack.close()
            except Exception:
                logger.warning('Could not end proposer pair observation')
            finally:
                self._current_pair.reset(token)

    def _update_pair(self, span: LangfuseChain, outcome: Accepted | Rejected, attempts: int) -> None:
        output = {**decision(outcome), 'attempts': attempts}
        if isinstance(outcome, Rejected) and self.capture_content:
            output['reason'] = outcome.reason
        try:
            span.update(output=output, level='WARNING' if isinstance(outcome, Rejected) else 'DEFAULT')
        except Exception:
            logger.warning('Could not record proposer pair outcome')

    @contextmanager
    def attempt(self, messages: list[Message], model: str) -> Iterator[LangfuseGeneration | None]:
        pair = self._current_pair.get()
        if pair is None:
            yield None
            return
        pair.attempts += 1
        generation = None
        if pair.id:
            try:
                generation = self.sdk.start_observation(
                    as_type='generation', name='proposer-openai',
                    input=messages if self.capture_content else None,
                    metadata={'attempt': pair.attempts, 'requested_model': model},
                )
                pair.generation_ids.add(generation.id)
            except Exception:
                logger.warning('Could not start proposer generation')
        try:
            yield generation
        except BaseException as exc:
            if generation is not None:
                try:
                    generation.update(level='ERROR', status_message=type(exc).__name__)
                except Exception:
                    logger.warning('Could not record proposer request error')
            raise
        finally:
            if generation is not None:
                try:
                    generation.end()
                except Exception:
                    logger.warning('Could not end proposer generation')

    def record_response(self, generation: LangfuseGeneration, raw: httpx2.Response) -> None:
        try:
            response = raw.json()
            usage = response.get('usage') or {}
            generation.update(
                model=response.get('model'),
                usage_details=_usage_details(usage),
                output=response.get('output') if self.capture_content else None,
            )
        except Exception:
            logger.warning('Could not record proposer response telemetry')

    def cost_report(self, database: Path, *, pairs_sent: int, completed: bool) -> dict:
        """Reconcile process-local counts with persisted spans for this run."""
        exported_pairs = set()
        rows = []
        try:
            with open_lite_database(database) as db:
                db.row_factory = sqlite3.Row
                exported_pairs, rows = self._persisted(db)
        except sqlite3.Error:
            logger.warning('Could not read Langfuse Lite cost data')
        observed = defaultdict(set)
        for row in rows:
            observed[row['parent_observation_id']].add(row['id'])
        attempts = sum(pair.attempts for pair in self.pairs)
        with_usage = 0
        priced = 0
        subtotal = 0.0
        input_tokens = output_tokens = 0
        for row in rows:
            usage = json.loads(row['provided_usage_details'])
            input_tokens += usage.get('input', 0) + usage.get('input_cached_tokens', 0)
            output_tokens += usage.get('output', 0) + usage.get('output_reasoning_tokens', 0)
            if 'input' in usage and 'output' in usage:
                with_usage += 1
                if row['internal_model_id'] and row['total_cost'] is not None:
                    subtotal += row['total_cost']
                    costs = json.loads(row['cost_details'])
                    if all(usage.get(token, 0) == 0 or token in costs for token in
                           ('input', 'input_cached_tokens', 'output', 'output_reasoning_tokens')):
                        priced += 1
        complete = (
            completed and pairs_sent == len(self.pairs) == len(exported_pairs) and attempts == priced
            and all(pair.id in exported_pairs and 0 < pair.attempts == len(observed[pair.id])
                    for pair in self.pairs)
        )
        return {
            'stage': 'proposer', 'run_id': self.run_id, 'status': 'complete' if complete else 'partial',
            'attempted_pairs': pairs_sent, 'observed_pairs': len(exported_pairs),
            'expected_generations': attempts, 'generations': len(rows),
            'input_tokens': input_tokens, 'output_tokens': output_tokens,
            'generations_with_usage': with_usage, 'generations_with_pricing': priced,
            'usage_coverage': with_usage / attempts if attempts else None,
            'pricing_coverage': priced / attempts if attempts else None,
            'validation_retries': sum(max(0, pair.attempts - 1) for pair in self.pairs),
            'estimated_usd': subtotal if complete else None, 'priced_subtotal_usd': subtotal,
            'estimated_usd_per_pair': subtotal / pairs_sent if complete and pairs_sent else None,
            'models': sorted({row['model'] for row in rows if row['model']}),
        }

    def _persisted(self, db: sqlite3.Connection) -> tuple[set[str], list[sqlite3.Row]]:
        pairs = {pair.id: pair.generation_ids for pair in self.pairs if pair.id}
        roots, rows = set(), []
        for row in db.execute(
            """
            SELECT id, parent_observation_id, type, model, internal_model_id,
                   provided_usage_details, cost_details, total_cost
            FROM observations
            WHERE session_id = ? AND name IN ('propose-pair', 'proposer-openai')
            """, (self.run_id,),
        ):
            if row['type'] == 'CHAIN' and row['id'] in pairs:
                roots.add(row['id'])
            if (row['type'] == 'GENERATION'
                    and row['id'] in pairs.get(row['parent_observation_id'], ())):
                rows.append(row)
        return roots, rows


def _usage_details(usage: dict) -> dict[str, int]:
    """Map the Responses API totals to Lite's billable token categories."""
    result = {}
    for direction, category in (('input', 'cached'), ('output', 'reasoning')):
        total = usage.get(f'{direction}_tokens')
        if type(total) is not int or total < 0:
            continue
        detail = (usage.get(f'{direction}_tokens_details') or {}).get(f'{category}_tokens')
        if type(detail) is int and 0 < detail <= total:
            result[f'{direction}_{category}_tokens'] = detail
            total -= detail
        result[direction] = total
    return result


def open_lite_database(database: Path) -> closing[sqlite3.Connection]:
    return closing(sqlite3.connect(f'{database.as_uri()}?mode=ro', uri=True, timeout=2))


def print_cost(report: dict) -> None:
    print('Proposer cost estimate: ' + json.dumps(report, sort_keys=True))


def finish(sdk: Langfuse) -> None:
    try:
        sdk.shutdown()
    except Exception:
        logger.warning('Could not flush and shut down proposer tracing')
