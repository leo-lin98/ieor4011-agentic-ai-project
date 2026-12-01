"""Exercise the real SDK and Lite server with mocked OpenAI Responses HTTP."""
import asyncio
import contextlib
import io
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import httpx
import httpx2
from langfuse._client.resource_manager import LangfuseResourceManager
from openai import AsyncOpenAI

from evaluation.proposer import __main__ as experiments
from evaluation.proposer.fixtures import Fixture
from judge.pipeline import PROPOSER_ENTRY
from proposer import __main__ as cli, config
from proposer.runner import run
from proposer.llm import OpenAIProposerClient
from proposer.tracing import LiteSettings, ProposerTracing, finish

try:
    from langfuse_lite import serve
except ImportError:
    serve = None

INPUT_MARKER = 'market-rules-private-marker'
OUTPUT_MARKER = 'assistant-output-private-marker'
USAGE = {
    'input_tokens': 120, 'output_tokens': 30, 'total_tokens': 150,
    'input_tokens_details': {'cached_tokens': 20}, 'output_tokens_details': {'reasoning_tokens': 0},
}


def raw_event(venue, uid):
    return {
        'event_uid': f'{venue}:{uid}', 'title': uid, 'category': 'Politics',
        'contracts': [{'market_uid': f'{venue}:{uid}-{leg}', 'market_title': leg, 'yes_means': 'yes',
                       'rules': INPUT_MARKER, 'close_time_ms': 1, 'rules_hash': 'hash'}
                      for leg in ('A', 'B')],
    }


def retrieval(path, *, reverse=False, count=2, invalid=True):
    venues = ['POLYUS', 'KALSHI'] if reverse else ['KALSHI', 'POLYUS']
    metadata = dict(model='retrieval', resolved_revision='a' * 40, mapping_sha256='b' * 64,
                    query_platform=venues[0], candidate_platform=venues[1])
    records = [
        {'query': raw_event(venues[0], str(i)), 'candidates': [
            {'event': raw_event(venues[1], str(i)), 'score': 0.9}]} for i in range(count)
    ]
    if invalid:
        records.append({'query': {}, 'candidates': 'invalid'})
    path.write_text('{"metadata":' + json.dumps(metadata) + ',"results":['
                    + ','.join(json.dumps(record) for record in records) + ']}')


def answer(kalshi, polyus, relationship='identical'):
    return {'matches': [{'relationship': relationship, 'kalshi_legs': kalshi, 'polyus_legs': polyus,
                         'explanation': {'yes_conditions': [
                             {'market_uid': leg, 'yes_condition': 'yes'} for leg in kalshi + polyus],
                             'assumptions': [], 'rule_differences': [], 'summary': OUTPUT_MARKER}}]}


def response(output, model='gpt-4.1', usage=USAGE):
    return {
        'id': 'resp_1', 'object': 'response', 'created_at': 0, 'model': model, 'status': 'completed',
        'output': [{'type': 'message', 'id': 'msg_1', 'role': 'assistant', 'status': 'completed',
                    'content': [{'type': 'output_text', 'text': json.dumps(output), 'annotations': []}]}],
        'parallel_tool_calls': False, 'tool_choice': 'auto', 'tools': [], 'usage': usage,
    }


def openai_factory(respond):
    def factory(**kwargs):
        async def handle(request):
            await asyncio.sleep(0)
            payload = json.loads(request.content)
            return httpx2.Response(200, json=respond(payload['input']))
        return AsyncOpenAI(**kwargs, http_client=httpx2.AsyncClient(transport=httpx2.MockTransport(handle)))
    return factory


def empty_client(**kwargs):
    return openai_factory(lambda _: response({'matches': []}))(**kwargs)


