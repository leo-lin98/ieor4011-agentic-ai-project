"""Analyst charts: the model names an intent, fields and a tool call; the server picks the chart from the intent and
the kind of each field, and builds every number from that result."""
import pytest

from dashboard.analyst.charts import InvalidChartError, axis_label, build_chart, build_charts, field_kind, short_id
from dashboard.analyst.view import ChartSpec

ROWS = [
    {"pair_id": "A", "stage": "before_confirm", "lived_ms": 10, "edge_c": 0.5, "ts_ms": 3},
    {"pair_id": "A", "stage": "at_confirm", "lived_ms": 30, "edge_c": 1.5, "ts_ms": 1},
    {"pair_id": "B", "stage": "before_confirm", "lived_ms": 50, "edge_c": 2.0, "ts_ms": 2},
    {"pair_id": "B", "stage": "before_confirm", "lived_ms": None, "edge_c": 1.0, "ts_ms": 4},
]
T0 = 1796510666000  # a real epoch-ms timestamp, so fired_ms reads as time
TRADES = [
    {"fired_ms": T0 + 3000, "locked_pnl": 2.0, "edge_c": 3.0, "phase": "in_play"},
    {"fired_ms": T0, "locked_pnl": 1.0, "edge_c": 1.0, "phase": "pre_game"},
    {"fired_ms": T0 + 1000, "locked_pnl": -0.5, "edge_c": 2.0, "phase": "in_play"},
]


def spec(**kw):
    base = {"intent": "comparison", "tool_call_id": "c1", "by": "pair_id", "measure": None, "color": None,
            "title": "t", "caption": "c"}
    return ChartSpec.model_validate({**base, **kw})


def result(rows):
    return {"rows": rows, "total": len(rows)}


def test_comparison_counts_sums_money_and_averages_the_rest():
    count = build_chart(spec(), result(ROWS))
    assert (count["mark"], count["aggregate"]) == ("bar", "count")
    assert count["categories"] == ["A", "B"] and count["series"] == [{"name": "count", "values": [2, 2]}]
    money = build_chart(spec(by="phase", measure="locked_pnl"), result(TRADES))
    assert money["aggregate"] == "sum" and money["categories"] == ["in_play", "pre_game"]
    assert money["series"][0]["values"] == [1.5, 1.0]
    cents = build_chart(spec(measure="edge_c", color="stage"), result(ROWS))  # edges do not add up: mean, B 1.5, A 1.0
    assert cents["aggregate"] == "mean" and cents["categories"] == ["B", "A"]
    assert cents["series"] == [{"name": "before_confirm", "values": [1.5, 0.5]}, {"name": "at_confirm", "values": [0, 1.5]}]


def test_trend_of_money_is_a_running_total_in_time_order():
    t = build_chart(spec(intent="trend", by="fired_ms", measure="locked_pnl"), result(TRADES))
    assert (t["mark"], t["x_kind"], t["y_label"]) == ("step", "time", "running total of locked pnl ($)")
    assert t["series"] == [{"name": "locked_pnl", "points": [[T0, 1.0], [T0 + 1000, 0.5], [T0 + 3000, 2.5]]}]
    by_phase = build_chart(spec(intent="trend", by="fired_ms", measure="locked_pnl", color="phase"), result(TRADES))
    assert by_phase["series"][0] == {"name": "in_play", "points": [[T0 + 1000, -0.5], [T0 + 3000, 1.5]]}


def test_trend_without_measure_counts_rows_per_time_bucket():
    t = build_chart(spec(intent="trend", by="fired_ms"), result(TRADES))
    assert (t["mark"], t["x_kind"], t["y_label"]) == ("histogram", "time", "count")
    assert sum(t["series"][0]["values"]) == 3 and t["edges"][0] == T0 and t["edges"][-1] == T0 + 3000


def test_trend_of_a_non_additive_measure_is_its_mean_per_bucket():
    t = build_chart(spec(intent="trend", by="fired_ms", measure="edge_c"), result(TRADES))
    assert (t["mark"], t["y_label"]) == ("line", "mean of edge (¢)")
    xs = [p[0] for p in t["series"][0]["points"]]
    assert xs == sorted(xs) and [p[1] for p in t["series"][0]["points"]] == [1.0, 2.0, 3.0]


def test_distribution_bins_and_skips_missing_values():
    h = build_chart(spec(intent="distribution", by="lived_ms"), result(ROWS))
    assert h["mark"] == "histogram" and len(h["categories"]) == 10 and sum(h["series"][0]["values"]) == 3
    assert h["series"][0]["values"][0] == 1 and h["series"][0]["values"][-1] == 1
    assert "1 row without lived_ms skipped" in h["note"]


