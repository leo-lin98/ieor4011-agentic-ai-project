"""The model's structured answer. No defaults: strict structured-output schema (same convention as proposer/response.py).

Field order is generation order: readings first, then per match the checklist and divergences, and the
relationship last, so the model states the differences before it commits to calling two markets the same.
"""
from enum import StrEnum

from proposer.response import Relationship, ResponseModel


class Scope(StrEnum):
    """Divergence scope: the sports judge's labels (judge/core.py)."""

    ordinary = 'ordinary'
    exceptional = 'exceptional'
    informational = 'informational'


class Topic(StrEnum):
    """Checklist topics; every match answers each exactly once."""

    source = 'source'
    timing = 'timing'
    threshold = 'threshold'
    yes_side = 'yes_side'
    postponement = 'postponement'
    cancellation = 'cancellation'
    revisions = 'revisions'
    tie_or_boundary = 'tie_or_boundary'


class Answer(StrEnum):
    same = 'same'
    different = 'different'
    not_stated = 'not_stated'
    not_applicable = 'not_applicable'


class Payout(StrEnum):
    """What one YES contract pays in a situation."""

    one = '1'
    zero = '0'
    partial = 'partial'
    not_stated = 'not_stated'


class Operator(StrEnum):
    gt = '>'
    ge = '>='
    lt = '<'
    le = '<='
    eq = '=='
    none = 'none'


class Label(StrEnum):
    field = 'field'
    checklist = 'checklist'
    divergence = 'divergence'
    no_payout_effect = 'no_payout_effect'


class MarketReading(ResponseModel):
    """What one market's own sentences say."""

    market_uid: str
    yes_condition: str
    subject: str | None
    threshold_operator: Operator
    threshold_value: str | None
    unit: str | None
    observation_date: str | None
    observation_time: str | None
    source: str | None
    whole_numbers: bool                # the measured value can only be a whole number (a count)
    text_problem: str | None           # the title contradicts the rules, or a rule sentence is garbled; null if none
    sentence_ids: list[str]


class ChecklistAnswer(ResponseModel):
    topic: Topic
    answer: Answer
    kalshi: str
    polyus: str
    sentence_ids: list[str]


class Divergence(ResponseModel):
    """A situation where the legs do not pay what the relationship requires."""

    situation: str
    scope: Scope
    why_rare: str
    kalshi_yes_pays: Payout
    polyus_yes_pays: Payout
    sentence_ids: list[str]
    fact_question: str | None          # ordinary only: yes/no question on whether the trigger already happened
    window_end: str | None             # last date (YYYY-MM-DD) of the period the trigger can happen in, if known


class MatchReview(ResponseModel):
    kalshi_legs: list[str]
    polyus_legs: list[str]
    checklist: list[ChecklistAnswer]
    divergences: list[Divergence]
    relationship: Relationship
    summary: str


class SentenceLabel(ResponseModel):
    sentence_id: str
    label: Label
    note: str


class ReviewResponse(ResponseModel):
    """All matches for one event pair; empty matches means none."""

    readings: list[MarketReading]
    matches: list[MatchReview]
    sentence_labels: list[SentenceLabel]
