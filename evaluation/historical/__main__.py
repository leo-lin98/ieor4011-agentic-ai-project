"""Reproducible ingestion, public evidence capture, coverage, and set scoring."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import time
import tempfile
import os
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).parent
COMMIT = '6779f4b0d439d8ee0f85924457a6225d7f99d072'
REPO = 'https://github.com/AgenticsFintekColumbia/cross-platform-pm-arbitrage'
HASHES = {
    'CandidateMatchesAll.json': '17a2170296da9581c790aaf280431968d6fc48f8b4f456954f127812393d2d14',
    'MarketMatchCheck_sample_labeled.json': '95192d5e901f99af71782efb67ddd6862da08a2e62132ec4c2f4a5b710947a7b',
    'OpenAIResponses_gpt-4.1.json': '498260676fb267cadb008bf61f5a357325c50f0de9f139b99da3689f5e1e8687',
    'OpenAIResponses_gpt-4o-2024-08-06.json': 'f168d29d38e818e8aeaacfdc4ab903dda450627cf0c962e69260386f80d0e9bc',
    'LICENSE': 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',
}
KALSHI = 'https://api.elections.kalshi.com/trade-api/v2'
GAMMA = 'https://gamma-api.polymarket.com'


def now():
    return datetime.now(timezone.utc).isoformat()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    return json.loads(Path(path).read_text())


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent, delete=False) as handle:
        temp_path = Path(handle.name)
        try:
            handle.write(json.dumps(value, indent=2, ensure_ascii=False) + '\n')
        except BaseException:
            temp_path.unlink(missing_ok=True)
            raise
    os.replace(temp_path, path)


def ident(value):
    if value is None or isinstance(value, bool) or not str(value).strip():
        raise ValueError('missing market ID')
    return str(value)


def ingest(source, work):
    source, work = Path(source), Path(work)
    for name, expected in HASHES.items():
        actual = digest((source / name).read_bytes())
        if actual != expected:
            raise ValueError(f'hash mismatch for {name}: {actual}')
    labels = read(source / 'MarketMatchCheck_sample_labeled.json')
    candidates = read(source / 'CandidateMatchesAll.json')
    by_ticker = {}
    duplicate_candidates = []
    for row in candidates:
        ticker = ident(row.get('ticker.kalshi'))
        if ticker in by_ticker:
            duplicate_candidates.append(ticker)
        by_ticker[ticker] = row
    cases, answers, seen = [], {}, set()
    issues = {'duplicate_labeled_tickers': [], 'duplicate_source_tickers': duplicate_candidates,
              'missing_candidate_sets': [], 'labels_outside_candidates': {},
              'duplicate_candidate_ids': {}, 'missing_text': [], 'missing_ids': []}
    for label in labels:
        ticker = ident(label.get('ticker.kalshi'))
        if ticker in seen:
            issues['duplicate_labeled_tickers'].append(ticker)
            continue
        seen.add(ticker)
        row = by_ticker.get(ticker)
        if row is None:
            issues['missing_candidate_sets'].append(ticker)
            continue
        entries = []
        for candidate in row['markets.polym']:
            try:
                market_id = ident(candidate.get('id.polym'))
            except ValueError:
                issues['missing_ids'].append(ticker)
                continue
            title = candidate.get('question.polym')
            if not title:
                issues['missing_text'].append(f'{ticker}:{market_id}')
            entries.append({'id': market_id, 'title': title})
        ids = [e['id'] for e in entries]
        duplicates = sorted(k for k, v in Counter(ids).items() if v > 1)
        if duplicates:
            issues['duplicate_candidate_ids'][ticker] = duplicates
        answer = [ident(x.get('id.polym')) for x in label['markets']]
        outside = sorted(set(answer) - set(ids))
        if outside:
            issues['labels_outside_candidates'][ticker] = outside
        if not row.get('title.kalshi'):
            issues['missing_text'].append(ticker)
        cases.append({'ticker': ticker, 'venue': 'KALSHI', 'title': row.get('title.kalshi'),
                      'yes_sub_title': row.get('yes_sub_title.kalshi'), 'candidates': entries})
        answers[ticker] = answer
    stats = {'labeled_rows': len(labels), 'joined_cases': len(cases),
             'positive_cases': sum(bool(v) for v in answers.values()),
             'empty_cases': sum(not v for v in answers.values()),
             'candidate_entries': sum(len(c['candidates']) for c in cases),
             'unique_candidate_ids': len({e['id'] for c in cases for e in c['candidates']}),
             'candidate_count_distribution': dict(sorted(Counter(str(len(c['candidates'])) for c in cases).items(), key=lambda x: int(x[0]))),
             'issues': issues}
    write(work / 'inputs.json', {'source_commit': COMMIT, 'cases': cases})
    write(work / 'labels.json', answers)
    write(work / 'ingestion.json', stats)
    if any(issues[k] for k in ('duplicate_labeled_tickers', 'missing_candidate_sets', 'labels_outside_candidates', 'missing_ids')):
        raise ValueError('invalid source join; see ingestion.json')
    return stats


def request(url, retries=3, delay=0.5, audit=None):
    for attempt in range(retries + 1):
        try:
            with urlopen(Request(url, headers={'User-Agent': 'historical-contract-eval/1.0'}), timeout=30) as response:
                body = response.read()
                if audit is not None:
                    audit.append({'retrieved_at': now(), 'http_status': response.status, 'error': None, 'content_sha256': digest(body), 'raw_body_hex': body.hex()})
                return response.status, body, None
        except HTTPError as exc:
            body = exc.read()
            if audit is not None:
                audit.append({'retrieved_at': now(), 'http_status': exc.code, 'error': f'http_{exc.code}', 'content_sha256': digest(body), 'raw_body_hex': body.hex()})
            if exc.code not in (429, 500, 502, 503, 504) or attempt == retries:
                return exc.code, body, f'http_{exc.code}'
        except (URLError, TimeoutError, OSError) as exc:
            if audit is not None:
                audit.append({'retrieved_at': now(), 'http_status': None, 'error': f'{type(exc).__name__}: {exc}', 'content_sha256': digest(b''), 'raw_body_hex': ''})
            if attempt == retries:
                return None, b'', f'{type(exc).__name__}: {exc}'
        time.sleep(delay * 2 ** attempt)
    raise AssertionError('unreachable')


def capture(work, venue, market_id, endpoint, refresh=False, requester=request):
    folder = Path(work) / 'raw' / venue / quote(market_id, safe='')
    captures = sorted(folder.glob('*.json')) if folder.exists() else []
    if not refresh and captures:
        item = read(captures[-1])
        if item['error'] is None and item.get('id_matches', True):
            return item
    attempts = []
    status, body, error = request(endpoint, audit=attempts) if requester is request else requester(endpoint)
    try:
        payload = json.loads(body) if body else None
    except (ValueError, UnicodeDecodeError):
        payload, error = None, error or 'invalid_json'
    obj = payload.get('market', {}) if venue == 'kalshi' and isinstance(payload, dict) else payload.get('event', {}) if venue == 'kalshi_event' and isinstance(payload, dict) else payload
    returned = (obj.get('ticker') if venue == 'kalshi' else obj.get('event_ticker') if venue == 'kalshi_event' else obj.get('id')) if isinstance(obj, dict) else None
    matches = str(returned) == market_id if venue in ('kalshi', 'polymarket', 'kalshi_event') else True
    if not error and not matches:
        error = 'id_mismatch' if returned is not None else 'missing_returned_id'
    item = {'venue': venue, 'requested_id': market_id, 'endpoint': endpoint, 'http_status': status,
            'retrieved_at': now(), 'returned_id': returned, 'id_matches': matches,
            'content_sha256': digest(body), 'error': error, 'response': payload,
            'raw_body_hex': body.hex(), 'attempts': attempts}
    folder.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    write(folder / f'{stamp}.json', item)
    return item


def retrieve_kalshi(work, ticker, refresh=False, requester=request):
    market = capture(work, 'kalshi', ticker, f'{KALSHI}/markets/{quote(ticker, safe="")}', refresh, requester)
    if market['error'] == 'http_404':
        return capture(work, 'kalshi', ticker, f'{KALSHI}/historical/markets/{quote(ticker, safe="")}', refresh, requester)
    return market


def retrieve(work, limit=None, refresh=False, pilot=False, delay=0.15):
    work = Path(work)
    cases = read(work / 'inputs.json')['cases']
    labels = read(work / 'labels.json')
    if pilot:
        # Deterministic class and size strata, without using labels as model input.
        selected = []
        for predicate in (lambda c: not labels[c['ticker']], lambda c: len(labels[c['ticker']]) == 1,
                          lambda c: len(labels[c['ticker']]) > 1):
            selected.extend(next((c for c in cases if predicate(c) and c not in selected), None) for _ in range(1))
        selected.extend(sorted(cases, key=lambda c: len(c['candidates']), reverse=True)[:2])
        cases = list({c['ticker']: c for c in selected if c}.values())
    if limit is not None:
        cases = cases[:limit]
    capture(work, 'metadata', 'cutoff', f'{KALSHI}/historical/cutoff', refresh)
    def fetch_kalshi(c):
        cached = latest(work, 'kalshi', c['ticker'])
        if refresh or not cached or cached['error']:
            retrieve_kalshi(work, c['ticker'], refresh)
            time.sleep(delay)
    def fetch_poly(market_id):
        cached = latest(work, 'polymarket', market_id)
        if refresh or not cached or cached['error']:
            capture(work, 'polymarket', market_id, f'{GAMMA}/markets/{quote(market_id, safe="")}', refresh)
            time.sleep(delay)
    ids = list(dict.fromkeys(x['id'] for c in cases for x in c['candidates']))
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(fetch_kalshi, cases))
        list(pool.map(fetch_poly, ids))


def latest(work, venue, market_id):
    folder = Path(work) / 'raw' / venue / quote(market_id, safe='')
    files = sorted(folder.glob('*.json')) if folder.exists() else []
    return read(files[-1]) if files else None


def usable(text):
    return isinstance(text, str) and len(text.strip()) >= 40 and len(text.split()) >= 6


def evidence(item, venue):
    if not item or item['error']:
        return {'available': False, 'usable': False, 'reason': item['error'] if item else 'not_requested'}
    obj = item['response'].get('market', {}) if venue == 'kalshi' else item['response']
    fields = (['ticker', 'title', 'yes_sub_title', 'event_ticker', 'rules_primary', 'rules_secondary', 'early_close_condition', 'open_time', 'close_time', 'expiration_time', 'settlement_ts', 'updated_time', 'status'] if venue == 'kalshi' else
              ['id', 'question', 'description', 'rulesDisclaimer', 'resolutionSource', 'slug', 'events', 'outcomes', 'startDate', 'endDate', 'updatedAt', 'closed'])
    values = {k: obj.get(k) for k in fields if k in obj}
    # Do not send settlement outcomes or status to the model.
    values.pop('status', None)
    values.pop('closed', None)
    if 'events' in values:
        values['events'] = [{k: event.get(k) for k in ('id', 'slug', 'ticker') if k in event} for event in (values['events'] or []) if isinstance(event, dict)]
    primary = obj.get('rules_primary') if venue == 'kalshi' else obj.get('description')
    urls = sorted(set(re.findall(r'https?://[^\s<>\"\)]+', ' '.join(str(v) for v in values.values() if v))))
    return {'available': True, 'usable': usable(primary), 'reason': None if usable(primary) else 'empty_or_generic_text',
            'fields': values, 'source_sha256': item['content_sha256'], 'retrieved_at': item['retrieved_at'],
            'endpoint': item['endpoint'], 'referenced_documents': {'status': 'not_checked', 'urls': urls}}


def build_fixture(work):
    work = Path(work)
    cases = read(work / 'inputs.json')['cases']
    event_path = work / 'event-context.json'
    event_data = read(event_path) if event_path.exists() else {}
    for c in cases:
        c['evidence'] = evidence(latest(work, 'kalshi', c['ticker']), 'kalshi')
        event_id = c['evidence'].get('fields', {}).get('event_ticker')
        c['event_context'] = event_data.get('kalshi_events', {}).get(event_id, {'status': 'not_requested'})
        for candidate in c['candidates']:
            candidate['venue'] = 'POLYMARKET_INTERNATIONAL'
            candidate['evidence'] = evidence(latest(work, 'polymarket', candidate['id']), 'polymarket')
            candidate['event_context'] = event_data.get('polymarket_markets', {}).get(candidate['id'], {'status': 'not_requested'})
    fixture = {'source_commit': COMMIT, 'generated_at': now(), 'cases': cases}
    write(work / 'fixture.json', fixture)
    return fixture


def coverage(work):
    work = Path(work)
    cases = build_fixture(work)['cases']
    labels = read(work / 'labels.json')
    polys = {x['id']: x['evidence'] for c in cases for x in c['candidates']}
    kal = [c['evidence'] for c in cases]
    complete = [c for c in cases if c['evidence']['usable'] and all(x['evidence']['usable'] for x in c['candidates'])]
    positive_legs = [x for c in cases for x in c['candidates'] if x['id'] in labels[c['ticker']]]
    result = {'generated_at': now(), 'cases': len(cases), 'unique_candidate_ids': len(polys),
      'kalshi_returned': sum(x['available'] for x in kal), 'kalshi_usable_primary': sum(x['usable'] for x in kal),
      'kalshi_primary_present': sum(bool(x.get('fields', {}).get('rules_primary')) for x in kal),
      'kalshi_secondary_present': sum(bool(x.get('fields', {}).get('rules_secondary')) for x in kal),
      'kalshi_reasons': dict(Counter(x['reason'] for x in kal if x['reason'])),
      'polymarket_returned': sum(x['available'] for x in polys.values()),
      'polymarket_descriptions_present': sum(bool(x.get('fields', {}).get('description')) for x in polys.values()),
      'polymarket_usable_descriptions': sum(x['usable'] for x in polys.values()),
      'polymarket_resolution_sources_present': sum(bool(x.get('fields', {}).get('resolutionSource')) for x in polys.values()),
      'polymarket_reasons': dict(Counter(x['reason'] for x in polys.values() if x['reason'])),
      'complete_cases': len(complete), 'complete_positive_cases': sum(bool(labels[c['ticker']]) for c in complete),
      'complete_empty_cases': sum(not labels[c['ticker']] for c in complete),
      'partial_candidate_cases': sum(any(x['evidence']['usable'] for x in c['candidates']) and not all(x['evidence']['usable'] for x in c['candidates']) for c in cases),
      'empty_label_cases': sum(not labels[c['ticker']] for c in cases),
      'empty_label_cases_complete': sum(not labels[c['ticker']] for c in complete),
      'empty_label_cases_partial_candidates': sum(not labels[c['ticker']] and any(x['evidence']['usable'] for x in c['candidates']) and not all(x['evidence']['usable'] for x in c['candidates']) for c in cases),
      'positive_legs': len(positive_legs), 'usable_positive_legs': sum(x['evidence']['usable'] for x in positive_legs),
      'positive_cases_with_kalshi_and_all_positive_legs': sum(bool(labels[c['ticker']]) and c['evidence']['usable'] and all(x['evidence']['usable'] for x in c['candidates'] if x['id'] in labels[c['ticker']]) for c in cases),
      'manual_review': 'not performed', 'referenced_documents': 'not checked',
      'markets_with_detected_urls': sum(bool(x.get('referenced_documents', {}).get('urls')) for x in [*kal, *polys.values()]),
      'temporal_limit': 'Later API captures are not proof of wording at labeling or trading time.'}
    manifest = {'source_commit': COMMIT, 'generated_at': now(), 'markets': {}}
    for venue, ids in (('kalshi', [c['ticker'] for c in cases]), ('polymarket', list(polys))):
        manifest['markets'][venue] = {}
        for market_id in ids:
            folder = work / 'raw' / venue / quote(market_id, safe='')
            paths = sorted(folder.glob('*.json')) if folder.exists() else []
            item = read(paths[-1]) if paths else None
            manifest['markets'][venue][market_id] = {'capture_files': [str(p.relative_to(work)) for p in paths],
                'error': item['error'] if item else 'not_requested',
                'endpoint': item['endpoint'] if item else None, 'http_status': item['http_status'] if item else None,
                'returned_id': item['returned_id'] if item else None, 'retrieved_at': item['retrieved_at'] if item else None,
                'content_sha256': item['content_sha256'] if item else None}
    write(work / 'manifest.json', manifest)
    write(work / 'coverage.json', result)
    lines = ['# Historical evidence coverage', '', f"Generated: {result['generated_at']}", '', '```json', json.dumps(result, indent=2), '```', '',
             'Usable means at least 40 non-whitespace characters and six words in the primary rule or description. This screening criterion is not proof of completeness; referenced documents and a stratified sample require manual review before scoring rules-aware predictions.', '', result['temporal_limit']]
    (work / 'coverage.md').write_text('\n'.join(lines) + '\n')
    return result


def score(cases, labels, predictions):
    by_ticker = {}
    for p in predictions:
        ticker = p['ticker']
        if ticker in by_ticker:
            raise ValueError(f'duplicate prediction: {ticker}')
        by_ticker[ticker] = p
    rows = []
    for c in cases:
        ticker = c['ticker']; truth = set(labels[ticker]); p = by_ticker.get(ticker)
        status = p.get('status', 'ok') if p else 'missing'
        ids = p.get('ids') if p else None
        if status == 'ok' and (not isinstance(ids, list) or any(not isinstance(x, (str, int)) or isinstance(x, bool) or not str(x).strip() for x in ids)):
            status = 'invalid'
        predicted = set(map(ident, ids)) if status == 'ok' else set()
        if status == 'ok' and not predicted <= {x['id'] for x in c['candidates']}:
            status = 'invalid_outside_candidates'
        rows.append({'ticker': ticker, 'status': status, 'duplicate_prediction_ids': status == 'ok' and len(ids) != len(predicted), 'exact': predicted == truth if status == 'ok' else False,
                     'false_positive_ids': sorted(predicted - truth) if status == 'ok' else [],
                     'missed_ids': sorted(truth - predicted) if status == 'ok' else [],
                     'complete_evidence': bool(c.get('evidence', {}).get('usable')) and all(x.get('evidence', {}).get('usable', False) for x in c['candidates']),
                     'positive_label': bool(truth)})
    complete = [r for r in rows if r['complete_evidence']]
    return {'cases': len(rows), 'exact': sum(r['exact'] for r in rows),
            'accuracy': sum(r['exact'] for r in rows) / len(rows) if rows else None,
            'statuses': dict(Counter(r['status'] for r in rows)),
            'complete_evidence': {'cases': len(complete), 'positive': sum(r['positive_label'] for r in complete),
                                  'exact': sum(r['exact'] for r in complete)}, 'case_results': rows}


def baselines(source, work):
    cases = read(Path(work) / 'inputs.json')['cases']; labels = read(Path(work) / 'labels.json')
    results = {}
    for model in ('gpt-4.1', 'gpt-4o-2024-08-06'):
        raw = read(Path(source) / f'OpenAIResponses_{model}.json')
        tickers = {c['ticker'] for c in cases}
        preds = [{'ticker': r['ticker_kalshi'], 'ids': [ident(x['id']) for x in r['polymarket_markets']]} for r in raw if r['ticker_kalshi'] in tickers]
        results[model] = score(cases, labels, preds)
        write(Path(work) / f'baseline-{model}.json', results[model])
    return {k: {x: v[x] for x in ('cases', 'exact', 'accuracy', 'statuses')} for k, v in results.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', default=str(ROOT / 'source'))
    parser.add_argument('--work', default=str(ROOT / 'work'))
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('ingest'); sub.add_parser('baselines'); sub.add_parser('coverage')
    p = sub.add_parser('retrieve'); p.add_argument('--pilot', action='store_true'); p.add_argument('--limit', type=int); p.add_argument('--refresh', action='store_true'); p.add_argument('--delay', type=float, default=0.15)
    p = sub.add_parser('retrieve-events'); p.add_argument('--pilot', action='store_true'); p.add_argument('--refresh', action='store_true'); p.add_argument('--delay', type=float, default=0.3)
    p = sub.add_parser('export-inputs'); p.add_argument('--output', required=True)
    p = sub.add_parser('run'); p.add_argument('--model', required=True); p.add_argument('--output', required=True); p.add_argument('--review', required=True); p.add_argument('--max-output-tokens', type=int, default=2048); p.add_argument('--input-price', type=float, required=True); p.add_argument('--output-price', type=float, required=True)
    p = sub.add_parser('score'); p.add_argument('predictions'); p.add_argument('--output', required=True)
    args = parser.parse_args()
    if args.command == 'ingest': result = ingest(args.source, args.work)
    elif args.command == 'retrieve': retrieve(args.work, args.limit, args.refresh, args.pilot, args.delay); result = coverage(args.work)
    elif args.command == 'coverage': result = coverage(args.work)
    elif args.command == 'baselines': result = baselines(args.source, args.work)
    elif args.command == 'retrieve-events':
        from .events import collect
        result = collect(args.work, pilot=args.pilot, refresh=args.refresh, delay=args.delay)
    elif args.command == 'export-inputs':
        from .model import model_input
        fixture = read(Path(args.work) / 'fixture.json')
        inputs = [{'ticker': case['ticker'], 'input': model_input(case)} for case in fixture['cases']]
        write(args.output, inputs)
        result = {'output': args.output, 'cases': len(inputs)}
    elif args.command == 'run':
        from .model import run
        run(args.work, args.output, args.model, args.max_output_tokens, args.review, args.input_price, args.output_price)
        result = {'output': args.output}
    else:
        fixture = read(Path(args.work) / 'fixture.json')
        predictions = read(args.predictions)
        result = score(fixture['cases'], read(Path(args.work) / 'labels.json'), predictions.get('predictions', []) if isinstance(predictions, dict) else predictions)
        write(args.output, result)
        result = {k: v for k, v in result.items() if k != 'case_results'}
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
