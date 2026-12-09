"""Turn the model's ChartSpecs into chart data. Every number comes from the cited tool result, never from the model.

Each axis also gets a kind (time, duration, money, cents, count, number, id, category) and a readable label, read
from the field's name and values, so the drawer formats every chart the same way whatever the question."""
from collections.abc import Callable
from dataclasses import asdict, dataclass
from statistics import mean, median
from typing import Literal

from dashboard.analyst.config import HISTOGRAM_BINS, MAX_BAR_CATEGORIES, MAX_CHARTS, MAX_COLOR_GROUPS
from dashboard.analyst.view import ChartSpec

_ID_FIELDS = {"combo", "combo_key", "cap_key"}
_MONEY_WORDS = {"pnl", "cost", "fee", "fees", "payout", "rebate", "gap", "loss", "cash"}
_UNITS = {"time": "UTC", "duration": "ms", "money": "$", "cents": "¢"}
_EPOCH_MS = 1e12  # a *_ms value above this is a timestamp (2001 on); below it is a duration


class InvalidChartError(ValueError):
    """A ChartSpec that cannot be drawn from its tool result; the message names the bad field."""


def field_kind(field: str, values: list) -> str:
    """What a field's values mean, from its name and (non-null) values: decides axis format and units."""
    if field.endswith(("_id", "_uid")) or field in _ID_FIELDS:
        return "id"
    if not values or not all(_is_number(v) for v in values):
        return "category"
    if field.endswith("_ms"):
        return "time" if median(values) > _EPOCH_MS else "duration"
    if field.endswith("_c"):
        return "cents"
    return "money" if _MONEY_WORDS & set(field.split("_")) else "number"


def axis_label(field: str, kind: str) -> str:
    """locked_pnl -> 'locked pnl ($)', fired_ms -> 'fired (UTC)', edge_c -> 'edge (¢)'."""
    name = field.removesuffix("_ms") if kind in ("time", "duration") else field.removesuffix("_c") if kind == "cents" else field
    name = name.replace("_", " ")
    return f"{name} ({_UNITS[kind]})" if kind in _UNITS else name


def short_id(value: str) -> str:
    """A readable id: the Kalshi ticker of a pair or combo, without platform prefixes.
    KALSHI:KXNHLGAME-26DEC05NJPIT-PIT__POLYUS:3104558|K.yes+P.yes -> NHLGAME-26DEC05NJPIT-PIT K.yes+P.yes"""
    head, _, tail = value.partition("|")
    ticker = head.split("__")[0].removeprefix("KALSHI:").removeprefix("POLYUS:").removeprefix("KX")
    return f"{ticker} {tail}".strip()


def _rows(result: dict) -> list[dict]:
    """The first list of row dicts in a tool result (`rows` for row tools, `stages` for funnel)."""
    for value in result.values():
        if isinstance(value, list) and value and all(isinstance(r, dict) for r in value):
            return value
    raise InvalidChartError(f"the tool result has no rows to chart (keys: {sorted(result)})")


def _is_number(v: object) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


@dataclass(frozen=True)
class _Draw:
    """The chart the server chose for a spec: a mark and the fields it reads."""

    mark: Literal["bar", "histogram", "scatter", "step", "line"]
    x: str
    y: str | None
    aggregate: Literal["count", "sum", "mean", "running total"] | None
    color: str | None


def _check_fields(spec: ChartSpec, rows: list[dict]) -> None:
    for name in ("by", "measure", "color"):
        field = getattr(spec, name)
        if field is not None and not any(field in r for r in rows):
            fields = sorted({k for r in rows for k, v in r.items() if not isinstance(v, (dict, list))})
            raise InvalidChartError(f"{name}={field!r} is not a field of tool call {spec.tool_call_id}; fields: {fields}")


