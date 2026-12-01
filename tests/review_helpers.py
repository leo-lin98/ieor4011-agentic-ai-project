"""Build combined-review answers (tier_rules.REVIEW_SCHEMA) from a real review payload."""
from judge import tier_rules


def first_span(payload, example="a", venue="kalshi"):
    spans = next(e for e in payload["examples"] if e["example"] == example)[venue]["evidence_spans"]
    return next(iter(spans))


def fields(payload, venue, **values):
    span = first_span(payload, "a", venue)
    raw = {key: {"value": None, "span_ids": []} for key in tier_rules.FIELD_SCHEMAS}
    for key, value in values.items():
        raw[key] = {"value": value, "span_ids": [span]}
    return raw


def divergence(payload, direction="same", cls="exceptional", kalshi="1", polyus="0", likelihood="0.01",
               example="a", polyus_example=None):
    return {"direction": direction, "class": cls, "trigger": "The result is revised after settlement.",
            "likelihood": likelihood,
            "kalshi_yes_payout": {"amount_per_dollar": kalshi, "reasoning": "r",
                                  "span_ids": [first_span(payload, example, "kalshi")]},
            "polymarket_yes_payout": {"amount_per_dollar": polyus, "reasoning": "r",
                                      "span_ids": [first_span(payload, polyus_example or example, "polymarket")]}}


def answer(payload, *, tiers=None, divergences=(), kalshi_fields=None, polymarket_fields=None,
           source="Federal Reserve"):
    directions = [e["direction"] for e in payload["examples"]]
    tiers = tiers or {}
    return {
        "kalshi_fields": kalshi_fields if kalshi_fields is not None else fields(payload, "kalshi", source_entity=source),
        "polymarket_fields": (polymarket_fields if polymarket_fields is not None
                              else fields(payload, "polymarket", source_entity=source)),
        "proposed_tiers": [{"direction": d, "tier": tiers.get(d, "Equivalent")} for d in directions],
        "rationale": "Reviewed.",
        "divergences": list(divergences),
    }
