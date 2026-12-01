"""Thin adapter from upstream's candidates.json (streamed) to the proposer's input contract."""
from collections import Counter
from collections.abc import Generator, Iterator
from contextlib import closing
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from embeddings.reporting.results import iter_results
from proposer.contract import (
    Candidate,
    Event,
    Market,
    Platform,
    RetrievalMetadata,
    RetrievalResult,
)

_DIRECTION_KEYS = ('query_platform', 'candidate_platform')
_METADATA_KEYS = ('model', 'resolved_revision', 'mapping_sha256', *_DIRECTION_KEYS)


@dataclass(frozen=True)
class InvalidRecord:
    """A retrieval record that could not be converted."""

    query_event_uid: str | None
    reason: str
    query_platform: Platform = 'KALSHI'

    @property
    def kalshi_event_uid(self) -> str | None:
        return self.query_event_uid if self.query_platform == 'KALSHI' else None


def read_metadata(path: Path) -> RetrievalMetadata:
    """Return the retrieval metadata, raising ValueError if the file or metadata is malformed."""
    raw, stream = _open(path)
    with closing(stream):
        return _metadata(path, raw)


def iter_retrieval_results(
    path: Path, *, query_event_uid: str | None = None,
) -> Iterator[RetrievalResult | InvalidRecord]:
    """Stream one RetrievalResult per upstream record; a malformed record becomes an InvalidRecord."""
    raw, records = _open(path)
    with closing(records):
        metadata = _metadata(path, raw)
        candidate_events = _candidate_events(path, raw)
        for record in records:
            if query_event_uid is not None and _readable_uid(record) != query_event_uid:
                continue
            yield _convert_record(record, candidate_events, metadata)


def _open(path: Path) -> tuple[Any, Generator[Any, None, None]]:
    """Start the upstream stream; return its raw metadata and the iterator over result records."""
    stream = iter_results(path)
    return next(stream), stream


def _metadata(path: Path, raw: Any) -> RetrievalMetadata:
    """Validate raw upstream metadata into RetrievalMetadata, raising ValueError if malformed."""
    try:
        if not isinstance(raw, dict):
            raise ValueError('metadata must be an object')
        if sum(key in raw for key in _DIRECTION_KEYS) == 1:
            raise ValueError('query_platform and candidate_platform must be supplied together')
        return RetrievalMetadata.model_validate({key: raw[key] for key in _METADATA_KEYS if key in raw})
    except ValueError as error:
        raise ValueError(f'malformed retrieval metadata in {path}: {error}') from error


def _candidate_events(path: Path, raw_metadata: Any) -> dict[str, Any]:
    """Return upstream's candidate_events by uid (top-only files), or {} when absent."""
    events = raw_metadata.get('candidate_events', [])
    try:
        if not isinstance(events, list):
            raise TypeError('candidate_events must be a list')
        uids = [e['event_uid'] for e in events]
        if not all(isinstance(uid, str) for uid in uids):
            raise TypeError('candidate event UIDs must be strings')
    except (TypeError, KeyError) as error:
        raise ValueError(f'malformed candidate_events in {path}: {error!r}') from error
    duplicated = sorted(u for u, n in Counter(uids).items() if n > 1)
    if duplicated:
        raise ValueError(f'duplicate candidate_events uids in {path}: {duplicated}')
    return dict(zip(uids, events, strict=True))


def _convert_record(
    record: Any, candidate_events: dict[str, Any], metadata: RetrievalMetadata
) -> RetrievalResult | InvalidRecord:
    """Convert one upstream result dict, or describe why it is invalid."""
    try:
        if not isinstance(record['candidates'], list):
            raise TypeError(f"candidates must be a list, got {type(record['candidates']).__name__}")
        candidates = tuple(
            Candidate(
                rank=entry.get('rank', rank), score=entry['score'],
                event=event_from_retrieval(_resolve(entry, candidate_events), metadata.candidate_platform))
            for rank, entry in enumerate(record['candidates'], start=1))
        return RetrievalResult(
            query_event=event_from_retrieval(record['query'], metadata.query_platform), candidates=candidates,
            query_platform=metadata.query_platform, candidate_platform=metadata.candidate_platform)
    except (ValueError, KeyError, TypeError, AttributeError) as error:
        return InvalidRecord(_readable_uid(record), f'{type(error).__name__}: {error}', metadata.query_platform)


def _readable_uid(record: Any) -> str | None:
    """Return the query event UID if it can be read."""
    try:
        uid = record['query']['event_uid']
    except (KeyError, TypeError):
        return None
    return uid if isinstance(uid, str) else None


def _resolve(entry: Any, candidate_events: dict[str, Any]) -> Any:
    """Return the upstream event dict of a candidate entry (inline, or looked up for top-only shape)."""
    if 'event' in entry:
        return entry['event']
    return candidate_events[entry['event_uid']]


def event_from_retrieval(raw: Any, platform: Platform) -> Event:
    """Map an upstream event dict (markets under 'contracts') to an Event."""
    if raw.get('platform', platform) != platform:
        raise ValueError(f"event {raw['event_uid']} has platform {raw['platform']!r}; expected {platform}")
    return Event(
        event_uid=raw['event_uid'], title=raw.get('title'), category=raw.get('category'),
        markets=tuple(_market(c) for c in raw['contracts']))


def _market(raw: Any) -> Market:
    """Map an upstream profile row to a Market."""
    return Market(
        market_uid=raw['market_uid'], market_title=raw.get('market_title'), yes_means=raw.get('yes_means'),
        rules=raw.get('rules'), close_time_ms=raw.get('close_time_ms'), rules_hash=raw.get('rules_hash'))
