"""Fetch and tier contract pairs, or score a report against human labels."""
import argparse
import csv
import hashlib
import json
import threading
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
from pathlib import Path
from urllib.parse import quote

import httpx

from collector.config import DATA, KALSHI_BASE, POLYUS_BASE

from . import core, sports, templates, tier_rules
from . import policy as policy_module
from .pairs import DIRECTIONS, _load_catalogs, _market_evidence

SIDES = ("kalshi", "polymarket")


def _documents(fields):
    documents = {}
    for key, value in fields.items():
        if isinstance(value, str) and value.strip():
            documents[key] = value
        elif isinstance(value, (list, dict)) and value:
            documents[key] = json.dumps(value, ensure_ascii=False, sort_keys=True)
    return documents


def kalshi_market(event_response, ticker, source_url):
    event = event_response["event"]
    if not source_url.startswith(KALSHI_BASE + "/") and not source_url.startswith(
        "https://api.elections.kalshi.com/trade-api/v2/"
    ):
        raise ValueError("Expected an official Kalshi event endpoint")
    market = next((row for row in event_response.get("markets", event.get("markets", []))
                   if row["ticker"] == ticker), None)
    if market is None:
        raise ValueError(f"{ticker} was not found in the Kalshi event")
    return {
        "venue": "kalshi", "market_id": ticker, "side": "Yes", "source_url": source_url,
        "market_title": market.get("title"), "trading_end": market.get("close_time"),
        "documents": _documents({
            "rules_primary": market.get("rules_primary"), "rules_secondary": market.get("rules_secondary"),
            "settlement_sources": market.get("settlement_sources") or event.get("settlement_sources"),
        }),
    }


def fetch_pair(pair, get):
    """Fetch exact selected Kalshi and Polymarket US contracts via public, read-only endpoints."""
    ticker = pair["kalshi_ticker"]
    event = pair["kalshi_event_ticker"]
    url = f"{KALSHI_BASE}/events/{quote(event, safe='')}"
    left = kalshi_market(get(url), ticker, url)
    slug = pair["polymarket_market_slug"]
    side = pair.get("polymarket_side", "Yes")
    if pair.get("polymarket_venue", "polymarket_us") != "polymarket_us" or side not in ("Yes", "No"):
        raise ValueError("Only Polymarket US contracts with a Yes or No side are supported")
    url = f"{POLYUS_BASE}/v1/market/slug/{quote(slug, safe='')}"
    response = get(url)
    market = response.get("market", response)
    if market.get("slug") != slug:
        raise ValueError(f"Polymarket US response did not match {slug}")
    return left, {
        "venue": venue, "market_id": slug, "side": side, "source_url": url,
        "market_title": market.get("title"), "trading_end": market.get("endDate"),
        "documents": _documents({
            "description": market.get("description"),
            "resolutionSource": market.get("resolutionSource"),
        }),
    }


def catalog_pair(pair, catalogs):
    result = []
    for side, uid_key, venue in (
        ("kalshi", "kalshi_market_uid", "kalshi"), ("polyus", "polyus_market_uid", "polymarket_us"),
    ):
        uid = pair[uid_key]
        if not uid.startswith("KALSHI:" if side == "kalshi" else "POLYUS:"):
            raise ValueError(f"Unexpected catalog venue for {uid}")
        row = catalogs.get(uid)
        if row is None:
            raise ValueError(f"Missing catalog market {uid}")
        expected_hash = pair.get("kalshi_rules_hash" if side == "kalshi" else "polyus_rules_hash")
        if expected_hash and expected_hash != row.get("rules_hash"):
            raise ValueError(f"Rules changed since proposal for {uid}")
        evidence = _market_evidence(row, side)
        result.append({
            "venue": venue, "market_id": uid, "side": "Yes", "source_url": row.get("market_url"),
            "market_title": row.get("market_title"), "trading_end": row.get("close_time_ms"),
            "documents": _documents(evidence["rules"]),
        })
    return tuple(result)


