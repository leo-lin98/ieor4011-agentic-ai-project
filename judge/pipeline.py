"""Run bounded non-sports retrieval and rule review from one command.

--engine combined (default): embeddings -> match_review (one call per event pair, code checks, search agent).
--engine proposer: embeddings -> proposer -> outcome verifier -> tier judge (the earlier three-step review)."""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from collector.config import DATA, ROOT
from proposer.config import CANDIDATES_SENT
from proposer.config import MODEL as MATCH_REVIEW_MODEL
from verification.outcome import SOURCE as VERIFIER_SOURCE

from . import core

# Keep Leo's existing CLI and T2 adapter. Point their outputs at this run so the
# sports refresh loop and earlier proposal runs can keep using their own data.
PROPOSER_ENTRY = """
from pathlib import Path
import sys
from collector import flags
from proposer import config
from proposer.__main__ import main
run = Path(sys.argv[1])
flags.FLAGS_PATH = run / "match_flags.parquet"
config.PROPOSALS_DIR = run / "proposals"
main(sys.argv[2:])
"""
REVIEW_SOURCES = ("proposer", VERIFIER_SOURCE)


def _snapshot_inputs(data, run, queries):
    import pyarrow.parquet as pq

    from embeddings.prepare import build_events
    from embeddings.search import configs, scope_events

    # Freeze complete events so validation and retrieval see the same category evidence.
    snapshot = run / "profiles.parquet"
    shutil.copyfile(data / "market_profiles" / "market_profiles.parquet", snapshot)
    profiles = pq.read_table(snapshot, columns=["platform", "event_uid", "category"])
    events, _ = build_events(profiles.to_pylist())
    categories, _, _ = configs()
    non_sports, _ = scope_events(events, categories, "non-sports")
    available = {event["event_uid"] for event in non_sports if event["platform"] == "POLYUS"}
    if not available:
        raise ValueError("No categorized non-sports Polymarket US profiles are available")
    missing = sorted(set(queries) - available)
    if missing:
        raise ValueError(f"Expected non-sports Polymarket US events in the profiles: {', '.join(missing)}")

    catalog = run / "catalog"
    catalog.mkdir()
    for platform in ("KALSHI", "POLYUS"):
        file = f"{platform}.parquet"
        shutil.copyfile(data / "market_catalog" / "current" / file, catalog / file)


def _review_input(run):
    import pyarrow.parquet as pq

    flags = run / "match_flags.parquet"
    rows = pq.read_table(flags, filters=[("source", "in", REVIEW_SOURCES)]).to_pylist() if flags.exists() else []
    path = run / "pairs.json"
    path.write_text(json.dumps(rows, indent=2) + "\n")
    return path


def _record_outcome(run, report_path):
    """Store verification on this run's T2 flags without activating order-book collection."""
    import pyarrow as pa
    import pyarrow.parquet as pq

    from collector.util import now_ms

    reports = {row["pair_id"]: row for row in json.loads(report_path.read_text()) if "outcome_verification" in row}
    if not reports:
        return
    flags = run / "match_flags.parquet"
    table = pq.read_table(flags)
    rows = table.to_pylist()
    for row in rows:
        result = reports.get(row["pair_id"])
        if result is None or row["source"] not in REVIEW_SOURCES:
            continue
        verification = result["outcome_verification"]
        if verification["pair_id"] != row["pair_id"] or verification["relationship"] != row["relationship"]:
            raise ValueError(f"Outcome verification does not match the run-local pair {row['pair_id']}")
        row.update({
            "numeric_checks_passed": verification["passed"],
            "source": VERIFIER_SOURCE,
            "rules_review_status": result["eligibility"],
            "judge_verdict": result["tier"],
            "updated_ts": now_ms(),
            "is_active": False,
        })
    pending = flags.with_suffix(".pending")
    try:
        pq.write_table(pa.Table.from_pylist(rows, schema=table.schema), pending, compression="zstd")
        pending.replace(flags)
    finally:
        pending.unlink(missing_ok=True)


