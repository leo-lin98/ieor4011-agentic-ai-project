"""One batch: retrieval results in, a run folder out.

For each query event and each of its top candidates (one event pair):
  1. number both events' website rules (sentences.py) and make one call (prompt.py, llm.py), cached;
  2. validate (validate.py); on failure retry once with the failures listed, then give up on the event pair;
  3. decide every 1x1 match in code (decide.py);
  4. for pairs approved with exceptional risks, ask the search agent how likely each risk is (search.py, once per
     clause, cached); a risk above policy.search.rare_probability holds the pair;
  5. if any pair is still approved and policy.second_look is on, make a second independent call (look 2) and keep a
     pair approved only if look 2 also approves it; otherwise it becomes unsure.

The run folder has the layout nonsports/flag.py reads (match_flags.parquet with source
"rules_review_outcome_verifier" and reviews.json with tier, eligibility, size_cap and outcome_verification),
so `python -m nonsports.flag --run <folder>` can activate approved pairs with no change to that code.
"""
import asyncio
import json
import re
import time
import unicodedata
import uuid
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

from collector.schemas import MATCH_FLAGS
from collector.util import now_ms
from match_review import cache as cache_mod
from match_review import config
from match_review import factcheck
from match_review import search as search_mod
from match_review.decide import Decision, apply_estimates, decide, hold
from match_review.llm import ReviewClient
from match_review.prompt import build_messages, retry_messages
from match_review.schema import ReviewResponse, Scope
from match_review.sentences import index, number
from nonsports import templates as T
from match_review.validate import find_failures
from proposer.adapter import InvalidRecord
from proposer.contract import Event, RetrievalResult
from proposer.llm import InvalidResponseError, ProposerCallError
from proposer.response import Relationship
from verification.outcome import SOURCE as REVIEWED_SOURCE

TRADEABLE = (Relationship.identical, Relationship.complementary)


@dataclass
class EventPair:
    kalshi: Event
    polyus: Event
    rank: int
    score: float


@dataclass
class Searcher:
    """The search agent plus its cache; concurrent requests for the same clause share one call."""

    client: search_mod.SearchClient
    cache: search_mod.SearchCache
    budget: int | None = None                  # policy search.max_calls_per_run
    inflight: dict = field(default_factory=dict)
    calls: int = 0
    started: int = 0
    refused: int = 0

    def allow_call(self) -> bool:
        if self.budget is not None and self.started >= self.budget:
            self.refused += 1
            return False
        self.started += 1
        return True

    async def estimate(self, risk, quotes, category, titles, horizon, max_age_days) -> dict:
        key = search_mod.risk_key(risk, horizon, self.client.name)   # one call per clause and strike
        if key not in self.inflight:
            async def go():
                result = await search_mod.estimate(risk, quotes, category, titles, horizon, self.client, self.cache, max_age_days,
                                                   allow_call=self.allow_call)
                if not result.get('cache_hit') and not result.get('budget_exhausted'):
                    self.calls += 1
                return result
            self.inflight[key] = asyncio.ensure_future(go())
        return dict(await self.inflight[key])


@dataclass
class FactChecker:
    """Answers fact questions once per question across concurrent pairs, through the shared cache."""

    client: search_mod.SearchClient
    cache: search_mod.SearchCache
    max_age_days: float
    domains: list[str] = field(default_factory=list)
    budget: int | None = None                  # policy fact_check.max_calls_per_run
    inflight: dict = field(default_factory=dict)
    calls: int = 0
    started: int = 0
    refused: int = 0

    def allow_call(self) -> bool:
        if self.budget is not None and self.started >= self.budget:
            self.refused += 1
            return False
        self.started += 1
        return True

    async def verify(self, divergence: dict, quotes: list[str], titles: tuple[str, str]) -> dict:
        key = factcheck.question_key(divergence['fact_question'], divergence.get('window_end'), quotes)
        if key not in self.inflight:
            async def go():
                result = await factcheck.verify(divergence, quotes, titles, self.client, self.cache, self.max_age_days,
                                                domains=self.domains, allow_call=self.allow_call)
                if result.get('asked'):
                    self.calls += 1
                return result
            self.inflight[key] = asyncio.ensure_future(go())
        return dict(await self.inflight[key])


