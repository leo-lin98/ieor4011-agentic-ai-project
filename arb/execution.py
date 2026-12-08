"""Execution models for the paper trader (arb/REALISTIC_ARBITRAGE_SCENERIOS.md section 4, DECISIONS D13).

One detection stream (arb/paper.py) hands every fire to several execution models. Each model owns a Portfolio:
its own cash, trades, caps and consumed-liquidity memory, so the books differ in execution only, never in signal.

Per fire, per model:
  order     two independent FOK legs for the model's fire-time quantity. Each leg's limit is the worst (highest)
            level the fire-time walk touched; each arrives at fire time + the venue's latency (+ exchange hold)
  arrival   the live book is re-walked. Full quantity at or below the limit and still tradeable -> fill at the
            arrival-time average price; anything less -> miss (FOK). The fire-time book is never reused
  outcome   both fill -> trade kind `filled`. One fills -> it is hedged on its own venue the moment the miss is
            known (buy the opposite side of the same market from the live book): kind `hedged`; depth that cannot
            be hedged stays `naked`, carried at its worst case until settlement. Both miss -> counted only
  memory    liquidity is consumed once: quantity taken per (market, side, price) is subtracted from later walks
            until the live level changes or CONSUME_TTL_MS pass. The shared in-memory books are not mutated

Files per model (data/paper/ for `instant`, data/paper/<model>/ otherwise): trades.jsonl, orders.jsonl (every
completed order, filled or not), state.json. python -m arb latency writes data/arb/latency.json; when present the
sampled models draw each order's latency from it.
"""
import json
import logging
import os
import random
from collections import defaultdict

from collector.config import DATA
from collector.util import now_ms

from . import fees

log = logging.getLogger("arb.execution")

LATENCY_FILE = DATA / "arb" / "latency.json"
MODELS = {
    "instant": {"latency_k_ms": 0, "latency_p_ms": 0, "hold_k_ms": 0, "hold_p_ms": 0, "sampled": False},
    "measured": {"latency_k_ms": 30, "latency_p_ms": 40, "hold_k_ms": 0, "hold_p_ms": 0, "sampled": True},
    "hold3s": {"latency_k_ms": 30, "latency_p_ms": 40, "hold_k_ms": 0, "hold_p_ms": 3_000, "sampled": True},
}
CONSUME_TTL_MS = 60_000
MIN_QTY = 0.01
FILL_COUNTERS = ("orders", "filled", "missed_k", "missed_p", "missed_both", "hedged", "naked", "nothing_left", "cap_blocked")


def _append(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a") as f:
        f.write(json.dumps(obj, default=str) + "\n")


def _write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, default=str))
    os.replace(tmp, path)


def load_latency_samples(path=LATENCY_FILE):
    """{'KALSHI': [ms, ...], 'POLYUS': [ms, ...]} from python -m arb latency, or {} when never measured."""
    if not path.exists():
        return {}
    try:
        d = json.loads(path.read_text())
    except (OSError, ValueError):
        return {}
    return {p: [int(x) for x in d.get(p) or [] if x is not None] for p in ("KALSHI", "POLYUS") if d.get(p)}


class ExecutionModel:
    def __init__(self, name, latency_k_ms=0, latency_p_ms=0, hold_k_ms=0, hold_p_ms=0, sampled=False, samples=None, seed=None):
        self.name = name
        self.default = {"KALSHI": int(latency_k_ms), "POLYUS": int(latency_p_ms)}
        self.hold = {"KALSHI": int(hold_k_ms), "POLYUS": int(hold_p_ms)}
        self.sampled = sampled
        self.samples = samples or {}
        self.rng = random.Random(seed)

    @classmethod
    def named(cls, name, samples=None, **overrides):
        spec = {**MODELS[name], **{k: v for k, v in overrides.items() if v is not None}}
        return cls(name, samples=samples if spec["sampled"] else None, **spec)

    def latency(self, platform):
        s = self.samples.get(platform) if self.sampled else None
        return int(self.rng.choice(s)) if s else self.default[platform]

    def delay(self, platform):
        return self.latency(platform) + self.hold[platform]

    def describe(self):
        return {"name": self.name, "latency_ms": dict(self.default), "hold_ms": dict(self.hold), "sampled": self.sampled,
                "samples": {p: len(s) for p, s in self.samples.items()}}


