"""Pure analyst queries over rows already read from the paper lane's JSONL files."""
from collections import Counter
from statistics import median


def trade_breakdown(trade: dict) -> dict:
    """Expected edge, fees, rebate, settled P&L, timing and expected-vs-settled gap for one trade row."""
    return {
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