async def _fact_check(match, decision: Decision, readings, pair: EventPair, sentence_index, policy,
                      checker: 'FactChecker | None') -> tuple[Decision, list[dict]]:
    """Re-decide a pair rejected only for ordinary divergences that each carry a fact question, if every answer is
    did_not_happen. Any other blocking reason, a divergence without a question, or any other verdict: unchanged."""
    if checker is None or not policy['fact_check']['enabled'] or decision.decision != 'rejected':
        return decision, []
    if any(r['tier'] == 'Blocking' and r['check'] != 'ordinary_divergence' for r in decision.reasons):
        return decision, []
    ordinary = [(i, d) for i, d in enumerate(match.divergences) if d.scope is Scope.ordinary]
    if not ordinary or any(not (d.fact_question or '').strip() for _, d in ordinary):
        return decision, []
    titles = {m.market_uid: m.market_title or m.market_uid for m in (*pair.kalshi.markets, *pair.polyus.markets)}
    legs = (titles[match.kalshi_legs[0]], titles[match.polyus_legs[0]])
    verdicts = await asyncio.gather(*(
        checker.verify(d.model_dump(mode='json'), [sentence_index[s][1] for s in d.sentence_ids if s in sentence_index], legs)
        for _, d in ordinary))
    audit = [{'question': d.fact_question, 'window_end': d.window_end, 'verdict': v['verdict'],
              'period_checked': v.get('period_checked'), 'sources': [x.get('url') for x in v.get('sources') or []],
              'cache_hit': v.get('cache_hit')} for (_, d), v in zip(ordinary, verdicts)]
    if all(v['verdict'] == factcheck.Verdict.did_not_happen for v in verdicts):
        cleared = {i: f"fact check: did not happen ({v.get('period_checked') or d.window_end or 'period over'}): "
                      f"{(v.get('reasoning') or '')[:300]}" for (i, d), v in zip(ordinary, verdicts)}
        return decide(match, readings, sentence_index, policy, cleared), audit
    return decision, audit


async def _fact_check_all(decided: dict, readings, pair, sentence_index, policy, checker) -> list[dict]:
    keys = list(decided)
    results = await asyncio.gather(*(_fact_check(decided[k][0], decided[k][1], readings, pair, sentence_index, policy, checker)
                                     for k in keys))
    audit = []
    for k, (decision, entries) in zip(keys, results):
        decided[k] = (decided[k][0], decision)
        audit.extend({'pair_id': k, **e} for e in entries)
    return audit


@dataclass
class Outcome:
    pair: EventPair
    looks: list[dict] = field(default_factory=list)          # audit: one entry per look
    reviews: list[dict] = field(default_factory=list)
    flags: list[dict] = field(default_factory=list)
    error: str | None = None


def _chunks(event: Event, size: int) -> list[Event]:
    """The event split into parts of at most `size` markets (one part when it is small enough)."""
    if not size or len(event.markets) <= size:
        return [event]
    return [event.model_copy(update={'markets': event.markets[i:i + size]}) for i in range(0, len(event.markets), size)]


NUMBER = re.compile(r'-?\d[\d,]*(?:\.\d+)?')
STOP = {'will', 'the', 'and', 'with', 'win', 'wins', 'above', 'below', 'between', 'more', 'than', 'least', 'rank', 'price',
        'range', 'market', 'yes', 'before', 'after', 'end', 'from'}


def _label(market) -> str:
    """What tells one market from its siblings; Polymarket US puts it in the last parentheses of the title."""
    title = market.market_title or ''
    if '(' in title and title.rstrip().endswith(')'):
        return title[title.rindex('(') + 1:title.rstrip().rindex(')')]
    return market.yes_means or title


def _value(market) -> float | None:
    found = NUMBER.search(_label(market))
    return float(found.group().replace(',', '')) if found else None


