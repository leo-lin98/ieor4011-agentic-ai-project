"""Analyst view: a ViewSpec is applied only if lane/tab is a real tab and sel/run came from this investigation's tool results."""
import re
from pathlib import Path

import pytest
from pydantic import ValidationError

SEEN_IDS = frozenset({"pair-1", "trade-7"})
SEEN_RUNS = frozenset({"run-a"})


def test_unknown_lane_rejected_by_model():
    from dashboard.analyst.view import ViewSpec
    with pytest.raises(ValidationError):
        ViewSpec(lane="crypto", tab=1, sel=None, run=None)


@pytest.mark.parametrize("lane,tab", [("sports", 9), ("sports", 8), ("sports", 1), ("sports", 11), ("nonsports", 1), ("nonsports", 3), ("nonsports", 7)])
def test_tab_not_in_lane_rejected(lane, tab):
    from dashboard.analyst.view import InvalidViewError, ViewSpec, validate_view
    with pytest.raises(InvalidViewError, match=rf"tab.*{tab}"):
        validate_view(ViewSpec(lane=lane, tab=tab, sel=None, run=None), SEEN_IDS, SEEN_RUNS)


@pytest.mark.parametrize("lane,tab", [("sports", 2), ("sports", 6), ("nonsports", 8), ("nonsports", 10), ("nonsports", 11),
                                      ("nonsports", 4), ("nonsports", 5), ("nonsports", 6)])
def test_valid_spec_returned_unchanged(lane, tab):
    from dashboard.analyst.view import ViewSpec, validate_view
    for sel, run in [(None, None), ("pair-1", "run-a"), ("trade-7", None)]:
        spec = ViewSpec(lane=lane, tab=tab, sel=sel, run=run)
        assert validate_view(spec, SEEN_IDS, SEEN_RUNS) == spec


@pytest.mark.parametrize("field,value", [("sel", "pair-made-up"), ("run", "run-zzz")])
def test_unseen_sel_or_run_rejected(field, value):
    from dashboard.analyst.view import InvalidViewError, ViewSpec, validate_view
    spec = ViewSpec(lane="nonsports", tab=9, **{"sel": None, "run": None, field: value})
    with pytest.raises(InvalidViewError, match=rf"{field}.*{value}"):
        validate_view(spec, SEEN_IDS, SEEN_RUNS)


def test_tabs_match_index_html():
    from dashboard.analyst import view
    html = (Path(__file__).resolve().parents[1] / "dashboard" / "index.html").read_text()
    block = re.search(r"const TABS = \{(.*?)\};", html, re.S).group(1)
    lanes = {m.group(1): tuple(int(n) for n in re.findall(r"\[(\d+),", m.group(2)))
             for m in re.finditer(r"(\w+): \[(.*?\])\]", block, re.S)}
    assert lanes == {"sports": (2, 3, 7, 4, 5, 6), "nonsports": (8, 9, 11, 10, 4, 5, 6)}  # guards the parser itself
    assert view.TABS == lanes


def test_analyst_answer_from_json():
    from dashboard.analyst.view import AnalystAnswer
    data = {"plan": ["Read trade-7 breakdown", "Compare locked vs settled"],
            "finding": {"summary": "Gap is fees.",
                        "findings": [{"claim": "Fees ate 3c", "tool_call_ids": ["call_1", "call_2"]}],
                        "open_questions": ["Was the rebate paid?"]},
            "view_spec": {"lane": "sports", "tab": 5, "sel": "trade-7", "run": None},
            "charts": [{"mark": "histogram", "tool_call_id": "call_1", "x": "lived_ms", "y": None, "aggregate": None,
                        "color": "stage", "title": "Edge lifetimes", "caption": "Most edges die within 30 ms."}]}
    answer = AnalystAnswer.model_validate(data)
    assert answer.finding.findings[0].tool_call_ids == ["call_1", "call_2"]
    assert answer.view_spec.sel == "trade-7"
    assert answer.plan == ["Read trade-7 breakdown", "Compare locked vs settled"]
    assert answer.model_dump() == data
