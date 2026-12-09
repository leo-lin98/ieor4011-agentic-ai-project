"""Read-only analyst tools: Responses-API specs and their dispatch over existing dashboard readers."""
from arb.lane import MODELS, active_flags, model_dir, paper_dir
from dashboard import metrics, nonsports
from dashboard.analyst import queries
from dashboard.analyst.config import MAX_TOOL_ROWS
from dashboard.data import Store, records
from dashboard.metrics import _read_jsonl
from nonsports.flag import latest_run

NO_RULES = "rules no longer in catalog"
_LANE = {"type": "string", "enum": ["sports", "nonsports"]}
_MODEL = {"type": "string", "enum": list(MODELS), "description": "execution book: instant (upper bound), "
          "measured (order latency, FOK misses, hedges) or hold3s (measured + 3 s Polymarket US hold)"}
_STR_OR_NULL = {"type": ["string", "null"]}
_INT_OR_NULL = {"type": ["integer", "null"]}


def _spec(name: str, description: str, properties: dict) -> dict:
    """A strict function tool: every property required, nothing else allowed."""
    return {"type": "function", "name": name, "description": description, "strict": True,
            "parameters": {"type": "object", "properties": properties, "required": list(properties),
                           "additionalProperties": False}}


TOOL_SPECS = [
    _spec("paper_trades", "Paper trade rows of one execution book (fields as in trades.jsonl); null filter = all.",
          {"lane": _LANE, "model": _MODEL, "pair_id": _STR_OR_NULL, "status": _STR_OR_NULL}),
    _spec("trade_breakdown", "One trade: expected edge, fees, rebate, settled P&L, skew, confirm latency, "
          "gap between expected and settled. trade ids belong to one execution book.",
          {"lane": _LANE, "model": _MODEL, "trade_id": {"type": "string"}}),
    _spec("edges", "Logged positive-edge moments with counts per pair; ts_ms bounds inclusive, null = open.",
          {"lane": _LANE, "pair_id": _STR_OR_NULL, "start_ms": _INT_OR_NULL, "end_ms": _INT_OR_NULL}),
    _spec("vanished", "Edges that vanished before firing, with stage counts and lived_ms spread.",
          {"lane": _LANE, "pair_id": _STR_OR_NULL}),
    _spec("metrics", "The Metrics tab's numbers. books: the three book cards (instant, measured, hold3s), every "
          "trade counted (trades, open, locked and settled P&L, fills, hedged, naked). totals (fees, fee drag, ROI, "
          "reconciliation gap), fills and the breakdowns are for the named model's book and leave out "
          "degraded-confirm trades, summarised under degraded.", {"lane": _LANE, "model": _MODEL}),
    _spec("pair_detail", "Both markets of a pair with rulebooks and verdicts. run: nonsports run name "
          "(null = latest); ignored for sports.", {"lane": _LANE, "pair_id": {"type": "string"}, "run": _STR_OR_NULL}),
    _spec("pairs", "Candidate or flagged pairs. run: nonsports run name (null = latest); ignored for sports. "
          "status: pair status filter, null = all.", {"lane": _LANE, "run": _STR_OR_NULL, "status": _STR_OR_NULL}),
    _spec("funnel", "Distinct pairs per stage: candidates, judge, flags, edges, trades. run as in pairs.",
          {"lane": _LANE, "run": _STR_OR_NULL}),
]


class UnknownToolError(ValueError):
    """The model asked for a tool that is not in TOOL_SPECS."""


def _paper(lane: str, name: str) -> list[dict]:
    """Rows of one paper jsonl file, newest first (as the Paper tab shows them via Store.paper)."""
    return _read_jsonl(paper_dir(lane) / name)[::-1]


def _trades(lane: str, model: str) -> list[dict]:
    """One execution book's trade rows, newest first."""
    return _read_jsonl(model_dir(lane, model) / "trades.jsonl")[::-1]


def capped(result: dict) -> dict:
    """What the model sees: a row tool's rows cut to MAX_TOOL_ROWS, the uncut row count under `total`."""
    if "rows" not in result:
        return result
    return {**result, "rows": result["rows"][:MAX_TOOL_ROWS], "total": len(result["rows"])}


def _paper_trades(args: dict, store: Store) -> dict:
    rows = [t for t in _trades(args["lane"], args["model"])
            if (args["pair_id"] is None or t["pair_id"] == args["pair_id"])
            and (args["status"] is None or t["status"] == args["status"])]
    return {"rows": rows}


def _edges(args: dict, store: Store) -> dict:
    rows = _paper(args["lane"], "edges.jsonl")
    return queries.edges_summary(rows, args["pair_id"], args["start_ms"], args["end_ms"])


def _vanished(args: dict, store: Store) -> dict:
    return queries.vanished_summary(_paper(args["lane"], "vanished.jsonl"), args["pair_id"])


