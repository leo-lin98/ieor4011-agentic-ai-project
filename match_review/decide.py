"""Code checks and the decision for one tradeable pair (one Kalshi leg, one Polymarket US leg).

rejected  any ordinary divergence; thresholds or dates that differ (compared in code from the readings)
unsure    a reading reports a text problem (title and rules disagree, or a garbled rule); the YES side is not stated;
          a threshold on one side only, or a date on one side only unless timing is the same; different units; a watch-listed
          exceptional situation; a core checklist topic marked "different" with no divergence explaining it;
          a basket (not tradeable as a pair)
approved  otherwise; with exceptional divergences it is approved_with_exceptional (capped), and each
          exceptional clause gets a key so exposure can be capped across pairs that share it
"""
import hashlib
import re
from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal

from match_review.schema import Answer, MarketReading, MatchReview, Operator, Scope
from proposer.response import Relationship

UNITS = {'usd': 'usd', '$': 'usd', 'dollar': 'usd', 'dollars': 'usd', '%': 'pct', 'percent': 'pct',
         'percentage': 'pct', 'pct': 'pct', 'bps': 'bps', 'bp': 'bps', 'basis points': 'bps', 'basis point': 'bps',
         'percentage points': 'pct_points', 'percentage point': 'pct_points', 'pp': 'pct_points', 'pts': 'pct_points',
         'points': 'pct_points', 'point': 'pct_points'}
# "18%" and "18 percentage points" are the same number when the threshold is a level, share or margin ("wins by 18%+"),
# but not when it is a change of a rate ("rises 0.25%" is relative, "rises 0.25 percentage points" absolute).
PERCENT_UNITS = {'pct', 'pct_points'}
CHANGE_WORDS = re.compile(r'\b(chang\w*|increas\w*|decreas\w*|ris\w*|fall\w*|fell|cut\w*|hik\w*|rais\w*|lower\w*|'
                          r'grow\w*|declin\w*|drop\w*|jump\w*)\b', re.IGNORECASE)
NUMBERS = re.compile(r'\d[\d,.]*')


@dataclass
class Decision:
    decision: str                       # approved | approved_with_exceptional | unsure | rejected
    tier: str
    eligibility: str
    reasons: list[dict] = field(default_factory=list)        # {check, tier, reason, key}
    exceptional: list[dict] = field(default_factory=list)
    clause_keys: list[str] = field(default_factory=list)
    size_cap: float | None = None
    code_checks_passed: bool = False
    max_risk: float | None = None       # summed risks above rare_probability: the trader needs a larger edge


def _unit(value: str | None) -> str | None:
    if value is None:
        return None
    text = value.strip().lower()
    return UNITS.get(text, text)


def _same_unit(k: MarketReading, p: MarketReading) -> bool:
    """Units match, or one says % and the other percentage points for a level, share or margin (not a change)."""
    ku, pu = _unit(k.unit), _unit(p.unit)
    if not ku or not pu or ku == pu:
        return True
    if {ku, pu} <= PERCENT_UNITS:
        return not any(CHANGE_WORDS.search(f'{r.yes_condition} {r.subject or ""}') for r in (k, p))
    return False


def _yes_set(reading: MarketReading) -> tuple:
    """The YES set as (lower, lower_inclusive, upper, upper_inclusive); None means unbounded."""
    v = Decimal(reading.threshold_value)
    return {Operator.gt: (v, False, None, None), Operator.ge: (v, True, None, None),
            Operator.lt: (None, None, v, False), Operator.le: (None, None, v, True),
            Operator.eq: (v, True, v, True)}[reading.threshold_operator]


def _whole(s: tuple) -> tuple:
    """For whole-number counts, strict integer bounds become inclusive ones: "> 5" is ">= 6", "< 6" is "<= 5"."""
    lo, lo_inc, hi, hi_inc = s
    if lo is not None and not lo_inc and lo == lo.to_integral_value():
        lo, lo_inc = lo + 1, True
    if hi is not None and not hi_inc and hi == hi.to_integral_value():
        hi, hi_inc = hi - 1, True
    return (lo, lo_inc, hi, hi_inc)


