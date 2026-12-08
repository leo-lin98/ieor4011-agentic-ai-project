"""Evaluate production proposer logic on reviewed historical contract sets in isolation."""
import argparse
import asyncio
import hashlib
import json
import os
import subprocess
from pathlib import Path

from openai import AsyncOpenAI
from proposer import config
from proposer.contract import Event, Market
from proposer.llm import OpenAIProposerClient
from proposer.prompt import SYSTEM_PROMPT
from proposer.propose import Accepted, propose_pair
from .__main__ import write
from .review_ui import WORK, load_json

# The schema requires POLYUS identifiers; aliases are internal and never represent venue identity.
PROMPT = SYSTEM_PROMPT.replace('Polymarket US', 'Polymarket international')


def make_event(event, market_ids, prefix, event_id):
    markets = []
    for m in event['markets']:
        mid = str(m['market_uid'])
        if mid in market_ids:
            markets.append(Market(market_uid=prefix + mid, market_title=m.get('market_title'),
                                  yes_means=m.get('yes_means'), rules=m.get('rules'),
                                  close_time_ms=m.get('close_time_ms'), rules_hash=None))
    if len(markets) != len(market_ids):
        raise ValueError('Selected market IDs missing or duplicated')
    return Event(event_uid=prefix + event_id, title=event.get('title'), category=event.get('category'), markets=tuple(markets))


async def run(snapshot, output, concurrency):
    review_bytes = subprocess.check_output(['git', 'show', snapshot + ':evaluation/historical/work/risk-label-reviews.json'])
    reviews = json.loads(review_bytes)['reviews']
    input_bytes = (WORK / 'model-inputs.json').read_bytes()
    inputs = {x['ticker']: x['input'] for x in json.loads(input_bytes)}
    label = json.loads(review_bytes)
    if hashlib.sha256(input_bytes).hexdigest() != label['source_hashes']['inputs_sha256']:
        raise ValueError('Snapshot and input hashes do not match')
    output = Path(output)
    if output.exists():
        raise ValueError('Output exists; choose a new file')
    result = {'snapshot_commit': snapshot, 'review_sha256': hashlib.sha256(review_bytes).hexdigest(),
              'inputs_sha256': hashlib.sha256(input_bytes).hexdigest(), 'model': config.MODEL,
              'reasoning_effort': config.REASONING_EFFORT, 'prompt': PROMPT,
              'design': 'One Kalshi contract against the human-selected candidate set, with synthetic event wrappers; international venue prompt; no human decision in model input.',
              'cases': []}
    write(output, result)
    sem = asyncio.Semaphore(concurrency)
    async with AsyncOpenAI(api_key=os.environ['OPENAI_API_KEY'], max_retries=config.API_MAX_RETRIES, timeout=config.API_TIMEOUT_S) as api:
        client = OpenAIProposerClient(api, config.MODEL, config.REASONING_EFFORT, config.MAX_OUTPUT_TOKENS)
        async def one(ticker, review):
            async with sem:
                row = {'ticker': ticker, 'review_decision': review['decision'], 'review_ids': review['ids']}
                try:
                    case = inputs[ticker]
                    ids = set(review['ids'])
                    if not ids:
                        return dict(row, status='not_tested', reason='No selected candidate contracts')
                    k = make_event(case['kalshi_event'], {ticker}, 'KALSHI:', ticker)
                    p = make_event(case['polymarket_candidate_set'], ids, 'POLYUS:', ticker)
                    response = await propose_pair(client, k, p, system_prompt=PROMPT)
                    if isinstance(response, Accepted):
                        return dict(row, status='ok', matches=[m.model_dump(mode='json') for m in response.matches])
                    return dict(row, status='failed', reason=response.reason)
                except Exception as exc:
                    return dict(row, status='failed', reason=f'{type(exc).__name__}: {exc}')
        tasks = [asyncio.create_task(one(t, r)) for t, r in reviews.items()]
        for task in asyncio.as_completed(tasks):
            row = await task
            result['cases'].append(row)
            write(output, result)
            print(row['ticker'], row['status'], flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--snapshot', default='f00a17f')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--concurrency', type=int, default=8)
    args = parser.parse_args()
    if args.concurrency < 1:
        parser.error('concurrency must be positive')
    asyncio.run(run(args.snapshot, args.output, args.concurrency))

if __name__ == '__main__':
    main()
