"""Nonsports lane views: completed pipeline runs, their proposed pairs with the rules judge's decision, and the
lane's T2 flags. Everything is read from disk on request (runs change once a day)."""
import json
from collections import Counter
from pathlib import Path

import pyarrow.parquet as pq

from arb.lane import NONSPORTS_SRC
from collector import flags as F
from nonsports import human as HUMAN
from nonsports.flag import completed_runs, read_run

TIERS = ("Equivalent", "Minor", "Material", "Blocking")


def _mtime_ms(path):
    try:
        return int(path.stat().st_mtime * 1000)
    except OSError:
        return None


def _count_json(path):
    if not path.exists():
        return None
    try:
        d = json.loads(path.read_text())
    except (OSError, ValueError):
        return None
    if isinstance(d, list):
        return len(d)
    if isinstance(d, dict):
        for key in ("queries", "results", "events"):
            if isinstance(d.get(key), list):
                return len(d[key])
    return None


def runs():
    """One row per completed run, newest first, with the funnel counts."""
    out = []
    for run in reversed(completed_runs()):
        rows, reviews = read_run(run)
        reviewed = [r for r in rows if r.get("source") == "rules_review_outcome_verifier"]
        out.append({
            "run": run.name, "path": str(run), "finished_ms": _mtime_ms(run / "reviews.json"),
            "started_ms": _mtime_ms(run / "candidates.json") or _mtime_ms(run),
            "queries": _count_json(run / "candidates.json"), "proposed": len(rows), "reviewed": len(reviewed),
            "tiers": dict(Counter(r.get("judge_verdict") or "none" for r in reviewed)),
            "eligibility": dict(Counter(r.get("rules_review_status") or "none" for r in reviewed)),
            "relationship": dict(Counter(r.get("relationship") or "?" for r in rows)),
            "live": (run / "live").is_dir(),
        })
    return out


def _run_dir(name):
    for run in completed_runs():
        if run.name == name:
            return run
    return None


def _titles(run, uids):
    """market_uid -> (event title, market/question, yes label, close_ms, category, url) from the run's frozen catalog."""
    out = {}
    cat = run / "catalog"
    for plat in ("KALSHI", "POLYUS"):
        p = cat / f"{plat}.parquet"
        if not p.exists():
            continue
        cols = ["market_uid", "event_title", "market_title", "market_question", "yes_title", "yes_side_label",
                "close_time_ms", "category", "market_url"]
        have = set(pq.read_schema(p).names)
        cols = [c for c in cols if c in have]
        t = pq.read_table(p, columns=cols, filters=[("market_uid", "in", sorted(u for u in uids if u.startswith(plat)))])
        for r in t.to_pylist():
            out[r["market_uid"]] = {
                "event_title": r.get("event_title"), "market": r.get("market_question") or r.get("market_title"),
                "yes": r.get("yes_title") or r.get("yes_side_label"), "close_ms": r.get("close_time_ms"),
                "category": r.get("category"), "url": r.get("market_url"),
            }
    return out


def _explanation(raw):
    if not raw:
        return None
    try:
        d = json.loads(raw)
    except ValueError:
        return {"summary": raw}
    return d if isinstance(d, dict) else {"summary": str(d)}


