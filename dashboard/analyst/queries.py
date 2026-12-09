"""Pure analyst queries over rows already read from the paper lane's JSONL files."""
from collections import Counter
from statistics import median


def _kind(trade: dict) -> str:
    """filled / hedged / naked; rows written before the execution models (arb/execution.py) have none and filled."""
    return trade.get("kind", "filled")


def _leg(leg: dict) -> dict:
    """One booked leg with how far its average price walked past the top of the book (cents, positive = paid more)."""
    return {**leg, "fill": leg.get("fill") or "filled", "slippage_c": round(leg["avg_price_c"] - leg["top_price_c"], 4)}


def _hedge_after_ms(legs: list[dict]) -> int | None:
    """Hedge fill time minus the filled leg's fill time; None when the trade was not hedged."""
    hedge = next((leg for leg in legs if leg["fill"] == "hedge"), None)
    if hedge is None:
        return None
    return hedge["filled_ms"] - max(leg["filled_ms"] for leg in legs if leg["fill"] == "filled")


def trade_breakdown(trade: dict) -> dict:
    """Expected edge, fees, rebate, settled P&L, timing, expected-vs-settled gap, and each booked leg (fill, top vs
    average price, levels walked, timing) for one trade row."""
    legs = [_leg(leg) for leg in trade["legs"]]
    return {
        "kind": _kind(trade),
        "legs": legs,
        "hedge_after_ms": _hedge_after_ms(legs),
        "trade_id": trade["trade_id"],
        "pair_id": trade["pair_id"],
        "status": trade["status"],
        "result": trade["result"],
        "edge_c": trade["edge_c"],
        "expected_pnl": trade["locked_pnl"],
        "fee_k": trade["fee_k"],
        "fee_p": trade["fee_p"],
        "fees": trade["fee_k"] + trade["fee_p"],
        "rebate_expected": trade["rebate_expected"],
        "settled_pnl": trade["settled_pnl"],
        "gap": None if trade["settled_pnl"] is None else trade["settled_pnl"] - trade["locked_pnl"],
        "skew_ms": trade["skew_ms"],
        "confirm_latency_ms": trade["confirm_latency_ms"],
    }


def order_id(trade: dict) -> str:
    """The order a trade row was booked from: arb/execution.py suffixes `-<kind>` on all but filled trades."""
    kind = _kind(trade)
    return trade["trade_id"] if kind == "filled" else trade["trade_id"].removesuffix(f"-{kind}")


def missed_legs(order: dict | None) -> list[dict] | None:
    """The order's legs that did not fill, with why (fok: book too thin at arrival; not_tradeable). Trade rows
    leave missed legs out, so they come from orders.jsonl; None when there is no order record (unknown)."""
    if order is None:
        return None
    return [{"platform": platform, "reason": leg["reason"], "available": leg["available"], "limit_c": leg["limit_c"],
             "fire_price_c": leg["fire_price_c"], "arrive_ms": leg["arrive_ms"]}
            for platform, leg in order["legs"].items() if leg["status"] == "missed"]


def same_fire(trade: dict, model: str, books: dict[str, list[dict]]) -> list[dict]:
    """The same fire's other trade rows in every book (same pair, combo and fire time), the trade itself left out.
    Books number their orders separately, so trade ids do not line up across books."""
    key = (trade["pair_id"], trade["combo"], trade["fired_ms"])
    return [{"model": book, "trade_id": t["trade_id"], "kind": _kind(t), "locked_pnl": t["locked_pnl"],
             "settled_pnl": t["settled_pnl"]}
            for book, rows in books.items() for t in rows
            if (t["pair_id"], t["combo"], t["fired_ms"]) == key and not (book == model and t["trade_id"] == trade["trade_id"])]


def edges_summary(rows: list[dict], pair_id: str | None, start_ms: int | None, end_ms: int | None) -> dict:
    """Edge rows matching the filters (None = no filter; ts_ms bounds inclusive), with count and count per pair."""
    matched = [r for r in rows
               if (pair_id is None or r["pair_id"] == pair_id)
               and (start_ms is None or r["ts_ms"] >= start_ms)
               and (end_ms is None or r["ts_ms"] <= end_ms)]
    return {"rows": matched, "count": len(matched), "by_pair": dict(Counter(r["pair_id"] for r in matched))}


def vanished_summary(rows: list[dict], pair_id: str | None) -> dict:
    """Vanished rows for a pair (None = all; pair is the combo_key prefix), with stage counts and lived_ms spread."""
    matched = [r for r in rows if pair_id is None or r["combo_key"].split("|")[0] == pair_id]
    lived = [r["lived_ms"] for r in matched]
    return {"rows": matched, "count": len(matched), "by_stage": dict(Counter(r["stage"] for r in matched)),
            "lived_ms": {"min": min(lived), "median": median(lived), "max": max(lived)} if lived else None}


def funnel(candidate_ids: set[str], judged_ids: set[str], flagged_ids: set[str],
           edge_rows: list[dict], trade_rows: list[dict]) -> list[dict]:
    """Distinct pairs at each stage, candidates through trades, in pipeline order."""
    stages = {"candidates": candidate_ids, "judge": judged_ids, "flags": flagged_ids,
              "edges": {r["pair_id"] for r in edge_rows}, "trades": {r["pair_id"] for r in trade_rows}}
    return [{"stage": stage, "pairs": len(ids)} for stage, ids in stages.items()]
