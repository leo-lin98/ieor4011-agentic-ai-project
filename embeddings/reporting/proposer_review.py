"""Load frozen proposer cases and saved suggestions for human contract review."""
from contextlib import closing
from functools import lru_cache
import json
from pathlib import Path
import sqlite3

from embeddings.prepare import build_events
from evaluation.proposer.fixtures import Case, digest
from proposer.adapter import InvalidRecord, event_from_retrieval, iter_retrieval_results
from proposer.contract import Event, platform_prefix

STARTER_FIXTURE = Path(__file__).resolve().parents[2] / 'evaluation' / 'proposer' / 'cases.json'


def _report_path(db: sqlite3.Connection, key: str) -> Path | None:
    row = db.execute('SELECT value FROM run_metadata WHERE key = ?', (key,)).fetchone()
    value = json.loads(row[0]) if row else None
    return Path(value) if isinstance(value, str) else None


@lru_cache(maxsize=16)
def _retrieval_query(path: Path, query: str, modified_ns: int):
    with closing(iter_retrieval_results(path, query_event_uid=query)) as records:
        return next(records, None)


def _profile_events(db: sqlite3.Connection, query: str, candidate: str) -> dict[str, Event]:
    """Recover complete contracts for legacy reports when their source JSON is gone."""
    import pyarrow.parquet as pq

    profiles = _report_path(db, 'profiles')
    if not profiles or not profiles.is_file():
        raise ValueError('The report is missing its source retrieval file and profile snapshot.')
    fields = ('platform', 'event_uid', 'title', 'category', 'market_uid', 'market_title', 'yes_means', 'rules')
    table = pq.read_table(
        profiles, columns=[*fields, 'close_time_ms', 'rules_hash'],
        filters=[('event_uid', 'in', [query, candidate])],
    )
    rows = table.to_pylist()
    saved = [
        tuple(row) for row in db.execute(
            f"SELECT {', '.join(fields)} FROM contracts WHERE event_uid IN (?, ?) ORDER BY market_uid",
            (query, candidate),
        )
    ]
    # A report can outlive a refreshed parquet file. Require the same contracts and visible rules.
    snapshot = [tuple(row[field] for field in fields) for row in sorted(rows, key=lambda row: row['market_uid'])]
    if not saved or snapshot != saved:
        raise ValueError('The profile snapshot differs from this report. Open a report with its source retrieval file.')
    events, _ = build_events(rows)
    return {row['event_uid']: event_from_retrieval(row, row['platform']) for row in events}


def load_case(db: sqlite3.Connection, query: str, candidate: str) -> Case:
    if not db.execute('SELECT 1 FROM matches WHERE event_uid = ? AND candidate_uid = ?', (query, candidate)).fetchone():
        raise ValueError('This event pair is missing from the report.')
    if platform_prefix(query) == platform_prefix(candidate):
        raise ValueError('Select one event from each venue.')
    source = _report_path(db, 'retrieval_input')
    if source and source.is_file():
        record = _retrieval_query(source, query, source.stat().st_mtime_ns)
        if record is None or isinstance(record, InvalidRecord):
            raise ValueError('The source retrieval file has no usable entry for this query event.')
        target = next((entry.event for entry in record.candidates if entry.event.event_uid == candidate), None)
        if target is None:
            raise ValueError('The candidate is missing from the source retrieval file.')
        events = {query: record.query_event, candidate: target}
    else:
        events = _profile_events(db, query, candidate)
    if set(events) != {query, candidate}:
        raise ValueError('The report is missing contract data for one or both venues.')
    kalshi, polyus = sorted(events.values(), key=lambda event: event.event_uid)
    uid = digest([event.model_dump(mode='json') for event in (kalshi, polyus)])
    return Case(id=f'pair-{uid[:20]}', kalshi_event=kalshi, polyus_event=polyus)


def saved_suggestions(path: Path | None, kalshi: str, polyus: str) -> list[dict]:
    if not path or not path.is_file():
        return []
    with closing(sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True)) as db:
        db.row_factory = sqlite3.Row
        rows = db.execute(
            """
            SELECT relationship, kalshi_legs, polyus_legs, explanation, run_id, rules_hashes
            FROM matches WHERE kalshi_event_uid = ? AND polyus_event_uid = ?
            ORDER BY relationship, kalshi_legs, polyus_legs
            """, (kalshi, polyus),
        )
        return [{**row, **{key: json.loads(row[key]) for key in
                          ('kalshi_legs', 'polyus_legs', 'explanation', 'rules_hashes')}} for row in rows]