def ladder_take(ladder, qty, limit_c=None):
    """Take `qty` from an ascending ask ladder, best level first, stopping above limit_c.
    Returns ([(price_c, taken, level_qty)], quantity actually taken)."""
    fills, need = [], qty
    for p, q in ladder:
        if need <= 1e-9:
            break
        if limit_c is not None and p > limit_c + 1e-9:
            break
        take = min(q, need)
        fills.append((p, take, q))
        need -= take
    return fills, round(qty - need, 4)


class BookView:
    """A book as one model sees it: the live ladder minus what this model already took at each level, until the
    live level changes (someone else traded or quoted there) or the memory expires."""
    __slots__ = ("book", "overlay", "now")

    def __init__(self, book, overlay, now):
        self.book, self.overlay, self.now = book, overlay, now

    def asks(self, side):
        ladder = self.book.asks(side)
        taken = self.overlay.get((self.book.market_uid, side))
        if not taken:
            return ladder
        live = {p for p, _ in ladder}
        for p in [p for p in taken if p not in live]:
            del taken[p]
        out = []
        for p, q in ladder:
            e = taken.get(p)
            if e is not None:
                if self.now - e["ts"] > CONSUME_TTL_MS or abs(q - e["seen"]) > 1e-9:
                    del taken[p]
                else:
                    q -= e["qty"]
            if q >= MIN_QTY:
                out.append((p, q))
        return out

    def best_ask(self, side):
        a = self.asks(side)
        return a[0] if a else (None, 0.0)

    def __getattr__(self, name):
        return getattr(self.book, name)


def leg_pays(leg, direction, result):
    """Does this leg pay $1 when Kalshi's result is `result` (yes|no)? Polymarket's YES is the Kalshi YES event for
    `same` pairs and the Kalshi NO event for `opposite` pairs."""
    if leg["platform"] == "KALSHI":
        return (leg["side"] == "yes") == (result == "yes")
    p_yes_pays = (result == "yes") if direction == "same" else (result == "no")
    return (leg["side"] == "yes") == p_yes_pays


