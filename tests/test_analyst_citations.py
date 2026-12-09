"""Citation check: every number in a claim must appear in a tool result the claim cites, up to its written rounding."""
import pytest

TRADE = {"trade_id": "1796512005461-44-hedged", "expected_pnl": -393.6161, "cost_total": 1546.6161, "qty": 1153.0,
         "legs": [{"avg_price_c": 81.3249, "levels": 18}], "hedge_after_ms": 3022, "fill_rate_p": 0.8,
         "fee_cents": 1312}


@pytest.mark.parametrize("claim", [
    "The trade lost -$393.62 on $1,546.6161 of cost.",           # sign ignored, thousands separator, rounded
    "1,153 contracts; the hedge averaged 81.3249¢ over 18 levels.",
    "It lost about $394.",                                        # rounded to whole dollars
    "Trade 1796512005461-44-hedged was hedged.",                  # digits inside an id match the id in the result
    "The Polymarket fill rate was 80%.",                          # ratio written as a percent
    "The hedge came 3.0 s later (3,022 ms).",                     # ms written as seconds
    "Fees were $13.12.",                                          # cents written as dollars
    "Fired on 2026-12-05 at 23:06 UTC, see t1.",                  # dates, clock times and call ids are not checked
    "No numbers here at all.",
])
def test_numbers_found_in_the_cited_result_are_verified(claim):
    from dashboard.analyst.citations import unverified_numbers
    assert unverified_numbers(claim, [TRADE]) == []


def test_numbers_missing_from_the_cited_results_are_listed_as_written():
    from dashboard.analyst.citations import unverified_numbers
    claim = "19 of 20 trades were hedged, losing $953.32, and the hedge paid 81.3¢."
    assert unverified_numbers(claim, [TRADE]) == ["19", "20", "953.32"]
    assert unverified_numbers("It lost $393.62.", []) == ["393.62"]  # nothing cited, nothing verified


def test_checked_finding_checks_each_claim_against_only_its_own_citations():
    from dashboard.analyst.citations import checked_finding
    from dashboard.analyst.view import Claim, Finding
    finding = Finding(summary="s", open_questions=["q"], findings=[
        Claim(claim="It lost $393.62.", tool_call_ids=["t1"]),
        Claim(claim="It lost $393.62.", tool_call_ids=["t2"]),       # the number is in t1, not in t2
        Claim(claim="18 levels.", tool_call_ids=["t1", "t9"])])       # t9 was never called
    tool_calls = [{"id": "t1", "result": TRADE}, {"id": "t2", "result": {"rows": [], "total": 0}}]
    out = checked_finding(finding, tool_calls)
    assert out["summary"] == "s" and out["open_questions"] == ["q"]
    assert [(c["claim"], c["tool_call_ids"], c["unverified_numbers"], c["unknown_citations"]) for c in out["findings"]] == [
        ("It lost $393.62.", ["t1"], [], []),
        ("It lost $393.62.", ["t2"], ["393.62"], []),
        ("18 levels.", ["t1", "t9"], [], ["t9"])]