def _words(market) -> set[str]:
    text = unicodedata.normalize('NFKD', _label(market)).encode('ascii', 'ignore').decode().lower()
    return {w for w in re.findall(r'[a-z0-9]{4,}', text) if w not in STOP}


def _sub(event: Event, markets) -> Event:
    return event.model_copy(update={'markets': tuple(markets)})


def _crossed(kalshi: Event, polyus: Event, size: int) -> list[tuple[Event, Event]]:
    return [(k, p) for k in _chunks(kalshi, size) for p in _chunks(polyus, size)]


def _parts(kalshi: Event, polyus: Event, size: int | None) -> list[tuple[Event, Event]]:
    """The calls for one event pair, each with at most `size` markets per side.

    One side large: its parts each go with the whole other side. Both large: crossing every part with every part made
    100+ calls for one BTC ladder, so each part of the larger side goes only with the other side's markets that can be
    its counterparts: strikes within the part's range plus one step for number ladders, a shared name word for lists of
    people, songs or companies. When either side cannot be read that way, every part is crossed as before."""
    if not size or len(kalshi.markets) <= size or len(polyus.markets) <= size:
        return _crossed(kalshi, polyus, size)
    swap = len(polyus.markets) > len(kalshi.markets)
    a, b = (polyus, kalshi) if swap else (kalshi, polyus)
    out = []
    a_vals, b_vals = [_value(m) for m in a.markets], [_value(m) for m in b.markets]
    if all(v is not None for v in a_vals + b_vals):
        a_sorted = sorted(zip(a_vals, a.markets), key=lambda x: x[0])
        b_sorted = sorted(zip(b_vals, b.markets), key=lambda x: x[0])
        step = (a_sorted[-1][0] - a_sorted[0][0]) / max(len(a_sorted) - 1, 1)
        for i in range(0, len(a_sorted), size):
            part = a_sorted[i:i + size]
            near = [m for v, m in b_sorted if part[0][0] - step <= v <= part[-1][0] + step]
            out += [(_sub(a, [m for _, m in part]), _sub(b, near[j:j + size])) for j in range(0, len(near), size)]
    else:
        a_words, b_words = [_words(m) for m in a.markets], [_words(m) for m in b.markets]
        if not all(a_words) or not all(b_words):
            return _crossed(kalshi, polyus, size)
        for i in range(0, len(a.markets), size):
            words = set().union(*a_words[i:i + size])
            near = [m for m, w in zip(b.markets, b_words) if w & words]
            out += [(_sub(a, a.markets[i:i + size]), _sub(b, near[j:j + size])) for j in range(0, len(near), size)]
    return [(p, k) for k, p in out] if swap else out


def _open(event: Event, now: int) -> Event | None:
    """The event with only the markets still open for trading (no close time counts as open); None if none are."""
    markets = tuple(m for m in event.markets if m.close_time_ms is None or m.close_time_ms > now)
    if not markets:
        return None
    return event if len(markets) == len(event.markets) else _sub(event, markets)


TERMS_LABEL = "Contract terms (Kalshi's structured data for this market)"


def contract_terms(strike_type, floor_strike, cap_strike, custom_strike) -> str | None:
    """One line of a Kalshi market's structured strike fields, or None if it has none.

    Kalshi's rule template sometimes drops a symbol: 19 of 20 Fed ">25bps" markets read "a Hike of   25bps" while the
    market's custom_strike says {"Hike": ">25"}. The reviewer gets these terms so it can read such a rule; it decides."""
    parts = []
    try:
        custom = json.loads(custom_strike) if custom_strike else None
    except ValueError:
        custom = None
    if isinstance(custom, dict):
        parts += [f'{k} {v}' for k, v in custom.items() if v not in (None, '')]
    num = lambda x: None if x is None or x != x else (str(int(x)) if x == int(x) else repr(float(x)))   # exact, never rounded
    lo, hi = num(floor_strike), num(cap_strike)
    if strike_type and strike_type != 'custom' and (lo or hi):
        bounds = f'{lo} to {hi}' if lo and hi else (lo or hi)
        parts.append(f'strike type {strike_type}, strike {bounds}')
    return '; '.join(parts) or None


