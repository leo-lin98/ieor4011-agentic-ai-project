"""Paper-trading engine (DECISIONS D11.8, D13): detects, confirms and "executes" riskless combos on live books.

Rules (agreed 2026-11-25, execution models added 2026-12-05):
  fire      net edge after both taker fees > 0, and the two legs' books were received within MAX_SKEW_MS
  confirm   an opportunity must still be there CONFIRM_MS after first detection (quote persisted) before it fires;
            the fire uses the books as they are at that moment
  size      joint depth walk (edge.walk), capped at CAP_PER_SIDE dollars of cost per leg per trade and
            PAIR_CAP_PER_SIDE cumulative per leg per game (sports lane: the Kalshi event ticker) or per pair
            (nonsports lane); never below $0 cash in either account. A flag whose note carries cap=<dollars>
            (nonsports.flag writes it for eligible_capped pairs, e.g. match review's approved_with_exceptional) is
            held to that amount per leg per trade and cumulative; one carrying risk=<p> (0-1) fires only when the
            edge per contract is above p dollars; one carrying max_edge=<cents> does not fire above that edge per
            contract (counted edge_suspicious, logged once per combo per minute to suspicious.jsonl)
  execute   every fire goes to every execution model (arb/execution.py): `instant` fills at the fire-time book
            (the D11.9 book), `measured` delays each leg by the venue's order latency and fills against the live
            book at arrival (FOK), `hold3s` adds Polymarket's 3 s in-play hold. One leg filled alone is hedged on
            its venue; what cannot be hedged is carried naked at its worst case. Each model has its own cash,
            caps, trades and consumed-liquidity memory; the shared books are never mutated by paper fills
  after     the same combo cannot fire again until both books have changed and COOLDOWN_MS has passed
  accounts  START_CASH per platform per model; cash -= cost + fee per leg at fill; += $1 x qty on the paying leg
  settle    from Kalshi's market result (status finalized/settled, result yes/no). The two legs are the same
            proposition by construction, so Kalshi's result settles both. A tie pays $0.50 per leg.

Files (data/paper/ for the sports lane, data/paper_nonsports/ for the nonsports lane, see arb/lane.py; the
`instant` model writes there, every other model in a subfolder of its name): trades.jsonl, orders.jsonl, state.json
per model; edges.jsonl (every detected positive edge, one line per combo per second), vanished.jsonl, survival.jsonl
(how long the level each fire would hit kept quoting; censored at SURVIVAL_CENSOR_MS) for the lane; plus
data/arb/live.json for the dashboard.
"""
import json
import logging
import os
import re
from collections import defaultdict

from collector.config import DATA
from collector.util import now_ms

from . import edge
from .execution import FILL_COUNTERS, ExecutionModel, Portfolio, load_latency_samples
from .legs import combos

log = logging.getLogger("arb.paper")

START_CASH = 100_000.0
CAP_PER_SIDE = 1_000.0
PAIR_CAP_PER_SIDE = 10_000.0
MAX_SKEW_MS = 150         # was 500; the Polymarket leg was 50-230 ms older than Kalshi's at every fire on night one
CONFIRM_MS = 20           # one order round trip from the Ohio box (Stefan, 2026-11-26); was 300 (every in-game edge vanished first)
COOLDOWN_MS = 3_000
SURVIVAL_CENSOR_MS = 10_000

PAPER = DATA / "paper"
LIVE = DATA / "arb" / "live.json"


def _append(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a") as f:
        f.write(json.dumps(obj, default=str) + "\n")


def _write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, default=str))
    os.replace(tmp, path)


CAP_NOTE = re.compile(r"(?:^|\s)cap=(\d+(?:\.\d+)?)(?=\s|$)")
RISK_NOTE = re.compile(r"(?:^|\s)risk=(\d+(?:\.\d+)?)(?=\s|$)")
MAX_EDGE_NOTE = re.compile(r"(?:^|\s)max_edge=(\d+(?:\.\d+)?)(?=\s|$)")


def note_cap(note):
    """The per-pair dollar cap a flag note carries (cap=<dollars>), or None."""
    m = CAP_NOTE.search(note or "")
    return float(m.group(1)) if m else None


def note_max_edge(note):
    """The largest edge per contract (cents) a flag note trusts (max_edge=<cents>), or None."""
    m = MAX_EDGE_NOTE.search(note or "")
    return float(m.group(1)) if m else None