def run_pipeline(args):
    proposer = args.proposer_root.resolve()
    data = args.data_dir.resolve() if args.data_dir else proposer / "data"
    cache = args.cache.resolve() if args.cache else DATA / "embeddings" / "pipeline-events.sqlite3"
    for entry in ("embeddings/embed.py", "proposer/__main__.py"):
        if not (proposer / entry).is_file():
            raise ValueError(f"{entry} is missing. Set --proposer-root to an integration checkout.")
    if not args.dry_run and not os.environ.get("OPENAI_API_KEY"):
        raise ValueError("Export OPENAI_API_KEY in this terminal before running the proposer and judge.")

    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    run = Path(tempfile.mkdtemp(prefix="run-", dir=output))
    print(f"Run directory: {run}", flush=True)
    if args.live:
        data = run / "live"
        refresh_env = {**os.environ, "IEOR_COLLECTOR_DATA_DIR": str(data)}
        subprocess.run([sys.executable, "-m", "collector", "catalog", "--no-stats-sweep"],
                       cwd=ROOT, env=refresh_env, check=True)
    _snapshot_inputs(data, run, args.query_id or [])
    cache.parent.mkdir(parents=True, exist_ok=True)
    candidates = run / "candidates.json"
    command = [
        sys.executable, "-m", "embeddings.embed", "--profiles", str(run / "profiles.parquet"),
        "--output", str(candidates), "--cache", str(cache), "--top-k", "10",
        "--query-platform", "POLYUS", "--scope", "non-sports", "--top-only",
        "--model", args.embedding_model,
    ]
    if args.query_id:
        for uid in args.query_id:
            command.extend(["--query-id", uid])
    elif not getattr(args, "all_queries", False):
        command.extend(["--queries", str(args.queries or 3)])
    subprocess.run(command, cwd=proposer, check=True)
    if args.dry_run:
        print(f"Retrieval complete: {candidates}")
        return run

    if args.engine == "combined":
        # One structured call per event pair, code checks, search agent for exceptional risks (match_review/README.md).
        # Writes match_flags.parquet and reviews.json into this run folder in the layout nonsports.flag reads.
        subprocess.run([
            sys.executable, "-m", "match_review", "run", "--candidates", str(candidates), "--run-dir", str(run),
            "--candidates-per-query", str(args.candidate_limit), "--model", args.review_model,
        ], cwd=ROOT, check=True)
        print(f"Rules review complete: {run / 'reviews.json'}")
        return run

    subprocess.run([
        sys.executable, "-c", PROPOSER_ENTRY, str(run), "--candidates", str(candidates),
        "--concurrency", str(args.concurrency), "--candidate-limit", str(args.candidate_limit),
    ], cwd=proposer, check=True)
    pairs = _review_input(run)
    report = run / "reviews.json"
    pending = run / "reviews.pending"
    tier_mode = args.tier or (args.live and not args.structured)
    if tier_mode:
        command = [sys.executable, "-m", "judge", "tier", "run", "--pairs", str(pairs), "--snapshot-output", str(run),
                   "--workers", str(args.concurrency)]
        if (data / "raw").is_dir():
            command.extend(["--snapshot-archive", str(data / "raw")])
    else:
        command = [sys.executable, "-m", "judge", "pairs", "--input", str(pairs)]
        if args.structured:
            command.append("--structured")
        if args.check_order:
            command.append("--check-order")
    command.extend(["--catalog-dir", str(run / "catalog"), "--model", args.judge_model])
    with pending.open("w") as stream:
        subprocess.run(command, cwd=ROOT, stdout=stream, check=True)
    if tier_mode:
        _record_outcome(run, pending)
    pending.replace(report)
    print(f"Rules review complete: {report}")
    return run


def main(argv=None):
    parser = argparse.ArgumentParser(prog="judge pipeline", description=__doc__)
    parser.add_argument("--proposer-root", type=Path, default=ROOT,
                        help="Checkout containing the integrated embeddings and proposer modules")
    parser.add_argument("--data-dir", type=Path,
                        help="Collector data directory. Defaults to data in the proposer checkout.")
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--query-id", action="append",
                           help="Polymarket US non-sports event UID. Repeat to select multiple events.")
    selection.add_argument("--queries", type=int,
                           help="Sample this many open non-sports Polymarket US events (default 3).")
    selection.add_argument("--all-queries", action="store_true",
                           help="Match every open non-sports Polymarket US event (the daily full-scope run on the box).")
    parser.add_argument("--live", action="store_true", help="Refresh both venue catalogs before matching open markets.")
    parser.add_argument("--output-dir", type=Path, default=DATA / "non_sports_runs")
    parser.add_argument("--cache", type=Path, help="Optional existing embeddings cache")
    parser.add_argument("--embedding-model", default="google/embeddinggemma-300m")
    parser.add_argument("--judge-model", default=core.MODEL)
    parser.add_argument("--engine", choices=("combined", "proposer"), default="combined",
                        help="combined (default since 2026-12-04): match_review, one call per event pair with code checks "
                             "and the search agent; proposer: the earlier proposer -> outcome verifier -> tier judge")
    parser.add_argument("--review-model", default=MATCH_REVIEW_MODEL, help="model for --engine combined")
    parser.add_argument("--concurrency", type=int, default=2)
    parser.add_argument("--candidate-limit", type=int, default=CANDIDATES_SENT,
                        help="Maximum retrieved candidates sent per query (default %(default)s, up to 10 available)")
    judge_mode = parser.add_mutually_exclusive_group()
    judge_mode.add_argument("--structured", action="store_true", help="Use fixed-scenario payout comparison")
    judge_mode.add_argument("--tier", action="store_true",
                            help="Freeze rules, verify outcomes, and assign settlement-risk tiers (default for --live)")
    parser.add_argument("--check-order", action="store_true", help="Reassess the same scenarios in reverse venue order")
    parser.add_argument("--dry-run", action="store_true", help="Run retrieval without calling OpenAI")
    args = parser.parse_args(argv)
    if args.concurrency < 1 or (args.queries is not None and args.queries < 1):
        parser.error("--concurrency and --queries must be positive")
    if args.candidate_limit < 1:
        parser.error("--candidate-limit must be positive")
    if args.live and args.data_dir:
        parser.error("--live refreshes its own data directory")
    if args.check_order and not args.structured:
        parser.error("--check-order requires --structured")
    if args.engine == "combined" and (args.structured or args.tier or args.check_order):
        parser.error("--structured, --tier and --check-order apply to --engine proposer only")
    try:
        run_pipeline(args)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Pipeline failed: {error}\n")