def with_terms(pairs: Iterable[EventPair], terms: dict[str, str]) -> list[EventPair]:
    """The pairs with each Kalshi market's contract terms put before its rules, as their own first sentence."""
    def add(m):
        t = terms.get(m.market_uid)
        return m if not t else m.model_copy(update={'rules': f'{TERMS_LABEL}: {t}.\n\n{(m.rules or "").lstrip()}'.rstrip()})
    return [EventPair(_sub(p.kalshi, [add(m) for m in p.kalshi.markets]), p.polyus, p.rank, p.score) for p in pairs]


def kalshi_terms(uids: set[str]) -> dict[str, str]:
    """market_uid -> contract terms, from the current Kalshi catalog."""
    from collector.store import read_catalog

    cols = ['market_uid', 'strike_type', 'floor_strike', 'cap_strike', 'custom_strike']
    cat = read_catalog('KALSHI', cols)
    if cat is None:
        return {}
    out = {}
    for u, st, lo, hi, cs in zip(*(cat.column(c).to_pylist() for c in cols)):
        if u in uids and (t := contract_terms(st, lo, hi, cs)):
            out[u] = t
    return out


def event_pairs(results: Iterable[RetrievalResult | InvalidRecord], per_query: int,
                max_markets: int | None = config.MAX_MARKETS_PER_CALL, now: int | None = None) -> Iterable[EventPair]:
    """Each query event with each of its first `per_query` candidates, oriented Kalshi / Polymarket US.

    Large events are split so one call sees at most `max_markets` markets per side (_parts). Long lists made the
    model invent market ids. Markets that have closed are dropped first: they can never be traded, and reviewing them
    only invites "it is over, so it cannot happen" answers."""
    now = now_ms() if now is None else now
    for result in results:
        if isinstance(result, InvalidRecord):
            continue
        for candidate in result.candidates[:per_query]:
            pair = (result.query_event, candidate.event)
            kalshi, polyus = pair if result.query_platform == 'KALSHI' else pair[::-1]
            kalshi, polyus = _open(kalshi, now), _open(polyus, now)
            if kalshi is None or polyus is None:
                continue
            for k_part, p_part in _parts(kalshi, polyus, max_markets):
                yield EventPair(k_part, p_part, candidate.rank, candidate.score)


async def _look(client: ReviewClient, responses: cache_mod.ResponseCache, messages, look: int, check) -> tuple[ReviewResponse | None, dict]:
    """One validated answer (cached), with one retry on failed checks. Returns (answer or None, audit entry)."""
    audit = {'look': look, 'calls': 0, 'cache_hit': False, 'failures': []}
    cache_key = cache_mod.key(client.name, messages, look)
    cached = responses.get(cache_key)
    if cached is not None:
        audit['cache_hit'] = True
        return cached, audit
    attempt = messages
    for _ in range(2):
        audit['calls'] += 1
        answer = await client.review(attempt)
        failures = check(answer)
        if not failures:
            responses.put(cache_key, answer)
            return answer, audit
        audit['failures'].append(failures)
        attempt = retry_messages(messages, failures)
    return None, audit


def _pairs(answer: ReviewResponse) -> list:
    return [m for m in answer.matches if m.relationship in TRADEABLE and len(m.kalshi_legs) == 1 and len(m.polyus_legs) == 1]