def note_risk(note):
    """The chance (0-1) that the legs pay differently, from risk=<p> in the flag note, or None."""
    m = RISK_NOTE.search(note or "")
    return float(m.group(1)) if m else None


class Pair:
    __slots__ = ("pair_id", "direction", "kalshi_uid", "polyus_uid", "combos", "note", "fee_k", "fee_p", "size_cap", "risk", "max_edge", "event_time_ms")

    def __init__(self, flag, fee_k=None, fee_p=None, labels=None):
        self.pair_id = flag["pair_id"]
        self.direction = "same" if flag["relationship"] == "identical" else "opposite"
        self.kalshi_uid, self.polyus_uid = flag["kalshi_market_uid"], flag["polyus_market_uid"]
        self.note = flag.get("note") or ""
        self.size_cap = note_cap(self.note)       # None: only the engine's caps apply
        self.risk = note_risk(self.note)          # None: no edge condition
        self.max_edge = note_max_edge(self.note)  # None: no ceiling
        labels = labels or {}
        self.event_time_ms = labels.get("event_time_ms")   # game start (candidate set); None when unknown
        self.combos = combos(self.pair_id, self.direction, self.kalshi_uid, self.polyus_uid,
                             kalshi_yes_label=labels.get("kalshi_yes") or "", polyus_yes_label=labels.get("polyus_yes") or "",
                             polyus_no_label=labels.get("polyus_no") or "")
        self.fee_k = fee_k or {"fee_type": "quadratic_with_maker_fees", "fee_multiplier": 1.0}
        self.fee_p = fee_p or {}


