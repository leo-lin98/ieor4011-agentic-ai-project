"""Analyst tools (T3a): TOOL_SPECS, run_tool dispatch over a frozen paper sample, seen_ids.

The sample (tests/fixtures/analyst_paper, 4 edge pairs, 2 traded) is a snapshot of data/paper from 2026-12-04; the live
data/paper files change with every box commit, so tests must not read them. Store() cannot be built on the sample (no
market catalog), so tools get a small stub with the same shapes."""
import json
from collections import Counter
from pathlib import Path

import pandas as pd
import pytest

import arb.lane

SAMPLE = Path(__file__).resolve().parent / "fixtures" / "analyst_paper"
TOOLS = {"paper_trades", "trade_breakdown", "edges", "vanished", "metrics", "pair_detail", "pairs", "funnel"}
NOTE = "rules no longer in catalog"


def _read(name):
    return [json.loads(line) for line in (SAMPLE / name).read_text().splitlines() if line.strip()]


@pytest.fixture(autouse=True)
def _sports_on_sample(monkeypatch):
    """Pin the sports lane to the committed sample even if IEOR_COLLECTOR_DATA_DIR is set."""
    monkeypatch.setitem(arb.lane.LANES["sports"], "paper", SAMPLE)


class StubStore:
    """What the tools need from dashboard.data.Store: pairs/templates frames, pair_detail, filter_pairs."""

    def __init__(self, pairs, templates, details):
        self.pairs, self.templates, self._details = pairs, templates, details

    def pair_detail(self, pair_id):
        return self._details.get(pair_id)

    def filter_pairs(self, source=None, league=None, direction=None, status=None, map_key=None, q=None):
        return self.pairs if status is None else self.pairs[self.pairs.status == status]


def _empty_store():
    return StubStore(pd.DataFrame(columns=["pair_id", "template_pair_id", "status"]),
                     pd.DataFrame(columns=["template_pair_id", "verdict"]), {})


def _find(obj, key):
    """Every value under `key` anywhere in a nested dict/list."""
    if isinstance(obj, dict):
        return [v for k, v in obj.items() if k == key] + [x for v in obj.values() for x in _find(v, key)]
    if isinstance(obj, list):
        return [x for v in obj for x in _find(v, key)]
    return []


def test_tool_specs_are_the_eight_strict_tools():
    from dashboard.analyst.tools import TOOL_SPECS
    assert {s["name"] for s in TOOL_SPECS} == TOOLS and len(TOOL_SPECS) == 8
    for s in TOOL_SPECS:
        p = s["parameters"]
        assert s["type"] == "function" and s["strict"] is True, s["name"]
        assert p["additionalProperties"] is False, s["name"]
        assert set(p["required"]) == set(p["properties"]) and "lane" in p["properties"], s["name"]


def test_trade_breakdown_returns_the_sample_trades_numbers():
    from dashboard.analyst.tools import run_tool
    t = _read("trades.jsonl")[0]
    b = run_tool("trade_breakdown", {"lane": "sports", "model": "instant", "trade_id": t["trade_id"]}, _empty_store())
    assert b["trade_id"] == t["trade_id"] and b["pair_id"] == t["pair_id"]
    assert b["edge_c"] == t["edge_c"] and b["expected_pnl"] == t["locked_pnl"]
    assert b["fees"] == pytest.approx(t["fee_k"] + t["fee_p"]) and b["rebate_expected"] == t["rebate_expected"]
    assert b["settled_pnl"] == t["settled_pnl"] and b["gap"] == pytest.approx(t["settled_pnl"] - t["locked_pnl"])
    assert b["skew_ms"] == t["skew_ms"] and b["confirm_latency_ms"] == t["confirm_latency_ms"]
    missing = run_tool("trade_breakdown", {"lane": "sports", "model": "instant", "trade_id": "no-such-trade"}, _empty_store())
    assert set(missing) == {"error"} and missing["error"]


def test_row_tools_cap_rows_and_report_total(monkeypatch):
    import dashboard.analyst.config as config
    import dashboard.analyst.tools as tools
    monkeypatch.setattr(config, "MAX_TOOL_ROWS", 3)
    monkeypatch.setattr(tools, "MAX_TOOL_ROWS", 3, raising=False)
    trades = tools.run_tool("paper_trades", {"lane": "sports", "model": "instant", "pair_id": None, "status": None}, _empty_store())
    edges = tools.run_tool("edges", {"lane": "sports", "pair_id": None, "start_ms": None, "end_ms": None},
                           _empty_store())
    assert len(trades["rows"]) == 3 and trades["total"] == len(_read("trades.jsonl"))
    assert len(edges["rows"]) == 3 and edges["total"] == len(_read("edges.jsonl"))