def _review_row(pair_id: str, match, decision: Decision, category, policy, second, template_key=None) -> dict:
    return {
        'pair_id': pair_id, 'category': category, 'relationship': match.relationship.value, 'status': 'reviewed',
        'tier': decision.tier, 'eligibility': decision.eligibility, 'size_cap': decision.size_cap, 'max_risk': decision.max_risk,
        'decision': decision.decision, 'decided_by': 'match_review', 'needs_human': decision.decision == 'unsure',
        'decision_reason': '; '.join(f"{r['check']}: {r['reason']}" for r in decision.reasons if r['tier'] in ('Blocking', 'Material'))[:2000] or None,
        'findings': decision.reasons, 'exceptional_risks': decision.exceptional, 'clause_keys': decision.clause_keys,
        'caps': policy.get('caps'), 'second_look': second, 'summary': match.summary,
        'checklist': [a.model_dump(mode='json') for a in match.checklist],
        'policy_version': policy['version'], 'review_source': config.REVIEW_VERSION, 'template_key': template_key, 'error': None,
        'outcome_verification': {'passed': decision.code_checks_passed, 'version': config.REVIEW_VERSION,
                                 'checks': [{'check': r['check'], 'status': 'fail' if r['tier'] in ('Blocking', 'Material') else 'pass',
                                             'reason': r['reason']} for r in decision.reasons]},
    }


def _flag_row(pair_id: str, match, decision: Decision, kalshi: Event, polyus: Event, ts: int) -> dict:
    hashes = {m.market_uid: m.rules_hash for m in (*kalshi.markets, *polyus.markets)}
    return {
        'pair_id': pair_id, 'kalshi_market_uid': match.kalshi_legs[0], 'polyus_market_uid': match.polyus_legs[0],
        'market_identical': match.relationship is Relationship.identical, 'relationship': match.relationship.value,
        'proposer_explanation': json.dumps({'summary': match.summary, 'review': config.REVIEW_VERSION}),
        'judge_verdict': decision.tier, 'numeric_checks_passed': decision.code_checks_passed,
        'rules_review_status': decision.eligibility, 'human_review_status': None,
        'kalshi_rules_hash': hashes.get(match.kalshi_legs[0]), 'polyus_rules_hash': hashes.get(match.polyus_legs[0]),
        'flagged_ts': ts, 'updated_ts': ts, 'is_active': False, 'source': REVIEWED_SOURCE,
        'note': f'match_review decision={decision.decision}',
    }


def _horizon(kalshi: Event, polyus: Event, match) -> str:
    closes = [m.close_time_ms for m in (*kalshi.markets, *polyus.markets)
              if m.market_uid in (*match.kalshi_legs, *match.polyus_legs) and m.close_time_ms]
    return search_mod.horizon_bucket((max(closes) - now_ms()) / 86_400_000 if closes else None)


async def _search_risks(decided: dict, pair: EventPair, sentence_index, policy, searcher: Searcher) -> list[dict]:
    """Estimate every exceptional risk of every approved_with_exceptional pair, then apply the policy."""
    audit = []
    titles = {m.market_uid: m.market_title or m.market_uid for m in (*pair.kalshi.markets, *pair.polyus.markets)}
    category = pair.polyus.category or pair.kalshi.category
    for match, decision in decided.values():
        if decision.decision != 'approved_with_exceptional':
            continue
        horizon = _horizon(pair.kalshi, pair.polyus, match)
        legs = (titles[match.kalshi_legs[0]], titles[match.polyus_legs[0]])
        searched = [risk for risk in decision.exceptional if not risk.get('accepted')]   # policy 'accepted': no search
        estimates = await asyncio.gather(*(                       # a pair's risks are searched in parallel
            searcher.estimate(risk, [sentence_index[s][1] for s in risk['sentence_ids'] if s in sentence_index],
                              category, legs, horizon, policy['search']['max_age_days'])
            for risk in searched))
        for risk, found in zip(searched, estimates):
            risk['estimate'] = found
            audit.append({'key': risk['key'], 'horizon': horizon, 'estimate': risk['estimate']['estimate'],
                          'probability_upper': risk['estimate'].get('probability_upper'),
                          'cache_hit': risk['estimate'].get('cache_hit'), 'failed': bool(risk['estimate'].get('search_failed'))})
        apply_estimates(decision, policy)
    return audit


