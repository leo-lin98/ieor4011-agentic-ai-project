"""Run the live monitor + paper trader for every active match_flags pair of one lane (arb/lane.py).

    python -m arb                       # sports lane: streams, detects, paper-trades, writes data/paper and data/arb/live.json
    python -m arb --lane nonsports      # nonsports lane: own $100k/venue book, data/paper_nonsports, data/arb/live_nonsports.json
    python -m arb --cap-side 1000 --pair-cap 10000 --skew-ms 500 --confirm-ms 300
    python -m arb --models instant,measured,hold3s   # execution models run side by side (default: all three, arb/execution.py)
    python -m arb latency --n 20        # signed HTTPS round trips to both venues -> data/arb/latency.json (the measured models sample it)

Loops:
  books.changed  -> engine.on_book(uid)          every WebSocket message
  every 10 ms    -> engine.tick()                 confirm + fire (also run directly on a book update once CONFIRM_MS has passed)
  every 1 s      -> write state.json / live.json  (dashboard)
  every 60 s     -> reload active flags; subscribe new markets; drop deactivated pairs
  every 5 min    -> settlement check on Kalshi for markets with open paper positions
"""
import argparse
import asyncio
import glob
import json
import logging
import sys
import time
from collections import defaultdict

import httpx
import pyarrow.parquet as pq

from collector.config import DATA, KALSHI_BASE, USER_AGENT
from collector.store import read_catalog
from collector.util import iso_ms, now_ms, utc_date

from . import lane as L
from . import paper
from .books import Books, make_streams

log = logging.getLogger("arb")


def fee_params_from_t3():
    """Latest T3 row per market -> fee parameters (Kalshi fee_type/fee_multiplier; Polymarket theta stays the API default)."""
    out = {}
    for plat in ("KALSHI", "POLYUS"):
        files = sorted(glob.glob(str(DATA / "pricing_snapshots" / plat / "*" / "*.parquet")))[-3:]
        for f in files:
            t = pq.read_table(f, columns=["market_uid", "fee_type", "fee_multiplier", "fee_type_override", "fee_multiplier_override"])
            for u, ft, fm, fto, fmo in zip(*(t.column(i).to_pylist() for i in range(5))):
                if plat == "KALSHI":
                    out[u] = {"fee_type": fto or ft or "quadratic", "fee_multiplier": fmo if fmo is not None else (fm if fm is not None else 1.0)}
    return out


def pair_labels(flags=()):
    """pair_id -> labels for what each YES/NO side means (logs and the Live tab). Sports pairs: team labels from
    every candidate set. Any other flagged pair (nonsports lane): the catalog's own side labels."""
    out = {}
    for f in glob.glob(str(DATA / "candidate_pairs" / "**" / "candidate_pairs.parquet"), recursive=True):
        cols = ["pair_id", "kalshi_yes", "polyus_yes"] + (["event_time_ms"] if "event_time_ms" in pq.read_schema(f).names else [])
        t = pq.read_table(f, columns=cols)
        for row in zip(*(t.column(i).to_pylist() for i in range(len(cols)))):
            pid, ky, py = row[:3]
            out[pid] = {"kalshi_yes": ky, "polyus_yes": py, "polyus_no": None, "event_time_ms": row[3] if len(row) > 3 else None}
    rest = [f for f in flags if f["pair_id"] not in out]
    if rest:
        out.update(catalog_labels(rest))
    return out


