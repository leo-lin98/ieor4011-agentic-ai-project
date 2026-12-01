"""Verify retrieval formats and the venue-ordered proposer handoff."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from proposer.adapter import InvalidRecord, iter_retrieval_results, read_metadata
from proposer.response import Explanation, LegCondition, ProposedMatch, ProposerResponse, Relationship
from proposer.runner import run
from proposer.store import MatchStore

META = {'model': 'model', 'resolved_revision': 'revision', 'mapping_sha256': 'hash'}
POLYUS_FIRST = dict(META, query_platform='POLYUS', candidate_platform='KALSHI')


def event(platform, number):
    market_uid = f'{platform}:market-{number}'
    return {
        'event_uid': f'{platform}:event-{number}', 'platform': platform, 'title': f'Event {number}',
        'contracts': [{'market_uid': market_uid, 'rules_hash': f'hash-{market_uid}',
                       'yes_means': f'Yes condition for {market_uid}'}],
    }


def write_results(path, metadata, results):
    path.write_text(json.dumps({'metadata': metadata, 'results': results}, separators=(',', ':')))


class RetrievalDirectionTests(unittest.IsolatedAsyncioTestCase):
    async def test_compact_and_inline_polymarket_runs_keep_ranks_scores_and_venues(self):
        kalshi = [event('KALSHI', n) for n in range(1, 11)]
        queries = [event('POLYUS', n) for n in range(1, 4)]
        for compact in (True, False):
            with self.subTest(compact=compact), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                path = root / 'candidates.json'
                metadata = dict(POLYUS_FIRST, candidate_events=kalshi) if compact else POLYUS_FIRST
                results = []
                for query, count in zip(queries, (10, 2, 0), strict=True):
                    candidates = []
                    for rank, candidate in enumerate(kalshi[:count], 1):
                        entry = {'event_uid': candidate['event_uid']} if compact else {'event': candidate}
                        candidates.append(dict(entry, score=1 - rank / 20))
                    results.append(dict(query=query, candidates=candidates))
                write_results(path, metadata, results)
                self.assertEqual(read_metadata(path).query_platform, 'POLYUS')

                for limit in (3, 10):
                    client = SampleProposer()
                    proposals = root / f'proposals-{limit}'
                    with patch('collector.flags.FLAGS_PATH', root / f'flags-{limit}.parquet'):
                        summary = await run(client, path, proposals, 'sample', 1, candidate_limit=limit)
                    self.assertEqual((summary.query_platform, summary.query_events), ('POLYUS', 3))
                    expected_calls = [(f'KALSHI:market-{n}', 'POLYUS:market-1') for n in range(1, limit + 1)]
                    expected_calls += [('KALSHI:market-1', 'POLYUS:market-2'),
                                       ('KALSHI:market-2', 'POLYUS:market-2')]
                    self.assertEqual(summary.pairs_sent, len(expected_calls))
                    self.assertEqual(client.calls, expected_calls)
                    audits = [json.loads(line) for line in (proposals / 'sample/audit.jsonl').read_text().splitlines()]
                    for audit, query, count in zip(audits, queries, (10, 2, 0), strict=True):
                        self.assertEqual(audit['query_event_uid'], query['event_uid'])
                        self.assertEqual(audit['query_platform'], 'POLYUS')
                        self.assertEqual(audit['top_k'], [
                            {'event_uid': k['event_uid'], 'rank': rank, 'score': 1 - rank / 20}
                            for rank, k in enumerate(kalshi[:count], 1)
                        ])
                        self.assertEqual(audit['sent'], [e['event_uid'] for e in kalshi[:min(count, limit)]])

                    with MatchStore(proposals / 'matches.sqlite3') as store:
                        matches = list(store.matches_for_run('sample'))
                    self.assertEqual(len(matches), 1 if limit == 10 else 0)
                    if matches:
                        match, = matches
                        self.assertEqual((match.kalshi_event_uid, match.polyus_event_uid),
                                         ('KALSHI:event-5', 'POLYUS:event-1'))
                        self.assertEqual((match.candidate_rank, match.candidate_score), (5, 0.75))
                        self.assertEqual((match.kalshi_legs, match.polyus_legs),
                                         (('KALSHI:market-5',), ('POLYUS:market-1',)))
                        self.assertEqual(match.rules_hashes, {
                            'KALSHI:market-5': 'hash-KALSHI:market-5', 'POLYUS:market-1': 'hash-POLYUS:market-1',
                        })

    def test_direction_checks_event_venues_and_defaults_legacy_files_to_kalshi(self):
        k, p = event('KALSHI', 1), event('POLYUS', 1)
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'candidates.json'
            write_results(path, POLYUS_FIRST, [
                {'query': k, 'candidates': []},
                {'query': p, 'candidates': [{'event': p, 'score': 1}]},
                {'query': dict(p, platform='KALSHI'), 'candidates': []},
            ])
            self.assertTrue(all(isinstance(r, InvalidRecord) for r in iter_retrieval_results(path)))
            write_results(path, META, [{'query': k, 'candidates': [{'event': p, 'score': 1}]}])
            result, = iter_retrieval_results(path)
            self.assertEqual((result.query_platform, result.candidate_platform), ('KALSHI', 'POLYUS'))
            self.assertEqual(result.query_event.markets[0].market_uid, 'KALSHI:market-1')
            self.assertEqual(result.candidates[0].event.markets[0].market_uid, 'POLYUS:market-1')

    def test_rejects_partial_or_conflicting_direction(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'candidates.json'
            for invalid in (dict(META, query_platform='POLYUS'),
                            dict(POLYUS_FIRST, candidate_platform='POLYUS'),
                            dict(POLYUS_FIRST, candidate_platform='OTHER')):
                write_results(path, invalid, [])
                with self.assertRaises(ValueError):
                    read_metadata(path)


class SampleProposer:
    def __init__(self):
        self.calls = []

    async def propose(self, messages):
        payload = json.loads(messages[1]['content'])
        kalshi, = payload['kalshi_event']['markets']
        polyus, = payload['polymarket_event']['markets']
        pair = kalshi['market_uid'], polyus['market_uid']
        self.calls.append(pair)
        for uid, market in zip(pair, (kalshi, polyus), strict=True):
            if market['yes_means'] != f'Yes condition for {uid}':
                raise AssertionError(f'Wrong payout condition for {uid}')
        if pair != ('KALSHI:market-5', 'POLYUS:market-1'):
            return ProposerResponse(matches=[])
        return ProposerResponse(matches=[ProposedMatch(
            relationship=Relationship.complementary, kalshi_legs=[pair[0]], polyus_legs=[pair[1]],
            explanation=Explanation(
                yes_conditions=[LegCondition(market_uid=uid, yes_condition='Test condition') for uid in pair],
                assumptions=[], rule_differences=[], summary='Complementary payout conditions.',
            ),
        )])
