"""Use the sports judge's template verdicts for sports pairs instead of a second LLM review.

The sports flow (candidates/sports and `python -m judge sports ...`) judges each template pair once and
gives every pair a status: auto_confirmed, needs_template_review or template_rejected. This module
reads that status, read-only, and maps it onto the shared tier scale through
policy/settlement_risk.yaml (sports_mapping.to_shared). The rules review makes no model call for a
sports pair; the pair's own outcome verification and snapshot checks still apply.

The sports judge reads the market rules, not the linked product-terms PDFs, so a contingency that
appears only in the terms is not covered by its verdict.
"""
from pathlib import Path

from collector.config import DATA

STATUS_FIELDS = ("sports_status", "candidate_status", "status")
CANDIDATE_ROOT = DATA / "candidate_pairs" / "sports"


def load_statuses(root=CANDIDATE_ROOT):
    """{pair_id: {status, template_pair_id}} from every written candidate_pairs.parquet, if any."""
    found = {}
    root = Path(root)
    if not root.exists():
        return found
    import pyarrow.parquet as pq

    for path in sorted(root.rglob("candidate_pairs.parquet")):
        for row in pq.read_table(path, columns=["pair_id", "status", "template_pair_id"]).to_pylist():
            found[row["pair_id"]] = {"status": row["status"], "template_pair_id": row["template_pair_id"],
                                     "source": str(path)}
    return found


def verdict(pair, statuses):
    """The sports judge's status for a pair: from the pair row first, then the written outputs."""
    for field in STATUS_FIELDS:
        value = pair.get(field)
        if isinstance(value, str) and value in ("auto_confirmed", "needs_template_review", "template_rejected"):
            return {"status": value, "template_pair_id": pair.get("template_pair_id"), "source": f"pair.{field}"}
    pair_id = f"{pair.get('kalshi_market_uid')}__{pair.get('polyus_market_uid')}"
    return statuses.get(pair_id)


def finding(found, policy):
    """The shared-scale finding for a sports verdict, or a hold when there is none."""
    if not found:
        return {"check": "sports_verdict_missing", "tier": "Material",
                "reason": "No sports judge verdict for this pair; run the sports matcher and judge for its template."}
    tier = policy["sports_mapping"]["to_shared"].get(found["status"])
    if tier is None:
        return {"check": "sports_verdict_unknown", "tier": "Material",
                "reason": f"Unknown sports status {found['status']!r}."}
    return {"check": "sports_judge", "tier": tier, "evidence": found,
            "reason": f"Sports judge status {found['status']} (template {found.get('template_pair_id')})."}
