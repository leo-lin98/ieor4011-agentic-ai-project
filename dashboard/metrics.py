"""Paper-trading metrics, computed from the lane's paper directory (data/paper, data/paper_nonsports) on request.

Definitions (shown on the Metrics tab as well):
  cost_total       both legs' cost + both fees, per trade (what leaves the two accounts at fire)
  gross_gap        qty x (100 - sum of the two asks) / 100: the edge before fees
  fee_drag         fees / gross_gap
  turnover         sum of cost_total over all trades (capital turned over)
  peak_tied_up     max over time of capital in open positions at once (what must actually be funded)
  roi_turnover     P&L / turnover          roi_peak  P&L / peak_tied_up        roi_equity  P&L / starting equity
  return_per_$_hour  P&L / sum(cost_total x hours held)   (settled trades; open ones use time so far)
  regime           lock_in: sum of asks >= 98c (decided game); mid: everything else
"""
import json
from collections import defaultdict
from datetime import datetime, timezone

from arb.lane import paper_dir
from collector.util import now_ms

LOCK_IN_SUM_C = 98.0


def _read_jsonl(path):
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text().splitlines() if l.strip()]


def _median(xs):
    xs = sorted(xs)
    if not xs:
        return None
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2


def _pct(xs, q):
    xs = sorted(xs)
    if not xs:
        return None
    return xs[min(len(xs) - 1, int(q * (len(xs) - 1)))]


def _mean(xs):
    return sum(xs) / len(xs) if xs else None


def _day(ms):
    return datetime.fromtimestamp(ms / 1000, timezone.utc).strftime("%Y-%m-%d")


def _game(pair_id):
    """KALSHI:KXNBAGAME-26NOV25SASPOR-SAS__POLYUS:… -> KXNBAGAME-26NOV25SASPOR"""
    k = pair_id.split("__")[0].split(":", 1)[-1]
    return k.rsplit("-", 1)[0] if "-" in k else k


def _league(note):
    """First word of the flag note: the league for sports pairs (nfl, nba), 'nonsports' for the other lane.
    For nonsports notes the second word is the catalog category, which is the more useful split."""
    words = (note or "").split(" ")
    if words and words[0] == "nonsports" and len(words) > 1:
        return words[1]
    return (words[0] if words else "") or "?"