def _market_inputs(pair, catalogs, get):
    if "markets" in pair:
        left, right = (pair["markets"][side] for side in SIDES)
    elif "kalshi_market_uid" in pair:
        left, right = catalog_pair(pair, catalogs)
    else:
        left, right = fetch_pair(pair, get)
    if left["venue"] != "kalshi" or right["venue"] != "polymarket_us":
        raise ValueError("Expected a Kalshi contract and a Polymarket US contract")
    for market in (left, right):
        source = market["documents"]
        primary = "rules_primary" if market["venue"] == "kalshi" else "description"
        if not isinstance(source, dict) or not isinstance(source.get(primary), str) or not source[primary].strip():
            raise ValueError(f"Missing primary settlement rules for {market['market_id']}")
    return left, right


def _snapshot_market(snapshot):
    return {
        "venue": snapshot["venue"], "market_id": snapshot["market_uid"], "side": "Yes",
        "market_title": snapshot["market_title"], "source_url": snapshot["source_url"],
        "trading_end": snapshot.get("trading_end"), "documents": snapshot["documents"],
    }


def _snapshot_findings(pair, snapshots):
    findings = []
    for venue, snapshot in snapshots.items():
        if snapshot.get("terms_missing"):
            findings.append({
                "check": "terms_missing", "tier": "Material",
                "reason": f"Referenced product terms could not be frozen for {venue}.",
                "evidence": snapshot.get("terms", []),
            })
        proposed_hash = pair.get(f"{venue}_rules_hash")
        captured_hash = snapshot.get("catalog_rules_hash")
        changed = [item for item in snapshot.get("findings", []) if item.get("code") == "catalog_rules_changed"]
        if changed or proposed_hash and proposed_hash != captured_hash:
            findings.append({
                "check": "stale_proposal", "tier": "Material",
                "reason": f"Captured {venue} rules differ from the proposal. Refresh the proposal.",
                "evidence": {"proposed": proposed_hash, "captured": captured_hash, "findings": changed},
            })
        conflicts = [item for item in snapshot.get("findings", [])
                     if item.get("code") in ("scheduled_time_conflict", "conflicting_timing")]
        if conflicts:
            findings.append({
                "check": "conflicting_timing", "tier": "Material",
                "reason": f"Captured {venue} rule text and API schedule disagree.", "evidence": conflicts,
            })
    return findings


def _outcome_finding(verification, policy=None):
    tier, reason = policy_module.outcome_tier(verification, policy or policy_module.load())
    if tier is None:
        return []
    return [{"check": "outcome_verification", "tier": tier, "reason": reason,
             "evidence": [check for check in verification["checks"] if check["status"] != "pass"]}]


def agent_version():
    from verification.outcome import VERSION as verifier

    return f"{tier_rules.EXTRACTION_VERSION}+{tier_rules.JUDGE_VERSION}+{verifier}"


def _finalize(result, policy, decisions):
    """Apply a current human decision and the shared policy; attach the decision contract."""
    snapshots = result.get("snapshots") or {}
    kalshi_hash = (snapshots.get("kalshi") or {}).get("snapshot_hash")
    polyus_hash = (snapshots.get("polyus") or {}).get("snapshot_hash")
    human, expired = policy_module.human_decision(decisions, result["pair_id"], kalshi_hash, polyus_hash)
    if expired:
        result["expired_human_decisions"] = expired  # Either snapshot changed since the decision.
    tier, decided_by = result.get("tier"), "judge" if result.get("status") == "reviewed" else "code"
    if human:
        result["reviewed_tier"] = tier
        tier, decided_by = human["tier"], "human"
        result.update({"tier": tier, "human_decision": human})
    why = None
    if tier == "Blocking":
        decision, cap = "excluded", None
    elif tier is None or (result.get("status") != "reviewed" and not human):
        decision, cap, why = "hold", None, "The review is not complete."
    else:
        decision, cap, why = policy_module.decide(tier, policy)
        verification = result.get("outcome_verification") or {}
        outcome, _ = policy_module.outcome_tier(verification, policy) if verification else ("Material", None)
        if decision in ("eligible", "eligible_capped") and outcome not in (None, "Equivalent", "Minor") and not human:
            decision, cap, why = "hold", None, "Eligibility needs a passing outcome verification."
    result.update({"eligibility": decision, "size_cap": cap, "decided_by": decided_by})
    if why:
        result["decision_reason"] = why
    result["contract"] = policy_module.contract(result, policy, agent_version=agent_version(),
                                                decided_by=decided_by, decision=decision, size_cap=cap,
                                                template_key=result.get("template_key"))
    return result