def test_relationship_is_one_dot_per_row():
    sc = build_chart(spec(intent="relationship", by="lived_ms", measure="edge_c", color="pair_id"), result(ROWS))
    assert sc["mark"] == "scatter"
    assert sc["series"] == [{"name": "A", "points": [[10, 0.5], [30, 1.5]]}, {"name": "B", "points": [[50, 2.0]]}]


@pytest.mark.parametrize("field, values, kind", [
    ("fired_ms", [1796510666686, 1796510666700], "time"),
    ("lived_ms", [10, 3000], "duration"),
    ("locked_pnl", [0.2, -1.0], "money"),
    ("fee_k", [0.47], "money"),
    ("edge_c", [1.5], "cents"),
    ("qty", [117.0], "number"),
    ("pair_id", ["A"], "id"),
    ("combo", ["A|K.yes+P.no"], "id"),
    ("stage", ["at_confirm"], "category"),
])
def test_field_kind_from_name_and_values(field, values, kind):
    assert field_kind(field, values) == kind


def test_axes_get_readable_titles_and_kinds():
    assert axis_label("locked_pnl", "money") == "locked pnl ($)" and axis_label("fired_ms", "time") == "fired (UTC)"
    assert axis_label("edge_c", "cents") == "edge (¢)" and axis_label("lived_ms", "duration") == "lived (ms)"
    s = build_chart(spec(measure="edge_c"), result(ROWS))
    assert (s["x_kind"], s["x_label"], s["y_kind"], s["y_label"]) == ("id", "pair id", "cents", "mean of edge (¢)")
    h = build_chart(spec(intent="distribution", by="lived_ms"), result(ROWS))
    assert (h["x_kind"], h["y_label"]) == ("duration", "count") and len(h["edges"]) == 11


def test_id_bars_get_short_labels():
    pid = "KALSHI:KXNHLGAME-26DEC05NJPIT-PIT__POLYUS:3104558"
    assert short_id(pid) == "NHLGAME-26DEC05NJPIT-PIT" and short_id(pid + "|K.yes+P.yes") == "NHLGAME-26DEC05NJPIT-PIT K.yes+P.yes"
    b = build_chart(spec(), result([{"pair_id": pid}]))
    assert b["categories"] == [pid] and b["labels"] == ["NHLGAME-26DEC05NJPIT-PIT"]


def test_many_categories_keep_the_largest_and_merge_the_rest_into_other():
    rows = [{"pair_id": f"P{i:02d}", "pnl": float(i)} for i in range(20)]
    b = build_chart(spec(measure="pnl"), result(rows))
    assert b["categories"][:3] == ["P19", "P18", "P17"] and b["categories"][-1] == "other (9)" and len(b["categories"]) == 12
    assert b["series"][0]["values"][-1] == sum(range(9))  # P00..P08
    assert sum(b["series"][0]["values"]) == sum(range(20))


def test_funnel_stages_keep_the_tools_order():
    stages = [{"stage": "candidates", "pairs": 6}, {"stage": "judge", "pairs": 9}, {"stage": "trades", "pairs": 2}]
    f = build_chart(spec(by="stage", measure="pairs"), {"lane": "sports", "stages": stages})
    assert f["categories"] == ["candidates", "judge", "trades"] and f["series"][0]["values"] == [6, 9, 2]


@pytest.mark.parametrize("bad, match", [
    ({"by": "nope"}, "by='nope'"),
    ({"intent": "trend", "by": "pair_id"}, "timestamp"),
    ({"intent": "trend", "by": "lived_ms"}, "duration"),  # a duration is not a time axis
    ({"measure": "stage"}, "not numeric"),
    ({"intent": "relationship", "by": "stage", "measure": "edge_c"}, "numeric by"),
    ({"intent": "relationship", "by": "lived_ms"}, "needs a numeric measure"),
    ({"intent": "distribution", "by": "lived_ms", "measure": "edge_c"}, "measure null"),
    ({"intent": "relationship", "by": "ts_ms", "measure": "edge_c", "color": "lived_ms"}, "groups"),
])
def test_bad_specs_raise_actionable_errors(bad, match):
    with pytest.raises(InvalidChartError, match=match):
        build_chart(spec(**bad), result(ROWS))


def test_result_without_rows_is_rejected():
    with pytest.raises(InvalidChartError, match="no rows"):
        build_chart(spec(), {"totals": {"fees": 1.0}})


def test_build_charts_collects_errors_and_caps_count():
    calls = [{"id": "c1", "result": result(ROWS)}]
    out = build_charts([spec(), spec(tool_call_id="c9"), spec(), spec()], calls)
    assert len(out["charts"]) == 2
    assert any("c9" in e for e in out["chart_errors"]) and any("at most 3" in e for e in out["chart_errors"])
