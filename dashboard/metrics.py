"""Paper-trading metrics, computed on request from one execution model's folder (arb/lane.py model_dir: data/paper for
`instant`, data/paper/<model> for the others; data/paper_nonsports/... for the nonsports lane).

Definitions (shown on the Metrics tab as well):
  cost_total       both legs' cost + both fees, per trade (what leaves the two accounts at fill)
  gross_gap        qty x (100 - sum of the two asks) / 100: the edge before fees (filled trades; 0 for hedged / naked)
  fee_drag         fees / gross_gap
  turnover         sum of cost_total over all trades (capital turned over)
  peak_tied_up     max over time of capital in open positions at once (what must actually be funded)
  roi_turnover     P&L / turnover          roi_peak  P&L / peak_tied_up        roi_equity  P&L / starting equity
  return_per_$_hour  P&L / sum(cost_total x hours held)   (settled trades; open ones use time so far)
  regime           lock_in: sum of asks >= 98c (decided game); mid: everything else; hedged / naked: one leg missed
  phase            pre_game / in_play from the candidate set's game start; unknown when the flag had none
  headline         trades whose confirm latency was over DEGRADED_CONFIRM_MS (engine starved) are shown separately
  fill rate        per venue, from orders.jsonl: legs that filled at arrival / orders placed
  survival         survival.jsonl: how long the level each fire would hit kept quoting (censored at 10 s)
"""
import json
from collections import defaultdict
from datetime import datetime, timezone

from arb.lane import MODELS, model_dir, paper_dir
from collector.util import now_ms

LOCK_IN_SUM_C = 98.0
DEGRADED_CONFIRM_MS = 100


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


def _bet(note):
    """Second word of a sports flag note: the bet type (nfl_full_game_winner, nba_full_game_player_points, ...).
    Nonsports notes have no bet type."""
    words = (note or "").split(" ")
    if not words or words[0] == "nonsports" or len(words) < 2 or "=" in words[1]:
        return "?"
    return words[1]


def _rows(trades, now):
    rows = []
    for t in trades:
        kind = t.get("kind") or "filled"
        gross = t["qty"] * (100 - t["sum_c"]) / 100 if kind == "filled" else 0.0
        end = t.get("settled_ms") or now
        hold_h = max(0.0, (end - t["fired_ms"]) / 3_600_000)
        rows.append({**t, "kind": kind, "phase": t.get("phase") or "unknown", "gross_gap": gross, "fees": t["fee_k"] + t["fee_p"], "hold_h": hold_h,
                     "regime": kind if kind != "filled" else ("lock_in" if t["sum_c"] >= LOCK_IN_SUM_C else "mid"),
                     "league": _league(t.get("note")), "bet": _bet(t.get("note")), "game": _game(t["pair_id"]), "day": _day(t["fired_ms"])})
    return rows


def _headline(rows):
    """Rows counted in the headline: degraded-confirm trades left out, unless every trade is degraded."""
    return [r for r in rows if (r.get("confirm_latency_ms") or 0) <= DEGRADED_CONFIRM_MS] or rows


def _fills(orders, rows):
    """Fill statistics from orders.jsonl (every order, filled or not) plus the cost of the misses from the trades."""
    n = len(orders)
    k_ok = sum(1 for o in orders if (o.get("legs") or {}).get("KALSHI", {}).get("status") == "filled")
    p_ok = sum(1 for o in orders if (o.get("legs") or {}).get("POLYUS", {}).get("status") == "filled")
    reasons = defaultdict(int)
    for o in orders:
        for p, l in (o.get("legs") or {}).items():
            if l.get("status") == "missed":
                reasons[f"{p}:{l.get('reason')}"] += 1
    outcomes = defaultdict(int)
    for o in orders:
        outcomes[o.get("outcome") or "?"] += 1
    hedged = [r for r in rows if r["kind"] == "hedged"]
    naked = [r for r in rows if r["kind"] == "naked"]
    return {
        "orders": n, "filled_both": outcomes.get("filled", 0), "missed_both": outcomes.get("missed_both", 0),
        "missed_k": n - k_ok, "missed_p": n - p_ok,
        "fill_rate_k": round(k_ok / n, 3) if n else None, "fill_rate_p": round(p_ok / n, 3) if n else None,
        "fill_rate_both": round(outcomes.get("filled", 0) / n, 3) if n else None,
        "hedged": len(hedged), "naked": len(naked), "hedge_loss": round(sum(r["locked_pnl"] for r in hedged), 2),
        "naked_worst_case_open": round(-sum(r["locked_pnl"] for r in naked if r["status"] == "open"), 2),
        "naked_settled_pnl": round(sum(r["settled_pnl"] or 0 for r in naked if r["status"] == "settled"), 2),
        "miss_reasons": dict(reasons), "outcomes": dict(outcomes),
        "fire_value_missed": round(sum((o.get("fire_locked_pnl") or 0) for o in orders if o.get("outcome") == "missed_both"), 2),
    }