def catalog_labels(flags):
    """Side labels straight from the two catalogs: Kalshi yes_title (falls back to market_title), Polymarket US
    yes_side_label / no_side_label (fall back to market_question)."""
    k_uids = {f["kalshi_market_uid"] for f in flags}
    p_uids = {f["polyus_market_uid"] for f in flags}
    k, p = {}, {}
    cat = read_catalog("KALSHI", ["market_uid", "yes_title", "market_title"])
    if cat is not None:
        for u, y, m in zip(*(cat.column(i).to_pylist() for i in range(3))):
            if u in k_uids:
                k[u] = y or m
    cat = read_catalog("POLYUS", ["market_uid", "yes_side_label", "no_side_label", "market_question"])
    if cat is not None:
        for u, y, n, q in zip(*(cat.column(i).to_pylist() for i in range(4))):
            if u in p_uids:
                p[u] = (y or q, n)
    out = {}
    for f in flags:
        py, pn = p.get(f["polyus_market_uid"], (None, None))
        out[f["pair_id"]] = {"kalshi_yes": k.get(f["kalshi_market_uid"]), "polyus_yes": py, "polyus_no": pn}
    return out


def polyus_slugs(uids):
    cat = read_catalog("POLYUS", ["market_uid", "market_slug"])
    return {s: u for u, s in zip(cat.column(0).to_pylist(), cat.column(1).to_pylist()) if u in uids and s}


async def kalshi_status_loop(engine, books, every_s=15):
    """Kalshi's stream carries no market status. Poll GET /markets?tickers=... (signed, batched) so a book is only
    tradeable while its market is `active` and before close_time. Also used for settlement detection."""
    from collector.auth import signers
    k_signer, _, _ = signers()
    async with httpx.AsyncClient(base_url=KALSHI_BASE, headers={"User-Agent": USER_AGENT}, timeout=30) as client:
        while True:
            tickers = sorted({p.kalshi_uid.split(":", 1)[1] for p in engine.pairs.values()})
            for i in range(0, len(tickers), 100):
                chunk = tickers[i:i + 100]
                try:
                    hdr = k_signer.headers("GET", "/trade-api/v2/markets") if k_signer else {}
                    r = await client.get("/markets", params={"tickers": ",".join(chunk), "limit": len(chunk)}, headers=hdr)
                    for m in (r.json() or {}).get("markets") or []:
                        b = books.get(f"KALSHI:{m['ticker']}", "KALSHI")
                        b.state = m.get("status")
                        b.close_ms = iso_ms(m.get("close_time"))
                except Exception as e:  # noqa: BLE001
                    log.warning("kalshi status poll: %r", e)
            engine.counters["kalshi_status_polls"] += 1
            await asyncio.sleep(every_s)


async def settlement_loop(engine, every_s=300):
    async with httpx.AsyncClient(base_url=KALSHI_BASE, headers={"User-Agent": USER_AGENT}, timeout=30) as client:
        while True:
            await asyncio.sleep(every_s)
            for uid in sorted(engine.open_kalshi_uids()):
                try:
                    r = await client.get(f"/markets/{uid.split(':', 1)[1]}")
                    m = (r.json() or {}).get("market") or {}
                except Exception as e:  # noqa: BLE001
                    log.warning("settlement check %s: %r", uid, e)
                    continue
                st, res = m.get("status"), (m.get("result") or "").lower()
                if st in ("finalized", "settled", "determined") and res in ("yes", "no"):
                    engine.settle(uid, res)
                elif st in ("finalized", "settled") and res not in ("yes", "no"):
                    engine.settle(uid, "tie")


