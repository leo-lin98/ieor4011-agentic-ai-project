"""Analyst charts: the model names a mark, fields and a tool call; the server builds every number from that result."""
import pytest

from dashboard.analyst.charts import InvalidChartError, build_chart, build_charts
from dashboard.analyst.view import ChartSpec

ROWS = [
    {"pair_id": "A", "stage": "before_confirm", "lived_ms": 10, "edge_c": 0.5, "ts_ms": 3},
    {"pair_id": "A", "stage": "at_confirm", "lived_ms": 30, "edge_c": 1.5, "ts_ms": 1},
    {"pair_id": "B", "stage": "before_confirm", "lived_ms": 50, "edge_c": 2.0, "ts_ms": 2},
    {"pair_id": "B", "stage": "before_confirm", "lived_ms": None, "edge_c": 1.0, "ts_ms": 4},
]


def spec(**kw):
    base = {"mark": "bar", "tool_call_id": "c1", "x": "pair_id", "y": None, "aggregate": "count", "color": None,
            "title": "t", "caption": "c"}
    return ChartSpec.model_validate({**base, **kw})


def result(rows, total=None):
    return {"rows": rows, "total": len(rows) if total is None else total}


def test_bar_count_and_sum_with_color():
    count = build_chart(spec(), result(ROWS))
    assert count["categories"] == ["A", "B"] and count["series"] == [{"name": "count", "values": [2, 2]}]
    s = build_chart(spec(y="edge_c", aggregate="sum", color="stage"), result(ROWS))
    assert s["series"] == [{"name": "before_confirm", "values": [0.5, 3.0]}, {"name": "at_confirm", "values": [1.5, 0]}]
    mean = build_chart(spec(y="edge_c", aggregate="mean"), result(ROWS))
    assert mean["series"][0]["values"] == [1.0, 1.5]


def test_histogram_bins_and_skips_missing_values():
    h = build_chart(spec(mark="histogram", x="lived_ms", aggregate=None), result(ROWS))
    assert len(h["categories"]) == 10 and sum(h["series"][0]["values"]) == 3
    assert h["series"][0]["values"][0] == 1 and h["series"][0]["values"][-1] == 1
    assert "1 row without lived_ms skipped" in h["note"]


def test_scatter_points_and_line_sorted_by_x():
    sc = build_chart(spec(mark="scatter", x="lived_ms", y="edge_c", aggregate=None, color="pair_id"), result(ROWS))
    assert sc["series"] == [{"name": "A", "points": [[10, 0.5], [30, 1.5]]}, {"name": "B", "points": [[50, 2.0]]}]
    ln = build_chart(spec(mark="line", x="ts_ms", y="edge_c", aggregate=None), result(ROWS))
    assert [p[0] for p in ln["series"][0]["points"]] == [1, 2, 3, 4]


def test_note_says_when_rows_were_cut():
    assert "newest 4 of 120 rows" in build_chart(spec(), result(ROWS, total=120))["note"]


def test_funnel_stages_are_chartable():
    stages = {"lane": "sports", "stages": [{"stage": "candidates", "pairs": 6}, {"stage": "trades", "pairs": 2}]}
    f = build_chart(spec(x="stage", y="pairs", aggregate="sum"), stages)
    assert f["categories"] == ["candidates", "trades"] and f["series"][0]["values"] == [6, 2]


@pytest.mark.parametrize("bad, match", [
    ({"x": "nope"}, "x='nope'"),
    ({"mark": "scatter", "x": "stage", "y": "edge_c", "aggregate": None}, "numeric"),
    ({"aggregate": "sum"}, "needs y"),
    ({"mark": "scatter", "x": "lived_ms", "y": "edge_c", "aggregate": "sum"}, "aggregate"),
    ({"mark": "scatter", "x": "ts_ms", "y": "edge_c", "aggregate": None, "color": "lived_ms"}, "groups"),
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
