"""Code-side validation of one answer. [] means valid.

Leo's checks (proposer/validate.py) run unchanged on a translation of the answer: legs exist in their event,
no duplicates, no market on both sides, leg counts per relationship, one reading per leg. On top:
every cited sentence exists and belongs to the right markets, every sentence of every leg is labelled,
every match answers each checklist topic once, and values have the stated formats.
"""
from collections import Counter
from datetime import date
from decimal import Decimal, InvalidOperation

from match_review.schema import MarketReading, Operator, ReviewResponse, Topic
from proposer import validate as proposer_validate
from proposer.contract import Event
from proposer.response import Explanation, LegCondition, ProposedMatch, ProposerResponse


def as_proposer_response(response: ReviewResponse) -> ProposerResponse:
    """Translate the answer into the proposer's response so Leo's validation applies as is."""
    readings = {r.market_uid: r for r in response.readings}
    return ProposerResponse(matches=[
        ProposedMatch(
            relationship=m.relationship, kalshi_legs=m.kalshi_legs, polyus_legs=m.polyus_legs,
            explanation=Explanation(
                yes_conditions=[LegCondition(market_uid=u, yes_condition=readings[u].yes_condition)
                                for u in [*m.kalshi_legs, *m.polyus_legs] if u in readings],
                assumptions=[], rule_differences=[d.situation for d in m.divergences], summary=m.summary))
        for m in response.matches])


def _reading_failures(reading: MarketReading) -> list[str]:
    prefix = f'reading {reading.market_uid}:'
    failures = []
    if reading.threshold_operator is Operator.none:
        if reading.threshold_value is not None:
            failures.append(f'{prefix} threshold_value must be null when threshold_operator is none')
    else:
        try:
            Decimal(reading.threshold_value or '')
        except InvalidOperation:
            failures.append(f'{prefix} threshold_value {reading.threshold_value!r} is not a plain decimal')
    if reading.observation_date is not None:
        try:
            date.fromisoformat(reading.observation_date)
        except ValueError:
            failures.append(f'{prefix} observation_date {reading.observation_date!r} is not YYYY-MM-DD')
    return failures


def find_failures(response: ReviewResponse, kalshi_event: Event, polyus_event: Event,
                  sentence_index: dict[str, tuple[str, str]]) -> list[str]:
    """Return every failure in the answer."""
    failures = proposer_validate.find_failures(as_proposer_response(response), kalshi_event, polyus_event)
    counts = Counter(r.market_uid for r in response.readings)
    failures += [f'market {u} has {n} readings' for u, n in counts.items() if n > 1]
    for reading in response.readings:
        failures += _reading_failures(reading)
        failures += [f'reading {reading.market_uid}: sentence {s} is not one of its own sentences'
                     for s in reading.sentence_ids if sentence_index.get(s, (None,))[0] != reading.market_uid]

    legs: set[str] = set()
    for i, match in enumerate(response.matches):
        match_legs = {*match.kalshi_legs, *match.polyus_legs}
        legs |= match_legs
        topics = Counter(a.topic for a in match.checklist)
        failures += [f'match {i}: checklist is missing {t.value}' for t in Topic if topics[t] == 0]
        failures += [f'match {i}: checklist answers {t.value} {n} times' for t, n in topics.items() if n > 1]
        cited = [s for a in match.checklist for s in a.sentence_ids] + [s for d in match.divergences for s in d.sentence_ids]
        failures += [f'match {i}: sentence {s} does not belong to its legs' for s in cited
                     if sentence_index.get(s, (None,))[0] not in match_legs]
        failures += [f'match {i}: divergence {j} cites no sentence' for j, d in enumerate(match.divergences)
                     if d.scope != 'informational' and not d.sentence_ids]

    labels = Counter(label.sentence_id for label in response.sentence_labels)
    failures += [f'label for unknown sentence {s}' for s in labels if s not in sentence_index]
    failures += [f'sentence {s} is labelled {n} times' for s, n in labels.items() if n > 1 and s in sentence_index]
    failures += [f'sentence {sid} of leg {uid} has no label' for sid, (uid, _) in sentence_index.items()
                 if uid in legs and sid not in labels]
    return failures