def test_vanished_by_stage_matches_manual_count():
    from dashboard.analyst.tools import run_tool
    v = run_tool("vanished", {"lane": "sports", "pair_id": None}, _empty_store())
    assert v["by_stage"] == dict(Counter(r["stage"] for r in _read("vanished.jsonl")))


def test_metrics_tool_matches_metrics_compute():
    from dashboard import metrics
    from dashboard.analyst.tools import run_tool
    m = run_tool("metrics", {"lane": "sports", "model": "instant"}, _empty_store())
    want = metrics.compute(lane="sports")["totals"]
    for k in ("trades", "locked_pnl", "settled_pnl", "fees", "fee_drag", "roi_turnover", "reconciliation_gap"):
        assert m["totals"][k] == want[k], k


def test_pair_detail_notes_a_side_missing_from_catalog():
    from dashboard.analyst.tools import run_tool
    pid = "KALSHI:K-1__POLYUS:9"
    store = StubStore(pd.DataFrame({"pair_id": [pid], "template_pair_id": ["t1"], "status": ["enabled"]}),
                      pd.DataFrame({"template_pair_id": ["t1"], "verdict": ["approved"]}),
                      {pid: {"pair_id": pid, "kalshi_market_uid": "KALSHI:K-1", "polyus_market_uid": "POLYUS:9",
                             "kalshi": {"market": "Team A wins", "rules": "Resolves YES if Team A wins."},
                             "polyus": None}})
    d = run_tool("pair_detail", {"lane": "sports", "pair_id": pid, "run": None}, store)
    assert [s["rules"] for s in _find(d, "polyus")] == [NOTE]
    assert [s["rules"] for s in _find(d, "kalshi")] == ["Resolves YES if Team A wins."]
    missing = run_tool("pair_detail", {"lane": "sports", "pair_id": "KALSHI:X__POLYUS:0", "run": None}, store)
    assert set(missing) == {"error"} and missing["error"]


def test_funnel_sports_counts_each_stage(monkeypatch):
    import dashboard.analyst.tools as tools
    edge_ids = sorted({r["pair_id"] for r in _read("edges.jsonl")})          # 4 pairs in the sample
    cand = edge_ids + ["KALSHI:EXTRA-1__POLYUS:1", "KALSHI:EXTRA-2__POLYUS:2"]
    tpl = ["ta", "ta", "tb", "tc", "tc", "td"]
    store = StubStore(pd.DataFrame({"pair_id": cand, "template_pair_id": tpl, "status": ["enabled"] * 6}),
                      pd.DataFrame({"template_pair_id": ["ta", "tb", "tc", "td"],
                                    "verdict": ["approved", "not_judged", "rejected", "not_judged"]}), {})
    flags = [{"pair_id": cand[0], "source": "manual"}, {"pair_id": cand[2], "source": "candidates:x"},
             {"pair_id": cand[3], "source": "manual"}]
    fake = lambda lane: flags if lane == "sports" else []  # noqa: E731
    monkeypatch.setattr(arb.lane, "active_flags", fake)
    monkeypatch.setattr(tools, "active_flags", fake, raising=False)
    f = tools.run_tool("funnel", {"lane": "sports", "run": None}, store)
    stages = next(v for v in f.values() if isinstance(v, list))   # run_tool returns a dict; key name not fixed
    assert [(s["stage"], s["pairs"]) for s in stages] == [
        ("candidates", 6), ("judge", 4), ("flags", 3), ("edges", len(edge_ids)),
        ("trades", len({r["pair_id"] for r in _read("trades.jsonl")}))]


def test_unknown_tool_raises():
    from dashboard.analyst.tools import UnknownToolError, run_tool
    with pytest.raises(UnknownToolError):
        run_tool("drop_tables", {"lane": "sports"}, _empty_store())


def test_seen_ids_walks_nested_dicts_and_lists():
    from dashboard.analyst.tools import seen_ids
    result = {"pair_id": "p0", "rows": [{"trade_id": "t1", "legs": [{"pair_id": "p2"}]}, {"x": {"run": "r1"}}],
              "nested": {"deep": [[{"run": "r2", "trade_id": None}]]}, "note": "p9"}
    assert seen_ids(result) == (frozenset({"p0", "t1", "p2"}), frozenset({"r1", "r2"}))


