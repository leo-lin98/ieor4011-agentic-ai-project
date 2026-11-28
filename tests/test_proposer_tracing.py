"""Integration tests for Langfuse tracing: a real run through the patched OpenAI SDK, spans captured in memory."""
import asyncio
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import httpx2
import langfuse.openai  # noqa: F401  (patches the OpenAI SDK, as proposer.__main__ does)
from langfuse import Langfuse
from langfuse._client.attributes import LangfuseOtelSpanAttributes as Attr
from langfuse._client.resource_manager import LangfuseResourceManager
from openai import AsyncOpenAI
from opentelemetry.sdk.trace import ReadableSpan
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter

import collector.flags
from proposer import config
from proposer.llm import OpenAIProposerClient
from proposer.runner import run

SHA = 'b' * 64
REVISION = 'a' * 40
USAGE = {'input_tokens': 120, 'output_tokens': 30, 'total_tokens': 150,
         'input_tokens_details': {'cached_tokens': 0}, 'output_tokens_details': {'reasoning_tokens': 10}}


def raw_event(platform, event_id):
    return {
        'platform': platform, 'event_uid': f'{platform}:{event_id}', 'title': f'title {event_id}',
        'category': 'Politics',
        'contracts': [{
            'market_uid': f'{platform}:{event_id}-A', 'market_title': 'm', 'yes_means': 'y', 'rules': 'r',
            'close_time_ms': 1767225600000.0, 'rules_hash': f'hash-{event_id}',
        }],
    }


def write_candidates(path, kalshi_ids):
    results = [{'query': raw_event('KALSHI', k), 'candidates': [{'event': raw_event('POLYUS', f'{k}P1'), 'score': 0.9}]}
               for k in kalshi_ids]
    metadata = {'model': 'm', 'resolved_revision': REVISION, 'mapping_sha256': SHA}
    text = '{"metadata":' + json.dumps(metadata) + ',"results":[' + ','.join(json.dumps(r) for r in results) + ']}'
    Path(path).write_text(text, encoding='utf-8')


def identical_answer(kalshi_uid, polyus_uid):
    legs = [kalshi_uid, polyus_uid]
    return {'matches': [{
        'relationship': 'identical', 'kalshi_legs': [kalshi_uid], 'polyus_legs': [polyus_uid],
        'explanation': {'yes_conditions': [{'market_uid': u, 'yes_condition': 'yes'} for u in legs],
                        'assumptions': [], 'rule_differences': [], 'summary': 'same outcome'},
    }]}


def responses_body(answer):
    return {
        'id': 'resp_1', 'object': 'response', 'created_at': 0, 'model': config.MODEL, 'status': 'completed',
        'output': [{'type': 'message', 'id': 'msg_1', 'role': 'assistant', 'status': 'completed',
                    'content': [{'type': 'output_text', 'text': json.dumps(answer), 'annotations': []}]}],
        'parallel_tool_calls': False, 'tool_choice': 'auto', 'tools': [], 'usage': USAGE,
    }


def openai_client(answer_for):
    """A real AsyncOpenAI whose HTTP layer answers each request with answer_for(request_text)."""
    def handle(request):
        return httpx2.Response(200, json=responses_body(answer_for(request.content.decode('utf-8'))))
    return AsyncOpenAI(api_key='test-key', max_retries=0,
                       http_client=httpx2.AsyncClient(transport=httpx2.MockTransport(handle)))


def answer_identical(request_text):
    kalshi_id = next(k for k in ('K1', 'K2') if f'KALSHI:{k}-A' in request_text)
    return identical_answer(f'KALSHI:{kalshi_id}-A', f'POLYUS:{kalshi_id}P1-A')


def answer_unknown_market(request_text):
    return identical_answer('KALSHI:NOPE-A', 'POLYUS:NOPE-A')


class TracingCase(unittest.TestCase):
    def setUp(self):
        LangfuseResourceManager.reset()
        self.addCleanup(LangfuseResourceManager.reset)
        self.exporter = InMemorySpanExporter()
        self.langfuse = Langfuse(public_key='pk-lf-test', secret_key='sk-lf-test', base_url='http://localhost',
                                 span_exporter=self.exporter)
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.candidates = root / 'candidates.json'
        self.proposals = root / 'proposals'
        patcher = mock.patch.object(collector.flags, 'FLAGS_PATH', root / 'flags' / 'match_flags.parquet')
        patcher.start()
        self.addCleanup(patcher.stop)

    def go(self, answer_for, run_id):
        async def body():
            async with openai_client(answer_for) as client:
                proposer = OpenAIProposerClient(client=client, model=config.MODEL, reasoning_effort='medium',
                                                max_output_tokens=1000)
                return await run(proposer, self.candidates, self.proposals, run_id, 2)
        summary = asyncio.run(body())
        self.langfuse.flush()
        return summary

    def spans(self, name):
        return [s for s in self.exporter.get_finished_spans() if s.name == name]

    def generations(self):
        return [s for s in self.exporter.get_finished_spans()
                if (s.attributes or {}).get(Attr.OBSERVATION_TYPE) == 'generation']