def compute(start_cash_total=200_000.0, lane="sports"):
    now = now_ms()
    PAPER = paper_dir(lane)
    trades = _read_jsonl(PAPER / "trades.jsonl")
    vanished = _read_jsonl(PAPER / "vanished.jsonl")
    state = json.loads((PAPER / "state.json").read_text()) if (PAPER / "state.json").exists() else {}
    out = {"ts_ms": now, "lane": lane, "n_trades": len(trades), "definitions": __doc__.strip(), "caveat":
           "All fills are paper fills at displayed depth after a 20 ms persistence check. Until live tiny-size "
           "execution is measured, every number here is an upper bound."}
    if not trades:
        out.update(series={}, totals={}, by={}, capture={"counters": state.get("counters", {})})
        return out

    rows = []
    for t in trades:
        gross = t["qty"] * (100 - t["sum_c"]) / 100
        end = t.get("settled_ms") or now
        hold_h = max(0.0, (end - t["fired_ms"]) / 3_600_000)
        rows.append({**t, "gross_gap": gross, "fees": t["fee_k"] + t["fee_p"], "hold_h": hold_h,
                     "regime": "lock_in" if t["sum_c"] >= LOCK_IN_SUM_C else "mid",
                     "league": _league(t.get("note")), "game": _game(t["pair_id"]), "day": _day(t["fired_ms"])})

    locked = sum(r["locked_pnl"] for r in rows)
    settled_rows = [r for r in rows if r["status"] == "settled"]
    settled = sum(r["settled_pnl"] or 0 for r in settled_rows)
    rebate = sum(r.get("rebate_expected") or 0 for r in rows)
    fees = sum(r["fees"] for r in rows)
    gross = sum(r["gross_gap"] for r in rows)
    turnover = sum(r["cost_total"] for r in rows)
    cap_hours = sum(r["cost_total"] * r["hold_h"] for r in rows)

    # peak capital tied up: sweep over open intervals
    events = []
    for r in rows:
        events.append((r["fired_ms"], r["cost_total"]))
        events.append((r.get("settled_ms") or now + 1, -r["cost_total"]))
    events.sort()
    cur = peak = 0.0
    for _, d in events:
        cur += d
        peak = max(peak, cur)
    open_rows = [r for r in rows if r["status"] == "open"]
    tied_now = sum(r["cost_total"] for r in open_rows)

    pnl = locked   # locked == settled for settled trades by construction; locked covers open ones too
    out["totals"] = {
        "trades": len(rows), "open": len(open_rows), "settled": len(settled_rows),
        "locked_pnl": round(locked, 2), "settled_pnl": round(settled, 2), "rebate_expected": round(rebate, 2),
        "pnl_incl_rebate": round(locked + rebate, 2),
        "gross_gap": round(gross, 2), "fees": round(fees, 2), "fee_drag": round(fees / gross, 4) if gross else None,
        "turnover": round(turnover, 2), "peak_tied_up": round(peak, 2), "tied_up_now": round(tied_now, 2),
        "roi_turnover": round(pnl / turnover, 5) if turnover else None,
        "roi_peak": round(pnl / peak, 5) if peak else None,
        "roi_equity": round(pnl / start_cash_total, 6),
        "return_per_dollar_hour": round(pnl / cap_hours, 6) if cap_hours else None,
        "avg_cost_total": round(_mean([r["cost_total"] for r in rows]), 2), "median_cost_total": round(_median([r["cost_total"] for r in rows]), 2),
        "avg_cost_k": round(_mean([r["cost_k"] for r in rows]), 2), "avg_cost_p": round(_mean([r["cost_p"] for r in rows]), 2),
        "avg_qty": round(_mean([r["qty"] for r in rows]), 2), "median_qty": round(_median([r["qty"] for r in rows]), 2),
        "avg_edge_c": round(_mean([r["edge_c"] for r in rows]), 3), "avg_sum_c": round(_mean([r["sum_c"] for r in rows]), 2),
        "avg_pnl_per_trade": round(pnl / len(rows), 3),
        "hold_h_mean": round(_mean([r["hold_h"] for r in settled_rows]), 2) if settled_rows else None,
        "hold_h_median": round(_median([r["hold_h"] for r in settled_rows]), 2) if settled_rows else None,
        "best_trade": round(max(r["locked_pnl"] for r in rows), 2), "worst_trade": round(min(r["locked_pnl"] for r in rows), 2),
        "reconciliation_gap": round(sum((r["settled_pnl"] or 0) - r["locked_pnl"] for r in settled_rows), 4),
        "games_traded": len({r["game"] for r in rows}), "days_traded": len({r["day"] for r in rows}),
        "start_cash_total": start_cash_total,
    }

    def group(key):
        g = defaultdict(lambda: {"trades": 0, "pnl": 0.0, "cost": 0.0, "qty": 0.0, "fees": 0.0, "gross": 0.0})
        for r in rows:
            d = g[r[key]]
            d["trades"] += 1
            d["pnl"] += r["locked_pnl"]
            d["cost"] += r["cost_total"]
            d["qty"] += r["qty"]
            d["fees"] += r["fees"]
            d["gross"] += r["gross_gap"]
        return [{"key": k, **{m: round(v, 2) if isinstance(v, float) else v for m, v in d.items()},
                 "roi": round(d["pnl"] / d["cost"], 4) if d["cost"] else None,
                 "fee_drag": round(d["fees"] / d["gross"], 3) if d["gross"] else None}
                for k, d in sorted(g.items(), key=lambda kv: -kv[1]["pnl"])]

    out["by"] = {"regime": group("regime"), "league": group("league"), "direction": group("direction"),
                 "day": sorted(group("day"), key=lambda d: d["key"]), "game": group("game")[:25]}

    # capture / speed
    lat = [r["confirm_latency_ms"] for r in rows]
    skew = [r["skew_ms"] for r in rows]
    lived = [v["lived_ms"] for v in vanished]
    out["capture"] = {
        "counters": state.get("counters", {}),
        "vanished": len(vanished), "vanished_lived_ms_median": _median(lived), "vanished_lived_ms_p25": _pct(lived, .25),
        "vanished_lived_ms_p75": _pct(lived, .75), "vanished_value": round(sum(v.get("locked_pnl") or 0 for v in vanished), 2),
        "confirm_ms_median": _median(lat), "confirm_ms_max": max(lat) if lat else None,
        "skew_ms_median": _median(skew), "skew_ms_p90": _pct(skew, .9), "skew_ms_max": max(skew) if skew else None,
        "age_p_ms_median": _median([r["fired_ms"] - r["book_recv_p_ms"] for r in rows]),
        "age_k_ms_median": _median([r["fired_ms"] - r["book_recv_k_ms"] for r in rows]),
    }
    c = out["capture"]["counters"]
    det, fired = c.get("detected", 0), c.get("fired", 0)
    out["capture"]["fire_rate"] = round(fired / det, 3) if det else None

    # chart series
    fires = sorted(rows, key=lambda r: r["fired_ms"])
    cum = reb = 0.0
    locked_pts, rebate_pts = [], []
    for r in fires:
        cum += r["locked_pnl"]
        reb += r.get("rebate_expected") or 0
        locked_pts.append([r["fired_ms"], round(cum, 2)])
        rebate_pts.append([r["fired_ms"], round(cum + reb, 2)])
    settles = sorted((r for r in settled_rows), key=lambda r: r["settled_ms"])
    cum = 0.0
    settled_pts = []
    for r in settles:
        cum += r["settled_pnl"] or 0
        settled_pts.append([r["settled_ms"], round(cum, 2)])
    daily = out["by"]["day"]
    out["series"] = {"locked": locked_pts, "settled": settled_pts, "locked_plus_rebate": rebate_pts,
                     "daily": [[d["key"], d["pnl"], d["trades"]] for d in daily],
                     "t0": fires[0]["fired_ms"], "t1": max(now, fires[-1]["fired_ms"])}
    out["trades_small"] = [{k: r[k] for k in ("fired_ms", "pair_id", "direction", "regime", "league", "qty", "sum_c", "edge_c",
                                              "cost_total", "fees", "locked_pnl", "status", "settled_pnl", "hold_h", "skew_ms",
                                              "confirm_latency_ms")} for r in fires]
    return out