def _complement(s: tuple) -> tuple | None:
    lo, lo_inc, hi, hi_inc = s
    if hi is None:
        return (None, None, lo, not lo_inc)
    if lo is None:
        return (hi, not hi_inc, None, None)
    return None                                   # the complement of a point is two intervals


def _compare_thresholds(k: MarketReading, p: MarketReading, relationship: Relationship, tolerance: Decimal) -> str:
    """'same', 'boundary' (differs only within the tolerance at the bound) or 'different'."""
    ks, ps = _yes_set(k), _yes_set(p)
    if relationship is Relationship.complementary:
        ps = _complement(ps)
        if ps is None:
            return 'different'
    if ks == ps:
        return 'same'
    # Whole-number counts only ever make two sets the same ("> 5" and ">= 6"); they never turn a boundary difference
    # ("> 200" vs ">= 200", which differ at exactly 200) into a larger one.
    if k.whole_numbers and p.whole_numbers and _whole(ks) == _whole(ps):
        return 'same'
    (klo, _, khi, _), (plo, _, phi, _) = ks, ps
    if (klo is None) != (plo is None) or (khi is None) != (phi is None):
        return 'different'
    gaps = [abs(a - b) for a, b in ((klo, plo), (khi, phi)) if a is not None]
    return 'boundary' if all(g <= tolerance for g in gaps) else 'different'


def clause_key(texts: list[str]) -> str:
    """Key of an exceptional clause: its cited sentences with numbers removed, so it is shared across a ladder."""
    normal = ' | '.join(sorted(NUMBERS.sub('#', ' '.join(t.lower().split())) for t in texts))
    return 'clause|' + hashlib.sha256(normal.encode()).hexdigest()[:12]


def hold(decision: Decision, policy: dict, check: str, text: str, key: str | None = None) -> Decision:
    """Turn a decision into unsure, keeping its reasons."""
    unsure = policy['decisions']['unsure']
    decision.reasons.append({'check': check, 'tier': 'Material', 'reason': text, 'key': key})
    decision.decision, decision.tier, decision.eligibility = 'unsure', unsure['tier'], unsure['eligibility']
    decision.size_cap, decision.code_checks_passed = None, False
    return decision


def apply_estimates(decision: Decision, policy: dict) -> Decision:
    """Apply the search agent's estimates (already stored on decision.exceptional) to an approved_with_exceptional decision."""
    if decision.decision != 'approved_with_exceptional':
        return decision
    rule = policy['search']
    for risk in decision.exceptional:
        found = risk.get('estimate')
        if not found:
            continue
        if found.get('budget_exhausted'):
            hold(decision, policy, 'search_budget', f"{risk['situation']} (not searched: the run's search budget is used up)", risk['key'])
        elif found.get('mismatch'):
            hold(decision, policy, 'search_mismatch', f"{risk['situation']} (the search estimated another situation: "
                                                      f"{', '.join(found['mismatch'])} not in its question)", risk['key'])
        elif found.get('period_underway'):
            hold(decision, policy, 'search_period_underway', f"{risk['situation']} (the period has started and its data "
                                                             f"so far was not found; searched again next run)", risk['key'])
        elif found['estimate'] == 'estimated':
            p = Decimal(found['probability_upper'])
            if p > rule['max_probability']:
                hold(decision, policy, 'search_not_rare', f"{risk['situation']} (estimated up to {p:.2%}, above "
                                                          f"{rule['max_probability']:.0%})", risk['key'])
            elif p > rule['rare_probability']:
                # Edge-aware: kept, but only worth trading when the edge per contract beats the chance of losing it.
                decision.max_risk = round((decision.max_risk or 0) + float(p), 4)
        elif rule['cannot_estimate'] == 'hold':
            hold(decision, policy, 'search_cannot_estimate', risk['situation'], risk['key'])
    if decision.max_risk is not None and decision.max_risk > float(rule['max_probability']) \
            and decision.decision == 'approved_with_exceptional':
        hold(decision, policy, 'risk_total', f"the pair's risks add up to {decision.max_risk:.1%}, above "
                                             f"{rule['max_probability']:.0%}")
    if decision.decision != 'approved_with_exceptional':
        decision.max_risk = None
    return decision


