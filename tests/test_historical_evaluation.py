import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from evaluation.historical import __main__ as h
from evaluation.historical.model import model_input


class HistoricalEvaluationTests(unittest.TestCase):
    def test_exact_sets_empty_multileg_and_failure(self):
        cases = [{'ticker': 'a', 'candidates': [{'id': '1'}, {'id': '2'}]},
                 {'ticker': 'b', 'candidates': []}, {'ticker': 'c', 'candidates': []}]
        result = h.score(cases, {'a': ['1', '2'], 'b': [], 'c': []}, [
            {'ticker': 'a', 'ids': ['2', '1']}, {'ticker': 'b', 'ids': []},
            {'ticker': 'c', 'status': 'abstained'}])
        self.assertEqual(result['exact'], 2)
        self.assertFalse(result['case_results'][2]['exact'])
        self.assertEqual(result['statuses']['abstained'], 1)

    def test_wrong_leg_and_outside_id(self):
        cases = [{'ticker': 'a', 'candidates': [{'id': '1'}, {'id': '2'}]}]
        result = h.score(cases, {'a': ['1']}, [{'ticker': 'a', 'ids': ['2']}])
        self.assertEqual(result['case_results'][0]['missed_ids'], ['1'])
        self.assertEqual(result['case_results'][0]['false_positive_ids'], ['2'])
        self.assertEqual(h.score(cases, {'a': []}, [{'ticker': 'a', 'ids': ['3']}])['statuses'], {'invalid_outside_candidates': 1})

    def test_duplicate_prediction_is_set_normalized(self):
        cases = [{'ticker': 'a', 'candidates': [{'id': '1'}]}]
        row = h.score(cases, {'a': ['1']}, [{'ticker': 'a', 'ids': ['1', '1']}])['case_results'][0]
        self.assertTrue(row['exact'])
        self.assertTrue(row['duplicate_prediction_ids'])

    def test_fallback_and_success_cache(self):
        calls = []
        def fake(url):
            calls.append(url)
            if '/historical/' not in url:
                return 404, b'{}', 'http_404'
            return 200, b'{"market":{"ticker":"T","rules_primary":"long enough rule text for this test case"}}', None
        with tempfile.TemporaryDirectory() as d:
            first = h.retrieve_kalshi(d, 'T', requester=fake)
            second = h.retrieve_kalshi(d, 'T', requester=fake)
            self.assertIsNone(first['error'])
            self.assertEqual(first, second)
            self.assertEqual(len(calls), 2)
            self.assertEqual(len(list(Path(d).rglob('*.json'))), 2)

    def test_kalshi_server_failure_does_not_trigger_fallback(self):
        calls = []
        def failing(url):
            calls.append(url)
            return 503, b'{}', 'http_503'
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(h.retrieve_kalshi(d, 'T', requester=failing)['error'], 'http_503')
        self.assertEqual(len(calls), 1)

    def test_retries_and_missing_rules(self):
        class Response:
            status = 200
            def __enter__(self): return self
            def __exit__(self, *args): pass
            def read(self): return b'{}'
        attempts = []
        with patch.object(h, 'urlopen', side_effect=[h.URLError('temporary'), Response()]), patch.object(h.time, 'sleep'):
            status, _, error = h.request('https://example.com', retries=1, audit=attempts)
            self.assertEqual((status, error), (200, None))
        self.assertEqual(len(attempts), 2)
        self.assertIsNotNone(attempts[0]['error'])
        item = {'error': None, 'response': {'market': {'ticker': 'T'}}, 'content_sha256': 'x', 'retrieved_at': 't', 'endpoint': 'e'}
        self.assertEqual(h.evidence(item, 'kalshi')['reason'], 'empty_or_generic_text')

    def test_id_mismatch_and_refresh_keeps_versions(self):
        with tempfile.TemporaryDirectory() as d:
            wrong = lambda url: (200, b'{"id":"other"}', None)
            self.assertEqual(h.capture(d, 'polymarket', '1', 'https://example.com', requester=wrong)['error'], 'id_mismatch')
            good = lambda url: (200, b'{"id":"1"}', None)
            h.capture(d, 'polymarket', '1', 'https://example.com', refresh=True, requester=good)
            self.assertEqual(len(list(Path(d).rglob('*.json'))), 2)

    def test_ingestion_join_and_dedup(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d); source = root / 'source'; source.mkdir()
            fixtures = {'CandidateMatchesAll.json': [{'ticker.kalshi':'T', 'title.kalshi':'Title', 'markets.polym':[{'id.polym':1,'question.polym':'Q'}, {'id.polym':1,'question.polym':'Q'}]}],
                        'MarketMatchCheck_sample_labeled.json': [{'ticker.kalshi':'T','markets':[{'id.polym':1}]}],
                        'OpenAIResponses_gpt-4.1.json': [], 'OpenAIResponses_gpt-4o-2024-08-06.json': [], 'LICENSE': ''}
            hashes = {}
            for name, obj in fixtures.items():
                body = b'' if name == 'LICENSE' else json.dumps(obj).encode()
                (source / name).write_bytes(body); hashes[name] = h.digest(body)
            with patch.object(h, 'HASHES', hashes): stats = h.ingest(source, root / 'work')
            self.assertEqual(stats['candidate_entries'], 2)
            self.assertEqual(stats['unique_candidate_ids'], 1)
            self.assertEqual(stats['issues']['duplicate_candidate_ids'], {'T': ['1']})
            self.assertNotIn('markets', h.read(root / 'work' / 'inputs.json')['cases'][0])

    def test_model_input_excludes_outcomes_and_labels(self):
        case = {'ticker':'T','title':'T','evidence':{'fields':{'rules_primary':'rule','result':'yes'}},
                'candidates':[{'id':'1','title':'Q','evidence':{'fields':{'description':'rule','outcomes':['Yes','No'], 'closed': True}}}], 'label':['1']}
        encoded = json.dumps(model_input(case))
        self.assertNotIn('outcomes', encoded)
        self.assertNotIn('label', encoded)
        self.assertNotIn('result', encoded)


if __name__ == '__main__': unittest.main()
