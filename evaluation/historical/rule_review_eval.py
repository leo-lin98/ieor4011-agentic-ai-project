"""Run the settlement-review branch on historical one-to-one human reviews.

Requires a checkout of the pinned branch and captured historical inputs. This adapter
uses the branch's verifier, judge, checks, and policy, while identifying the historical
international venue explicitly in model prompts. Each selected candidate is reviewed separately.
"""
import argparse
import hashlib
import json
import os
import sys
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

WORK = Path(__file__).resolve().parent / 'work'
ROOT = Path(__file__).resolve().parents[2]
BRANCH_COMMIT = '2bbbae7b996a6da36b148a64ffa80d160bed5f43'


def digest(value):
    return hashlib.sha256(value).hexdigest()


def snapshot(market, side):
    uid = ('KALSHI:' if side == 'kalshi' else 'POLYUS:') + str(market['market_uid'])
    text = market.get('rules') or ''
    if not text.strip():
        raise ValueError('Missing captured rules')
    documents = {('rules_primary' if side == 'kalshi' else 'description'): text}
    h = digest(json.dumps([uid, documents], sort_keys=True).encode())
    return {'market_uid': uid, 'venue': 'kalshi' if side == 'kalshi' else 'polymarket_us',
            'market_title': market.get('market_title'), 'documents': documents,
            'raw': {'market': {'title': market.get('market_title')}},
            'rules_hash': digest(text.encode()), 'snapshot_hash': h,
            'terms_missing': side == 'kalshi', 'terms': [], 'findings': [], 'source_url': None,
            'trading_end': None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reviewer-root', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--workers', type=int, default=4)
    parser.add_argument('--limit', type=int)
    args = parser.parse_args()
    import subprocess
    commit = subprocess.check_output(['git', '-C', str(args.reviewer_root), 'rev-parse', 'HEAD'], text=True).strip()
    if commit != BRANCH_COMMIT:
        raise ValueError('Reviewer checkout does not match pinned commit')
    sys.path.insert(0, str(args.reviewer_root))
    from judge import core, policy, tier, tier_rules
    from verification.outcome import verify_pair

    load_dotenv(ROOT / '.env')
    client = OpenAI(api_key=os.environ['OPENAI_API_KEY'], timeout=180, max_retries=2)
    input_bytes = (WORK / 'model-inputs.json').read_bytes()
    review_bytes = (WORK / 'risk-label-reviews.json').read_bytes()
    review_doc = json.loads(review_bytes)
    if digest(input_bytes) != review_doc['source_hashes']['inputs_sha256']:
        raise ValueError('Review input hash mismatch')
    inputs = {row['ticker']: row['input'] for row in json.loads(input_bytes)}
    reviews = review_doc['reviews']
    config = policy.load()
    meta = {'branch_commit': commit, 'inputs_sha256': digest(input_bytes), 'reviews_sha256': digest(review_bytes),
            'model': core.MODEL, 'policy': config,
            'adaptation': 'Historical Polymarket international evidence is passed under the required POLYUS internal alias; model instructions name the actual venue. Snapshots use saved rule text and omit unavailable structured US fields and product terms; missing Kalshi product terms create the original Material floor. Same-side direction is a hypothesis. Each selected candidate is reviewed individually.'}
    if args.output.exists():
        result = json.loads(args.output.read_text())
        if result['metadata'] != meta:
            raise ValueError('Output metadata differs; choose another output')
    else:
        result = {'metadata': meta, 'cases': []}
    done = {(r['ticker'], r['candidate_id']) for r in result['cases'] if r['status'] == 'reviewed'}
    cache = args.output.with_suffix('.sqlite3')
    verifier_cache = {}
    lock = threading.Lock()

    def call(model, system, payload, schema):
        system = system.replace('Polymarket US', 'Polymarket international')
        return core.call_model(client, model, system, payload, schema)[0]

    def one(ticker, human, candidate_id):
        row = {'ticker': ticker, 'human_decision': human['decision'], 'candidate_id': candidate_id}
        try:
            case = inputs[ticker]
            left_market = next(m for m in case['kalshi_event']['markets'] if str(m['market_uid']) == ticker)
            right_market = next(m for m in case['polymarket_candidate_set']['markets'] if str(m['market_uid']) == candidate_id)
            left, right = snapshot(left_market, 'kalshi'), snapshot(right_market, 'polyus')
            pair = {'pair_id': ticker + '__' + candidate_id, 'relationship': 'identical',
                    'kalshi_market_uid': left['market_uid'], 'polyus_market_uid': right['market_uid']}
            verification = verify_pair(pair, left, right, model=core.MODEL, call=None)
            if verification['passed'] is not True:
                verification = verify_pair(pair, left, right, model=core.MODEL, call=call, cache=verifier_cache)
            snapshots = {'kalshi': left, 'polyus': right}
            findings = tier._snapshot_findings(pair, snapshots) + tier._outcome_finding(verification, config)
            to_market = lambda s: {'venue': s['venue'], 'market_id': s['market_uid'], 'side': 'Yes',
                                  'market_title': s['market_title'], 'source_url': None, 'trading_end': None,
                                  'documents': s['documents']}
            reviewed = tier_rules.judge_pair(to_market(left), to_market(right), direction='same', model=core.MODEL,
                                             cache=cache, call=call, outcome_verification=verification,
                                             evidence_findings=findings, policy=config)
            record = {**pair, **reviewed, 'snapshots': snapshots, 'outcome_verification': verification}
            final = tier._finalize(record, config, [])
            return {**row, 'status': final['status'], 'result': final}
        except Exception as exc:
            return {**row, 'status': 'error', 'error': f'{type(exc).__name__}: {exc}'}

    pending = [(t, r, candidate) for t, r in reviews.items() for candidate in r['ids'] if (t, candidate) not in done]
    if args.limit is not None:
        pending = pending[:args.limit]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        tasks = [pool.submit(one, t, r, candidate) for t, r, candidate in pending]
        for future in as_completed(tasks):
            row = future.result()
            with lock:
                result['cases'] = [x for x in result['cases'] if (x['ticker'], x['candidate_id']) != (row['ticker'], row['candidate_id'])] + [row]
                temp = args.output.with_suffix('.tmp')
                temp.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
                temp.replace(args.output)
            print(row['ticker'], row['status'], flush=True)


if __name__ == '__main__':
    main()