def _manifest_rows(args):
    from verification.replay import _load_leg

    manifest = args.manifest.resolve()
    dataset = json.loads(manifest.read_text())
    if args.split == "heldout" and not args.allow_heldout:
        raise ValueError("Held-out pairs need --allow-heldout")
    wanted = set(getattr(args, "pair", None) or ())
    rows = [row for row in dataset["pairs"] if row["split"] == args.split and (not wanted or row["pair_id"] in wanted)]
    if wanted - {row["pair_id"] for row in rows}:
        raise ValueError("Unknown pair IDs for this split")
    outcomes = {}
    if args.outcomes is not None:
        outcomes = {row["pair_id"]: row.get("outcome_verification")
                    for row in json.loads(args.outcomes.read_text())["results"]}
    frozen = {}
    for row in rows:
        if row["status"] == "frozen":
            frozen[row["pair_id"]] = {side: _load_leg(manifest.parent, row, side) for side in ("kalshi", "polyus")}
        if outcomes.get(row["pair_id"]):
            row["outcome_verification"] = outcomes[row["pair_id"]]
        # The manifest's hashes identify the frozen snapshots, not a proposal; a catalog-hash
        # comparison against them would always differ.
        row.pop("kalshi_rules_hash", None)
        row.pop("polyus_rules_hash", None)
    return rows, frozen


def _pairs(path):
    rows = json.loads(path.read_text())
    if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
        raise ValueError("Expected a JSON array of pairs")
    ids = [str(row["pair_id"]).strip() for row in rows]
    if not all(ids) or len(ids) != len(set(ids)):
        raise ValueError("Pair IDs must be nonempty and unique")
    return [{**row, "pair_id": pair_id} for row, pair_id in zip(rows, ids)]