def decide(match: MatchReview, readings: dict[str, MarketReading], sentence_index: dict[str, tuple[str, str]],
           policy: dict, cleared: dict[int, str] | None = None) -> Decision:
    """Decide one 1x1 identical or complementary match. Baskets come back unsure.

    cleared: {index of an ordinary divergence: evidence} for divergences the fact check found can no longer happen.
    They count as accepted exceptional risks: the pair can be approved, always with the cap."""
    cleared = cleared or {}
    blocking, holding, notes = [], [], []

    def reason(bucket, check, text, key=None):
        bucket.append({'check': check, 'reason': text, 'key': key})

    if match.relationship not in (Relationship.identical, Relationship.complementary):
        reason(holding, 'not_a_pair', f'{match.relationship.value} matches are not traded as a pair')

    exceptional = []
    for i, d in enumerate(match.divergences):
        if d.scope is Scope.ordinary and i in cleared:
            key = clause_key([sentence_index[s][1] for s in d.sentence_ids if s in sentence_index])
            exceptional.append({'situation': d.situation, 'why_rare': cleared[i], 'kalshi_yes_pays': d.kalshi_yes_pays.value,
                                'polyus_yes_pays': d.polyus_yes_pays.value, 'sentence_ids': d.sentence_ids, 'key': key,
                                'accepted': 'fact_checked_did_not_happen'})
        elif d.scope is Scope.ordinary:
            reason(blocking, 'ordinary_divergence', d.situation)
        elif d.scope is Scope.exceptional:
            watched = [w['name'] for w in policy['watch_list'] if w['pattern'].search(f'{d.situation} {d.why_rare}')]
            key = clause_key([sentence_index[s][1] for s in d.sentence_ids if s in sentence_index])
            accepted = [a['name'] for a in policy.get('accepted', []) if a['pattern'].search(f'{d.situation} {d.why_rare}')]
            if watched:
                reason(holding, 'watch_list', f'{", ".join(watched)}: {d.situation}', key)
            exceptional.append({'situation': d.situation, 'why_rare': d.why_rare, 'kalshi_yes_pays': d.kalshi_yes_pays.value,
                                'polyus_yes_pays': d.polyus_yes_pays.value, 'sentence_ids': d.sentence_ids, 'key': key,
                                'accepted': ', '.join(accepted) or None})
        else:
            reason(notes, 'informational', d.situation)

    # A core topic answered "different" must be explained by a divergence. Strike and date are compared in code below,
    # so an unexplained "different" holds the pair for a person rather than rejecting it.
    for answer in match.checklist:
        if answer.topic.value in policy['core_topics'] and answer.answer is Answer.different and not match.divergences:
            reason(holding, f'checklist_{answer.topic.value}', f'Kalshi: {answer.kalshi} | Polymarket US: {answer.polyus} '
                                                              f'(marked different, but no divergence explains it)')
        if answer.topic.value == 'yes_side' and answer.answer is Answer.not_stated:
            reason(holding, 'yes_side_not_stated', 'The rules do not state which outcome pays YES on both venues')

    for uid in (*match.kalshi_legs, *match.polyus_legs):
        problem = readings[uid].text_problem if uid in readings else None
        if problem:
            reason(holding, 'text_problem', f'{uid}: {problem}')

    k = readings.get(match.kalshi_legs[0]) if len(match.kalshi_legs) == 1 else None
    p = readings.get(match.polyus_legs[0]) if len(match.polyus_legs) == 1 else None
    if k and p:
        k_has, p_has = k.threshold_operator is not Operator.none, p.threshold_operator is not Operator.none
        if k_has and p_has:
            if not _same_unit(k, p):
                reason(holding, 'unit', f'Units differ: {k.unit} vs {p.unit}')
            else:
                result = _compare_thresholds(k, p, match.relationship, policy['boundary_tolerance'])
                if result == 'different':
                    reason(blocking, 'threshold', f'Kalshi {k.threshold_operator.value} {k.threshold_value} vs '
                                                  f'Polymarket US {p.threshold_operator.value} {p.threshold_value}')
                elif result == 'boundary':
                    reason(notes, 'threshold_boundary', f'Kalshi {k.threshold_operator.value} {k.threshold_value} vs '
                                                        f'Polymarket US {p.threshold_operator.value} {p.threshold_value} differ only at the boundary')
        elif k_has != p_has:
            # "More than 0 cuts" against "Fed rate cut?" is the same bet: hold only when the model did not find the
            # threshold the same.
            threshold = next((a.answer for a in match.checklist if a.topic.value == 'threshold'), None)
            reason(notes if threshold is Answer.same else holding, 'threshold_one_side',
                   'Only one venue states a threshold' + (' (threshold judged the same)' if threshold is Answer.same else ''))
        if k.observation_date and p.observation_date:
            if date.fromisoformat(k.observation_date) != date.fromisoformat(p.observation_date):
                reason(blocking, 'date', f'Kalshi {k.observation_date} vs Polymarket US {p.observation_date}')
        elif bool(k.observation_date) != bool(p.observation_date):
            # One venue not repeating the date is not a difference by itself. Timing judged the same: a note.
            # Judged different: hold. Otherwise (a venue is silent) the legs split only if the outcome comes after the
            # stated date: an exceptional risk, which the search agent sizes like any other.
            timing = next((a for a in match.checklist if a.topic.value == 'timing'), None)
            dated, venue, side = (k, 'Kalshi', 'kalshi') if k.observation_date else (p, 'Polymarket US', 'polyus')
            if timing is not None and timing.answer is Answer.same:
                reason(notes, 'date_one_side', 'Only one venue states the observation date (timing judged the same)')
            elif timing is not None and timing.answer is Answer.different:
                reason(holding, 'date_one_side', 'Only one venue states the observation date and timing was judged different')
            else:
                cited = list(dict.fromkeys([*dated.sentence_ids, *(timing.sentence_ids if timing else [])]))
                exceptional.append({
                    'situation': f'The outcome is decided after {dated.observation_date}, the last date {venue} states; '
                                 f'the other venue states no date.',
                    'why_rare': f'the event must happen or be settled later than {dated.observation_date}',
                    'kalshi_yes_pays': '0' if side == 'kalshi' else 'not_stated',
                    'polyus_yes_pays': '0' if side == 'polyus' else 'not_stated',
                    'sentence_ids': cited, 'accepted': None, 'source': 'date_one_side',
                    'key': clause_key([sentence_index[s][1] for s in cited if s in sentence_index] + ['date_one_side'])})
                reason(notes, 'date_one_side', f'Only {venue} states a date ({dated.observation_date}): sized as an exceptional risk')
    elif match.relationship in (Relationship.identical, Relationship.complementary):
        reason(holding, 'reading_missing', 'A leg has no reading')

    decisions = policy['decisions']
    if blocking:
        name = 'rejected'
    elif holding:
        name = 'unsure'
    elif exceptional:
        name = 'approved_with_exceptional'
    else:
        name = 'approved'
    reasons =([{**r, 'tier': 'Blocking'} for r in blocking] + [{**r, 'tier': 'Material'} for r in holding]
               + [{'check': 'exceptional', 'reason': e['situation'], 'key': e['key'], 'tier': 'Minor'} for e in exceptional]
               + [{**r, 'tier': 'Equivalent'} for r in notes])
    caps = policy.get('caps') or {}
    return Decision(
        decision=name, tier=decisions[name]['tier'], eligibility=decisions[name]['eligibility'],
        reasons=reasons, exceptional=exceptional, clause_keys=sorted({e['key'] for e in exceptional}),
        size_cap=caps.get('per_pair_usd') if name == 'approved_with_exceptional' else None,
        code_checks_passed=not blocking and not holding)
