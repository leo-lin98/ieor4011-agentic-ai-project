"""Recall on known divergences (evaluation/match_review/known_divergences.json).

For each case the expected decision and the divergences that must be found (scope + keywords) were written
before any run. A case passes when the decision is one of the expected ones and every must_find is matched by a
divergence of that scope whose text contains one of the keywords. "unsafe" counts cases expected to be rejected
that came back approved: that number must stay 0.
"""
import json
from pathlib import Path

from match_review.cache import ResponseCache
from match_review.llm import ReviewClient
from match_review.run import EventPair, Searcher, review_pair
from match_review.search import SearchCache
from proposer.contract import Event


def _texts(review: dict, scope: str) -> list[str]:
    if scope == 'exceptional':
        return [f"{e['situation']} {e['why_rare']}" for e in review.get('exceptional_risks') or []]
    check = {'ordinary': 'ordinary_divergence', 'informational': 'informational'}[scope]
    return [f['reason'] for f in review.get('findings') or [] if f['check'] == check]


def score_case(case: dict, reviews: list[dict], error: str | None) -> dict:
    review = next((r for r in reviews if r['pair_id'] == case['pair_id']), None)
    decision = review['decision'] if review else ('error' if error else 'not_matched')
    found = []
    for want in case['must_find']:
        texts = _texts(review, want['scope']) if review else []
        found.append(any(k.lower() in t.lower() for t in texts for k in want['any_of']))
    return {'case': case['name'], 'decision': decision, 'expected': case['expected_decisions'],
            'decision_ok': decision in case['expected_decisions'], 'must_find': len(found), 'found': sum(found),
            'unsafe': 'rejected' in case['expected_decisions'] and decision.startswith('approved'), 'error': error}


async def evaluate(cases_path: Path, client: ReviewClient, policy: dict, cache_path: Path | None, search_client=None) -> dict:
    cases = json.loads(Path(cases_path).read_text())['cases']
    responses = ResponseCache(cache_path)
    searcher = Searcher(search_client, SearchCache(cache_path)) if search_client is not None else None
    rows = []
    for case in cases:
        pair = EventPair(Event.model_validate(case['kalshi_event']), Event.model_validate(case['polyus_event']), 1, 1.0)
        outcome = await review_pair(pair, client, responses, policy, searcher)
        row = score_case(case, outcome.reviews, outcome.error)
        review = next((r for r in outcome.reviews if r['pair_id'] == case['pair_id']), None)
        row['estimates'] = [{'situation': e['situation'][:120], 'estimate': (e.get('estimate') or {}).get('estimate'),
                             'probability_upper': (e.get('estimate') or {}).get('probability_upper')}
                            for e in (review or {}).get('exceptional_risks') or []]
        rows.append(row)
    return {'client': client.name, 'search': search_client.name if search_client else None, 'cases': rows,
            'decisions_ok': sum(r['decision_ok'] for r in rows), 'total': len(rows),
            'divergences_found': sum(r['found'] for r in rows), 'divergences_expected': sum(r['must_find'] for r in rows),
            'unsafe': sum(r['unsafe'] for r in rows)}
