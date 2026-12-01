"""Shared settlement-risk policy (spec A5), human decisions, and the decision contract (A8).

Enforcement order:
  1. Code findings set the floor: anything unverified, not stated, unread, unresolved or in
     disagreement is already Material on its finding; a failed outcome verification is Blocking.
  2. A divergence in the normal course of the event is Blocking.
  3. An exceptional or edge divergence: an undetermined payout or a likelihood that cannot be
     estimated is Material; one that is not rare, or whose expected loss is not small next to the
     expected edge, is Blocking; otherwise Minor with the size cap. A threshold the team has not
     set yet means the comparison cannot be made, so the divergence is Material.
  4. The judge may raise a tier, never lower it. A human decision bound to both current
     snapshots overrides the result.
"""
import json
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
POLICY_PATH = ROOT / "policy" / "settlement_risk.yaml"
TIERS = ("Equivalent", "Minor", "Material", "Blocking")
DECISIONS = ("eligible", "eligible_capped", "hold", "excluded")
DIVERGENCE_CLASSES = ("normal_course", "exceptional", "edge")
THRESHOLDS = ("time_tolerance_seconds", "rare_probability", "max_expected_loss_vs_edge", "size_cap_minor")


def max_tier(*tiers):
    return max(tiers, key=TIERS.index, default="Equivalent")


def load(path=POLICY_PATH):
    policy = yaml.safe_load(Path(path).read_text())
    if not isinstance(policy, dict) or not isinstance(policy.get("version"), str) or not policy["version"]:
        raise ValueError("The policy needs a version")
    if policy.get("scale") != dict(zip(TIERS, DECISIONS)):
        raise ValueError("The policy scale must map Equivalent/Minor/Material/Blocking to "
                         "eligible/eligible_capped/hold/excluded")
    thresholds = policy.get("thresholds") or {}
    if set(thresholds) != set(THRESHOLDS):
        raise ValueError(f"The policy thresholds must be exactly {', '.join(THRESHOLDS)}")
    for name, value in thresholds.items():
        if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0):
            raise ValueError(f"Threshold {name} must be a nonnegative number or null")
    if (policy.get("review") or {}).get("second_opinion") not in ("always", "when_material"):
        raise ValueError("review.second_opinion must be always or when_material")
    if (policy.get("outcome_rules") or {}).get("boundary_only_tie") not in TIERS:
        raise ValueError("outcome_rules.boundary_only_tie must be a shared tier")
    mapping = policy.get("sports_mapping") or {}
    if any(tier not in TIERS for tier in (mapping.get("to_shared") or {}).values()) or \
            set(mapping.get("from_shared") or {}) != set(TIERS):
        raise ValueError("The sports mapping must use the shared tiers in both directions")
    return policy


def _decimal(value):
    try:
        number = Decimal(str(value))
    except InvalidOperation:
        return None
    return number if number.is_finite() else None


def divergence_tier(divergence, policy, expected_edge=None):
    """Tier one judge divergence; the reason says which rule decided it."""
    thresholds = policy["thresholds"]
    if divergence["class"] == "normal_course":
        return "Blocking", "A divergence in the normal course of the event."
    loss = divergence.get("worst_case_loss_per_dollar")
    if loss is None:
        return "Material", "A payout in this situation is not determined by the rules."
    loss = Decimal(loss)
    if loss == 0:
        return "Equivalent", "The hedge still pays $1 in this situation."
    likelihood = divergence.get("likelihood")
    if likelihood == "cannot_estimate":
        return "Material", "The likelihood cannot be estimated."
    likelihood = Decimal(likelihood)
    if thresholds["rare_probability"] is None:
        return "Material", "rare_probability is not set (TODO: team decision)."
    if likelihood > _decimal(thresholds["rare_probability"]):
        return "Blocking", "The divergence is not rare."
    if thresholds["max_expected_loss_vs_edge"] is None:
        return "Material", "max_expected_loss_vs_edge is not set (TODO: team decision)."
    edge = _decimal(expected_edge) if expected_edge is not None else None
    if edge is None or edge <= 0:
        return "Material", "The expected edge for this pair is unknown."
    if likelihood * loss > _decimal(thresholds["max_expected_loss_vs_edge"]) * edge:
        return "Blocking", "The expected loss is not small next to the expected edge."
    return "Minor", "A rare, bounded divergence."


def outcome_tier(verification, policy):
    """Tier for an outcome verification: pass is None (no finding), a failure only at isolated
    boundary values follows outcome_rules.boundary_only_tie, any other failure is Blocking,
    and an unverified check is Material."""
    if verification.get("passed") is True:
        return None, None
    checks = verification.get("checks") or []
    failing = [check for check in checks if check["status"] == "fail"]
    unverified = any(check["status"] == "unverified" for check in checks)
    if not failing:
        return "Material", "One or more ordinary-outcome checks could not be verified."
    if all(check.get("boundary_only") is True for check in failing):
        values = sorted({value for check in failing for value in check.get("disputed_values", [])})
        tier = policy["outcome_rules"]["boundary_only_tie"]
        return (max_tier(tier, "Material") if unverified else tier,
                f"The venues differ only if the value lands exactly on {', '.join(values)}.")
    return "Blocking", "The proposed ordinary outcomes differ."