def _survival(rows):
    out = {"n": len(rows)}
    for p in ("KALSHI", "POLYUS"):
        xs = [r for r in rows if r.get("platform") == p]
        if not xs:
            continue
        lived = [r["lived_ms"] for r in xs if not r.get("censored")]
        out[p] = {"n": len(xs), "survived_10s": round(sum(1 for r in xs if r.get("censored")) / len(xs), 3),
                  "gone_within_50ms": round(sum(1 for r in xs if not r.get("censored") and r["lived_ms"] <= 50) / len(xs), 3),
                  "gone_within_3s": round(sum(1 for r in xs if not r.get("censored") and r["lived_ms"] <= 3000) / len(xs), 3),
                  "lived_ms_median_when_gone": _median(lived), "lived_ms_p25": _pct(lived, .25), "lived_ms_p75": _pct(lived, .75)}
    return out


def compute(start_cash_total=200_000.0, lane="sports", model="instant"):
    now = now_ms()
    PAPER, LANE = model_dir(lane, model), paper_dir(lane)
    trades = _read_jsonl(PAPER / "trades.jsonl")
    orders = _read_jsonl(PAPER / "orders.jsonl")
    vanished = _read_jsonl(LANE / "vanished.jsonl")
    survival = _read_jsonl(LANE / "survival.jsonl")
    state = json.loads((PAPER / "state.json").read_text()) if (PAPER / "state.json").exists() else {}
    out = {"ts_ms": now, "lane": lane, "model": model, "models": list(MODELS), "n_trades": len(trades), "definitions": __doc__.strip(), "caveat":
           ("All fills are paper fills against displayed depth after a 20 ms persistence check. `instant` fills at the fire-time book "
            "(an upper bound); `measured` and `hold3s` fill against the live book when the order would have arrived, miss (FOK) otherwise, "
            "and hedge a stranded leg. Order acknowledgement latency has not been measured with real orders yet."),
           "model_info": state.get("model")}
    if not trades:
        out.update(series={}, totals={}, by={}, degraded={"trades": 0}, fills=_fills(orders, []), survival=_survival(survival),
                   capture={"counters": state.get("counters", {})})
        return out

    all_rows = _rows(trades, now)
    slow = [r for r in all_rows if (r.get("confirm_latency_ms") or 0) > DEGRADED_CONFIRM_MS]
    rows = _headline(all_rows)
    out["degraded"] = {"trades": len(slow), "locked_pnl": round(sum(r["locked_pnl"] for r in slow), 2),
                       "settled_pnl": round(sum(r["settled_pnl"] or 0 for r in slow if r["status"] == "settled"), 2),
                       "threshold_ms": DEGRADED_CONFIRM_MS, "excluded": bool(slow) and rows is not all_rows}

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
    filled_settled = [r for r in settled_rows if r["kind"] != "naked"]

    pnl = locked   # locked == settled for filled/hedged trades by construction; naked carries its worst case until settled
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
        "reconciliation_gap": round(sum((r["settled_pnl"] or 0) - r["locked_pnl"] for r in filled_settled), 4),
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

    out["by"] = {"regime": group("regime"), "league": group("league"), "bet": group("bet"), "direction": group("direction"), "phase": group("phase"),
                 "kind": group("kind"), "day": sorted(group("day"), key=lambda d: d["key"]), "game": group("game")[:25]}
    out["fills"] = _fills(orders, all_rows)
    out["survival"] = _survival(survival)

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
        "age_p_ms_median": _median([r["fired_ms"] - r["book_recv_p_ms"] for r in rows if r.get("book_recv_p_ms")]),
        "age_k_ms_median": _median([r["fired_ms"] - r["book_recv_k_ms"] for r in rows if r.get("book_recv_k_ms")]),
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
    out["trades_small"] = [{k: r.get(k) for k in ("fired_ms", "pair_id", "direction", "regime", "league", "qty", "sum_c", "edge_c",
                                                  "cost_total", "fees", "locked_pnl", "status", "settled_pnl", "hold_h", "skew_ms",
                                                  "confirm_latency_ms", "kind", "phase", "model")} for r in fires]
    return out


def compare(lane="sports", start_cash_total=200_000.0):
    """The three books side by side: what execution realism costs. One entry per model, in MODELS order."""
    now = now_ms()
    out = []
    for m in MODELS:
        d = model_dir(lane, m)
        trades = _read_jsonl(d / "trades.jsonl")
        rows = _headline(_rows(trades, now))
        orders = _read_jsonl(d / "orders.jsonl")
        state = json.loads((d / "state.json").read_text()) if (d / "state.json").exists() else {}
        by_phase = defaultdict(lambda: {"trades": 0, "pnl": 0.0})
        for r in rows:
            by_phase[r["phase"]]["trades"] += 1
            by_phase[r["phase"]]["pnl"] += r["locked_pnl"]
        eq = state.get("equity") or {}
        out.append({
            "model": m, "exists": bool(trades or state), "info": state.get("model"),
            "trades": len(rows), "open": sum(1 for r in rows if r["status"] == "open"),
            "locked_pnl": round(sum(r["locked_pnl"] for r in rows), 2),
            "settled_pnl": round(sum(r["settled_pnl"] or 0 for r in rows if r["status"] == "settled"), 2),
            "equity": round(sum(eq.values()), 2) if eq else None, "vs_start": round(sum(eq.values()) - start_cash_total, 2) if eq else None,
            "by_phase": {k: {"trades": v["trades"], "pnl": round(v["pnl"], 2)} for k, v in by_phase.items()},
            "fills": _fills(orders, rows), "in_flight": state.get("in_flight", 0),
        })
    return out