def _draw(spec: ChartSpec, rows: list[dict]) -> _Draw:
    """The chart for an intent, from the kind of each field. Money adds up (sum, running total); cents, durations and
    plain numbers like prices do not, so they are averaged."""
    by_kind = field_kind(spec.by, [r[spec.by] for r in rows])
    m_kind = None if spec.measure is None else field_kind(spec.measure, [r[spec.measure] for r in rows])
    if m_kind in ("id", "category"):
        raise InvalidChartError(f"measure={spec.measure!r} is not numeric; use a numeric field or null to count rows")
    if spec.intent == "trend":
        if by_kind != "time":
            raise InvalidChartError(f"a trend needs by = a timestamp field (such as fired_ms or ts_ms); "
                                    f"by={spec.by!r} is a {by_kind} field")
        if spec.measure is None:
            return _Draw("histogram", spec.by, None, "count", spec.color)
        if m_kind == "money":
            return _Draw("step", spec.by, spec.measure, "running total", spec.color)
        return _Draw("line", spec.by, spec.measure, "mean", spec.color)
    if spec.intent == "comparison":
        if spec.measure is None:
            return _Draw("bar", spec.by, None, "count", spec.color)
        return _Draw("bar", spec.by, spec.measure, "sum" if m_kind == "money" else "mean", spec.color)
    if by_kind in ("id", "category"):
        raise InvalidChartError(f"a {spec.intent} needs a numeric by; by={spec.by!r} is a {by_kind} field")
    if spec.intent == "distribution":
        if spec.measure is not None:
            raise InvalidChartError("a distribution bins one field: put it in by and set measure null")
        return _Draw("histogram", spec.by, None, "count", spec.color)
    if spec.measure is None:
        raise InvalidChartError("a relationship needs a numeric measure for y")
    return _Draw("scatter", spec.by, spec.measure, None, spec.color)


def _groups(d: _Draw, rows: list[dict]) -> dict[str, list[dict]]:
    """Rows per color group, in first-seen order; one group named after the measure when there is no color."""
    if d.color is None:
        return {d.y or "count": rows}
    out: dict[str, list[dict]] = {}
    for r in rows:
        out.setdefault(str(r.get(d.color)), []).append(r)
    cap = MAX_COLOR_GROUPS[d.mark]
    if len(out) > cap:
        raise InvalidChartError(f"color={d.color!r} has {len(out)} groups; this chart shows at most {cap}. "
                                "Pick a field with fewer values or set color null")
    return out


def _bars(d: _Draw, rows: list[dict], groups: dict[str, list[dict]]) -> dict:
    """Bars sorted largest first, the tail past MAX_BAR_CATEGORIES merged into one 'other' bar. Rows that are
    already one per category (funnel stages) keep the tool's order."""
    def value(members: list[dict]) -> float:
        if d.aggregate == "sum":
            return round(sum(r[d.y] for r in members), 6)
        if d.aggregate == "mean":
            return round(mean(r[d.y] for r in members), 6) if members else 0
        return len(members)

    by_cat: dict[str, list[dict]] = {}
    for r in rows:
        by_cat.setdefault(str(r[d.x]), []).append(r)
    order = list(by_cat)
    if len(order) > MAX_BAR_CATEGORIES or any(len(m) > 1 for m in by_cat.values()):
        order.sort(key=lambda c: value(by_cat[c]), reverse=True)
    shown, rest = order[:MAX_BAR_CATEGORIES - 1], order[MAX_BAR_CATEGORIES - 1:]
    if len(rest) == 1:
        shown, rest = order, []
    other = f"other ({len(rest)})"
    bar_of = {**{c: c for c in shown}, **{c: other for c in rest}}
    categories = shown + ([other] if rest else [])
    series = [{"name": name, "values": [value([r for r in members if bar_of[str(r[d.x])] == c]) for c in categories]}
              for name, members in groups.items()]
    kind = field_kind(d.x, list(by_cat))
    labels = [short_id(c) if kind == "id" and c in by_cat else c for c in categories]
    return {"categories": categories, "labels": labels, "series": series}


def _bins(rows: list[dict], field: str) -> tuple[list[float], Callable[[float], int]]:
    """HISTOGRAM_BINS equal-width bin edges over a numeric field, and the bin index of a value."""
    lo, hi = min(r[field] for r in rows), max(r[field] for r in rows)
    width = (hi - lo) / HISTOGRAM_BINS or 1
    return [lo + i * width for i in range(HISTOGRAM_BINS + 1)], lambda v: min(int((v - lo) / width), HISTOGRAM_BINS - 1)


def _histogram(d: _Draw, rows: list[dict], groups: dict[str, list[dict]]) -> dict:
    edges, bin_of = _bins(rows, d.x)
    series = []
    for name, members in groups.items():
        counts = [0] * HISTOGRAM_BINS
        for r in members:
            counts[bin_of(r[d.x])] += 1
        series.append({"name": name, "values": counts})
    labels = [f"{edges[i]:.3g}–{edges[i + 1]:.3g}" for i in range(HISTOGRAM_BINS)]
    return {"categories": labels, "edges": edges, "series": series}


