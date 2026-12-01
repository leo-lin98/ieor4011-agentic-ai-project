"""Comparison wording shared by every literal rule parser.

BEFORE phrases precede the number ("at least $100"); AFTER phrases follow it
("$100 or more"). Longer phrases are tried first, so "not less than" is never
read as "less than". A negation this list does not name makes a match unusable.
"""

import re

BEFORE = {
    "greater than or equal to": ">=", "equal to or greater than": ">=", "equal to or above": ">=",
    "at or above": ">=", "at least": ">=", "no less than": ">=", "not less than": ">=",
    "no fewer than": ">=", "not fewer than": ">=", "not below": ">=", "a minimum of": ">=",
    "less than or equal to": "<=", "equal to or less than": "<=", "equal to or below": "<=",
    "at or below": "<=", "at most": "<=", "no more than": "<=", "not more than": "<=",
    "no greater than": "<=", "not greater than": "<=", "not above": "<=", "not exceeding": "<=",
    "does not exceed": "<=", "a maximum of": "<=",
    "greater than": ">", "more than": ">", "above": ">", "exceeds": ">", "exceed": ">",
    "in excess of": ">",
    "less than": "<", "fewer than": "<", "below": "<", "under": "<",
    "exactly": "=",
}
AFTER = {
    "or more": ">=", "or greater": ">=", "or higher": ">=", "or above": ">=", "or over": ">=",
    "and above": ">=", "and over": ">=", "and up": ">=",
    "or less": "<=", "or fewer": "<=", "or lower": "<=", "or below": "<=", "or under": "<=",
    "and below": "<=", "and under": "<=",
}
SYMBOLS = {">=": ">=", "<=": "<=", "≥": ">=", "≤": "<=", ">": ">", "<": "<"}


def _alternation(words):
    return "|".join(re.escape(word) for word in sorted(words, key=len, reverse=True))


BEFORE_PATTERN = rf"\b(?:{_alternation(BEFORE)})\b|>=|<=|[≥≤<>]"
AFTER_PATTERN = rf"(?:{_alternation(AFTER)})\b"
NEGATION = re.compile(r"(?:\b(?:not|no|never)|n't)\s*$", re.I)


def before(phrase):
    return BEFORE.get(phrase.lower()) or SYMBOLS[phrase]


def after(phrase):
    return AFTER[" ".join(phrase.lower().split())]


def negated(text, start):
    """True when an unlisted negation ("is not under") directly precedes a match."""
    return bool(NEGATION.search(text[:start]))
