"""Capture public parent-event context, retaining evidence and market associations."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import time
from urllib.parse import quote, urlencode

from .__main__ import GAMMA, KALSHI, capture, digest, latest, now, read, write


def collect(work, pilot=False, refresh=False, delay=0.3):
    work = Path(work)
    cases = read(work / 'fixture.json')['cases']
    if pilot:
        cases = cases[:5]
    kalshi_ids = list(dict.fromkeys(c['evidence'].get('fields', {}).get('event_ticker') for c in cases))
    kalshi_ids = [x for x in kalshi_ids if x]
    poly_ids = list(dict.fromkeys(x['id'] for c in cases for x in c['candidates']))
    batches = [poly_ids[i:i + 25] for i in range(0, len(poly_ids), 25)]

    def get_kalshi(event_id):
        prior = latest(work, 'kalshi_event', event_id)
        if refresh or not prior or prior['error']:
            capture(work, 'kalshi_event', event_id, f'{KALSHI}/events/{quote(event_id, safe="")}', refresh)
            time.sleep(delay)

    def get_batch(ids):
        batch_id = digest(','.join(ids).encode())[:24]
        prior = latest(work, 'poly_event_lookup', batch_id)
        if refresh or not prior or prior['error']:
            query = urlencode([('id', market_id) for market_id in ids] + [('closed', 'any'), ('limit', str(len(ids)))])
            capture(work, 'poly_event_lookup', batch_id, f'{GAMMA}/markets?{query}', refresh)
            time.sleep(delay)
        return batch_id

    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(get_kalshi, kalshi_ids))
        batch_ids = list(pool.map(get_batch, batches))

    kalshi = {}
    for event_id in kalshi_ids:
        item = latest(work, 'kalshi_event', event_id)
        if item and not item['error']:
            obj = item['response']['event']
            kalshi[event_id] = {'status': 'ok', 'event_ticker': event_id,
                'title': obj.get('title'), 'category': obj.get('category'),
                'settlement_sources': obj.get('settlement_sources'),
                'source_sha256': item['content_sha256'], 'retrieved_at': item['retrieved_at'],
                'endpoint': item['endpoint']}
        else:
            kalshi[event_id] = {'status': item['error'] if item else 'not_requested'}
    poly = {}
    for ids, batch_id in zip(batches, batch_ids):
        item = latest(work, 'poly_event_lookup', batch_id)
        if not item or item['error'] or not isinstance(item['response'], list):
            reason = item['error'] if item and item['error'] else 'invalid_response'
            for market_id in ids:
                poly[market_id] = {'status': reason}
            continue
        by_id = {}
        duplicates = set()
        for obj in item['response']:
            if not isinstance(obj, dict) or obj.get('id') is None:
                continue
            market_id = str(obj['id'])
            if market_id in by_id:
                duplicates.add(market_id)
            by_id[market_id] = obj
        for market_id in ids:
            obj = by_id.get(market_id)
            if not obj or market_id in duplicates:
                poly[market_id] = {'status': 'duplicate_returned_id' if market_id in duplicates else 'missing_market_in_response'}
                continue
            events = obj.get('events') or []
            clean = [{k: ev.get(k) for k in ('id', 'title', 'category', 'description', 'resolutionSource', 'updatedAt')}
                     for ev in events if isinstance(ev, dict) and ev.get('id') is not None]
            poly[market_id] = {'status': 'ok' if clean else 'missing_parent_event', 'events': clean,
                               'source_sha256': item['content_sha256'], 'retrieved_at': item['retrieved_at'],
                               'endpoint': item['endpoint']}
    data = {'generated_at': now(), 'pilot': pilot, 'kalshi_events': kalshi, 'polymarket_markets': poly}
    # A pilot never overwrites a full collection.
    output = work / ('event-context-pilot.json' if pilot else 'event-context.json')
    write(output, data)
    summary = {'generated_at': data['generated_at'], 'pilot': pilot, 'kalshi_events': len(kalshi),
               'kalshi_statuses': dict(Counter(x['status'] for x in kalshi.values())),
               'kalshi_titles': sum(bool(x.get('title')) for x in kalshi.values()),
               'kalshi_categories': sum(bool(x.get('category')) for x in kalshi.values()),
               'kalshi_settlement_sources': sum(bool(x.get('settlement_sources')) for x in kalshi.values()),
               'polymarket_market_ids': len(poly), 'polymarket_statuses': dict(Counter(x['status'] for x in poly.values())),
               'polymarket_with_event_titles': sum(any(e.get('title') for e in x.get('events', [])) for x in poly.values()),
               'polymarket_with_event_categories': sum(any(e.get('category') for e in x.get('events', [])) for x in poly.values()),
               'polymarket_with_event_descriptions': sum(any(e.get('description') for e in x.get('events', [])) for x in poly.values())}
    write(work / ('event-coverage-pilot.json' if pilot else 'event-coverage.json'), summary)
    return summary