def _bucket_means(d: _Draw, rows: list[dict], groups: dict[str, list[dict]]) -> dict:
    """The measure's mean per time bucket, one point at each non-empty bucket's middle."""
    edges, bin_of = _bins(rows, d.x)
    series = []
    for name, members in groups.items():
        buckets: dict[int, list[float]] = {}
        for r in members:
            buckets.setdefault(bin_of(r[d.x]), []).append(r[d.y])
        series.append({"name": name, "points": [[(edges[i] + edges[i + 1]) / 2, round(mean(v), 6)]
                                                for i, v in sorted(buckets.items())]})
    return {"series": series}


def _running_total(d: _Draw, rows: list[dict], groups: dict[str, list[dict]]) -> dict:
    """The measure summed up to each row, in x order: a book's P&L over time."""
    series = []
    for name, members in groups.items():
        total, points = 0.0, []
        for r in sorted(members, key=lambda r: r[d.x]):
            total += r[d.y]
            points.append([r[d.x], round(total, 6)])
        series.append({"name": name, "points": points})
    return {"series": series}


def _scatter(d: _Draw, rows: list[dict], groups: dict[str, list[dict]]) -> dict:
    return {"series": [{"name": name, "points": [[r[d.x], r[d.y]] for r in members]} for name, members in groups.items()]}


_BUILD = {"bar": _bars, "histogram": _histogram, "line": _bucket_means, "step": _running_total, "scatter": _scatter}


def build_chart(spec: ChartSpec, result: dict) -> dict:
    """Chart data for one spec: categories + series of values (bar, histogram) or series of [x, y] points."""
    rows = _rows(result)
    _check_fields(spec, rows)
    used = [f for f in (spec.by, spec.measure) if f is not None]
    kept = [r for r in rows if all(r.get(f) is not None for f in used)]
    notes = [f"{len(rows) - len(kept)} row{'s' if len(rows) - len(kept) != 1 else ''} without "
             f"{' or '.join(used)} skipped"] if len(kept) < len(rows) else []
    if not kept:
        raise InvalidChartError(f"no row of tool call {spec.tool_call_id} has a value for {' and '.join(used)}")
    d = _draw(spec, kept)
    built = _BUILD[d.mark](d, kept, _groups(d, kept))
    return {**spec.model_dump(), **asdict(d), **built, **_axes(d, kept), "note": "; ".join(notes) or None}


def _axes(d: _Draw, rows: list[dict]) -> dict:
    """Kinds and readable titles of both axes. y is the measure: a count unless the chart plots or sums a field."""
    x_kind = field_kind(d.x, [r[d.x] for r in rows])
    if d.y is None:
        return {"x_kind": x_kind, "x_label": axis_label(d.x, x_kind), "y_kind": "count", "y_label": "count"}
    y_kind = field_kind(d.y, [r[d.y] for r in rows])
    y_label = axis_label(d.y, y_kind)
    return {"x_kind": x_kind, "x_label": axis_label(d.x, x_kind), "y_kind": y_kind,
            "y_label": f"{d.aggregate} of {y_label}" if d.aggregate in ("sum", "mean", "running total") else y_label}


def build_charts(specs: list[ChartSpec], tool_calls: list[dict]) -> dict:
    """{"charts": [...], "chart_errors": [...]} for the model's specs against this investigation's tool results."""
    results = {t["id"]: t["result"] for t in tool_calls}
    charts, errors = [], []
    for i, spec in enumerate(specs):
        if i >= MAX_CHARTS:
            errors.append(f"chart {i + 1} ({spec.title!r}) dropped: at most {MAX_CHARTS} charts per answer")
            continue
        if spec.tool_call_id not in results:
            errors.append(f"chart {spec.title!r}: tool_call_id {spec.tool_call_id!r} is not a tool call of this investigation")
            continue
        try:
            charts.append(build_chart(spec, results[spec.tool_call_id]))
        except InvalidChartError as err:
            errors.append(f"chart {spec.title!r}: {err}")
    return {"charts": charts, "chart_errors": errors}