def measure_latency(n=20):
    """Signed HTTPS round trips (ms) to each venue's authenticated read endpoint, from this machine, written to
    data/arb/latency.json. A floor for order latency, not an order acknowledgement time (that needs real orders)."""
    from collector.auth import signers
    from collector.config import POLYUS_API_BASE
    k, p, problems = signers()
    for pr in problems:
        log.warning("latency: %s", pr)
    hdr = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    targets = []
    if k:
        path = "/trade-api/v2/portfolio/balance"
        targets.append(("KALSHI", KALSHI_BASE.replace("/trade-api/v2", "") + path, lambda: k.headers("GET", path)))
    if p:
        path_p = "/v1/account/balances"
        targets.append(("POLYUS", POLYUS_API_BASE + path_p, lambda: p.headers("GET", path_p)))
    out = {"ts_ms": now_ms(), "n": n, "method": "signed GET, HTTPS round trip incl. TLS reuse, ms"}
    with httpx.Client(headers=hdr, timeout=30) as client:
        for platform, url, headers in targets:
            samples, codes = [], defaultdict(int)
            for _ in range(n):
                t0 = time.perf_counter()
                try:
                    r = client.get(url, headers=headers())
                    codes[r.status_code] += 1
                except Exception as e:  # noqa: BLE001
                    codes[repr(e)[:40]] += 1
                    continue
                samples.append(round((time.perf_counter() - t0) * 1000))
                time.sleep(0.2)
            out[platform] = samples
            out[f"{platform}_status"] = dict(codes)
            srt = sorted(samples)
            print(f"{platform:7s} n={len(samples)} median={srt[len(srt) // 2] if srt else None} ms  min={srt[0] if srt else None}  "
                  f"max={srt[-1] if srt else None}  status={dict(codes)}")
    from .execution import LATENCY_FILE
    LATENCY_FILE.parent.mkdir(parents=True, exist_ok=True)
    LATENCY_FILE.write_text(json.dumps(out))
    print(f"wrote {LATENCY_FILE}")
    return out


async def main(a):
    books = Books()
    models = [m for m in a.models.split(",") if m]
    overrides = {"measured": {"latency_k_ms": a.latency_k_ms, "latency_p_ms": a.latency_p_ms},
                 "hold3s": {"latency_k_ms": a.latency_k_ms, "latency_p_ms": a.latency_p_ms, "hold_p_ms": a.hold_ms}}
    engine = paper.Engine(books, cap_per_side=a.cap_side, pair_cap=a.pair_cap, max_skew_ms=a.skew_ms, confirm_ms=a.confirm_ms,
                          paper_dir=L.paper_dir(a.lane), live_path=L.live_path(a.lane), models=models,
                          cap_scope="game" if a.lane == "sports" else "pair", model_overrides=overrides)
    for p in engine.portfolios.values():
        log.info("execution model %s -> %s", p.model.describe(), p.paper)
    flags = L.active_flags(a.lane)
    if not flags:
        hint = "python -m candidates.flag" if a.lane == "sports" else "python -m nonsports.flag"
        sys.exit(f"no active match_flags in lane {a.lane}: run `{hint}` first")
    fee_params = fee_params_from_t3()
    engine.set_pairs(flags, fee_params, pair_labels(flags))
    k_tickers = sorted({p.kalshi_uid.split(":", 1)[1] for p in engine.pairs.values()})
    slugs = polyus_slugs({p.polyus_uid for p in engine.pairs.values()})
    log.info("lane %s: %d pairs, %d kalshi markets, %d polyus markets", a.lane, len(engine.pairs), len(k_tickers), len(slugs))
    ks, ps = make_streams(books, k_tickers, slugs)
    tasks = [asyncio.create_task(ks.run()), asyncio.create_task(ps.run()), asyncio.create_task(settlement_loop(engine)),
             asyncio.create_task(kalshi_status_loop(engine, books))]
    warned_clock = False

    async def consume():
        while True:
            uid = await books.changed.get()
            uids = {uid}
            while not books.changed.empty():   # a burst of deltas on one market is one re-walk, not twenty
                uids.add(books.changed.get_nowait())
            books.stats["coalesced"] += len(uids) - 1 if len(uids) > 1 else 0
            for uid in uids:
                try:
                    engine.on_book(uid)
                except Exception as e:  # noqa: BLE001
                    log.exception("on_book %s: %r", uid, e)

    async def ticker():
        nonlocal warned_clock
        last_state = last_reload = time.monotonic()
        while True:
            await asyncio.sleep(0.01)
            try:
                engine.tick()
            except Exception as e:  # noqa: BLE001
                log.exception("tick: %r", e)
            now = time.monotonic()
            if now - last_state >= 1.0:
                clock = books.clock_report()
                engine.stream_stats = {**dict(books.stats), "kalshi_connected": ks.ws is not None, "polyus_connected": ps.connected > 0,
                                      "polyus_connections": f"{ps.connected}/{len(ps.conns)}",
                                       "clock_offset_ms": clock}
                engine.write_state(engine.live_rows())
                last_state = now
                if not warned_clock and clock and max(abs(v) for v in clock.values()) > 50:
                    warned_clock = True
                    log.warning("clock offset vs exchanges %s ms (exchange ts - our receive ts). Our clock is %s; "
                                "check NTP (timedatectl / sntp). Skew between legs is unaffected (same clock both sides).",
                                clock, "slow" if max(clock.values()) > 0 else "fast")
            if now - last_reload >= a.reload_s:
                last_reload = now
                try:
                    flags = L.active_flags(a.lane)
                    new_k, new_p = engine.set_pairs(flags, fee_params_from_t3(), pair_labels(flags))
                    if new_k:
                        ks.add(u.split(":", 1)[1] for u in new_k)
                    if new_p:
                        ps.add(polyus_slugs(new_p))
                    if new_k or new_p:
                        log.info("flags reloaded: +%d kalshi, +%d polyus markets; %d pairs", len(new_k), len(new_p), len(engine.pairs))
                except Exception as e:  # noqa: BLE001
                    log.exception("flag reload: %r", e)

    tasks += [asyncio.create_task(consume()), asyncio.create_task(ticker())]
    try:
        await asyncio.gather(*tasks)
    finally:
        engine.write_state(engine.live_rows())