def test_nonsports_lane_and_pairs_tools(monkeypatch):
    """Developer test (T3a implementor): nonsports paths via dashboard.nonsports, and the sports pairs tool."""
    import dashboard.analyst.tools as tools
    rows = [{"pair_id": "KALSHI:A__POLYUS:1", "tier": "Equivalent", "status": "eligible"},
            {"pair_id": "KALSHI:B__POLYUS:2", "tier": None, "status": None}]
    monkeypatch.setattr(tools, "latest_run", lambda: Path("run-1"))
    monkeypatch.setattr(tools.nonsports, "pairs",
                        lambda run: {"run": "run-1", "rows": rows} if run in (None, "run-1") else {"run": None, "rows": []})
    monkeypatch.setattr(tools.nonsports, "review", lambda run, pid: {"pair_id": pid, "run": run, "kalshi_rules": "",
                        "polyus_rules": "Resolves YES if A."} if (run, pid) == ("run-1", rows[0]["pair_id"]) else None)
    monkeypatch.setattr(tools, "active_flags", lambda lane: [{"pair_id": rows[0]["pair_id"]}] if lane == "nonsports" else [])
    p = tools.run_tool("pairs", {"lane": "nonsports", "run": None, "status": "eligible"}, _empty_store())
    assert (p["run"], p["total"], [r["pair_id"] for r in p["rows"]]) == ("run-1", 1, [rows[0]["pair_id"]])
    assert set(tools.run_tool("pairs", {"lane": "nonsports", "run": "nope", "status": None}, _empty_store())) == {"error"}
    d = tools.run_tool("pair_detail", {"lane": "nonsports", "pair_id": rows[0]["pair_id"], "run": None}, _empty_store())
    assert (d["kalshi_rules"], d["polyus_rules"]) == (NOTE, "Resolves YES if A.")
    assert set(tools.run_tool("pair_detail", {"lane": "nonsports", "pair_id": "x", "run": None}, _empty_store())) == {"error"}
    f = tools.run_tool("funnel", {"lane": "nonsports", "run": None}, _empty_store())
    assert [s["pairs"] for s in f["stages"]][:3] == [2, 1, 1]
    store = StubStore(pd.DataFrame({"pair_id": ["p1", "p2"], "template_pair_id": ["t", "t"], "status": ["enabled", "off"]}),
                      pd.DataFrame(columns=["template_pair_id", "verdict"]), {})
    s = tools.run_tool("pairs", {"lane": "sports", "run": None, "status": "enabled"}, store)
    assert (s["total"], s["rows"]) == (1, [{"pair_id": "p1", "template_pair_id": "t", "status": "enabled"}])


def test_row_tools_are_newest_first():
    """Developer test (T3a correction B1): row tools match the Paper tab (Store.paper), newest line first."""
    from dashboard.analyst.tools import run_tool
    t = run_tool("paper_trades", {"lane": "sports", "model": "instant", "pair_id": None, "status": None}, _empty_store())
    e = run_tool("edges", {"lane": "sports", "pair_id": None, "start_ms": None, "end_ms": None}, _empty_store())
    v = run_tool("vanished", {"lane": "sports", "pair_id": None}, _empty_store())
    assert t["rows"][0] == _read("trades.jsonl")[-1]
    assert e["rows"][0] == _read("edges.jsonl")[-1]
    assert v["rows"][0] == _read("vanished.jsonl")[-1]


def test_paper_trades_filters_and_metrics_drops_growing_lists():
    """Developer test (T3a correction B2): pair_id/status filters vs a manual filter; metrics omits per-trade lists."""
    from dashboard.analyst.tools import run_tool
    sample = _read("trades.jsonl")[::-1]
    pid = sample[0]["pair_id"]

    def call(pair_id, status):
        return run_tool("paper_trades", {"lane": "sports", "model": "instant", "pair_id": pair_id, "status": status}, _empty_store())

    want = [t for t in sample if t["pair_id"] == pid and t["status"] == "settled"]
    assert 0 < len(want) < len(sample) and call(pid, "settled")["rows"] == want
    assert call(None, "open")["total"] == len([t for t in sample if t["status"] == "open"])
    assert not {"series", "trades_small"} & set(run_tool("metrics", {"lane": "sports", "model": "instant"}, _empty_store()))