def pairs(run_name=None):
    """Every proposed pair of one run (default: latest) joined with its review and whether it is an active flag now."""
    run = _run_dir(run_name) if run_name else (completed_runs() or [None])[-1]
    if run is None:
        return {"run": None, "rows": [], "options": {}}
    rows, reviews = read_run(run)
    uids = {r["kalshi_market_uid"] for r in rows} | {r["polyus_market_uid"] for r in rows}
    titles = _titles(run, uids)
    active = {f["pair_id"]: f for f in F.load_flags() if str(f.get("source") or "").startswith(NONSPORTS_SRC)}
    decisions = HUMAN.latest()
    out = []
    for r in rows:
        h = decisions.get(r["pair_id"])
        rev = reviews.get(r["pair_id"], {})
        k, p = titles.get(r["kalshi_market_uid"], {}), titles.get(r["polyus_market_uid"], {})
        findings = rev.get("findings") or []
        flag = active.get(r["pair_id"])
        ex = _explanation(r.get("proposer_explanation")) or {}
        out.append({
            "pair_id": r["pair_id"], "relationship": r.get("relationship"),
            "direction": "same" if r.get("relationship") == "identical" else "opposite",
            "kalshi_market_uid": r["kalshi_market_uid"], "polyus_market_uid": r["polyus_market_uid"],
            "kalshi_title": k.get("event_title"), "kalshi_market": k.get("market"), "kalshi_yes": k.get("yes"),
            "polyus_title": p.get("event_title"), "polyus_market": p.get("market"), "polyus_yes": p.get("yes"),
            "category": k.get("category") or p.get("category") or rev.get("category"), "close_ms": k.get("close_ms"),
            "reviewed": r.get("source") == "rules_review_outcome_verifier",
            "tier": r.get("judge_verdict") or rev.get("tier"), "eligibility": r.get("rules_review_status") or rev.get("eligibility"),
            "numeric_checks_passed": r.get("numeric_checks_passed"), "status": rev.get("status"),
            "decided_by": rev.get("decided_by"), "decision_reason": rev.get("decision_reason"), "needs_human": rev.get("needs_human"),
            "size_cap": rev.get("size_cap"), "n_findings": len(findings),
            "worst_finding": max(findings, key=lambda f: TIERS.index(f.get("tier")) if f.get("tier") in TIERS else -1)["reason"]
            if findings else None,
            "proposer_summary": ex.get("summary"),
            "flag_active": bool(flag and flag.get("is_active")), "flag_note": (flag or {}).get("note"),
            "human": _human(h, r),
        })
    order = {"eligible": 0, "eligible_capped": 1, "hold": 2, "excluded": 3, None: 4}
    out.sort(key=lambda r: (order.get(r["eligibility"], 4), r["pair_id"]))
    opts = {c: [{"v": str(k), "n": n} for k, n in Counter(str(r[c]) for r in out).most_common()]
            for c in ("eligibility", "tier", "category", "relationship")}
    return {"run": run.name, "path": str(run), "total": len(out), "rows": out, "options": opts}


def review(run_name, pair_id):
    """The full review record of one pair plus the proposer's explanation and the frozen rulebooks."""
    run = _run_dir(run_name)
    if run is None:
        return None
    rows, reviews = read_run(run)
    row = next((r for r in rows if r["pair_id"] == pair_id), None)
    if row is None:
        return None
    rev = reviews.get(pair_id, {})
    markets = rev.get("markets") or {}
    out = {"pair_id": pair_id, "run": run.name, "flag": row, "explanation": _explanation(row.get("proposer_explanation")),
           "human": _human(HUMAN.latest().get(pair_id), row),
           "review": {k: v for k, v in rev.items() if k not in ("markets",)},
           "kalshi_rules": _rules_text(markets.get("kalshi")), "polyus_rules": _rules_text(markets.get("polymarket"))}
    if not out["kalshi_rules"] or not out["polyus_rules"]:
        from .data import rules_for
        out["kalshi_rules"] = out["kalshi_rules"] or rules_for(row["kalshi_market_uid"])
        out["polyus_rules"] = out["polyus_rules"] or rules_for(row["polyus_market_uid"])
    return out


def _human(decision, row):
    """A pair's latest human decision for display, with whether it still applies to these rules."""
    if not decision:
        return None
    return {**decision, "current": HUMAN.applies(decision, row.get("kalshi_rules_hash"), row.get("polyus_rules_hash"))}


def record_human(run_name, pair_id, body):
    """Record a person's decision on a pair of a run. The rules hashes come from the run, not from the browser."""
    run = _run_dir(str(run_name or ""))
    if run is None:
        raise ValueError("unknown run")
    rows, _ = read_run(run)
    row = next((r for r in rows if r["pair_id"] == pair_id), None)
    if row is None:
        raise ValueError("unknown pair")
    return HUMAN.record(pair_id, body.get("decision"), body.get("reviewer"), body.get("note"),
                        row.get("kalshi_rules_hash"), row.get("polyus_rules_hash"))


def _rules_text(market):
    if not isinstance(market, dict):
        return ""
    docs = market.get("documents")
    if isinstance(docs, list):
        parts = []
        for d in docs:
            if isinstance(d, dict):
                parts.append((d.get("title") or d.get("kind") or "") + "\n" + str(d.get("text") or d.get("content") or ""))
        return "\n\n".join(p.strip() for p in parts if p.strip())
    for key in ("rules", "text", "description"):
        if isinstance(market.get(key), str):
            return market[key]
    return ""


def flags():
    """The lane's T2 rows (active and inactive), newest first."""
    rows = [f for f in F.load_flags() if str(f.get("source") or "").startswith(NONSPORTS_SRC)]
    rows.sort(key=lambda f: (not f.get("is_active"), -(f.get("updated_ts") or 0)))
    return {"total": len(rows), "active": sum(1 for f in rows if f.get("is_active")), "rows": rows}


def latest_dir():
    runs_ = completed_runs()
    return Path(runs_[-1]) if runs_ else None
