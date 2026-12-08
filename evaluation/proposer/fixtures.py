"""Frozen proposer inputs and settlement-rule review labels."""
import hashlib
import json
from pathlib import Path
from typing import Self

from pydantic import Field, model_validator

from proposer.contract import KALSHI_PREFIX, POLYUS_PREFIX, ContractModel, Event
from proposer.response import Relationship, match_id


def digest(value: object) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


class ExpectedMatch(ContractModel):
    relationship: Relationship
    kalshi_legs: list[str]
    polyus_legs: list[str]

    @property
    def id(self) -> str:
        return match_id(self.relationship, self.kalshi_legs, self.polyus_legs)


class Case(ContractModel):
    id: str = Field(pattern=r'^[a-zA-Z0-9_-]+$')
    kalshi_event: Event
    polyus_event: Event
    expected: list[ExpectedMatch] | None = None
    review_notes: str | None = None

    @model_validator(mode='after')
    def check_venues_and_labels(self) -> Self:
        if not (self.kalshi_event.event_uid.startswith(KALSHI_PREFIX)
                and self.polyus_event.event_uid.startswith(POLYUS_PREFIX)):
            raise ValueError('case events must be in Kalshi, Polymarket US order')
        if self.expected is None:
            if 'expected' in self.model_fields_set:
                raise ValueError('omit expected for an unreviewed case')
            return self
        for match in self.expected:
            for event, legs in ((self.kalshi_event, match.kalshi_legs), (self.polyus_event, match.polyus_legs)):
                if not legs or len(legs) != len(set(legs)) or set(legs) - {m.market_uid for m in event.markets}:
                    raise ValueError(f'invalid labeled legs for {event.event_uid}')
            counts = sorted((len(match.kalshi_legs), len(match.polyus_legs)))
            if (match.relationship is Relationship.basket and (counts[0] != 1 or counts[1] < 2)
                    or match.relationship is not Relationship.basket and counts != [1, 1]):
                raise ValueError(f'invalid leg counts for {match.relationship}')
        if len({match.id for match in self.expected}) != len(self.expected):
            raise ValueError('duplicate matches in expected')
        return self

    def inputs(self) -> dict:
        return self.model_dump(mode='json', exclude={'expected', 'review_notes'})

    def expected_ids(self) -> list[str] | None:
        return None if self.expected is None else sorted(match.id for match in self.expected)


class Fixture(ContractModel):
    cases: list[Case] = Field(min_length=1)

    @model_validator(mode='after')
    def check_ids(self) -> Self:
        if len({case.id for case in self.cases}) != len(self.cases):
            raise ValueError('case IDs must be unique')
        return self

    @classmethod
    def read(cls, path: Path) -> 'Fixture':
        return cls.model_validate_json(path.read_text(encoding='utf-8'))

    @property
    def input_hash(self) -> str:
        return digest([case.inputs() for case in self.cases])

    @property
    def fixture_hash(self) -> str:
        return digest(self.model_dump(mode='json', exclude_unset=True))


def score_case(expected_ids: list[str] | None, decision: dict) -> dict | None:
    if expected_ids is None:
        return None
    if decision['outcome'] not in ('accepted', 'empty'):
        return {'reviewed_unusable': 1}
    expected, actual = set(expected_ids), set(decision['match_ids'])
    return {'reviewed_unusable': 0, 'false_matches': len(actual - expected), 'missed_matches': len(expected - actual)}


def score_saved(fixture: Fixture, saved: dict) -> dict:
    if saved['input_sha256'] != fixture.input_hash:
        raise ValueError('saved outputs and fixture have different case inputs')
    case_scores = {}
    for case in fixture.cases:
        result = saved['cases'].get(case.id, {'outcome': 'missing'})
        score = score_case(case.expected_ids(), result)
        if score is not None:
            case_scores[case.id] = score
    usable = sum(not score['reviewed_unusable'] for score in case_scores.values())
    return {
        'label_fixture_sha256': fixture.fixture_hash,
        'status': 'pending' if not case_scores else 'scored' if usable else 'no_usable_responses',
        'reviewed_cases': len(case_scores),
        'all_cases': len(fixture.cases),
        'reviewed_unusable': len(case_scores) - usable,
        'false_matches': sum(score.get('false_matches', 0) for score in case_scores.values()) if usable else None,
        'missed_matches': sum(score.get('missed_matches', 0) for score in case_scores.values()) if usable else None,
        'cases': case_scores,
    }