async def review_pair(pair: EventPair, client: ReviewClient, responses: cache_mod.ResponseCache, policy: dict,
                      searcher: Searcher | None = None, checker: FactChecker | None = None) -> Outcome:
    """Review one event pair end to end."""
    outcome = Outcome(pair)
    k_sent, p_sent = number(pair.kalshi, 'K'), number(pair.polyus, 'P')
    sentence_index = index(k_sent, p_sent)
    messages = build_messages(pair.kalshi, pair.polyus, k_sent, p_sent)

    def check(answer):
        return find_failures(answer, pair.kalshi, pair.polyus, sentence_index)

    try:
        first, audit = await _look(client, responses, messages, 1, check)
        outcome.looks.append(audit)
        if first is None:
            outcome.error = 'invalid_response'
            return outcome
        readings = {r.market_uid: r for r in first.readings}
        decided = {f'{m.kalshi_legs[0]}__{m.polyus_legs[0]}': (m, decide(m, readings, sentence_index, policy)) for m in _pairs(first)}
        facts = await _fact_check_all(decided, readings, pair, sentence_index, policy, checker)
        if facts:
            outcome.looks.append({'look': 'fact_check', 'calls': 0, 'cache_hit': False, 'facts': facts})
        if searcher is not None and policy['search']['enabled']:
            outcome.looks.append({'look': 'search', 'calls': 0, 'cache_hit': False,
                                  'searches': await _search_risks(decided, pair, sentence_index, policy, searcher)})
        second_decisions = None
        if policy['second_look'] and any(d.decision.startswith('approved') for _, d in decided.values()):
            second, audit = await _look(client, responses, messages, 2, check)
            outcome.looks.append(audit)
            second_decisions = {}
            if second is not None:
                readings2 = {r.market_uid: r for r in second.readings}
                second_decided = {f'{m.kalshi_legs[0]}__{m.polyus_legs[0]}': (m, decide(m, readings2, sentence_index, policy))
                                  for m in _pairs(second)}
                await _fact_check_all(second_decided, readings2, pair, sentence_index, policy, checker)
                second_decisions = {k: d for k, (_, d) in second_decided.items()}
    except (InvalidResponseError, ProposerCallError) as exc:
        outcome.error = f'{type(exc).__name__}: {exc}'
        return outcome

    ts = now_ms()
    category = pair.polyus.category or pair.kalshi.category
    markets = {m.market_uid: m for m in (*pair.kalshi.markets, *pair.polyus.markets)}
    for pair_id, (match, decision) in decided.items():
        # the pair's template (nonsports/templates.py): both rulebooks up to the markets' own names, numbers and
        # dates, so a person's decision on one strike, month or candidate covers the others (DECISIONS D16)
        km, pm = markets.get(match.kalshi_legs[0]), markets.get(match.polyus_legs[0])
        template_key = T.template_key(km.rules, pm.rules, match.relationship.value,
                                      T.names({'yes_title': km.yes_means, 'market_title': km.market_title}),
                                      T.names({'yes_title': pm.yes_means, 'market_title': pm.market_title})) \
            if km and pm and km.rules and pm.rules else None
        second = None
        if second_decisions is not None and decision.decision.startswith('approved'):
            other = second_decisions.get(pair_id)
            second = other.decision if other else 'missing'
            # The second look blocks only when it finds something that rejects the pair (an ordinary divergence the
            # first look missed, a different strike or date). Unsure or not listing the pair is recorded, not a veto:
            # the first look already passed every code check.
            if other is not None and other.decision == 'rejected':
                found = '; '.join(r['reason'] for r in other.reasons if r['tier'] == 'Blocking')[:500]
                hold(decision, policy, 'second_look', f'The second independent review rejected it: {found}')
            elif second != decision.decision:
                decision.reasons.append({'check': 'second_look', 'reason': f'The second independent review returned {second}',
                                         'key': None, 'tier': 'Equivalent'})
        outcome.reviews.append(_review_row(pair_id, match, decision, category, policy, second, template_key))
        outcome.flags.append(_flag_row(pair_id, match, decision, pair.kalshi, pair.polyus, ts))
    return outcome