def test_sports_tools_survive_column_less_frames(monkeypatch):
    """Developer test (final fix F1): load_pairs/load_templates return pd.DataFrame() with no candidate data."""
    from dashboard.analyst.tools import run_tool
    from dashboard.data import Store

    class ColumnLess(StubStore):
        pair_detail = Store.pair_detail

    store = ColumnLess(pd.DataFrame(), pd.DataFrame(), {})
    f = run_tool("funnel", {"lane": "sports", "run": None}, store)
    assert [s["pairs"] for s in f["stages"]][:2] == [0, 0]
    assert run_tool("pairs", {"lane": "sports", "run": None, "status": None}, store)["rows"] == []
    assert set(run_tool("pair_detail", {"lane": "sports", "pair_id": "x", "run": None}, store)) == {"error"}


def test_metrics_tool_books_count_degraded_trades_like_the_book_card(tmp_path, monkeypatch):
    """`books` holds the Metrics tab's cards (every trade counted); `totals` still leaves degraded trades out."""
    from dashboard import metrics
    from dashboard.analyst.tools import run_tool
    trades = _read("trades.jsonl")
    slow = {**trades[0], "trade_id": "slow", "locked_pnl": 7.0, "confirm_latency_ms": metrics.DEGRADED_CONFIRM_MS + 1}
    (tmp_path / "trades.jsonl").write_text("".join(json.dumps(t) + "\n" for t in trades + [slow]))
    monkeypatch.setitem(arb.lane.LANES["sports"], "paper", tmp_path)
    m = run_tool("metrics", {"lane": "sports", "model": "instant"}, _empty_store())
    card = metrics.compare(lane="sports")[0]
    assert m["books"][0]["trades"] == card["trades"] == len(trades) + 1
    assert m["books"][0]["locked_pnl"] == card["locked_pnl"]
    assert m["totals"]["trades"] == len(trades) and m["degraded"]["trades"] == 1


@pytest.fixture
def three_books(tmp_path, monkeypatch):
    """The sample as the instant book plus a measured book holding one trade with a different P&L; hold3s empty."""
    trades = _read("trades.jsonl")
    measured = [{**trades[0], "trade_id": "m-1", "locked_pnl": -1.25}]
    (tmp_path / "measured").mkdir()
    (tmp_path / "trades.jsonl").write_text("".join(json.dumps(t) + "\n" for t in trades))
    (tmp_path / "measured" / "trades.jsonl").write_text(json.dumps(measured[0]) + "\n")
    monkeypatch.setitem(arb.lane.LANES["sports"], "paper", tmp_path)
    return trades, measured


def test_trade_tools_read_the_named_execution_book(three_books):
    from dashboard.analyst.tools import run_tool
    trades, measured = three_books

    def rows(model):
        return run_tool("paper_trades", {"lane": "sports", "model": model, "pair_id": None, "status": None},
                        _empty_store())["rows"]

    assert rows("instant") == trades[::-1] and rows("measured") == measured and rows("hold3s") == []
    b = run_tool("trade_breakdown", {"lane": "sports", "model": "measured", "trade_id": "m-1"}, _empty_store())
    assert b["trade_id"] == "m-1" and b["expected_pnl"] == -1.25
    other = run_tool("trade_breakdown", {"lane": "sports", "model": "measured", "trade_id": trades[0]["trade_id"]},
                     _empty_store())
    assert "measured" in other["error"]


def test_metrics_tool_reads_the_named_book_and_returns_all_three_cards(three_books):
    from dashboard import metrics
    from dashboard.analyst.tools import run_tool
    m = run_tool("metrics", {"lane": "sports", "model": "measured"}, _empty_store())
    assert m["model"] == "measured" and m["totals"] == metrics.compute(lane="sports", model="measured")["totals"]
    cards = metrics.compare(lane="sports")
    assert [b["model"] for b in m["books"]] == ["instant", "measured", "hold3s"]
    assert [(b["trades"], b["locked_pnl"]) for b in m["books"]] == [(c["trades"], c["locked_pnl"]) for c in cards]
    assert m["books"][1]["locked_pnl"] == -1.25 and m["books"][2]["trades"] == 0


def test_trade_tool_specs_offer_every_execution_book():
    from arb.lane import MODELS
    from dashboard.analyst.tools import TOOL_SPECS
    specs = {s["name"]: s["parameters"]["properties"] for s in TOOL_SPECS}
    for name in ("paper_trades", "metrics"):
        assert specs[name]["model"]["enum"] == list(MODELS), name
    assert specs["trade_breakdown"]["model"]["enum"] == [*MODELS, None]  # null searches every book
    assert specs["trade_breakdown"]["model"]["type"] == ["string", "null"]


