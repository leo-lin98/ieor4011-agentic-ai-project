"""Analyst queries: trade breakdown, edges/vanished summaries, funnel over the committed paper sample."""
import json
from pathlib import Path

import pytest

SAMPLE = Path(__file__).resolve().parent / "fixtures" / "analyst_paper"   # frozen 2026-12-04 sample, not the live book


def _read(name):
    return [json.loads(line) for line in (SAMPLE / name).read_text().splitlines() if line.strip()]


def _trade(settled_pnl):
    return {"trade_id": "t1", "pair_id": "p1", "status": "settled", "result": "yes", "edge_c": 0.9,
            "locked_pnl": 2.5, "fee_k": 1.25, "fee_p": 0.5, "rebate_expected": 3.0, "settled_pnl": settled_pnl,
            "skew_ms": 4, "confirm_latency_ms": 27}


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