class Engine:
    def __init__(self, books, start_cash=START_CASH, cap_per_side=CAP_PER_SIDE, pair_cap=PAIR_CAP_PER_SIDE,
                 max_skew_ms=MAX_SKEW_MS, confirm_ms=CONFIRM_MS, cooldown_ms=COOLDOWN_MS, paper_dir=None, live_path=None,
                 models=("instant",), cap_scope="pair", latency_samples=None, model_overrides=None, clock=None):
        self.books = books
        self.paper, self.live = paper_dir or PAPER, live_path or LIVE   # per lane (arb.lane); defaults = sports
        self.cap, self.pair_cap, self.max_skew, self.confirm_ms, self.cooldown_ms = cap_per_side, pair_cap, max_skew_ms, confirm_ms, cooldown_ms
        self.clock = clock or now_ms
        self.pairs = {}                       # pair_id -> Pair
        self.by_uid = defaultdict(list)       # market_uid -> [Pair]
        self.pending = {}                     # combo_key -> dict(opp, detected_ms, pair, combo)
        self.last_fire = {}                   # combo_key -> dict(ms, vk, vp)
        self.last_edge_log = {}               # combo_key -> second bucket
        self.last_suspicious_log = {}         # combo_key -> minute bucket
        self.start_cash = start_cash
        self.counters = defaultdict(int)      # detection counters (fired = fire signals, shared by every model)
        self.stream_stats = {}
        self.watchers = []                    # quote-survival watchers, one per leg per fire
        samples = load_latency_samples() if latency_samples is None else latency_samples
        overrides = model_overrides or {}
        self.portfolios = {}
        for i, name in enumerate(models):
            model = name if isinstance(name, ExecutionModel) else ExecutionModel.named(name, samples=samples, seed=i, **overrides.get(name, {}))
            d = self.paper if i == 0 else self.paper / model.name
            self.portfolios[model.name] = Portfolio(model, books, d, start_cash, cap_scope=cap_scope, clock=self.clock)
        self.ref = next(iter(self.portfolios.values()))   # the reference book: sizes the fire, owns the lane's files
        self._load()

    # ------------------------------------------------------------ the reference book, for callers that know one book

    @property
    def cash(self):
        return self.ref.cash

    @property
    def realised(self):
        return self.ref.realised

    @property
    def trades(self):
        return self.ref.trades

    @property
    def rebate_expected(self):
        return self.ref.rebate_expected

    # ------------------------------------------------------------ persistence

    def _load(self):
        st = self.paper / "state.json"
        if st.exists():
            s = json.loads(st.read_text())
            skip = set(FILL_COUNTERS) | {"kalshi_status_polls"}
            self.counters.update({k: v for k, v in (s.get("counters") or {}).items() if k not in skip})  # cumulative across restarts
        if "fired" not in self.counters and self.ref.trades:
            self.counters["fired"] = len(self.ref.trades)

    def summary(self):
        s = self.ref.summary()
        s["counters"] = {**self.counters, **s["fills"]}
        s["models"] = {name: p.brief() for name, p in self.portfolios.items()}
        return s

    def write_state(self, live_rows=None):
        counters = dict(self.counters)
        for p in self.portfolios.values():
            p.write_state({"counters": {**counters, **p.counters}})
        _write_json(self.live, {"ts_ms": self.clock(), "stream": self.stream_stats, "pairs": len(self.pairs),
                                "books": {p: sum(1 for b in self.books.by_uid.values() if b.platform == p and (b.yes_bids or b.no_bids))
                                          for p in ("KALSHI", "POLYUS")},
                                "pending": len(self.pending), "models": {n: p.brief() for n, p in self.portfolios.items()},
                                "rows": live_rows or []})

    # ------------------------------------------------------------ pairs

    def set_pairs(self, flags, fee_params=None, labels=None):
        """(Re)load active flags. labels: pair_id -> {kalshi_yes, polyus_yes, polyus_no, event_time_ms} for display and phase.
        Returns (new kalshi uids, new polyus uids)."""
        fee_params, labels = fee_params or {}, labels or {}
        seen = set()
        new_k, new_p = set(), set()
        for f in flags:
            pid = f["pair_id"]
            seen.add(pid)
            if pid in self.pairs:
                old = self.pairs[pid]                       # a re-review can add, change or drop the cap
                old.note = f.get("note") or ""
                old.size_cap = note_cap(old.note)
                old.risk = note_risk(old.note)
                old.max_edge = note_max_edge(old.note)
                if old.event_time_ms is None:
                    old.event_time_ms = (labels.get(pid) or {}).get("event_time_ms")
                continue
            p = Pair(f, fee_params.get(f["kalshi_market_uid"]), fee_params.get(f["polyus_market_uid"]), labels.get(pid))
            self.pairs[pid] = p
            self.by_uid[p.kalshi_uid].append(p)
            self.by_uid[p.polyus_uid].append(p)
            new_k.add(p.kalshi_uid)
            new_p.add(p.polyus_uid)
        for pid in [x for x in self.pairs if x not in seen]:
            p = self.pairs.pop(pid)
            self.by_uid[p.kalshi_uid].remove(p)
            self.by_uid[p.polyus_uid].remove(p)
            for c in p.combos:
                self.pending.pop(c.key, None)
        return new_k, new_p

    # ------------------------------------------------------------ detection

    def on_book(self, uid):
        """Called for every book update. Detects / refreshes / drops pending opportunities on affected combos.
        Walks the books as the reference model sees them (its earlier paper fills subtracted)."""
        now = self.clock()
        for pair in self.by_uid.get(uid, ()):
            bk, bp = self.books.by_uid.get(pair.kalshi_uid), self.books.by_uid.get(pair.polyus_uid)
            if bk is None or bp is None or not (bk.yes_bids or bk.no_bids) or not (bp.yes_bids or bp.no_bids):
                continue
            if not (bk.tradeable and bp.tradeable):   # halted / suspended / closed / auction / stale after a seq gap
                for c in pair.combos:
                    if c.key in self.pending:
                        self._vanish(c.key, now, "not_tradeable")
                self.counters["not_tradeable"] += 1
                continue
            vk, vp = self.ref.view(bk), self.ref.view(bp)
            for c in pair.combos:
                opp = edge.walk(c, vk, vp, pair.fee_k, pair.fee_p, cap_per_side=self.cap)
                if opp is None or opp.locked_pnl <= 0:
                    if c.key in self.pending:
                        self._vanish(c.key, now, "before_confirm")
                    continue
                self._log_edge(opp, now)
                if opp.skew_ms > self.max_skew:
                    self.counters["skew_rejected"] += 1
                    continue
                if c.key not in self.pending:
                    self.pending[c.key] = {"opp": opp, "detected_ms": now, "pair": pair, "combo": c}
                    self.counters["detected"] += 1
                else:
                    self.pending[c.key]["opp"] = opp
        if any(now - p["detected_ms"] >= self.confirm_ms for p in self.pending.values()):
            self.tick()   # confirm on the update itself; don't wait for the timer

    def _vanish(self, key, now, stage):
        """A detected edge disappeared before it fired. Logs how long it lived, so the confirm window is tuned from data."""
        pend = self.pending.pop(key)
        lived = now - pend["detected_ms"]
        self.counters[f"vanished_{stage}"] += 1
        o = pend["opp"]
        _append(self.paper / "vanished.jsonl", {"ts_ms": now, "combo_key": key, "detected_ms": pend["detected_ms"], "lived_ms": lived,
                                                "stage": stage, "edge_c": o.edge_c, "qty": o.qty, "locked_pnl": o.locked_pnl,
                                                "vwap_k_c": o.vwap_k_c, "vwap_p_c": o.vwap_p_c, "skew_ms": o.skew_ms})

    def _log_suspicious(self, pair, opp, now):
        minute = now // 60_000
        if self.last_suspicious_log.get(opp.combo_key) == minute:
            return
        self.last_suspicious_log[opp.combo_key] = minute
        _append(self.paper / "suspicious.jsonl", {"ts_ms": now, "pair_id": pair.pair_id, "max_edge_c": pair.max_edge,
                                                  "risk": pair.risk, **opp.to_dict()})

    def _log_edge(self, opp, now):
        bucket = now // 1000
        if self.last_edge_log.get(opp.combo_key) == bucket:
            return
        self.last_edge_log[opp.combo_key] = bucket
        _append(self.paper / "edges.jsonl", {"ts_ms": now, **opp.to_dict()})

    # ------------------------------------------------------------ confirmation and fire

    def tick(self):
        """Called every ~10 ms and on book updates. Delivers the legs whose arrival time has come, then fires
        pending opportunities that have persisted CONFIRM_MS, re-walked on the books as they are now."""
        now = self.clock()
        self._advance(now)
        for key, pend in list(self.pending.items()):
            if now - pend["detected_ms"] < self.confirm_ms:
                continue
            pair, c = pend["pair"], pend["combo"]
            bk, bp = self.books.by_uid[pair.kalshi_uid], self.books.by_uid[pair.polyus_uid]
            lf = self.last_fire.get(key)
            if lf and (now - lf["ms"] < self.cooldown_ms or (lf["vk"] == bk.version and lf["vp"] == bp.version)):
                continue   # cooling down, or neither book has changed since we consumed it
            pair_cap = self.pair_cap if pair.size_cap is None else min(self.pair_cap, pair.size_cap)
            cap = min(self.cap, self.ref.room(pair.kalshi_uid, pair_cap))
            if cap <= 1.0:
                self.counters["cap_blocked"] += 1
                del self.pending[key]
                continue
            if not (bk.tradeable and bp.tradeable):
                self._vanish(key, now, "not_tradeable")
                continue
            opp = edge.walk(c, self.ref.view(bk), self.ref.view(bp), pair.fee_k, pair.fee_p, cap_per_side=cap)
            if opp is None or opp.locked_pnl <= 0:
                self._vanish(key, now, "at_confirm")
                continue
            del self.pending[key]
            if pair.risk is not None and opp.edge_c <= pair.risk * 100:
                self.counters["risk_blocked"] += 1      # edge per contract does not cover the chance of losing $1
                continue
            if pair.max_edge is not None and opp.edge_c > pair.max_edge:
                self.counters["edge_suspicious"] += 1   # too good: likely a rule difference the market is pricing
                self._log_suspicious(pair, opp, now)
                continue
            if opp.skew_ms > self.max_skew:
                self.counters["skew_rejected"] += 1
                continue
            self._fire(pair, c, opp, pend["detected_ms"], now, bk, bp, pair_cap)

    def _advance(self, now):
        """Legs in flight and quote-survival watchers."""
        for p in self.portfolios.values():
            p.process(now)
        if not self.watchers:
            return
        keep = []
        for w in self.watchers:
            book = self.books.by_uid.get(w["market_uid"])
            q = next((q for p, q in book.asks(w["side"]) if abs(p - w["price_c"]) < 1e-6), 0.0) if book is not None else 0.0
            changed = abs(q - w["qty"]) > 1e-9 or not (book is not None and book.tradeable)
            if changed or now - w["start_ms"] >= SURVIVAL_CENSOR_MS:
                _append(self.paper / "survival.jsonl", {**w, "ts_ms": now, "lived_ms": now - w["start_ms"], "censored": not changed,
                                                        "qty_now": q})
            else:
                keep.append(w)
        self.watchers = keep

    def _fire(self, pair, c, opp, detected_ms, fired_ms, bk, bp, pair_cap):
        self.counters["fired"] += 1
        start = pair.event_time_ms
        fire = {
            "detected_ms": detected_ms, "fired_ms": fired_ms, "confirm_latency_ms": fired_ms - detected_ms,
            "book_recv_k_ms": bk.recv_ms, "book_recv_p_ms": bp.recv_ms, "book_exch_k_ms": bk.exch_ms, "book_exch_p_ms": bp.exch_ms,
            "state_k": bk.state, "state_p": bp.state, "close_k_ms": bk.close_ms, "skew_ms": opp.skew_ms,
            "pair_id": pair.pair_id, "direction": pair.direction, "note": pair.note, "combo": c.key, "legs_text": c.describe(),
            "kalshi_uid": pair.kalshi_uid, "polyus_uid": pair.polyus_uid,
            "game_start_ms": start, "phase": None if start is None else ("pre_game" if fired_ms < start else "in_play"),
        }
        for platform, leg, top, book in (("KALSHI", c.kalshi, opp.top_k_c, bk), ("POLYUS", c.polyus, opp.top_p_c, bp)):
            qty = next((q for p, q in book.asks(leg.side) if abs(p - top) < 1e-6), 0.0)
            self.watchers.append({"fired_ms": fired_ms, "start_ms": fired_ms, "pair_id": pair.pair_id, "platform": platform,
                                  "market_uid": leg.market_uid, "side": leg.side, "price_c": top, "qty": qty, "phase": fire["phase"]})
        for p in self.portfolios.values():
            if p is self.ref:
                o = opp
            else:
                cap = min(self.cap, p.room(pair.kalshi_uid, pair_cap))
                if cap <= 1.0:
                    p.counters["cap_blocked"] += 1
                    continue
                o = edge.walk(c, p.view(bk), p.view(bp), pair.fee_k, pair.fee_p, cap_per_side=cap)
                if o is None or o.locked_pnl <= 0:
                    p.counters["nothing_left"] += 1
                    continue
            p.place(fire, pair, c, o, fired_ms)
        self.last_fire[c.key] = {"ms": fired_ms, "vk": bk.version, "vp": bp.version}
        log.info("PAPER FIRE %s qty=%.2f K.%s@%.2f + P.%s@%.2f sum=%.2f fees=%.2f locked=$%.2f skew=%dms confirm=%dms %s",
                 pair.pair_id, opp.qty, c.kalshi.side, opp.vwap_k_c, c.polyus.side, opp.vwap_p_c, opp.vwap_k_c + opp.vwap_p_c,
                 opp.fee_k + opp.fee_p, opp.locked_pnl, opp.skew_ms, fire["confirm_latency_ms"], fire["phase"] or "")

    # ------------------------------------------------------------ settlement

    def settle(self, kalshi_uid, result, settled_ms=None):
        """result: 'yes' | 'no' | 'tie'. Settles every open trade on this Kalshi market in every model's book."""
        settled_ms = settled_ms or self.clock()
        n = sum(p.settle(kalshi_uid, result, settled_ms) for p in self.portfolios.values())
        if n:
            log.info("settled %d trades on %s: result=%s", n, kalshi_uid, result)
        return n

    def open_kalshi_uids(self):
        return set().union(*(p.open_kalshi_uids() for p in self.portfolios.values()))

    # ------------------------------------------------------------ live view

    def live_rows(self):
        rows = []
        for pair in self.pairs.values():
            bk, bp = self.books.by_uid.get(pair.kalshi_uid), self.books.by_uid.get(pair.polyus_uid)
            for c in pair.combos:
                if bk is None or bp is None:
                    rows.append({"combo_key": c.key, "pair_id": pair.pair_id, "note": pair.note, "legs": c.describe(), "edge_c": None})
                    continue
                q = edge.quote(c, bk, bp, pair.fee_k, pair.fee_p)
                q.update(pair_id=pair.pair_id, note=pair.note, legs=c.describe(), kalshi_side=c.kalshi.side, polyus_side=c.polyus.side,
                         kalshi_uid=pair.kalshi_uid, polyus_uid=pair.polyus_uid, pending=c.key in self.pending,
                         book_state_p=bp.state, book_state_k=bk.state, tradeable=bk.tradeable and bp.tradeable)
                rows.append(q)
        rows.sort(key=lambda r: (r.get("edge_c") is None, -(r.get("edge_c") or -999)))
        return rows
