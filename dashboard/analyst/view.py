"""Analyst answer models and the check that a ViewSpec points at a real tab and at ids seen in tool results."""
from typing import Literal

from pydantic import BaseModel

# Must equal TABS in dashboard/index.html (lane -> tab numbers).
TABS = {"sports": (2, 3, 7, 4, 5, 6), "nonsports": (8, 9, 11, 10, 4, 5, 6)}


class ViewSpec(BaseModel):
    lane: Literal["sports", "nonsports"]
    tab: int
    sel: str | None
    run: str | None


class Claim(BaseModel):
    claim: str
    tool_call_ids: list[str]


class Finding(BaseModel):
    summary: str
    findings: list[Claim]
    open_questions: list[str]


class ChartSpec(BaseModel):
    """What a chart should show from one tool result. The server picks the chart type from the intent and the kind of
    each field, and reads every number from that result; the model supplies neither."""

    intent: Literal["trend", "comparison", "distribution", "relationship"]
    tool_call_id: str
    by: str  # trend: a timestamp; comparison: a category; distribution: the numeric field; relationship: x
    measure: str | None  # the numeric field shown; null counts rows (trend, comparison, distribution)
    color: str | None
    title: str
    caption: str


class AnalystAnswer(BaseModel):
    """The responses.parse target: the plan followed, the finding, where to point the dashboard, and any charts."""

    plan: list[str]
    finding: Finding
    view_spec: ViewSpec
    charts: list[ChartSpec]


class InvalidViewError(ValueError):
    """The model's ViewSpec points somewhere the dashboard cannot or should not go."""


def validate_view(spec: ViewSpec, seen_ids: frozenset[str], seen_runs: frozenset[str]) -> ViewSpec:
    """Return spec unchanged if its tab exists in its lane and its sel/run came from this investigation's tool results.

    Raises InvalidViewError naming the bad field and value otherwise.
    """
    allowed = TABS[spec.lane]
    if spec.tab not in allowed:
        raise InvalidViewError(f"view_spec.tab={spec.tab} is not a tab of lane {spec.lane!r}; allowed: {allowed}")
    if spec.sel is not None and spec.sel not in seen_ids:
        raise InvalidViewError(
            f"view_spec.sel={spec.sel!r} was not returned by any tool call; use an id from a tool result or null"
        )
    if spec.run is not None and spec.run not in seen_runs:
        raise InvalidViewError(
            f"view_spec.run={spec.run!r} was not returned by any tool call; use a run from a tool result or null"
        )
    return spec
