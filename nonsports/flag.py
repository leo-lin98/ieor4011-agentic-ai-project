"""Non-sports run -> T2: turn the rules judge's eligible pairs into active match_flags rows (decided 2026-12-01).

    python -m nonsports.flag                 # latest completed run under data/non_sports_runs
    python -m nonsports.flag --run data/non_sports_runs/run-abc123
    python -m nonsports.flag --max-days 0    # no close-date filter
    python -m nonsports.flag --mode accepted-risk
    python -m nonsports.flag --dry-run

Modes (--mode):
  strict         (default) the team's policy as is: only `eligible` / `eligible_capped` pairs.
  accepted-risk  the sports lane's D11 stance applied to non-sports: proposer says identical/complementary, the code
                 verifier confirmed the ordinary payout (operator, strike, units, timing, side mapping all pass) and the
                 judge did not find a Blocking difference. Material findings (unread clauses, unresolved sources,
                 exceptional divergences) are accepted risks, kept on the flag note and in the Pairs & reviews tab.

Mirror of candidates/flag.py for the nonsports lane. Idempotent. Rows written here carry source = "nonsports:tier".
A person's decision (nonsports/human.py) is applied per template (nonsports/templates.py): one decision covers every
pair of the run with the same two rule wordings, and the flag note carries template=<key>.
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
from nonsports import human as HUMAN
from nonsports import templates as T

SRC = NONSPORTS_SRC + "tier"
RUNS = DATA / "non_sports_runs"
REVIEWED_SOURCE = "rules_review_outcome_verifier"       # verification.outcome.SOURCE (not imported: that module pulls the judge)
ACTIVE_STATUSES = ("eligible", "eligible_capped")
MODES = ("strict", "accepted-risk")
# An edge above this many cents per contract on a non-sports pair is more likely a rule difference the market prices
# (Panama "above 200" vs "at least 200" at 9 cents, Fed ">25bps" vs "25bps" at 15 cents) than free money: the
# trader skips it and logs it (arb/paper.py, edge_suspicious).
MAX_EDGE_C = 5
MAX_DAYS = 30
DAY_MS = 86_400_000
SLIM_KEYS = ("pair_id", "category", "relationship", "status", "tier", "code_tier", "eligibility", "size_cap", "max_risk", "decided_by",
             "decision_reason", "needs_human", "findings", "judge_runs", "judge_run_tiers", "policy_version", "error",
             "review_source", "template_key", "human_decision",
             "decision", "summary", "exceptional_risks", "clause_keys", "second_look", "checklist")   # kept for the Review tab and the labelled set (D16)
SLIM_FILE = "reviews_slim2.json"      # renamed when SLIM_KEYS grew, so a cached slim file from before is rebuilt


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


def _slim_review(r):
    out = {k: r.get(k) for k in SLIM_KEYS if k in r}
    ov = r.get("outcome_verification")
    if isinstance(ov, dict):
        out["outcome_verification"] = {"passed": ov.get("passed"), "version": ov.get("version"),
                                       "checks": [{k: c.get(k) for k in ("check", "status", "reason", "boundary_only", "applicable")}
                                                  for c in ov.get("checks") or [] if isinstance(c, dict)]}
    return out


def slim_reviews(run):
    """reviews.json holds every frozen rulebook (hundreds of MB for a full run). Keep a slim copy per run with only the
    decision fields, rebuilt when reviews.json changes, so the hourly adapter and the dashboard stay cheap."""
    run = Path(run)
    full, slim = run / "reviews.json", run / SLIM_FILE
    if not full.exists():
        return {}
    if not slim.exists() or slim.stat().st_mtime < full.stat().st_mtime:
        rows = [_slim_review(r) for r in json.loads(full.read_text()) if isinstance(r, dict) and r.get("pair_id")]
        tmp = slim.with_suffix(".tmp")
        tmp.write_text(json.dumps(rows))
        tmp.replace(slim)
        return {r["pair_id"]: r for r in rows}
    return {r["pair_id"]: r for r in json.loads(slim.read_text())}


def read_run(run):
    """(flag rows, {pair_id: slim review}) of one run."""
    run = Path(run)
    rows = pq.read_table(run / "match_flags.parquet").to_pylist() if (run / "match_flags.parquet").exists() else []
    return rows, slim_reviews(run)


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


def qualify(row, review, k, p, now, max_days, mode="strict"):
    """None if the pair should be an active flag, else the reason it should not."""
    if row.get("source") != REVIEWED_SOURCE:
        return "not_reviewed"
    status = row.get("rules_review_status")
    if mode == "strict":
        if status not in ACTIVE_STATUSES:
            return f"not_eligible:{status or 'none'}"
    else:
        if review.get("status") != "reviewed":
            return f"review_{review.get('status') or 'missing'}"
        if (review.get("outcome_verification") or {}).get("passed") is not True:
            return "verifier_not_passed"
        if review.get("tier") == "Blocking" or status == "excluded":
            return "blocking"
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


def wanted_rows(run, rows, reviews, now, max_days=MAX_DAYS, mode="strict", human=None, templates=None, by_template=None):
    """{pair_id: flag row} to activate, and Counter of reasons for the pairs left out.

    human: {pair_id: decision} and by_template: {template_key: decision} (nonsports.human); a person's decision
    overrides the reviewer's while the rules are the ones they read: for a template decision every pair of the run
    with the same two wordings (templates: {pair_id: template_key}, nonsports/templates.py), for an older pair-bound
    decision that pair while both rules hashes match. Closed and far-off pairs stay out either way."""
    human = HUMAN.latest() if human is None else human
    by_template = HUMAN.by_template() if by_template is None else by_template
    templates = T.run_templates(run, rows) if templates is None else templates
    k_info = catalog_info("KALSHI", {r["kalshi_market_uid"] for r in rows})
    p_info = catalog_info("POLYUS", {r["polyus_market_uid"] for r in rows})
    wanted, skipped = {}, Counter()
    for r in rows:
        k, p = k_info.get(r["kalshi_market_uid"]), p_info.get(r["polyus_market_uid"])
        tkey = templates.get(r["pair_id"])
        h = HUMAN.decision_for(r["pair_id"], tkey, human, by_template)
        if h and not HUMAN.applies(h, r.get("kalshi_rules_hash"), r.get("polyus_rules_hash"), tkey):
            skipped["human_decision_stale"] += 1   # a venue changed its rules since: the reviewer decides again
            h = None
        if h and h["decision"] == "reject":
            skipped["human_rejected"] += 1
            continue
        if h:
            r = {**r, "rules_review_status": "eligible" if h["decision"] == "approve" else "eligible_capped"}
        why = qualify(r, reviews.get(r["pair_id"], {}), k, p, now, max_days, "strict" if h else mode)
        if why:
            skipped[why] += 1
            continue
        rev = reviews.get(r["pair_id"], {})
        cap = rev.get("size_cap")
        risk = rev.get("max_risk")                 # match review, edge-aware: arb/paper.py needs edge per contract > risk
        if h:
            cap, risk = (None, None) if h["decision"] == "approve" else (cap or HUMAN.DEFAULT_CAP, risk)
        category = (k or {}).get("category") or (p or {}).get("category") or rev.get("category") or "?"
        accepted = sorted({f.get("check") for f in rev.get("findings") or [] if f.get("tier") == "Material"}) if mode != "strict" else []
        note = (f"nonsports {str(category).lower().replace(' ', '_')} tier={r.get('judge_verdict')} elig={r['rules_review_status']}"
                + (f" cap={cap}" if cap else "") + (f" risk={risk}" if risk else "") + f" max_edge={MAX_EDGE_C}"
                + f" mode={mode} run={Path(run).name}"
                + (f" template={tkey}" if tkey else "")
                + (f" accepted_risk={','.join(accepted)}" if accepted else "")
                + (f" human={h['decision']} by={'_'.join(h['reviewer'].split())}" if h else "")
                + f" | {((k or {}).get('title') or '')[:80]} <> {((p or {}).get('title') or '')[:80]}")
        wanted[r["pair_id"]] = {
            "pair_id": r["pair_id"], "kalshi_market_uid": r["kalshi_market_uid"], "polyus_market_uid": r["polyus_market_uid"],
            "market_identical": r.get("relationship") == "identical", "relationship": r.get("relationship"),
            "proposer_explanation": r.get("proposer_explanation"),
            "judge_verdict": r.get("judge_verdict"), "numeric_checks_passed": r.get("numeric_checks_passed"),
            "rules_review_status": r["rules_review_status"],
            "human_review_status": "human" if h or rev.get("decided_by") == "human" else None,
            "kalshi_rules_hash": r.get("kalshi_rules_hash"), "polyus_rules_hash": r.get("polyus_rules_hash"),
            "flagged_ts": now, "updated_ts": now, "is_active": True, "source": SRC, "note": note,
        }
    return wanted, skipped


def run(run_dir=None, max_days=MAX_DAYS, write=True, mode="strict"):
    run_dir = Path(run_dir) if run_dir else latest_run()
    if run_dir is None:
        raise SystemExit(f"no completed non-sports run under {RUNS} (need reviews.json)")
    rows, reviews = read_run(run_dir)
    now = now_ms()
    wanted, skipped = wanted_rows(run_dir, rows, reviews, now, max_days, mode)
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
                or prev.get("rules_review_status") != row["rules_review_status"] or prev.get("note") != row["note"] \
                or prev.get("human_review_status") != row["human_review_status"]:      # the note carries cap, risk, max_edge, human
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
    return dict(run=str(run_dir), mode=mode, reviewed_rows=sum(1 for r in rows if r.get("source") == REVIEWED_SOURCE), rows=len(rows),
                wanted=len(wanted), added=added, updated=updated, unchanged=unchanged, deactivated=deactivated,
                skipped=dict(skipped), active_lane=sum(1 for f in out if f.get("source") == SRC and f["is_active"]),
                active_total=sum(1 for f in out if f["is_active"]), total=len(out))


def main():
    ap = argparse.ArgumentParser(prog="nonsports.flag")
    ap.add_argument("--run", help="run directory (default: latest completed run under data/non_sports_runs)")
    ap.add_argument("--max-days", type=float, default=MAX_DAYS, help="only pairs whose Kalshi market closes within this many days (0 = any)")
    ap.add_argument("--mode", choices=MODES, default="strict", help="strict = team policy (default); accepted-risk = verifier passed and not Blocking")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    r = run(a.run, a.max_days, write=not a.dry_run, mode=a.mode)
    print(("DRY RUN  " if a.dry_run else "") + json.dumps(r, indent=1))


if __name__ == "__main__":
    main()
