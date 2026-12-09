"""Analyst queries: trade breakdown, edges/vanished summaries, funnel over the committed paper sample."""
import json
from pathlib import Path

import pytest

SAMPLE = Path(__file__).resolve().parent / "fixtures" / "analyst_paper"   # frozen 2026-12-04 sample, not the live book


def _read(name):
    return [json.loads(line) for line in (SAMPLE / name).read_text().splitlines() if line.strip()]


def _leg(platform, side, fill, avg, top, levels, filled_ms):
    return {"platform": platform, "market_uid": f"{platform}:m", "side": side, "label": None, "qty": 10.0,
            "avg_price_c": avg, "top_price_c": top, "levels": levels, "cost": 10.0 * avg / 100, "fee": 0.1,
            "limit_c": None, "fire_price_c": top, "arrive_ms": filled_ms - 10, "filled_ms": filled_ms, "fill": fill}


def _trade(settled_pnl):
    """A row written before the execution models (arb/execution.py): no `kind`, no `fill` on its legs."""
    legs = [{k: v for k, v in _leg("KALSHI", "yes", None, 40.0, 40.0, 1, 1000).items() if k != "fill"},
            {k: v for k, v in _leg("POLYUS", "no", None, 58.5, 58.0, 2, 1005).items() if k != "fill"}]
    return {"trade_id": "t1", "pair_id": "p1", "status": "settled", "result": "yes", "edge_c": 0.9,
            "locked_pnl": 2.5, "fee_k": 1.25, "fee_p": 0.5, "rebate_expected": 3.0, "settled_pnl": settled_pnl,
            "skew_ms": 4, "confirm_latency_ms": 27, "legs": legs}


def _hedged():
    """hold3s-style: Kalshi YES filled, Polymarket US missed, Kalshi NO bought back 3,022 ms later across 18 levels."""
    return {**_trade(settled_pnl=-3.0), "trade_id": "1000-44-hedged", "kind": "hedged", "combo": "p1|K.yes+P.yes",
            "fired_ms": 990, "locked_pnl": -3.0,
            "legs": [_leg("KALSHI", "yes", "filled", 50.0, 50.0, 1, 1000),
                     _leg("KALSHI", "no", "hedge", 81.3249, 65.0, 18, 4022)]}


def test_trade_breakdown_lists_legs_with_slippage_and_hedge_delay():
    from dashboard.analyst.queries import trade_breakdown
    b = trade_breakdown(_hedged())
    assert b["kind"] == "hedged"
    assert [(leg["platform"], leg["side"], leg["fill"]) for leg in b["legs"]] == [("KALSHI", "yes", "filled"),
                                                                                    ("KALSHI", "no", "hedge")]
    assert [leg["slippage_c"] for leg in b["legs"]] == [0.0, pytest.approx(16.3249)]  # avg paid above the top level
    assert b["legs"][1]["levels"] == 18 and b["legs"][1]["top_price_c"] == 65.0
    assert b["hedge_after_ms"] == 3022  # hedge fill minus the filled leg's fill


def test_trade_breakdown_reads_rows_older_than_the_execution_models():
    from dashboard.analyst.queries import trade_breakdown
    b = trade_breakdown(_trade(settled_pnl=1.0))
    assert b["kind"] == "filled" and [leg["fill"] for leg in b["legs"]] == ["filled", "filled"]
    assert b["hedge_after_ms"] is None


def test_order_id_strips_the_kind_suffix():
    from dashboard.analyst.queries import order_id
    assert order_id(_hedged()) == "1000-44"
    assert order_id({**_hedged(), "trade_id": "1000-44", "kind": "filled"}) == "1000-44"
    assert order_id({"trade_id": "1000-44"}) == "1000-44"  # old rows have no kind


def test_missed_legs_come_from_the_order_record():
    from dashboard.analyst.queries import missed_legs
    order = {"trade_id": "1000-44", "legs": {
        "KALSHI": {"status": "filled", "reason": None, "arrive_ms": 993, "filled_ms": 1000, "limit_c": 50.0,
                   "fire_price_c": 50.0, "avg_price_c": 50.0, "available": None},
        "POLYUS": {"status": "missed", "reason": "fok", "arrive_ms": 4012, "filled_ms": 4022, "limit_c": 46.0,
                   "fire_price_c": 45.3894, "avg_price_c": None, "available": 0.0}}}
    assert missed_legs(order) == [{"platform": "POLYUS", "reason": "fok", "available": 0.0, "limit_c": 46.0,
                                   "fire_price_c": 45.3894, "arrive_ms": 4012}]
    assert missed_legs(None) is None  # no order record: unknown, not "nothing missed"


def test_same_fire_finds_the_fire_in_every_book_but_not_the_trade_itself():
    from dashboard.analyst.queries import same_fire
    trade = {**_hedged(), "model": "hold3s"}
    same = {"pair_id": "p1", "combo": "p1|K.yes+P.yes", "fired_ms": 990}
    books = {"instant": [{**same, "trade_id": "1000-7", "kind": "filled", "locked_pnl": 13.12, "settled_pnl": 13.12},
                         {**same, "fired_ms": 991, "trade_id": "1001-8", "kind": "filled", "locked_pnl": 1.0,
                          "settled_pnl": 1.0}],
             "measured": [{**same, "trade_id": "1000-9", "locked_pnl": 13.12, "settled_pnl": None}],
             "hold3s": [trade, {**same, "trade_id": "1000-44-naked", "kind": "naked", "locked_pnl": -2.0,
                                "settled_pnl": -2.0}]}
    assert same_fire(trade, "hold3s", books) == [
        {"model": "instant", "trade_id": "1000-7", "kind": "filled", "locked_pnl": 13.12, "settled_pnl": 13.12},
        {"model": "measured", "trade_id": "1000-9", "kind": "filled", "locked_pnl": 13.12, "settled_pnl": None},
        {"model": "hold3s", "trade_id": "1000-44-naked", "kind": "naked", "locked_pnl": -2.0, "settled_pnl": -2.0}]