@pytest.fixture
def hedged_fire(tmp_path, monkeypatch):
    """One fire in all three books: filled in instant and measured, hedged in hold3s (with its order record)."""
    base = {**_read("trades.jsonl")[0], "combo": "c|K.yes+P.yes", "fired_ms": 5000}
    leg = base["legs"][0]
    instant = {**base, "trade_id": "5000-1", "kind": "filled", "locked_pnl": 13.12}
    measured = {**base, "trade_id": "5000-2", "kind": "filled", "locked_pnl": 13.12}
    hold3s = {**base, "trade_id": "5000-44-hedged", "kind": "hedged", "locked_pnl": -393.62,
              "legs": [{**leg, "fill": "filled", "filled_ms": 5010},
                       {**leg, "side": "no", "fill": "hedge", "avg_price_c": 81.3, "top_price_c": 65.0,
                        "levels": 18, "filled_ms": 8032}]}
    order = {"trade_id": "5000-44", "legs": {
        "KALSHI": {"status": "filled", "reason": None, "arrive_ms": 5003, "filled_ms": 5010, "limit_c": 50.0,
                   "fire_price_c": 50.0, "avg_price_c": 50.0, "available": None},
        "POLYUS": {"status": "missed", "reason": "fok", "arrive_ms": 8022, "filled_ms": 8032, "limit_c": 46.0,
                   "fire_price_c": 45.4, "avg_price_c": None, "available": 0.0}}}
    for sub in ("measured", "hold3s"):
        (tmp_path / sub).mkdir()
    (tmp_path / "trades.jsonl").write_text(json.dumps(instant) + "\n")
    (tmp_path / "measured" / "trades.jsonl").write_text(json.dumps(measured) + "\n")
    (tmp_path / "hold3s" / "trades.jsonl").write_text(json.dumps(hold3s) + "\n")
    (tmp_path / "hold3s" / "orders.jsonl").write_text(json.dumps(order) + "\n")
    monkeypatch.setitem(arb.lane.LANES["sports"], "paper", tmp_path)
    return instant, measured, hold3s


def test_trade_breakdown_without_a_model_finds_the_book_and_explains_the_hedge(hedged_fire):
    from dashboard.analyst.tools import run_tool
    b = run_tool("trade_breakdown", {"lane": "sports", "model": None, "trade_id": "5000-44-hedged"}, _empty_store())
    assert b["model"] == "hold3s" and b["kind"] == "hedged" and b["expected_pnl"] == -393.62
    assert b["missed_legs"] == [{"platform": "POLYUS", "reason": "fok", "available": 0.0, "limit_c": 46.0,
                                 "fire_price_c": 45.4, "arrive_ms": 8022}]
    assert b["hedge_after_ms"] == 3022 and b["legs"][1]["slippage_c"] == pytest.approx(16.3)
    assert [(s["model"], s["trade_id"], s["locked_pnl"]) for s in b["same_fire"]] == [
        ("instant", "5000-1", 13.12), ("measured", "5000-2", 13.12)]


def test_trade_breakdown_with_a_model_still_reads_only_that_book(hedged_fire):
    from dashboard.analyst.tools import run_tool
    b = run_tool("trade_breakdown", {"lane": "sports", "model": "measured", "trade_id": "5000-2"}, _empty_store())
    assert b["model"] == "measured" and b["missed_legs"] is None  # measured has no orders.jsonl here
    miss = run_tool("trade_breakdown", {"lane": "sports", "model": "instant", "trade_id": "5000-2"}, _empty_store())
    assert set(miss) == {"error"} and "instant" in miss["error"]


def test_trade_breakdown_without_a_model_reports_missing_and_ambiguous_ids(hedged_fire, tmp_path):
    from dashboard.analyst.tools import run_tool
    missing = run_tool("trade_breakdown", {"lane": "sports", "model": None, "trade_id": "nope"}, _empty_store())
    assert set(missing) == {"error"} and all(m in missing["error"] for m in ("instant", "measured", "hold3s"))
    instant, measured, _ = hedged_fire
    (tmp_path / "measured" / "trades.jsonl").write_text(json.dumps({**measured, "trade_id": "5000-1"}) + "\n")
    both = run_tool("trade_breakdown", {"lane": "sports", "model": None, "trade_id": "5000-1"}, _empty_store())
    assert set(both) == {"error"} and "instant" in both["error"] and "measured" in both["error"]
    assert "hold3s" not in both["error"]  # names the books that hold it, so the model can pick one
