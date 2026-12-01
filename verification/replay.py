"""Replay outcome verification on the saved US workbook snapshots."""

import argparse
import json
from collections import Counter
from pathlib import Path

from judge import core

from .outcome import verify_pair
from .snapshots import _write_json


def _load_leg(root, row, side):
    path = (root / row[f"{side}_snapshot"]).resolve()
    if not path.is_relative_to(root):
        raise ValueError("Snapshot path is outside the manifest directory")
    snapshot = json.loads(path.read_text())
    for key in ("rules_hash", "snapshot_hash"):
        if snapshot[key] != row[f"{side}_{key}"]:
            raise ValueError(f"{row['pair_id']} {side} {key} does not match the manifest")
    return snapshot


def replay(manifest, *, model, call=None, split=None, pair_ids=()):
    manifest = manifest.resolve()
    dataset = json.loads(manifest.read_text())
    if dataset.get("schema_version") != 1:
        raise ValueError("Unsupported snapshot manifest version")
    selected = set(pair_ids)
    rows = [row for row in dataset["pairs"] if (split is None or row["split"] == split)
            and (not selected or row["pair_id"] in selected)]
    missing_ids = selected - {row["pair_id"] for row in rows}
    if missing_ids:
        raise ValueError(f"Unknown pair IDs for this split: {', '.join(sorted(missing_ids))}")
    cache = {}
    results = []
    for row in rows:
        record = {key: row[key] for key in ("pair_id", "pair_no", "split", "status")}
        record["expected_outcome_verifier"] = row.get("expected_outcome_verifier")
        if row["status"] != "frozen":
            results.append({**record, "errors": row["errors"]})
            continue
        legs = [_load_leg(manifest.parent, row, side) for side in ("kalshi", "polyus")]
        verification = verify_pair(row, *legs, model=model, call=call, cache=cache)
        results.append({**record, "status": "verified", "outcome_verification": verification})
    verdicts = Counter(row["outcome_verification"]["passed"] for row in results if row["status"] == "verified")
    return {
        "manifest": str(manifest), "mode": "literal_and_llm" if call is not None else "literal_only",
        "coverage": {"selected": len(rows), "verified": sum(verdicts.values()),
                     "snapshot_missing": [row["pair_id"] for row in results if row["status"] == "snapshot_missing"],
                     "snapshot_errors": [row["pair_id"] for row in results if row["status"] == "snapshot_error"]},
        "outcomes": {"pass": verdicts[True], "fail": verdicts[False], "unverified": verdicts[None]},
        "results": results,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--split", choices=("dev", "heldout"))
    parser.add_argument("--pair", action="append", default=[], help="Workbook pair ID, for example US50-29")
    parser.add_argument("--model", default=core.MODEL)
    parser.add_argument("--use-llm", action="store_true", help="Also run quote-grounded extraction with OpenAI")
    args = parser.parse_args(argv)
    call = None
    if args.use_llm:
        client = core.openai_client()

        def call(model, system, payload, schema):
            return core.call_model(client, model, system, payload, schema)[0]

    try:
        report = replay(args.manifest, model=args.model, call=call, split=args.split, pair_ids=args.pair)
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Outcome verifier replay failed: {error}\n")
    if args.output:
        _write_json(args.output, report)
        print(json.dumps({key: report[key] for key in ("coverage", "outcomes")}, indent=2))
    else:
        print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