def cli():
    ap = argparse.ArgumentParser(prog="arb")
    ap.add_argument("cmd", nargs="?", choices=["run", "latency"], default="run", help="run (default) or latency: measure round trips")
    ap.add_argument("--lane", choices=sorted(L.LANES), default="sports", help="which paper book / flag sources to run (default sports)")
    ap.add_argument("--models", default=",".join(L.MODELS), help=f"execution models, comma separated (default {','.join(L.MODELS)})")
    ap.add_argument("--latency-k-ms", type=int, default=None, help="override the measured models' default Kalshi order latency")
    ap.add_argument("--latency-p-ms", type=int, default=None, help="override the measured models' default Polymarket US order latency")
    ap.add_argument("--hold-ms", type=int, default=None, help="override hold3s's Polymarket exchange hold (default 3000)")
    ap.add_argument("--n", type=int, default=20, help="latency: samples per venue")
    ap.add_argument("--cap-side", type=float, default=paper.CAP_PER_SIDE, help="max $ cost per leg per paper trade")
    ap.add_argument("--pair-cap", type=float, default=paper.PAIR_CAP_PER_SIDE, help="max cumulative $ per leg per pair")
    ap.add_argument("--skew-ms", type=int, default=paper.MAX_SKEW_MS)
    ap.add_argument("--confirm-ms", type=int, default=paper.CONFIRM_MS)
    ap.add_argument("--reload-s", type=int, default=60)
    ap.add_argument("-v", "--verbose", action="store_true")
    a = ap.parse_args()
    (DATA / "logs").mkdir(parents=True, exist_ok=True)
    log_name = f"arb_{utc_date(now_ms())}.log" if a.lane == "sports" else f"arb_{a.lane}_{utc_date(now_ms())}.log"
    logging.basicConfig(level=logging.DEBUG if a.verbose else logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s",
                        handlers=[logging.StreamHandler(sys.stdout), logging.FileHandler(DATA / "logs" / log_name)])
    logging.Formatter.converter = time.gmtime
    logging.getLogger("websockets").setLevel(logging.WARNING)
    logging.getLogger("httpx").setLevel(logging.WARNING)      # one INFO line per status poll was ~250 MB of log a day
    if a.cmd == "latency":
        measure_latency(a.n)
        return
    try:
        asyncio.run(main(a))
    except KeyboardInterrupt:
        log.info("stopped")


if __name__ == "__main__":
    cli()
