"""Website rules split into numbered sentences, so every claim can cite them and coverage can be checked.

A market's `rules` is the collector's profile text (collector/profiles.py): on Kalshi rules_primary,
rules_secondary, the early-close condition and the settlement source names; on Polymarket US the
description, rulesDisclaimer and event description. No product-terms PDFs.

Ids: K<market>.<sentence> for Kalshi and P<market>.<sentence> for Polymarket US, markets numbered from 1
in the order the event lists them, e.g. K2.3 is the third sentence of the event's second Kalshi market.
"""
from judge.rules_checks import passages
from proposer.contract import Event

Sentences = dict[str, list[tuple[str, str]]]   # market_uid -> [(sentence_id, text)]


def number(event: Event, letter: str) -> Sentences:
    """Return the numbered sentences of every market in the event."""
    out: Sentences = {}
    for i, market in enumerate(event.markets, 1):
        out[market.market_uid] = [(f'{letter}{i}.{j}', text) for j, text in enumerate(passages(market.rules or ''), 1)]
    return out


def index(*numbered: Sentences) -> dict[str, tuple[str, str]]:
    """Return sentence_id -> (market_uid, text) over all the given markets."""
    return {sid: (uid, text) for sentences in numbered for uid, items in sentences.items() for sid, text in items}