async def run(pairs: Iterable[EventPair], client: ReviewClient, policy: dict, out_root: Path,
              cache_path: Path | None, concurrency: int, run_id: str | None = None,
              search_client: search_mod.SearchClient | None = None, folder: Path | None = None,
              fact_client: search_mod.SearchClient | None = None) -> dict:
    """Review every event pair and write the run folder. Returns the summary.

    folder: write into this existing directory (the judge pipeline's run folder, which already holds
    candidates.json and the frozen catalog) instead of a new <out_root>/run-<id>."""
    started = time.monotonic()
    if folder is not None:
        if (folder / 'reviews.json').exists():
            raise ValueError(f'{folder} already holds a completed review')
        run_id = folder.name.removeprefix('run-')
    else:
        run_id = run_id or f'{time.strftime("%Y%m%d-%H%M%S")}-{uuid.uuid4().hex[:6]}'
        folder = config.run_dir(out_root, run_id)
    folder.mkdir(parents=True, exist_ok=True)
    responses = cache_mod.ResponseCache(cache_path)
    searcher = (Searcher(search_client, search_mod.SearchCache(cache_path), policy['search'].get('max_calls_per_run'))
                if search_client is not None else None)
    checker = (FactChecker(fact_client, search_mod.SearchCache(cache_path), policy['fact_check']['max_age_days'],
                           policy['fact_check'].get('trusted_domains', []), policy['fact_check'].get('max_calls_per_run'))
               if fact_client is not None else None)
    gate = asyncio.Semaphore(concurrency)

    async def one(pair):
        async with gate:
            return await review_pair(pair, client, responses, policy, searcher, checker)

    outcomes = await asyncio.gather(*(one(p) for p in pairs))

    reviews, flags = {}, {}
    order = {'rejected': 0, 'unsure': 1, 'approved_with_exceptional': 2, 'approved': 3}
    for o in outcomes:
        for review, flag in zip(o.reviews, o.flags):
            prev = reviews.get(review['pair_id'])
            if prev is None or order[review['decision']] < order[prev['decision']]:   # the same pair twice: keep the stricter
                reviews[review['pair_id']], flags[review['pair_id']] = review, flag
    pq.write_table(pa.Table.from_pylist(list(flags.values()), schema=MATCH_FLAGS), folder / 'match_flags.parquet', compression='zstd')
    with open(folder / 'audit.jsonl', 'w') as audit, open(folder / 'rejected.jsonl', 'w') as rejected:
        for o in outcomes:
            entry = {'kalshi_event': o.pair.kalshi.event_uid, 'polyus_event': o.pair.polyus.event_uid,
                     'rank': o.pair.rank, 'score': o.pair.score, 'looks': o.looks, 'pairs': [r['pair_id'] for r in o.reviews]}
            audit.write(json.dumps(entry) + '\n')
            if o.error:
                rejected.write(json.dumps({**entry, 'error': o.error}) + '\n')
    summary = {
        'run_id': run_id, 'review_version': config.REVIEW_VERSION, 'policy_version': policy['version'],
        'client': client.name, 'event_pairs': len(outcomes), 'event_pairs_failed': sum(1 for o in outcomes if o.error),
        'llm_calls': sum(a['calls'] for o in outcomes for a in o.looks),
        'cache_hits': sum(1 for o in outcomes for a in o.looks if a['cache_hit']),
        'search_calls': searcher.calls if searcher else 0, 'fact_check_calls': checker.calls if checker else 0,
        'search_budget_refused': searcher.refused if searcher else 0, 'fact_check_budget_refused': checker.refused if checker else 0, 'search_enabled': searcher is not None and policy['search']['enabled'],
        'pairs': len(reviews), 'decisions': dict(Counter(r['decision'] for r in reviews.values())),
        'seconds': round(time.monotonic() - started, 1),
    }
    (folder / 'summary.json').write_text(json.dumps(summary, indent=1) + '\n')
    tmp = folder / 'reviews.json.tmp'           # written last: nonsports.flag treats reviews.json as "run complete"
    tmp.write_text(json.dumps(list(reviews.values())))
    tmp.replace(folder / 'reviews.json')
    return {**summary, 'folder': str(folder)}
