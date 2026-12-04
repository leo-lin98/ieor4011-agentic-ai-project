"""Test the non-sports handoff using real Parquet and simulated model calls."""
import argparse
import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pyarrow as pa
import pyarrow.parquet as pq

from collector.schemas import MATCH_FLAGS
from judge.pipeline import VERIFIER_SOURCE, _record_outcome, _review_input, _snapshot_inputs, run_pipeline


class JudgePipelineTests(unittest.TestCase):
    def test_outcome_record_preserves_manual_flags_and_includes_verified_pairs_in_handoff(self):
        with tempfile.TemporaryDirectory() as temp:
            run = Path(temp)
            flags = run / "match_flags.parquet"
            pq.write_table(pa.Table.from_pylist([
                {"pair_id": "new", "source": "proposer", "relationship": "complementary", "is_active": False},
                {"pair_id": "manual", "source": "manual", "relationship": "identical", "is_active": True},
            ], schema=MATCH_FLAGS), flags)
            report = run / "reviews.json"
            report.write_text(json.dumps([{
                "pair_id": "new", "tier": "Material", "eligibility": "hold",
                "outcome_verification": {"pair_id": "new", "relationship": "complementary", "passed": None},
            }]))

            _record_outcome(run, report)

            new, manual = pq.read_table(flags).to_pylist()
            self.assertEqual(new["source"], VERIFIER_SOURCE)
            self.assertIsNone(new["numeric_checks_passed"])
            self.assertFalse(new["is_active"])
            self.assertEqual(new["rules_review_status"], "hold")
            self.assertTrue(manual["is_active"])
            self.assertEqual(json.loads(_review_input(run).read_text()), [new])

    def test_run_passes_only_this_runs_proposals_and_frozen_catalog_to_judge(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for name in ("embeddings/embed.py", "proposer/__main__.py"):
                entry = root / name
                entry.parent.mkdir()
                entry.touch()
            data = root / "data"
            profiles = data / "market_profiles/market_profiles.parquet"
            profiles.parent.mkdir(parents=True)
            pq.write_table(pa.Table.from_pylist([
                {"platform": "KALSHI", "event_uid": "KALSHI:A", "category": "Economics"},
                {"platform": "KALSHI", "event_uid": "KALSHI:SPORT", "category": "Sports"},
                {"platform": "POLYUS", "event_uid": "POLYUS:B", "category": "macro"},
                {"platform": "POLYUS", "event_uid": "POLYUS:C", "category": "macro"},
                {"platform": "POLYUS", "event_uid": "POLYUS:C", "category": "sports"},
                {"platform": "POLYUS", "event_uid": "POLYUS:D", "category": "unknown category"},
            ]), profiles)
            catalog = data / "market_catalog/current"
            catalog.mkdir(parents=True)
            for platform in ("KALSHI", "POLYUS"):
                pq.write_table(pa.table({"market_uid": [platform + ":1"]}), catalog / f"{platform}.parquet")
            args = argparse.Namespace(
                proposer_root=root, data_dir=None, cache=root / "cache.sqlite3", output_dir=root / "runs",
                query_id=["POLYUS:B"], embedding_model="test", judge_model="test",
                concurrency=2, candidate_limit=10, dry_run=False, queries=None,
                live=False, tier=False, structured=True, check_order=True, engine="proposer", review_model="test",
            )

            def stage(command, **kwargs):
                if command[2] == "collector":
                    self.assertEqual(command[3:], ["catalog", "--no-stats-sweep"])
                    shutil.copytree(data, kwargs["env"]["IEOR_COLLECTOR_DATA_DIR"])
                elif command[2] == "embeddings.embed":
                    snapshot = Path(command[command.index("--profiles") + 1])
                    self.assertEqual(snapshot.read_bytes(), profiles.read_bytes())
                    for option, value in (("--query-platform", "POLYUS"), ("--scope", "non-sports"),
                                          ("--top-k", "10")):
                        self.assertEqual(command[command.index(option) + 1], value)
                    self.assertIn("--top-only", command)
                    self.assertEqual(command[-2:], ["--queries", "2"] if args.live else ["--query-id", "POLYUS:B"])
                    Path(command[command.index("--output") + 1]).write_text("{}")
                elif command[1] == "-c":
                    self.assertEqual(command[-2:], ["--candidate-limit", "10"])
                    output = Path(command[3])
                    pq.write_table(pa.Table.from_pylist([
                        {"pair_id": "new", "source": "proposer"},
                        {"pair_id": "unrelated", "source": "manual"},
                    ]), output / "match_flags.parquet")
                else:
                    expected_mode = ["judge", "tier", "run"] if args.live else ["judge", "pairs"]
                    self.assertEqual(command[2:2 + len(expected_mode)], expected_mode)
                    if not args.live:
                        self.assertIn("--structured", command)
                        self.assertIn("--check-order", command)
                    input_flag = "--pairs" if args.live else "--input"
                    path = Path(command[command.index(input_flag) + 1])
                    self.assertEqual(json.loads(path.read_text()), [{"pair_id": "new", "source": "proposer"}])
                    self.assertEqual(Path(command[command.index("--catalog-dir") + 1]), path.parent / "catalog")
                    if args.live:
                        self.assertEqual(Path(command[command.index("--snapshot-output") + 1]), path.parent)
                    json.dump([] if args.live else {"human_review_queue": []}, kwargs["stdout"])

            for live in (False, True):
                with self.subTest(live=live):
                    args.live, args.structured, args.check_order = live, not live, not live
                    args.query_id, args.queries = (None, 2) if live else (["POLYUS:B"], None)
                    with patch.dict(os.environ, {"OPENAI_API_KEY": "mock"}), patch(
                        "judge.pipeline.subprocess.run", side_effect=stage
                    ) as runner:
                        run = run_pipeline(args)
                    self.assertEqual(runner.call_count, 4 if live else 3)
                    self.assertTrue((run / "reviews.json").is_file())
                    self.assertFalse((data / "match_flags").exists())
                    self.assertFalse((run / "reviews.pending").exists())

            for uid in ("KALSHI:A", "POLYUS:C", "POLYUS:D"):
                with self.subTest(ineligible_query=uid):
                    run = root / "invalid"
                    run.mkdir(exist_ok=True)
                    with self.assertRaisesRegex(ValueError, f"non-sports Polymarket US events.*{uid}"):
                        _snapshot_inputs(data, run, [uid])


class CombinedEngineTests(unittest.TestCase):
    def test_combined_engine_runs_match_review_into_the_run_folder(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for name in ("embeddings/embed.py", "proposer/__main__.py"):
                (root / name).parent.mkdir()
                (root / name).touch()
            data = root / "data"
            profiles = data / "market_profiles/market_profiles.parquet"
            profiles.parent.mkdir(parents=True)
            pq.write_table(pa.Table.from_pylist([
                {"platform": "KALSHI", "event_uid": "KALSHI:A", "category": "Economics"},
                {"platform": "POLYUS", "event_uid": "POLYUS:B", "category": "macro"},
            ]), profiles)
            catalog = data / "market_catalog/current"
            catalog.mkdir(parents=True)
            for platform in ("KALSHI", "POLYUS"):
                pq.write_table(pa.table({"market_uid": [platform + ":1"]}), catalog / f"{platform}.parquet")
            args = argparse.Namespace(
                proposer_root=root, data_dir=None, cache=root / "cache.sqlite3", output_dir=root / "runs",
                query_id=["POLYUS:B"], embedding_model="test", judge_model="test", review_model="review-test",
                concurrency=2, candidate_limit=3, dry_run=False, queries=None,
                live=False, tier=False, structured=False, check_order=False, engine="combined",
            )
            calls = []

            def stage(command, **kwargs):
                calls.append(command[2])
                if command[2] == "embeddings.embed":
                    Path(command[command.index("--output") + 1]).write_text("{}")
                else:
                    self.assertEqual(command[2:4], ["match_review", "run"])
                    folder = Path(command[command.index("--run-dir") + 1])
                    self.assertEqual(Path(command[command.index("--candidates") + 1]), folder / "candidates.json")
                    self.assertEqual(command[command.index("--candidates-per-query") + 1], "3")
                    self.assertEqual(command[command.index("--model") + 1], "review-test")
                    self.assertTrue((folder / "catalog" / "KALSHI.parquet").is_file())
                    (folder / "reviews.json").write_text("[]")

            with patch.dict(os.environ, {"OPENAI_API_KEY": "mock"}), patch("judge.pipeline.subprocess.run", side_effect=stage):
                run = run_pipeline(args)
            self.assertEqual(calls, ["embeddings.embed", "match_review"])     # no proposer, no tier judge
            self.assertTrue((run / "reviews.json").is_file())
            self.assertFalse((run / "pairs.json").exists())