@unittest.skipUnless(serve, 'requires langfuse-lite==0.1.1')
class LangfuseLiteTest(unittest.TestCase):
    def setUp(self):
        LangfuseResourceManager.reset()
        self.lite = serve()
        self.addCleanup(self.lite.process.stdout.close)
        self.addCleanup(self.lite.stop)
        self.addCleanup(LangfuseResourceManager.reset)
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.enterContext(patch.dict(os.environ, {
            **self.lite.env, 'LANGFUSE_LITE_DB': self.lite.db, 'OPENAI_API_KEY': 'mock-key',
        }))
        self.settings = LiteSettings.from_environment()

    def _cli_batch(self, path, run_id, factory=empty_client):
        terminal = io.StringIO()
        with patch.object(cli, 'AsyncOpenAI', factory), patch.object(config, 'PROPOSALS_DIR', self.root / 'proposals'), \
                patch('proposer.runner.write_to_t2'), contextlib.redirect_stdout(terminal):
            summary = asyncio.run(cli._run_with_openai('mock-key', path, run_id, 2, 1))
        cost = json.loads(terminal.getvalue().split('Proposer cost estimate: ')[1])
        return summary, cost

    def test_venue_order_retry_metadata_and_cached_pricing(self):
        def respond(messages):
            pair = json.loads(messages[1]['content'])
            uid = pair['kalshi_event']['title']
            self.assertEqual(uid, pair['polymarket_event']['title'])
            if uid == '1':
                return response({'matches': []})
            if len(messages) == 2:
                # A schema error must retain the billed response's usage, without retaining the error text.
                return response({'matches': OUTPUT_MARKER})
            self.assertIn(OUTPUT_MARKER, messages[-1]['content'])
            return response(answer([f'KALSHI:{uid}-A'], [f'POLYUS:{uid}-A']))

        for reverse, run_id in [(False, 'forward'), (True, 'reverse')]:
            with self.subTest(reverse=reverse):
                path = self.root / f'{run_id}.json'
                retrieval(path, reverse=reverse)
                LangfuseResourceManager.reset()
                summary, cost = self._cli_batch(path, run_id, openai_factory(respond))
                self.assertEqual((summary.pairs_sent, summary.matches, summary.rejected), (2, 1, 1))
                self.assertEqual((cost['status'], cost['generations'], cost['expected_generations']), ('complete', 3, 3))
                self.assertEqual(cost['models'], ['gpt-4.1'])
                self.assertEqual((cost['input_tokens'], cost['output_tokens']), (360, 90))
                per_call = (100 * 2 + 20 * 0.5 + 30 * 8) / 1_000_000
                self.assertAlmostEqual(cost['estimated_usd'], 3 * per_call)
                self.assertAlmostEqual(cost['estimated_usd_per_pair'], 3 * per_call / 2)
                rows = json.loads(self.lite.cli('sql', f"SELECT * FROM observations WHERE session_id='{run_id}'", '--json'))
                roots = {row['id']: row for row in rows if row['type'] == 'CHAIN'}
                self.assertEqual({json.loads(row['output'])['outcome'] for row in roots.values()}, {'accepted', 'empty'})
                for row in rows:
                    if row['type'] == 'GENERATION':
                        self.assertEqual(row['trace_id'], roots[row['parent_observation_id']]['trace_id'])
                        self.assertIsNone(row['input'])
                        self.assertIsNone(row['output'])
                    else:
                        venues = json.loads(row['input'])
                        self.assertTrue(venues['kalshi_event_uid'].startswith('KALSHI:'))
                        self.assertTrue(venues['polyus_event_uid'].startswith('POLYUS:'))
                with contextlib.closing(sqlite3.connect(self.lite.db)) as db:
                    for body, in db.execute('SELECT body FROM otlp_requests'):
                        self.assertNotIn(INPUT_MARKER.encode(), body)
                        self.assertNotIn(OUTPUT_MARKER.encode(), body)

    def test_dropped_retry_turns_a_complete_run_partial(self):
        def respond(messages):
            if len(messages) == 2:
                return response(answer(['KALSHI:wrong'], ['POLYUS:wrong']))
            return response({'matches': []})

        sdk = self.settings.client()
        tracing = ProposerTracing(sdk, 'dropped-retry')
        path = self.root / 'retry.json'
        retrieval(path, count=1, invalid=False)

        async def batch():
            async with openai_factory(respond)(api_key='mock-key') as client:
                proposer = OpenAIProposerClient(client, 'gpt-6-luna', 'medium', 1000, tracing=tracing)
                return await run(proposer, path, self.root / 'proposals', 'dropped-retry', 2, tracing=tracing)

        with patch('proposer.runner.write_to_t2'):
            summary = asyncio.run(batch())
        finish(sdk)
        self.assertEqual(tracing.cost_report(self.settings.database, pairs_sent=summary.pairs_sent,
                                             completed=True)['status'], 'complete')
        with contextlib.closing(sqlite3.connect(self.lite.db)) as db:
            db.execute("DELETE FROM observations WHERE type='GENERATION' AND json_extract(metadata,'$.attempt')='2'")
            db.commit()
        report = tracing.cost_report(self.settings.database, pairs_sent=summary.pairs_sent, completed=True)
        self.assertEqual((report['observed_pairs'], report['generations'], report['expected_generations']), (1, 1, 2))
        self.assertEqual(report['status'], 'partial')
        self.assertIsNone(report['estimated_usd_per_pair'])

    def test_missing_spans_missing_usage_rejection_and_missing_model_price(self):
        def respond(messages):
            uid = json.loads(messages[1]['content'])['kalshi_event']['title']
            if uid == '0':
                return response(answer(['KALSHI:wrong'], ['POLYUS:wrong']))
            if uid == '1':
                return response({'matches': []}, usage=None)
            if uid == '2':
                return response({'matches': []}, model='gpt-6-luna',
                                usage={**USAGE, 'output_tokens_details': {'reasoning_tokens': 10}})
            return response({'matches': []}, model='no-rate-test-model')

        sdk = self.settings.client()
        tracing = ProposerTracing(sdk, 'partial')
        path = self.root / 'partial.json'
        retrieval(path, count=4, invalid=False)

        async def batch():
            async with openai_factory(respond)(api_key='mock-key') as client:
                proposer = OpenAIProposerClient(client, 'gpt-6-luna', 'medium', 1000, tracing=tracing)
                return await run(proposer, path, self.root / 'proposals', 'partial', 2, tracing=tracing)

        with patch('proposer.runner.write_to_t2'):
            summary = asyncio.run(batch())
        finish(sdk)
        report = tracing.cost_report(self.settings.database, pairs_sent=summary.pairs_sent, completed=True)
        self.assertEqual(summary.rejected, 1)
        self.assertEqual(report['expected_generations'], 5)
        self.assertEqual(report['generations_with_usage'], 4)
        self.assertEqual(report['generations_with_pricing'], 3)
        self.assertIsNone(report['estimated_usd_per_pair'])
        self.assertEqual(report['status'], 'partial')
        rows = json.loads(self.lite.cli('sql', "SELECT output FROM observations WHERE type='CHAIN'", '--json'))
        self.assertIn({'outcome': 'rejected', 'kind': 'invalid_response', 'attempts': 2},
                      [json.loads(row['output']) for row in rows])
        with contextlib.closing(sqlite3.connect(self.lite.db)) as db:
            luna_cost, = db.execute("SELECT total_cost FROM observations WHERE model='gpt-6-luna'").fetchone()
            self.assertAlmostEqual(luna_cost, (100 * 0.1 + 20 * 0.01 + 30 * 0.5) / 1_000_000)
            db.execute("DELETE FROM observations WHERE type='CHAIN'")
            db.commit()
        report = tracing.cost_report(self.settings.database, pairs_sent=4, completed=True)
        self.assertEqual(report['observed_pairs'], 0)

    def test_empty_invalid_input_and_pipeline_subprocess(self):
        path = self.root / 'empty.json'
        retrieval(path, count=0)
        summary, cost = self._cli_batch(path, 'empty')
        self.assertEqual((summary.pairs_sent, summary.rejected), (0, 1))
        self.assertEqual((cost['status'], cost['expected_generations']), ('complete', 0))
        self.assertIsNone(cost['estimated_usd_per_pair'])

        path = self.root / 'pipeline.json'
        retrieval(path, count=1, reverse=True, invalid=False)
        script = (
            'import sys\nsys.path.insert(0, "tests")\n'
            'from test_proposer_langfuse_lite import empty_client\n'
            'import proposer.__main__ as cli\ncli.AsyncOpenAI = empty_client\n' + PROPOSER_ENTRY
        )
        child = subprocess.run(
            [sys.executable, '-c', script, str(self.root / 'pipeline'), '--candidates', str(path), '--concurrency', '2'],
            check=True, capture_output=True, text=True,
        )
        cost = json.loads(child.stdout.splitlines()[0].split('Proposer cost estimate: ')[1])
        self.assertEqual((cost['status'], cost['generations']), ('complete', 1))

    def test_stopped_lite_and_original_batch_failure(self):
        path = self.root / 'down.json'
        retrieval(path, count=1, invalid=False)
        original = RuntimeError('original failure ' + INPUT_MARKER)

        def fail(_):
            raise original

        sdk = self.settings.client()
        with patch.object(LiteSettings, 'client', return_value=sdk), \
                patch.object(cli, 'AsyncOpenAI', openai_factory(fail)), \
                patch.object(config, 'PROPOSALS_DIR', self.root / 'proposals'), patch('proposer.runner.write_to_t2'), \
                patch.object(sdk, 'shutdown', side_effect=RuntimeError('export failure')), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            with self.assertRaises(RuntimeError) as raised:
                asyncio.run(cli._run_with_openai('mock-key', path, 'interrupted', 2, 1))
        self.assertIs(raised.exception, original)
        self.assertIn('"status": "partial"', out.getvalue())
        finish(sdk)
        with contextlib.closing(sqlite3.connect(self.lite.db)) as db:
            for body, in db.execute('SELECT body FROM otlp_requests'):
                self.assertNotIn(INPUT_MARKER.encode(), body)
        self.lite.stop()
        summary, report = self._cli_batch(path, 'down')
        self.assertEqual(summary.pairs_sent, 1)
        self.assertEqual(report['status'], 'unavailable')
        factory = Mock()
        with self.assertRaises(httpx.TransportError):
            experiments.run_comparison(Fixture.read(experiments.DEFAULT_CASES), self.settings, 'mock-key',
                                       self.root / 'no-run', 1, openai_factory=factory)
        factory.assert_not_called()

    def test_experiments_reuse_items_compare_decisions_and_rescore(self):
        fixture = Fixture.read(experiments.DEFAULT_CASES)
        case, rejected, empty = fixture.cases
        kalshi = [m.market_uid for m in case.kalshi_event.markets]
        polyus = [m.market_uid for m in case.polyus_event.markets]
        calls = []

        def respond(messages):
            calls.append(messages)
            payload = json.loads(messages[1]['content'])
            title = payload['kalshi_event']['title']
            if title == rejected.kalshi_event.title:
                return response(answer(['KALSHI:wrong'], ['POLYUS:wrong']))
            if title == empty.kalshi_event.title:
                return response({'matches': []})
            legs = kalshi[:2] if messages[0]['content'] == experiments.PROMPTS['baseline'] else kalshi[1::-1]
            return response(answer(legs, polyus[:1], 'basket'))

        output = self.root / 'experiments'
        with patch('proposer.runner.write_to_t2') as t2, contextlib.redirect_stdout(io.StringIO()):
            experiments.run_comparison(fixture, self.settings, 'mock-key', output, 2,
                                       openai_factory=openai_factory(respond))
        t2.assert_not_called()
        self.assertEqual(set(self.root.iterdir()), {output})
        self.assertEqual(len(calls), 8)
        baseline, variant = [json.loads((output / f'{name}.json').read_text()) for name in experiments.PROMPTS]
        self.assertEqual(baseline['quality']['status'], 'pending')
        self.assertEqual(baseline['item_ids'], variant['item_ids'])
        self.assertNotEqual(baseline['experiment_id'], variant['experiment_id'])
        self.assertEqual(baseline['cases'][case.id]['match_ids'], variant['cases'][case.id]['match_ids'])
        self.assertEqual(baseline['cases'][rejected.id]['kind'], 'invalid_response')
        self.assertEqual(baseline['cost']['generations_with_usage'], 4)
        rows = json.loads(self.lite.cli('sql', "SELECT input, output FROM observations WHERE type='GENERATION'", '--json'))
        self.assertTrue(any('Settlement-rule example' in row['input'] and OUTPUT_MARKER in row['output'] for row in rows))
        run_ids = [result['experiment_id'] for result in (baseline, variant)]
        comparison = json.loads(self.lite.cli('compare', *run_ids, '--json'))
        self.assertCountEqual([item['itemId'] for item in comparison['items']], baseline['item_ids'].values())
        for item in comparison['items']:
            self.assertEqual(set(item['runs']), set(run_ids))
            self.assertEqual(item['runs'][run_ids[0]]['output'], item['runs'][run_ids[1]]['output'])

        LangfuseResourceManager.reset()
        sdk = self.settings.client()
        dataset, items = experiments.import_fixture(sdk, fixture)
        self.assertEqual({item.id for item in dataset.items}, set(items) & set(baseline['item_ids'].values()))
        finish(sdk)

        labeled = fixture.model_dump(mode='json', exclude_unset=True)
        labeled['cases'][0]['expected'] = [
            {'relationship': 'basket', 'kalshi_legs': [kalshi[0], kalshi[2]], 'polyus_legs': polyus[:1]},
        ]
        labeled['cases'][1]['expected'] = []
        labeled_path = self.root / 'labeled.json'
        labeled_path.write_text(json.dumps(labeled))
        with patch.object(sys, 'argv', ['proposer', 'score', '--fixture', str(labeled_path), str(output / 'baseline.json')]), \
                patch.object(experiments, 'run_comparison') as rerun, contextlib.redirect_stdout(io.StringIO()) as out:
            experiments.main()
        rerun.assert_not_called()
        scores = json.loads(out.getvalue())
        self.assertEqual((scores['reviewed_cases'], scores['all_cases'], scores['reviewed_unusable']), (2, 3, 1))
        self.assertEqual((scores['false_matches'], scores['missed_matches']), (1, 1))
        self.assertEqual(len(calls), 8)

        del labeled['cases'][1]['expected']
        labeled['cases'][2]['expected'] = []
        reviewed = Fixture.model_validate(labeled)
        LangfuseResourceManager.reset()
        output = self.root / 'reviewed'
        with contextlib.redirect_stdout(io.StringIO()):
            experiments.run_comparison(reviewed, self.settings, 'mock-key', output, 2,
                                       openai_factory=openai_factory(respond))
        for name in experiments.PROMPTS:
            saved = json.loads((output / f'{name}.json').read_text())
            self.assertEqual(saved['cost']['generations_with_usage'], 4)
            quality = saved['quality']
            self.assertEqual((quality['reviewed_cases'], quality['all_cases'], quality['reviewed_unusable']), (2, 3, 0))
            self.assertEqual(quality['cases'][empty.id], {
                'false_matches': 0, 'missed_matches': 0, 'reviewed_unusable': 0,
            })
            self.assertNotIn(rejected.id, quality['cases'])
        scores = json.loads(self.lite.cli('sql', 'SELECT name, value FROM scores', '--json'))
        self.assertEqual(len(scores), 12)
        self.assertIn({'name': 'false_matches', 'value': 1}, scores)


if __name__ == '__main__':
    unittest.main()
