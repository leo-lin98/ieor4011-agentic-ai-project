"""Check that browser reviews round-trip through the proposer fixture schema."""
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest

from embeddings.reporting.proposer_review import load_case, saved_suggestions
from evaluation.proposer.fixtures import Fixture, score_saved


def raw_event(venue):
    return {
        'event_uid': f'{venue}:event', 'title': venue, 'category': 'Politics',
        'contracts': [{'market_uid': f'{venue}:contract', 'market_title': 'YES option',
                       'yes_means': 'Candidate wins', 'rules': 'Use certified results.',
                       'close_time_ms': 12345000, 'rules_hash': f'{venue}-rules'}],
    }


class ProposerReviewTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.db = self.enterContext(closing(sqlite3.connect(':memory:')))
        self.db.executescript('''
            CREATE TABLE matches(event_uid TEXT, candidate_uid TEXT);
            CREATE TABLE run_metadata(key TEXT, value TEXT);
        ''')

    def case_from(self, query, candidate):
        source = self.root / query
        source.write_text(json.dumps({
            'metadata': {'model': 'retrieval', 'resolved_revision': 'a' * 40, 'mapping_sha256': 'b' * 64,
                         'query_platform': query, 'candidate_platform': candidate},
            'results': [{'query': raw_event(query), 'candidates': [{'event': raw_event(candidate), 'score': 0.95}]}],
        }, separators=(',', ':')))
        self.db.execute('DELETE FROM run_metadata')
        self.db.execute('INSERT INTO run_metadata VALUES (?, ?)', ('retrieval_input', json.dumps(str(source))))
        ordered = (f'{query}:event', f'{candidate}:event')
        self.db.execute('INSERT INTO matches VALUES (?, ?)', ordered)
        return load_case(self.db, *ordered)

    def test_both_retrieval_directions_preserve_case_identity_and_prompt_inputs(self):
        forward = self.case_from('KALSHI', 'POLYUS')
        reverse = self.case_from('POLYUS', 'KALSHI')
        self.assertEqual(forward, reverse)
        self.assertEqual(reverse.kalshi_event.event_uid, 'KALSHI:event')
        self.assertEqual(reverse.polyus_event.markets[0].close_time_ms, 12345000)
        payload = reverse.model_dump(mode='json', exclude_unset=True)
        self.assertNotIn('expected', payload)
        before = Fixture.model_validate({'cases': [payload]})
        after = Fixture.model_validate({'cases': [{**payload, 'expected': [], 'review_notes': 'Different cutoff.'}]})
        self.assertEqual(before.input_hash, after.input_hash)
        saved = {'input_sha256': before.input_hash, 'cases': {reverse.id: {'outcome': 'empty', 'match_ids': []}}}
        scores = score_saved(after, saved)
        self.assertEqual((scores['reviewed_cases'], scores['false_matches'], scores['missed_matches']), (1, 0, 0))

    def test_saved_suggestions_are_exact_pair_scoped_and_read_only(self):
        path = self.root / 'proposals.sqlite3'
        with closing(sqlite3.connect(path)) as db, db:
            db.execute('''CREATE TABLE matches (relationship, kalshi_legs, polyus_legs, explanation,
                run_id, rules_hashes, kalshi_event_uid, polyus_event_uid)''')
            db.execute('INSERT INTO matches VALUES (?, ?, ?, ?, ?, ?, ?, ?)', (
                'identical', '["KALSHI:contract"]', '["POLYUS:contract"]', '{"summary": "Same payout."}',
                'run1', '{"KALSHI:contract":"old-hash"}', 'KALSHI:event', 'POLYUS:event',
            ))
        original = path.read_bytes()
        suggestion, = saved_suggestions(path, 'KALSHI:event', 'POLYUS:event')
        self.assertEqual(suggestion['polyus_legs'], ['POLYUS:contract'])
        self.assertEqual(suggestion['rules_hashes'], {'KALSHI:contract': 'old-hash'})
        self.assertEqual(saved_suggestions(path, 'KALSHI:event', 'POLYUS:other'), [])
        self.assertEqual(path.read_bytes(), original)

    def test_cannot_create_a_case_for_a_pair_outside_the_report(self):
        with self.assertRaisesRegex(ValueError, 'missing from the report'):
            load_case(self.db, 'KALSHI:event', 'POLYUS:other')