def decide(tier, policy):
    """The shared decision and size cap for a tier."""
    decision = policy["scale"][tier]
    cap = policy["thresholds"]["size_cap_minor"] if tier == "Minor" else None
    if tier == "Minor" and cap is None:
        return "hold", None, "size_cap_minor is not set (TODO: team decision), so a Minor pair is held."
    return decision, cap, None


# Human decisions ---------------------------------------------------------------------------

def load_decisions(path):
    if path is None or not Path(path).exists():
        return []
    rows = json.loads(Path(path).read_text())
    if not isinstance(rows, list):
        raise ValueError("Human decisions must be a JSON array")
    return rows


def human_decision(decisions, pair_id, kalshi_snapshot, polyus_snapshot):
    """Return (current decision or None, expired decisions for this pair)."""
    current, expired = None, []
    for row in decisions:
        if row.get("pair_id") != pair_id:
            continue
        if row.get("kalshi_snapshot") == kalshi_snapshot and row.get("polymarket_snapshot") == polyus_snapshot:
            if current is None or row["decided_at"] > current["decided_at"]:
                current = row
        else:
            expired.append(row)
    return current, expired


def record_decision(path, *, pair_id, tier, reviewer, reason_code, reason, kalshi_snapshot, polymarket_snapshot,
                    policy_version):
    if tier not in TIERS:
        raise ValueError("Unknown tier")
    if not all(isinstance(v, str) and v.strip() for v in (pair_id, reviewer, reason_code, reason,
                                                          kalshi_snapshot, polymarket_snapshot)):
        raise ValueError("A human decision needs a pair, reviewer, reason code, reason and both snapshot hashes")
    rows = load_decisions(path)
    row = {"pair_id": pair_id, "tier": tier, "reviewer": reviewer, "reason_code": reason_code, "reason": reason,
           "kalshi_snapshot": kalshi_snapshot, "polymarket_snapshot": polymarket_snapshot,
           "policy_version": policy_version, "decided_at": _now()}
    rows.append(row)  # Decisions are appended, never edited in place.
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n")
    return row


def _now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


# Decision contract -------------------------------------------------------------------------

def contract(result, policy, *, agent_version, decided_by, decision, size_cap, template_key=None):
    """The A8 record monitoring consumes."""
    snapshots = result.get("snapshots") or {}
    findings = result.get("findings") or []
    questions = {}
    for finding in findings:
        if finding.get("key") and finding.get("tier") in ("Material", "Blocking"):
            questions.setdefault(finding["key"], {"key": finding["key"], "check": finding["check"],
                                                  "question": finding.get("reason")})
    markets = result.get("markets") or {}
    # For monitoring's staleness check: the catalog rules hash the collector recomputes on every
    # refresh. A different current hash means the decision no longer describes the market.
    catalog_rules = {
        venue: {"market_uid": (markets.get(side) or {}).get("market_id"),
                "rules_hash": (snapshots.get(venue) or {}).get("catalog_rules_hash")}
        for venue, side in (("kalshi", "kalshi"), ("polyus", "polymarket"))
    }
    return {
        "pair_id": result["pair_id"], "tier": result.get("tier"), "decision": decision, "size_cap": size_cap,
        "findings": [{key: finding.get(key) for key in ("check", "tier", "reason", "key")} for finding in findings],
        "questions": list(questions.values()), "template_key": template_key,
        "kalshi_snapshot": (snapshots.get("kalshi") or {}).get("snapshot_hash"),
        "polymarket_snapshot": (snapshots.get("polyus") or {}).get("snapshot_hash"),
        "policy_version": policy["version"], "agent_version": agent_version,
        "decided_at": _now(), "decided_by": decided_by, "catalog_rules": catalog_rules,
    }


def stale_contracts(contracts, catalog_rows):
    """Contracts whose markets' current catalog rules hash differs from the decision's.

    catalog_rows maps market_uid to its current rules_hash. A market missing from the catalog, or
    a decision without a hash, is reported too: it cannot be confirmed current. Linked product terms
    are not in the catalog hash, so a terms-only change needs a fresh snapshot to be seen."""
    stale = []
    for contract in contracts:
        for venue, entry in (contract.get("catalog_rules") or {}).items():
            uid, decided = entry.get("market_uid"), entry.get("rules_hash")
            current = catalog_rows.get(uid)
            if decided is None or current is None or current != decided:
                stale.append({"pair_id": contract["pair_id"], "venue": venue, "market_uid": uid,
                              "decided_rules_hash": decided, "current_rules_hash": current,
                              "reason": ("not in the current catalog" if current is None else
                                         "no catalog hash recorded" if decided is None else "rules changed")})
    return stale
