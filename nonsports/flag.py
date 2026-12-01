"""Non-sports run -> T2: turn the rules judge's eligible pairs into active match_flags rows (decided 2026-12-01).

    python -m nonsports.flag                 # latest completed run under data/non_sports_runs
    python -m nonsports.flag --run data/non_sports_runs/run-abc123
    python -m nonsports.flag --max-days 0    # no close-date filter
    python -m nonsports.flag --dry-run

Mirror of candidates/flag.py for the nonsports lane. Idempotent. Rows written here carry source = "nonsports:tier".
On each run:
  - every pair the tier judge left `eligible` or `eligible_capped` (judge/policy.py scale: Equivalent / Minor) in the
    chosen run is upserted as an ACTIVE flag, provided both markets are still open in the current catalog, neither
    rulebook changed since the run (catalog rules_hash == the hash the judge saw) and the Kalshi market closes within
    --max-days (default 30: non-sports markets can lock paper capital for months otherwise);
  - adapter flags that no longer qualify are set INACTIVE, with the reason appended to the note;
  - flags from other sources (manual, candidates:*) are never touched.
Policy thresholds are the team's (policy/settlement_risk.yaml). With rare_probability / max_expected_loss_vs_edge /
size_cap_minor unset, only Equivalent pairs are eligible; eligible_capped rows then never occur. If they do (team sets
the thresholds), the cap is written into the note as cap=<dollars> and the engine's --pair-cap still applies.
"""
import argparse
import json
from collections import Counter
from pathlib import Path

import pyarrow.parquet as pq

from arb.lane import NONSPORTS_SRC
from collector import flags as F
from collector.config import DATA
from collector.store import read_catalog
from collector.util import now_ms

SRC = NONSPORTS_SRC + "tier"
RUNS = DATA / "non_sports_runs"
REVIEWED_SOURCE = "rules_review_outcome_verifier"       # verification.outcome.SOURCE (not imported: that module pulls the judge)
ACTIVE_STATUSES = ("eligible", "eligible_capped")
MAX_DAYS = 30
DAY_MS = 86_400_000


def completed_runs(root=None):
    """Run directories that finished the rules review (reviews.json present), oldest first. Both layouts:
    <root>/run-* (judge pipeline default) and <root>/dashboard-*/run-* (started from the dashboard)."""
    root = Path(root or RUNS)
    if not root.exists():
        return []
    runs = [p.parent for p in list(root.glob("run-*/reviews.json")) + list(root.glob("*/run-*/reviews.json"))]
    return sorted(set(runs), key=lambda p: (p / "reviews.json").stat().st_mtime)


def latest_run(root=None):
    runs = completed_runs(root)
    return runs[-1] if runs else None


def read_run(run):
    """(flag rows, {pair_id: review}) of one run."""
    run = Path(run)
    rows = pq.read_table(run / "match_flags.parquet").to_pylist() if (run / "match_flags.parquet").exists() else []
    reviews = {}
    if (run / "reviews.json").exists():
        for r in json.loads((run / "reviews.json").read_text()):
            if isinstance(r, dict) and r.get("pair_id"):
                reviews[r["pair_id"]] = r
    return rows, reviews


def catalog_info(platform, uids):
    """market_uid -> {rules_hash, close_ms, open, category, title} from the current catalog, for these uids only."""
    cols = ["market_uid", "rules_hash", "close_time_ms", "status_canonical", "category"]
    cols.append("event_title")
    cat = read_catalog(platform, cols)
    out = {}
    if cat is None:
        return out
    for u, h, close, st, c, t in zip(*(cat.column(i).to_pylist() for i in range(len(cols)))):
        if u in uids:
            out[u] = {"rules_hash": h, "close_ms": close, "open": st == "open", "category": c, "title": t}
    return out


def qualify(row, review, k, p, now, max_days):
    """None if the pair should be an active flag, else the reason it should not."""
    if row.get("source") != REVIEWED_SOURCE:
        return "not_reviewed"
    status = row.get("rules_review_status")
    if status not in ACTIVE_STATUSES:
        return f"not_eligible:{status or 'none'}"
    if k is None or p is None:
        return "not_in_catalog"
    if not (k["open"] and p["open"]):
        return "closed"
    if row.get("kalshi_rules_hash") and k["rules_hash"] and row["kalshi_rules_hash"] != k["rules_hash"]:
        return "kalshi_rules_changed"
    if row.get("polyus_rules_hash") and p["rules_hash"] and row["polyus_rules_hash"] != p["rules_hash"]:
        return "polyus_rules_changed"
    close = k["close_ms"]
    if close is not None and close <= now:
        return "closed"
    if max_days and max_days > 0 and (close is None or close > now + max_days * DAY_MS):
        return f"closes_after_{max_days}d"
    return None