def _metrics(args: dict, store: Store) -> dict:
    # Per-trade chart series and trade list grow with the book; paper_trades serves rows under the cap.
    out = {k: v for k, v in metrics.compute(lane=args["lane"], model=args["model"]).items()
           if k not in ("series", "trades_small")}
    # books: the Metrics tab's card strip, which counts degraded-confirm trades that `totals` leaves out.
    return {**out, "books": metrics.compare(lane=args["lane"])}


def _run_name(run: str | None) -> str | None:
    """The given nonsports run, or the latest completed one (None when there is none)."""
    if run is not None:
        return run
    latest = latest_run()
    return None if latest is None else latest.name


def _run_error(run: str | None) -> dict:
    return {"error": f"no completed nonsports run {run!r}; null picks the latest run"}


def _pairs(args: dict, store: Store) -> dict:
    if args["lane"] == "nonsports":
        found = nonsports.pairs(args["run"])
        if found["run"] is None:
            return _run_error(args["run"])
        rows = [r for r in found["rows"] if args["status"] is None or r["status"] == args["status"]]
        return {"run": found["run"], "rows": rows}
    df = store.filter_pairs(status=args["status"])
    return {"rows": records(df, list(df.columns))}


def _pair_detail(args: dict, store: Store) -> dict:
    if args["lane"] == "nonsports":
        run = _run_name(args["run"])
        detail = None if run is None else nonsports.review(run, args["pair_id"])
        if detail is None:
            return {"error": f"no pair {args['pair_id']!r} in nonsports run {run!r}; list pairs with pairs"}
        return {**detail, "kalshi_rules": detail["kalshi_rules"] or NO_RULES,
                "polyus_rules": detail["polyus_rules"] or NO_RULES}
    detail = store.pair_detail(args["pair_id"]) if len(store.pairs) else None
    if detail is None:
        return {"error": f"no pair {args['pair_id']!r} in the sports lane; list pairs with pairs"}
    return {**detail, **{side: {"rules": NO_RULES} for side in ("kalshi", "polyus") if detail[side] is None}}


def _funnel(args: dict, store: Store) -> dict:
    lane = args["lane"]
    flagged = {f["pair_id"] for f in active_flags(lane)}
    edges, trades = _paper(lane, "edges.jsonl"), _paper(lane, "trades.jsonl")
    if lane == "nonsports":
        found = nonsports.pairs(args["run"])
        if found["run"] is None:
            return _run_error(args["run"])
        rows = found["rows"]
        stages = queries.funnel({r["pair_id"] for r in rows}, {r["pair_id"] for r in rows if r["tier"] is not None},
                                flagged, edges, trades)
        return {"lane": lane, "stages": stages, "run": found["run"]}
    p, t = store.pairs, store.templates
    if not len(p):  # load_pairs gives a column-less frame with no candidate data
        return {"lane": lane, "stages": queries.funnel(set(), set(), flagged, edges, trades)}
    judged = set(p.pair_id[p.template_pair_id.isin(t.template_pair_id[t.verdict != "not_judged"])])
    return {"lane": lane, "stages": queries.funnel(set(p.pair_id), judged, flagged, edges, trades)}


def _trade_breakdown(args: dict, store: Store) -> dict:
    trade = next((t for t in _trades(args["lane"], args["model"]) if t["trade_id"] == args["trade_id"]), None)
    if trade is None:
        return {"error": f"no trade {args['trade_id']!r} in the {args['lane']} lane's {args['model']} book; "
                         "list ids with paper_trades"}
    return queries.trade_breakdown(trade)


_TOOLS = {"paper_trades": _paper_trades, "trade_breakdown": _trade_breakdown, "edges": _edges, "vanished": _vanished,
          "metrics": _metrics, "pair_detail": _pair_detail, "pairs": _pairs, "funnel": _funnel}


def full_result(name: str, args: dict, store: Store) -> dict:
    """Run one tool with the model's (schema-checked) arguments, every row kept: charts draw from this.
    Bad ids come back as {"error": ...}."""
    if name not in _TOOLS:
        raise UnknownToolError(f"unknown tool {name!r}; expected one of {sorted(_TOOLS)}")
    return _TOOLS[name](args, store)


def run_tool(name: str, args: dict, store: Store) -> dict:
    """The tool's result as the model sees it (rows capped)."""
    return capped(full_result(name, args, store))


def _strings_under(obj: object, keys: frozenset[str]) -> frozenset[str]:
    """Every str value stored under one of `keys`, anywhere in nested dicts and lists."""
    if isinstance(obj, dict):
        own = {v for k, v in obj.items() if k in keys and isinstance(v, str)}
        return frozenset(own).union(*(_strings_under(v, keys) for v in obj.values()))
    if isinstance(obj, list):
        return frozenset().union(*(_strings_under(v, keys) for v in obj))
    return frozenset()


def seen_ids(result: dict) -> tuple[frozenset[str], frozenset[str]]:
    """(pair and trade ids, run names) that appear in a tool result: what a view may point at."""
    return _strings_under(result, frozenset({"pair_id", "trade_id"})), _strings_under(result, frozenset({"run"}))