def _write(path, result):
    if path is None:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write a complete report before publishing it.
    from tempfile import NamedTemporaryFile

    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as stream:
        tmp = Path(stream.name)
        try:
            json.dump(result, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        except BaseException:
            tmp.unlink(missing_ok=True)
            raise
    tmp.replace(path)


def run(args):
    manifest = getattr(args, "manifest", None)
    frozen_legs = {}
    if manifest is not None:
        rows, frozen_legs = _manifest_rows(args)
        rows = rows[:args.limit]
    else:
        rows = _pairs(args.pairs)[:args.limit]
    if args.cache:
        args.cache.parent.mkdir(parents=True, exist_ok=True)
    policy = policy_module.load(getattr(args, "policy", None) or policy_module.POLICY_PATH)
    decisions = policy_module.load_decisions(getattr(args, "decisions", None))
    sports_statuses = sports.load_statuses()
    snapshot_output = getattr(args, "snapshot_output", None)
    reviewed_frozen = snapshot_output is not None or manifest is not None
    archive = None
    if reviewed_frozen:
        from verification.outcome import is_current, verify_pair
        from verification.snapshots import freeze_pair, load_archive, write_snapshot
    if snapshot_output is not None:
        from verification.outcome import is_current, verify_pair
        from verification.snapshots import freeze_pair, load_archive, write_snapshot

        if any("kalshi_market_uid" not in row or "polyus_market_uid" not in row for row in rows):
            raise ValueError("Snapshot verification requires T2 market IDs for both venues")
        if getattr(args, "snapshot_archive", None) is not None:
            uids = {row[key] for row in rows for key in ("kalshi_market_uid", "polyus_market_uid")}
            archive = load_archive(args.snapshot_archive, uids)
    catalogs = {} if manifest is not None else _load_catalogs(
        [row for row in rows if "kalshi_market_uid" in row and "markets" not in row], args.catalog_dir)
    client, client_lock = None, threading.Lock()
    template_locks, locks_lock = {}, threading.Lock()

    def call(model, system, payload, schema):
        nonlocal client
        with client_lock:
            if client is None:
                client = core.openai_client()
        from openai import AuthenticationError, OpenAIError

        try:
            return core.call_model(client, model, system, payload, schema)[0]
        except AuthenticationError as error:
            raise SystemExit("OpenAI rejected the configured API credential.") from error
        except OpenAIError as error:
            raise ValueError(f"Model call failed ({type(error).__name__})") from error

    with httpx.Client(timeout=20) as http:
        responses, terms_cache, verifier_cache = {}, {}, {}

        def get(url):
            if url not in responses:
                response = http.get(url)
                response.raise_for_status()
                responses[url] = response.json()
            return responses[url]

        def prepare(pair):
            """Freeze or load the evidence and verify the outcome. Returns a finished result, or the
            inputs for the rules review."""
            header = {"pair_id": pair["pair_id"], "category": pair.get("category")}
            evidence_findings = []
            try:
                direction = DIRECTIONS[pair.get("relationship", "identical")]
                if not reviewed_frozen:
                    left, right = _market_inputs(pair, catalogs, get)
                else:
                    if manifest is not None:
                        bundle = {**frozen_legs.get(pair["pair_id"], dict.fromkeys(("kalshi", "polyus"))),
                                  "errors": pair.get("errors") or {}}
                    else:
                        bundle = freeze_pair(pair, archive=archive, catalogs=catalogs, client=http, terms=terms_cache)
                    snapshots = {venue: bundle[venue] for venue in ("kalshi", "polyus") if bundle[venue] is not None}
                    header["snapshots"] = {
                        venue: {"path": (pair[f"{venue}_snapshot"] if manifest is not None
                                         else write_snapshot(snapshot_output, snapshot)),
                                "snapshot_hash": snapshot["snapshot_hash"], "rules_hash": snapshot["rules_hash"],
                                "catalog_rules_hash": snapshot.get("catalog_rules_hash")}
                        for venue, snapshot in snapshots.items()
                    }
                    if len(snapshots) != 2:
                        errors = bundle["errors"]
                        codes = {error["code"] for error in errors.values()}
                        status = "snapshot_missing" if codes == {"snapshot_missing"} else "snapshot_error"
                        return _finalize({**header, "status": status, "tier": None, "needs_human": True,
                                          "snapshot_errors": errors}, policy, decisions)
                    kalshi, polyus = snapshots["kalshi"], snapshots["polyus"]
                    left, right = _snapshot_market(kalshi), _snapshot_market(polyus)
                    header["template_key"] = templates.template_key(kalshi, polyus, direction)[0]
                    header["template_group"] = templates.template_key(kalshi, polyus, "any")[0]
                    evidence_findings = _snapshot_findings(pair, snapshots)
                    if not args.fetch_only:
                        verification = pair.get("outcome_verification")
                        if not isinstance(verification, dict) or not is_current(verification, pair, kalshi, polyus):
                            # The regex and API reading first; the model only when that cannot verify everything.
                            verification = verify_pair(pair, kalshi, polyus, model=args.model, call=None,
                                                       cache=verifier_cache)
                            if verification["passed"] is not True and not args.code_only:
                                verification = verify_pair(pair, kalshi, polyus, model=args.model, call=call,
                                                           cache=verifier_cache)
                        if not is_current(verification, pair, kalshi, polyus):
                            raise ValueError("Outcome verification is not current for these snapshots")
                        header["outcome_verification"] = verification
                        evidence_findings.extend(_outcome_finding(verification, policy))
                frozen = {"kalshi": left, "polymarket": right}
                identity = ([record["snapshot_hash"] for record in header["snapshots"].values()]
                            if reviewed_frozen else frozen)
                header.update({
                    "relationship": pair.get("relationship", "identical"), "markets": frozen,
                    "evidence_id": hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest(),
                })
                if args.fetch_only:
                    return _done({**header, "status": "fetched"})
                verdict = sports.verdict(pair, sports_statuses)
                if verdict or pair.get("category") == "sports":
                    # The sports judge has already reviewed this template: use its verdict, no model call.
                    # A league ticker alone (an NBA futures market) is not enough: without a verdict it gets
                    # the rules review.
                    found = sports.finding(verdict, policy)
                    findings = [found] + evidence_findings
                    tier = tier_rules.max_tier(*(item["tier"] for item in findings))
                    return _done({**header, "status": "reviewed", "review_source": "sports_judge", "tier": tier,
                                  "code_tier": tier, "findings": findings,
                                  "needs_human": tier_rules.TIERS.index(tier) >= tier_rules.TIERS.index("Material")})
                return {"pair": pair, "header": header, "direction": direction, "left": left, "right": right,
                        "evidence_findings": evidence_findings}
            except (ValueError, KeyError, TypeError, httpx.HTTPError) as error:
                return _failed(header, error, evidence_findings)

        def _done(result):
            return _finalize(result, policy, decisions) if reviewed_frozen else result

        def _failed(header, error, evidence_findings):
            result = {**header, "status": "error", "tier": None, "needs_human": True, "error": str(error)}
            if evidence_findings:
                result.update({"findings": evidence_findings,
                               "tier": tier_rules.max_tier(*(item["tier"] for item in evidence_findings))})
            return _done(result)

        def example(item):
            return {"direction": item["direction"], "kalshi": item["left"], "polymarket": item["right"],
                    "template_key": item["header"].get("template_key"),
                    "outcome_verification": item["header"].get("outcome_verification"),
                    "evidence_findings": item["evidence_findings"]}

        def review(item, siblings):
            header = item["header"]
            key = header.get("template_group") or header.get("template_key")
            with locks_lock:
                lock = template_locks.setdefault(key, threading.Lock()) if key else threading.Lock()
            try:
                with lock:  # Pairs of one template wait for its first review, then reuse it.
                    result = {**header, **tier_rules.judge_pair(
                        item["left"], item["right"], direction=item["direction"], model=args.model, cache=args.cache,
                        call=call, code_only=args.code_only, outcome_verification=header.get("outcome_verification"),
                        evidence_findings=item["evidence_findings"], second_model=getattr(args, "second_model", None),
                        policy=policy, template_key=header.get("template_key"),
                        siblings=[example(s) for s in siblings])}
            except (ValueError, KeyError, TypeError, httpx.HTTPError) as error:
                return _failed(header, error, item["evidence_findings"])
            return _done(result)

        workers = max(1, getattr(args, "workers", 1) or 1)
        with ThreadPoolExecutor(max_workers=workers) as pool:
            prepared = list(pool.map(prepare, rows))  # Results keep the input order.
            pending = [item for item in prepared if isinstance(item, dict) and "pair" in item]
            # One example per direction for each template group, so one call covers both directions.
            leads = {}
            for item in pending:
                group = item["header"].get("template_group")
                if group:
                    leads.setdefault(group, {}).setdefault(item["direction"], item)
            reviewed = list(pool.map(
                lambda item: review(item, [s for d, s in leads.get(item["header"].get("template_group"), {}).items()
                                           if d != item["direction"]]), pending))
        by_id = {id(item): result for item, result in zip(pending, reviewed)}
        results = [by_id.get(id(item), item) for item in prepared]
    _write(args.output, results)
    contracts = getattr(args, "contracts", None)
    if contracts is not None:
        contracts.parent.mkdir(parents=True, exist_ok=True)
        contracts.write_text("".join(json.dumps(r["contract"], ensure_ascii=False) + "\n"
                                     for r in results if "contract" in r))


def score_rows(labels, predictions, notes=None):
    """Score reviewer tiers only; report unscored positives separately."""
    ids = [str(row["pair_id"]) for row in predictions]
    if len(ids) != len(set(ids)):
        raise ValueError("Predictions contain duplicate pair IDs")
    by_id = dict(zip(ids, predictions))
    matrix = {actual: dict.fromkeys(tier_rules.TIERS, 0) for actual in tier_rules.TIERS}
    missed = []
    unscored = []
    scored = 0
    positives = 0
    true_positives = 0
    positive_labels = {"Material", "Blocking"}
    unscored_positive = 0
    snapshot_missing = [pair_id for pair_id, row in by_id.items() if row.get("status") == "snapshot_missing"]
    for pair_id, label in labels.items():
        row = by_id.get(pair_id, {})
        if row.get("status") == "snapshot_missing":
            continue
        predicted = row.get("tier")
        if predicted not in tier_rules.TIERS or row.get("status") == "incomplete":
            unscored.append(pair_id)
            unscored_positive += label in positive_labels
            continue
        matrix[label][predicted] += 1
        scored += 1
        if label in positive_labels:
            positives += 1
            true_positives += predicted in positive_labels
            if predicted not in positive_labels:
                missed.append({
                    "pair_id": pair_id, "human_tier": label, "predicted_tier": predicted,
                    "checks_triggered": [finding["check"] for finding in row.get("findings", [])],
                    "reviewer_note": (notes or {}).get(pair_id),
                })
    return {
        "status": "no_human_labels" if not labels else "scored" if scored else "no_scored_predictions",
        "human_labeled": len(labels), "scored": scored, "unscored_pair_ids": unscored,
        "snapshot_missing_pair_ids": snapshot_missing,
        "unscored_material_or_blocking": unscored_positive, "confusion_matrix": matrix,
        "material_or_blocking_recall": (
            true_positives / (positives + unscored_positive) if positives + unscored_positive else None
        ),
        "material_or_blocking_caught": true_positives, "material_or_blocking_scored": positives,
        "misses": missed,
    }


def read_labels(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        header = stream.readline()
        stream.seek(0)
        rows = csv.DictReader(stream, delimiter="\t" if "\t" in header else ",")
        if "Your tier" not in (rows.fieldnames or []) or not {"#", "pair_id"}.intersection(rows.fieldnames or []):
            raise ValueError("Labels need a # or pair_id column and a Your tier column")
        labels, notes = {}, {}
        for row in rows:
            label = (row["Your tier"] or "").strip().title()
            if not label:
                continue
            pair_id = (row.get("pair_id") or row.get("#") or "").strip()
            if label not in tier_rules.TIERS or not pair_id or pair_id in labels:
                raise ValueError(f"Invalid or duplicate human label for pair {pair_id!r}")
            labels[pair_id] = label
            notes[pair_id] = (row.get("Your notes") or "").strip() or None
        return labels, notes


def main(argv=None):
    parser = argparse.ArgumentParser(prog="judge tier", description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    review = commands.add_parser("run")
    sources = review.add_mutually_exclusive_group(required=True)
    sources.add_argument("--pairs", type=Path)
    sources.add_argument("--manifest", type=Path, help="Review frozen snapshots from a verification manifest")
    review.add_argument("--split", choices=("dev", "heldout", "new"), help="Manifest split to review")
    review.add_argument("--allow-heldout", action="store_true", help="Required to review held-out pairs")
    review.add_argument("--pair", action="append", help="Review only these manifest pair IDs")
    review.add_argument("--outcomes", type=Path, help="Saved outcome verification for the manifest")
    review.add_argument("--policy", type=Path, default=policy_module.POLICY_PATH)
    review.add_argument("--decisions", type=Path, default=DATA / "judge" / "human-decisions.json")
    review.add_argument("--contracts", type=Path, help="Write one decision contract per line (spec A8)")
    review.add_argument("--catalog-dir", type=Path)
    review.add_argument("--snapshot-output", type=Path,
                        help="Freeze US market evidence here and verify outcomes before reviewing the rules")
    review.add_argument("--snapshot-archive", type=Path,
                        help="Prefer matching market records from this collector raw archive")
    review.add_argument("--output", type=Path)
    review.add_argument("--model", default=core.MODEL)
    review.add_argument("--second-model", help="Model for the second extraction slot (default: --model)")
    review.add_argument("--cache", type=Path, default=DATA / "judge" / "tier-extractions.sqlite3")
    review.add_argument("--limit", type=int)
    review.add_argument("--workers", type=int, default=1, help="Pairs reviewed in parallel")
    modes = review.add_mutually_exclusive_group()
    modes.add_argument("--fetch-only", action="store_true")
    modes.add_argument("--code-only", action="store_true", help="Extract fields and report the code-only tier")
    decide = commands.add_parser("decide", help="Record a human tier bound to both snapshot hashes")
    decide.add_argument("--report", type=Path, required=True, help="A run report that contains the pair")
    decide.add_argument("--pair", required=True)
    decide.add_argument("--tier", required=True, choices=tier_rules.TIERS)
    decide.add_argument("--reviewer", required=True)
    decide.add_argument("--reason-code", required=True)
    decide.add_argument("--reason", required=True)
    decide.add_argument("--decisions", type=Path, default=DATA / "judge" / "human-decisions.json")
    decide.add_argument("--policy", type=Path, default=policy_module.POLICY_PATH)
    stale = commands.add_parser("stale", help="List decisions whose markets' rules changed in the catalog")
    stale.add_argument("--contracts", type=Path, required=True, help="Decision contracts, one JSON per line")
    stale.add_argument("--catalog-dir", type=Path, default=DATA / "market_catalog" / "current")
    stale.add_argument("--output", type=Path)
    evaluator = commands.add_parser("score")
    evaluator.add_argument("--labels", type=Path, required=True)
    evaluator.add_argument("--predictions", type=Path, required=True)
    evaluator.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "decide":
            row = next((r for r in _pairs(args.report) if r["pair_id"] == args.pair), None)
            snapshots = (row or {}).get("snapshots") or {}
            if not all((snapshots.get(v) or {}).get("snapshot_hash") for v in ("kalshi", "polyus")):
                raise ValueError("The report has no snapshot hashes for that pair")
            print(json.dumps(policy_module.record_decision(
                args.decisions, pair_id=args.pair, tier=args.tier, reviewer=args.reviewer,
                reason_code=args.reason_code, reason=args.reason,
                kalshi_snapshot=snapshots["kalshi"]["snapshot_hash"],
                polymarket_snapshot=snapshots["polyus"]["snapshot_hash"],
                policy_version=policy_module.load(args.policy)["version"]), indent=2))
            return
        if args.command == "stale":
            contracts = [json.loads(line) for line in args.contracts.read_text().splitlines() if line.strip()]
            uids = {entry["market_uid"] for c in contracts for entry in (c.get("catalog_rules") or {}).values()
                    if entry.get("market_uid")}
            import pyarrow.parquet as pq

            current = {}
            for platform in ("KALSHI", "POLYUS"):
                table = pq.read_table(args.catalog_dir / f"{platform}.parquet", columns=["market_uid", "rules_hash"],
                                      filters=[("market_uid", "in", sorted(uids))])
                current.update({row["market_uid"]: row["rules_hash"] for row in table.to_pylist()})
            stale_rows = policy_module.stale_contracts(contracts, current)
            _write(args.output, {"checked": len(contracts), "stale_pairs": sorted({r["pair_id"] for r in stale_rows}),
                                 "stale": stale_rows})
            return
        if args.command == "score":
            labels, notes = read_labels(args.labels)
            report = score_rows(labels, _pairs(args.predictions), notes)
            _write(args.output, report)
        else:
            if args.limit is not None and args.limit < 1:
                raise ValueError("--limit must be positive")
            if args.snapshot_archive is not None and args.snapshot_output is None:
                raise ValueError("--snapshot-archive requires --snapshot-output")
            if args.manifest is not None and (args.split is None or args.snapshot_output is not None):
                raise ValueError("--manifest needs --split and reviews frozen snapshots only")
            run(args)
    except (OSError, TypeError, KeyError, ValueError) as error:
        parser.error(str(error))