def wanted_rows(run, rows, reviews, now, max_days=MAX_DAYS):
    """{pair_id: flag row} to activate, and Counter of reasons for the pairs left out."""
    k_info = catalog_info("KALSHI", {r["kalshi_market_uid"] for r in rows})
    p_info = catalog_info("POLYUS", {r["polyus_market_uid"] for r in rows})
    wanted, skipped = {}, Counter()
    for r in rows:
        k, p = k_info.get(r["kalshi_market_uid"]), p_info.get(r["polyus_market_uid"])
        why = qualify(r, reviews.get(r["pair_id"], {}), k, p, now, max_days)
        if why:
            skipped[why] += 1
            continue
        rev = reviews.get(r["pair_id"], {})
        cap = rev.get("size_cap")
        category = (k or {}).get("category") or (p or {}).get("category") or rev.get("category") or "?"
        note = (f"nonsports {str(category).lower().replace(' ', '_')} tier={r.get('judge_verdict')} elig={r['rules_review_status']}"
                + (f" cap={cap}" if cap else "") + f" run={Path(run).name}"
                + f" | {((k or {}).get('title') or '')[:80]} <> {((p or {}).get('title') or '')[:80]}")
        wanted[r["pair_id"]] = {
            "pair_id": r["pair_id"], "kalshi_market_uid": r["kalshi_market_uid"], "polyus_market_uid": r["polyus_market_uid"],
            "market_identical": r.get("relationship") == "identical", "relationship": r.get("relationship"),
            "proposer_explanation": r.get("proposer_explanation"),
            "judge_verdict": r.get("judge_verdict"), "numeric_checks_passed": r.get("numeric_checks_passed"),
            "rules_review_status": r["rules_review_status"],
            "human_review_status": "human" if rev.get("decided_by") == "human" else None,
            "kalshi_rules_hash": r.get("kalshi_rules_hash"), "polyus_rules_hash": r.get("polyus_rules_hash"),
            "flagged_ts": now, "updated_ts": now, "is_active": True, "source": SRC, "note": note,
        }
    return wanted, skipped


def run(run_dir=None, max_days=MAX_DAYS, write=True):
    run_dir = Path(run_dir) if run_dir else latest_run()
    if run_dir is None:
        raise SystemExit(f"no completed non-sports run under {RUNS} (need reviews.json)")
    rows, reviews = read_run(run_dir)
    now = now_ms()
    wanted, skipped = wanted_rows(run_dir, rows, reviews, now, max_days)
    existing = F.load_flags()
    by_id = {f["pair_id"]: f for f in existing}
    added = updated = deactivated = unchanged = 0
    for pid, row in wanted.items():
        prev = by_id.get(pid)
        if prev is None:
            by_id[pid] = row
            added += 1
        elif str(prev.get("source") or "") != SRC and not str(prev.get("source") or "").startswith(NONSPORTS_SRC):
            skipped["owned_by_other_source"] += 1      # a manual / sports flag on the same pair wins
        elif not prev.get("is_active") or prev.get("kalshi_rules_hash") != row["kalshi_rules_hash"] \
                or prev.get("polyus_rules_hash") != row["polyus_rules_hash"] or prev.get("judge_verdict") != row["judge_verdict"] \
                or prev.get("rules_review_status") != row["rules_review_status"]:
            row["flagged_ts"] = prev.get("flagged_ts") or now
            by_id[pid] = row
            updated += 1
        else:
            unchanged += 1
    for pid, f in by_id.items():
        if f.get("source") == SRC and pid not in wanted and f.get("is_active"):
            f["is_active"] = False
            f["updated_ts"] = now
            f["note"] = (f.get("note") or "") + " | deactivated: no longer eligible in the latest run or filtered"
            deactivated += 1
    out = list(by_id.values())
    if write:
        F.save_flags(out)
    return dict(run=str(run_dir), reviewed_rows=sum(1 for r in rows if r.get("source") == REVIEWED_SOURCE), rows=len(rows),
                wanted=len(wanted), added=added, updated=updated, unchanged=unchanged, deactivated=deactivated,
                skipped=dict(skipped), active_lane=sum(1 for f in out if f.get("source") == SRC and f["is_active"]),
                active_total=sum(1 for f in out if f["is_active"]), total=len(out))


def main():
    ap = argparse.ArgumentParser(prog="nonsports.flag")
    ap.add_argument("--run", help="run directory (default: latest completed run under data/non_sports_runs)")
    ap.add_argument("--max-days", type=float, default=MAX_DAYS, help="only pairs whose Kalshi market closes within this many days (0 = any)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    r = run(a.run, a.max_days, write=not a.dry_run)
    print(("DRY RUN  " if a.dry_run else "") + json.dumps(r, indent=1))


if __name__ == "__main__":
    main()