class Portfolio:
    """One execution model's book: accounts, orders in flight, trades and files."""

    def __init__(self, model, books, paper_dir, start_cash, cap_scope="pair", clock=None):
        self.model, self.name = model, model.name
        self.books, self.paper, self.start_cash, self.cap_scope = books, paper_dir, start_cash, cap_scope
        self.clock = clock or now_ms
        self.cash = {"KALSHI": start_cash, "POLYUS": start_cash}
        self.realised = {"KALSHI": 0.0, "POLYUS": 0.0}
        self.rebate_expected = 0.0
        self.trades = []
        self.counters = defaultdict(int)
        self.spent = defaultdict(lambda: {"KALSHI": 0.0, "POLYUS": 0.0})    # cap key -> $ cost per venue, all time
        self.overlay = {}                                                     # (market_uid, side) -> {price_c: {qty, seen, ts}}
        self.orders = []                                                      # in flight
        self._load()

    # ------------------------------------------------------------ persistence

    def cap_key(self, kalshi_uid):
        """Per game (the Kalshi event ticker: both winner markets of a game are one position) or per market."""
        if self.cap_scope == "game" and "-" in kalshi_uid:
            return kalshi_uid.rsplit("-", 1)[0]
        return kalshi_uid

    def _load(self):
        st = self.paper / "state.json"
        if st.exists():
            s = json.loads(st.read_text())
            self.cash = s.get("cash", self.cash)
            self.realised = s.get("realised", self.realised)
            self.rebate_expected = s.get("rebate_expected", 0.0)
            self.counters.update(s.get("fills") or {})
        tr = self.paper / "trades.jsonl"
        if tr.exists():
            self.trades = [json.loads(l) for l in tr.read_text().splitlines() if l.strip()]
        for t in self.trades:                     # the cumulative cap survives restarts (it did not before D13)
            k = t.get("cap_key") or self.cap_key(t.get("kalshi_uid") or t["legs"][0]["market_uid"])
            self.spent[k]["KALSHI"] += t.get("cost_k", 0.0)
            self.spent[k]["POLYUS"] += t.get("cost_p", 0.0)
        log.info("paper book %s: cash %s, %d trades on file (%d open)", self.name, self.cash, len(self.trades),
                 sum(1 for t in self.trades if t["status"] == "open"))

    def summary(self):
        open_t = [t for t in self.trades if t["status"] == "open"]
        tied_up = {p: sum(t[f"cost_{'k' if p == 'KALSHI' else 'p'}"] + t[f"fee_{'k' if p == 'KALSHI' else 'p'}"] for t in open_t)
                   for p in ("KALSHI", "POLYUS")}
        kinds = defaultdict(int)
        for t in self.trades:
            kinds[t.get("kind", "filled")] += 1
        return {
            "ts_ms": self.clock(), "model": self.model.describe(), "start_cash": self.start_cash, "cash": self.cash,
            "tied_up": tied_up, "realised": self.realised,
            "equity": {p: self.cash[p] + tied_up[p] for p in self.cash},
            "trades": len(self.trades), "open": len(open_t), "settled": len(self.trades) - len(open_t), "kinds": dict(kinds),
            "locked_pnl_total": round(sum(t["locked_pnl"] for t in self.trades), 4),
            "locked_pnl_open": round(sum(t["locked_pnl"] for t in open_t), 4),
            "settled_pnl": round(sum(t.get("settled_pnl") or 0 for t in self.trades), 4),
            "fees_paid": round(sum(t["fee_k"] + t["fee_p"] for t in self.trades), 4),
            "rebate_expected": round(self.rebate_expected, 4),
            "fills": dict(self.counters), "in_flight": len(self.orders),
        }

    def brief(self):
        s = self.summary()
        return {k: s[k] for k in ("model", "trades", "open", "kinds", "locked_pnl_total", "settled_pnl", "equity", "fills", "in_flight")}

    def write_state(self, extra=None):
        _write_json(self.paper / "state.json", {**self.summary(), **(extra or {})})

    # ------------------------------------------------------------ books as this model sees them

    def view(self, book):
        return BookView(book, self.overlay, self.clock())

    def room(self, kalshi_uid, pair_cap):
        s = self.spent[self.cap_key(kalshi_uid)]
        return min(pair_cap - s["KALSHI"], pair_cap - s["POLYUS"], self.cash["KALSHI"], self.cash["POLYUS"])

    def _consume(self, uid, side, fills, now):
        taken = self.overlay.setdefault((uid, side), {})
        for p, take, seen in fills:
            e = taken.get(p)
            if e is None:
                taken[p] = {"qty": take, "seen": seen, "ts": now}
            else:
                e["qty"] += take
                e["ts"] = now

    # ------------------------------------------------------------ orders

    def place(self, fire, pair, combo, opp, now):
        """Two FOK legs for `opp` (this model's fire-time walk). Legs with zero delay resolve right away."""
        self.counters["orders"] += 1
        legs = {}
        for platform, leg, vwap, top in (("KALSHI", combo.kalshi, opp.vwap_k_c, opp.top_k_c), ("POLYUS", combo.polyus, opp.vwap_p_c, opp.top_p_c)):
            book = self.books.by_uid[leg.market_uid]
            fills, _ = ladder_take(self.view(book).asks(leg.side), opp.qty)
            legs[platform] = {"platform": platform, "market_uid": leg.market_uid, "side": leg.side, "label": leg.label,
                              "qty": opp.qty, "fire_price_c": vwap, "top_price_c": top,
                              "limit_c": fills[-1][0] if fills else vwap, "arrive_ms": now + self.model.delay(platform),
                              "status": "pending", "reason": None}
        order = {"trade_id": f"{now}-{self.counters['orders']}", "fire": fire, "pair": pair, "combo": combo, "opp": opp, "legs": legs}
        self.orders.append(order)
        self.process(now)
        return order

    def process(self, now):
        """Resolve every leg whose arrival time has come; complete orders whose two legs are resolved."""
        if not self.orders:
            return
        done = []
        for o in self.orders:
            for leg in o["legs"].values():
                if leg["status"] == "pending" and leg["arrive_ms"] <= now:
                    self._arrive(o, leg, now)
            if all(l["status"] != "pending" for l in o["legs"].values()):
                self._complete(o, now)
                done.append(o)
        for o in done:
            self.orders.remove(o)

    def _params(self, pair, platform):
        return pair.fee_k if platform == "KALSHI" else pair.fee_p

    def _arrive(self, order, leg, now):
        book = self.books.by_uid.get(leg["market_uid"])
        leg["filled_ms"] = now
        if book is None or not book.tradeable:
            leg.update(status="missed", reason="not_tradeable")
            return
        fills, got = ladder_take(self.view(book).asks(leg["side"]), leg["qty"], leg["limit_c"])
        if got < leg["qty"] - 1e-6:
            leg.update(status="missed", reason="fok", available=got)
            return
        self._fill(order["pair"], leg, fills, now)

    def _fill(self, pair, leg, fills, now):
        qty = leg["qty"]
        cost = sum(p * take for p, take, _ in fills) / 100
        avg = round(100 * cost / qty, 4)
        cost = round(qty * avg / 100, 4)
        fee = fees.fee(leg["platform"], avg, qty, params=self._params(pair, leg["platform"]))
        leg.update(status="filled", avg_price_c=avg, cost=cost, fee=fee, levels=len(fills), filled_ms=now)
        self.cash[leg["platform"]] -= cost + fee
        self.spent[self.cap_key(pair.kalshi_uid)][leg["platform"]] += cost
        self._consume(leg["market_uid"], leg["side"], fills, now)

    def _complete(self, order, now):
        lk, lp = order["legs"]["KALSHI"], order["legs"]["POLYUS"]
        fire, pair, opp = order["fire"], order["pair"], order["opp"]
        booked = []
        if lk["status"] == "missed":
            self.counters["missed_k"] += 1          # every Kalshi leg that missed, whatever the other leg did
        if lp["status"] == "missed":
            self.counters["missed_p"] += 1
        if lk["status"] == "filled" and lp["status"] == "filled":
            self.counters["filled"] += 1
            booked.append(self._book(order, "filled", [lk, lp], now))
        elif lk["status"] == "missed" and lp["status"] == "missed":
            self.counters["missed_both"] += 1
        else:
            booked += self._hedge(order, lk if lk["status"] == "filled" else lp, now)
        _append(self.paper / "orders.jsonl", {
            "ts_ms": now, "trade_id": order["trade_id"], "model": self.name, "pair_id": pair.pair_id, "combo": order["combo"].key,
            "fired_ms": fire["fired_ms"], "qty": opp.qty, "fire_sum_c": round(opp.vwap_k_c + opp.vwap_p_c, 4), "fire_locked_pnl": opp.locked_pnl,
            "phase": fire.get("phase"), "outcome": "+".join(t["kind"] for t in booked) or "missed_both",
            "locked_pnl": round(sum(t["locked_pnl"] for t in booked), 4),
            "legs": {p: {k: l.get(k) for k in ("status", "reason", "arrive_ms", "filled_ms", "limit_c", "fire_price_c", "avg_price_c", "available")}
                     for p, l in order["legs"].items()},
        })
        for t in booked:
            log.info("PAPER %s %s %s qty=%.2f locked=$%.2f (fire %.2f) arrive K+%d P+%d ms", self.name.upper(), t["kind"].upper(),
                     pair.pair_id, t["qty"], t["locked_pnl"], opp.locked_pnl, lk["arrive_ms"] - fire["fired_ms"], lp["arrive_ms"] - fire["fired_ms"])

    def _hedge(self, order, filled, now):
        """One leg filled, the other missed: buy the opposite side of the filled leg's market on its venue, at the
        live book, for as much of the quantity as the book has. The rest stays naked at its worst case."""
        pair = order["pair"]
        platform, qty = filled["platform"], filled["qty"]
        opp_side = "no" if filled["side"] == "yes" else "yes"
        book = self.books.by_uid.get(filled["market_uid"])
        out = []
        fills, got = ([], 0.0) if book is None or not book.tradeable else ladder_take(self.view(book).asks(opp_side), qty)
        if got >= MIN_QTY:
            hedge = {"platform": platform, "market_uid": filled["market_uid"], "side": opp_side, "label": None, "qty": got,
                     "fire_price_c": None, "top_price_c": fills[0][0], "limit_c": None, "arrive_ms": now, "status": "pending", "reason": "hedge"}
            self._fill(pair, hedge, fills, now)
            hedge["fill"] = "hedge"
            out.append(self._book(order, "hedged", [self._part(filled, got), hedge], now))
            self.counters["hedged"] += 1
        rest = round(qty - got, 4)
        if rest >= MIN_QTY:
            out.append(self._book(order, "naked", [self._part(filled, rest)], now))
            self.counters["naked"] += 1
        return out

    @staticmethod
    def _part(leg, qty):
        """The share of a filled leg that one trade record carries (hedged part vs naked remainder)."""
        f = qty / leg["qty"]
        return {**leg, "qty": qty, "cost": round(leg["cost"] * f, 4), "fee": round(leg["fee"] * f, 4)}

    def _book(self, order, kind, legs, now):
        fire, pair, opp = order["fire"], order["pair"], order["opp"]
        legs = [{k: l.get(k) for k in ("platform", "market_uid", "side", "label", "qty", "avg_price_c", "top_price_c", "levels", "cost", "fee",
                                       "limit_c", "fire_price_c", "arrive_ms", "filled_ms")} | {"fill": l.get("fill") or "filled"} for l in legs]
        qty = legs[0]["qty"]
        cost_k = round(sum(l["cost"] for l in legs if l["platform"] == "KALSHI"), 4)
        cost_p = round(sum(l["cost"] for l in legs if l["platform"] == "POLYUS"), 4)
        fee_k = round(sum(l["fee"] for l in legs if l["platform"] == "KALSHI"), 4)
        fee_p = round(sum(l["fee"] for l in legs if l["platform"] == "POLYUS"), 4)
        cost_total = round(cost_k + cost_p + fee_k + fee_p, 4)
        if kind == "naked":
            sum_c, locked = legs[0]["avg_price_c"], round(-cost_total, 4)          # worst case: the side loses
        else:
            sum_c = round(legs[0]["avg_price_c"] + legs[1]["avg_price_c"], 4)      # two sides that pay exactly $1 together
            locked = round(qty * (100 - sum_c) / 100 - fee_k - fee_p, 4)
        rebate = fees.polyus_rebate(fee_p)
        t = {
            **fire, "trade_id": order["trade_id"] + ("" if kind == "filled" else f"-{kind}"), "model": self.name, "kind": kind, "status": "open",
            "cap_key": self.cap_key(pair.kalshi_uid), "legs": legs, "qty": qty,
            "cost_k": cost_k, "cost_p": cost_p, "fee_k": fee_k, "fee_p": fee_p, "cost_total": cost_total,
            "sum_c": sum_c, "edge_c": round(100 * locked / qty, 4), "locked_pnl": locked, "rebate_expected": rebate,
            "fire_qty": opp.qty, "fire_sum_c": round(opp.vwap_k_c + opp.vwap_p_c, 4), "fire_locked_pnl": opp.locked_pnl,
            "arrive_k_ms": order["legs"]["KALSHI"]["arrive_ms"], "arrive_p_ms": order["legs"]["POLYUS"]["arrive_ms"], "completed_ms": now,
            "settled_ms": None, "result": None, "payout": None, "settled_pnl": None,
        }
        self.rebate_expected += rebate
        self.trades.append(t)
        _append(self.paper / "trades.jsonl", t)
        return t

    # ------------------------------------------------------------ settlement

    def settle(self, kalshi_uid, result, settled_ms):
        """result: yes | no | tie. Every open trade (any kind) whose Kalshi market is `kalshi_uid`."""
        n = 0
        for t in self.trades:
            if t["status"] != "open" or (t.get("kalshi_uid") or t["legs"][0]["market_uid"]) != kalshi_uid:
                continue
            payout = 0.0
            for leg in t["legs"]:
                pay = leg["qty"] * (0.5 if result == "tie" else (1.0 if leg_pays(leg, t["direction"], result) else 0.0))
                self.cash[leg["platform"]] += pay
                self.realised[leg["platform"]] += pay - leg["cost"] - leg["fee"]
                payout += pay
            if t.get("kind", "filled") in ("filled", "hedged") and result != "tie":
                assert abs(payout - t["qty"]) < 1e-6, "exactly one side must pay"
            t.update(status="settled", settled_ms=settled_ms, result=result, payout=round(payout, 4), settled_pnl=round(payout - t["cost_total"], 4))
            n += 1
        if n:
            self._rewrite_trades()
        return n

    def open_kalshi_uids(self):
        return {t.get("kalshi_uid") or t["legs"][0]["market_uid"] for t in self.trades if t["status"] == "open"}

    def _rewrite_trades(self):
        path = self.paper / "trades.jsonl"
        tmp = path.with_suffix(".tmp")
        tmp.write_text("".join(json.dumps(t, default=str) + "\n" for t in self.trades))
        os.replace(tmp, path)
