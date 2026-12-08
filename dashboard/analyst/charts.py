"""Turn the model's ChartSpecs into chart data. Every number comes from the cited tool result, never from the model."""
from statistics import mean

from dashboard.analyst.config import HISTOGRAM_BINS, MAX_BAR_CATEGORIES, MAX_CHARTS, MAX_COLOR_GROUPS
from dashboard.analyst.view import ChartSpec


class InvalidChartError(ValueError):
    """A ChartSpec that cannot be drawn from its tool result; the message names the bad field."""


def _rows(result: dict) -> list[dict]:
    """The first list of row dicts in a tool result (`rows` for row tools, `stages` for funnel)."""
    for value in result.values():
        if isinstance(value, list) and value and all(isinstance(r, dict) for r in value):
            return value
    raise InvalidChartError(f"the tool result has no rows to chart (keys: {sorted(result)})")


def _is_number(v: object) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _check_fields(spec: ChartSpec, rows: list[dict]) -> None:
    for axis in ("x", "y", "color"):
        field = getattr(spec, axis)
        if field is not None and not any(field in r for r in rows):
            fields = sorted({k for r in rows for k, v in r.items() if not isinstance(v, (dict, list))})
            raise InvalidChartError(f"{axis}={field!r} is not a field of tool call {spec.tool_call_id}; fields: {fields}")


def _check_shape(spec: ChartSpec) -> None:
    if spec.mark == "bar" and spec.aggregate in ("sum", "mean") and spec.y is None:
        raise InvalidChartError(f"bar with aggregate={spec.aggregate!r} needs y (the field to {spec.aggregate})")
    if spec.mark == "bar" and spec.aggregate in (None, "count") and spec.y is not None:
        raise InvalidChartError("bar with a y field needs aggregate 'sum' or 'mean'; use aggregate 'count' and y null to count rows")
    if spec.mark in ("scatter", "line") and (spec.y is None or spec.aggregate is not None):
        raise InvalidChartError(f"{spec.mark} needs y and aggregate null (it plots each row)")
    if spec.mark == "histogram" and (spec.y is not None or spec.aggregate not in (None, "count")):
        raise InvalidChartError("histogram counts rows per x bin: y and aggregate must be null")


def _numeric(spec: ChartSpec, rows: list[dict], axis: str) -> None:
    field = getattr(spec, axis)
    bad = next((r[field] for r in rows if not _is_number(r[field])), None)
    if bad is not None:
        raise InvalidChartError(f"{axis}={field!r} must be numeric for a {spec.mark}; got {bad!r}")


def _groups(spec: ChartSpec, rows: list[dict]) -> dict[str, list[dict]]:
    """Rows per color group, in first-seen order; one group named after the measure when there is no color."""
    if spec.color is None:
        return {spec.y if spec.mark in ("scatter", "line") or spec.aggregate in ("sum", "mean") else "count": rows}
    out: dict[str, list[dict]] = {}
    for r in rows:
        out.setdefault(str(r.get(spec.color)), []).append(r)
    cap = MAX_COLOR_GROUPS[spec.mark]
    if len(out) > cap:
        raise InvalidChartError(f"color={spec.color!r} has {len(out)} groups; a {spec.mark} shows at most {cap}. "
                                "Pick a field with fewer values or set color null")
    return out


def _bars(spec: ChartSpec, rows: list[dict], groups: dict[str, list[dict]]) -> dict:
    categories = list(dict.fromkeys(str(r[spec.x]) for r in rows))
    if len(categories) > MAX_BAR_CATEGORIES:
        raise InvalidChartError(f"x={spec.x!r} has {len(categories)} categories; a bar shows at most "
                                f"{MAX_BAR_CATEGORIES}. Pick a coarser field or filter the tool call")
    if spec.y is not None:
        _numeric(spec, rows, "y")

    def value(members: list[dict]) -> float:
        if spec.aggregate == "sum":
            return round(sum(r[spec.y] for r in members), 6)
        if spec.aggregate == "mean":
            return round(mean(r[spec.y] for r in members), 6) if members else 0
        return len(members)

    series = [{"name": name, "values": [value([r for r in members if str(r[spec.x]) == c]) for c in categories]}
              for name, members in groups.items()]
    return {"categories": categories, "series": series}


def _histogram(spec: ChartSpec, rows: list[dict], groups: dict[str, list[dict]]) -> dict:
    _numeric(spec, rows, "x")
    lo, hi = min(r[spec.x] for r in rows), max(r[spec.x] for r in rows)
    width = (hi - lo) / HISTOGRAM_BINS or 1
    edges = [lo + i * width for i in range(HISTOGRAM_BINS + 1)]

    def bin_of(v: float) -> int:
        return min(int((v - lo) / width), HISTOGRAM_BINS - 1)

    series = []
    for name, members in groups.items():
        counts = [0] * HISTOGRAM_BINS
        for r in members:
            counts[bin_of(r[spec.x])] += 1
        series.append({"name": name, "values": counts})
    labels = [f"{edges[i]:.3g}–{edges[i + 1]:.3g}" for i in range(HISTOGRAM_BINS)]
    return {"categories": labels, "series": series}


def _points(spec: ChartSpec, rows: list[dict], groups: dict[str, list[dict]]) -> dict:
    _numeric(spec, rows, "x")
    _numeric(spec, rows, "y")
    series = []
    for name, members in groups.items():
        pts = [[r[spec.x], r[spec.y]] for r in members]
        series.append({"name": name, "points": sorted(pts) if spec.mark == "line" else pts})
    return {"series": series}


def build_chart(spec: ChartSpec, result: dict) -> dict:
    """Chart data for one spec: categories + series of values (bar, histogram) or series of [x, y] points."""
    rows = _rows(result)
    _check_fields(spec, rows)
    _check_shape(spec)
    used = [f for f in (spec.x, spec.y) if f is not None]
    kept = [r for r in rows if all(r.get(f) is not None for f in used)]
    notes = [f"{len(rows) - len(kept)} row{'s' if len(rows) - len(kept) != 1 else ''} without "
             f"{' or '.join(used)} skipped"] if len(kept) < len(rows) else []
    if result.get("total", len(rows)) > len(rows):
        notes.append(f"covers the newest {len(rows)} of {result['total']} rows")
    if not kept:
        raise InvalidChartError(f"no row of tool call {spec.tool_call_id} has a value for {' and '.join(used)}")
    groups = _groups(spec, kept)
    build = {"bar": _bars, "histogram": _histogram}.get(spec.mark, _points)
    return {**spec.model_dump(), **build(spec, kept, groups), "note": "; ".join(notes) or None}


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