def attr(span: ReadableSpan, key: str) -> str:
    """The span's string attribute; fails the test if it is missing or not a string."""
    value = (span.attributes or {}).get(key)
    if not isinstance(value, str):
        raise AssertionError(f'span {span.name} attribute {key} is {value!r}, expected a string')
    return value


def span_id(span: ReadableSpan) -> int:
    """The span's own id."""
    if span.context is None:
        raise AssertionError(f'span {span.name} has no context')
    return span.context.span_id


def trace_id(span: ReadableSpan) -> int:
    """The id of the trace the span belongs to."""
    if span.context is None:
        raise AssertionError(f'span {span.name} has no context')
    return span.context.trace_id


def parent_id(span: ReadableSpan) -> int:
    """The id of the span's parent; fails the test if it is a root span."""
    if span.parent is None:
        raise AssertionError(f'span {span.name} has no parent')
    return span.parent.span_id


class AcceptedPairTrace(TracingCase):
    def test_one_trace_per_pair_with_session_input_and_output(self):
        write_candidates(self.candidates, ['K1'])
        self.go(answer_identical, 'run-a')
        [root] = self.spans('propose-pair')
        self.assertIsNone(root.parent)
        self.assertEqual(attr(root, Attr.OBSERVATION_TYPE), 'chain')
        self.assertEqual(attr(root, Attr.TRACE_SESSION_ID), 'run-a')
        self.assertEqual(json.loads(attr(root, Attr.OBSERVATION_INPUT)), {
            'kalshi_event': {'event_uid': 'KALSHI:K1', 'title': 'title K1'},
            'polyus_event': {'event_uid': 'POLYUS:K1P1', 'title': 'title K1P1'},
            'candidate_rank': 1, 'candidate_score': 0.9,
        })
        self.assertEqual(json.loads(attr(root, Attr.OBSERVATION_OUTPUT)), {
            'outcome': 'accepted',
            'matches': [{'relationship': 'identical', 'kalshi_legs': ['KALSHI:K1-A'],
                         'polyus_legs': ['POLYUS:K1P1-A'], 'summary': 'same outcome'}],
        })

    def test_llm_call_is_a_generation_nested_under_the_pair_with_model_and_usage(self):
        write_candidates(self.candidates, ['K1'])
        self.go(answer_identical, 'run-a')
        [root] = self.spans('propose-pair')
        [generation] = self.generations()
        self.assertEqual(trace_id(generation), trace_id(root))
        self.assertEqual(parent_id(generation), span_id(root))
        self.assertEqual(attr(generation, Attr.OBSERVATION_MODEL), config.MODEL)
        self.assertEqual(attr(generation, Attr.TRACE_SESSION_ID), 'run-a')
        usage = json.loads(attr(generation, Attr.OBSERVATION_USAGE_DETAILS))
        self.assertEqual((usage['input_tokens'], usage['output_tokens']), (120, 30))

    def test_each_pair_gets_its_own_trace_in_the_same_session(self):
        write_candidates(self.candidates, ['K1', 'K2'])
        self.go(answer_identical, 'run-b')
        roots = self.spans('propose-pair')
        self.assertEqual(len(roots), 2)
        self.assertEqual(len({trace_id(r) for r in roots}), 2)
        self.assertEqual({attr(r, Attr.TRACE_SESSION_ID) for r in roots}, {'run-b'})


class RejectedPairTrace(TracingCase):
    def test_rejected_pair_is_a_warning_with_both_attempts_and_the_reason(self):
        write_candidates(self.candidates, ['K1'])
        summary = self.go(answer_unknown_market, 'run-c')
        self.assertEqual(summary.rejected, 1)
        [root] = self.spans('propose-pair')
        self.assertEqual(attr(root, Attr.OBSERVATION_LEVEL), 'WARNING')
        self.assertIn('is not in the Kalshi event', attr(root, Attr.OBSERVATION_STATUS_MESSAGE))
        output = json.loads(attr(root, Attr.OBSERVATION_OUTPUT))
        self.assertEqual(output['outcome'], 'rejected')
        self.assertEqual(output['kind'], 'invalid_response')
        self.assertEqual([parent_id(g) for g in self.generations()], [span_id(root)] * 2)


if __name__ == '__main__':
    unittest.main()