def test_trade_breakdown_known_numbers():
    from dashboard.analyst.queries import trade_breakdown
    b = trade_breakdown(_trade(settled_pnl=-1.0))
    assert (b["trade_id"], b["pair_id"], b["status"], b["result"]) == ("t1", "p1", "settled", "yes")
    assert b["edge_c"] == 0.9 and b["expected_pnl"] == 2.5 and b["rebate_expected"] == 3.0
    assert b["fee_k"] == 1.25 and b["fee_p"] == 0.5 and b["fees"] == pytest.approx(1.75)
    assert b["settled_pnl"] == -1.0 and b["gap"] == pytest.approx(-3.5)
    assert b["skew_ms"] == 4 and b["confirm_latency_ms"] == 27


def test_trade_breakdown_open_trade_has_no_gap():
    from dashboard.analyst.queries import trade_breakdown
    b = trade_breakdown({**_trade(settled_pnl=None), "status": "open", "result": None})
    assert b["settled_pnl"] is None and b["gap"] is None and b["expected_pnl"] == 2.5


EDGES = [{"pair_id": "a", "ts_ms": 100}, {"pair_id": "a", "ts_ms": 200}, {"pair_id": "b", "ts_ms": 300},
         {"pair_id": "a", "ts_ms": 400}]


def test_edges_summary_no_filter_counts_by_pair():
    from dashboard.analyst.queries import edges_summary
    s = edges_summary(EDGES, pair_id=None, start_ms=None, end_ms=None)
    assert s["count"] == 4 and s["rows"] == EDGES and s["by_pair"] == {"a": 3, "b": 1}


def test_edges_summary_bounds_inclusive_and_pair_filter():
    from dashboard.analyst.queries import edges_summary
    s = edges_summary(EDGES, pair_id=None, start_ms=200, end_ms=300)
    assert [r["ts_ms"] for r in s["rows"]] == [200, 300] and s["by_pair"] == {"a": 1, "b": 1}
    assert edges_summary(EDGES, pair_id=None, start_ms=300, end_ms=None)["count"] == 2   # open end
    assert edges_summary(EDGES, pair_id=None, start_ms=None, end_ms=200)["count"] == 2   # open start
    s = edges_summary(EDGES, pair_id="a", start_ms=150, end_ms=None)
    assert [r["ts_ms"] for r in s["rows"]] == [200, 400] and s["count"] == 2 and s["by_pair"] == {"a": 2}


VANISHED = [{"combo_key": "a|K.yes+P.no", "stage": "before_confirm", "lived_ms": 30},
            {"combo_key": "a|K.no+P.yes", "stage": "before_fire", "lived_ms": 10},
            {"combo_key": "a|K.yes+P.no", "stage": "before_confirm", "lived_ms": 20},
            {"combo_key": "b|K.no+P.no", "stage": "before_confirm", "lived_ms": 500}]


def test_vanished_summary_derives_pair_from_combo_key():
    from dashboard.analyst.queries import vanished_summary
    s = vanished_summary(VANISHED, pair_id="a")
    assert s["count"] == 3 and len(s["rows"]) == 3
    assert all(r["combo_key"].startswith("a|") for r in s["rows"])
    assert s["by_stage"] == {"before_confirm": 2, "before_fire": 1}
    assert s["lived_ms"] == {"min": 10, "median": 20, "max": 30}
    assert vanished_summary(VANISHED, pair_id=None)["by_stage"] == {"before_confirm": 3, "before_fire": 1}


def test_vanished_summary_no_match_has_no_lived_ms():
    from dashboard.analyst.queries import vanished_summary
    s = vanished_summary(VANISHED, pair_id="zzz")
    assert s["count"] == 0 and s["rows"] == [] and s["by_stage"] == {} and s["lived_ms"] is None


def test_funnel_stage_order_and_distinct_pairs():
    from dashboard.analyst.queries import funnel
    edges = [{"pair_id": "a"}, {"pair_id": "a"}, {"pair_id": "b"}]
    trades = [{"pair_id": "a"}, {"pair_id": "a"}]
    f = funnel({"a", "b", "c", "d"}, {"a", "b", "c"}, {"a", "b"}, edges, trades)
    assert f == [{"stage": "candidates", "pairs": 4}, {"stage": "judge", "pairs": 3}, {"stage": "flags", "pairs": 2},
                 {"stage": "edges", "pairs": 2}, {"stage": "trades", "pairs": 1}]


def test_funnel_matches_manual_count_over_sample():
    from dashboard.analyst.queries import funnel
    edges, trades = _read("edges.jsonl"), _read("trades.jsonl")
    assert edges and trades
    want_edges, want_trades = len({r["pair_id"] for r in edges}), len({r["pair_id"] for r in trades})
    f = funnel(set(), set(), set(), edges, trades)
    assert [s["stage"] for s in f] == ["candidates", "judge", "flags", "edges", "trades"]
    assert [s["pairs"] for s in f] == [0, 0, 0, want_edges, want_trades]
