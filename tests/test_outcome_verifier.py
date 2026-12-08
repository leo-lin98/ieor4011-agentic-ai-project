"""Regression coverage for exact boundaries, verified direction, and replay gating."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from verification.outcome import SOURCE, is_current, verify_pair
from verification.replay import replay


PAIR = {"pair_id": "example", "relationship": "identical",
        "kalshi_market_uid": "KALSHI:EXAMPLE", "polyus_market_uid": "POLYUS:123"}
KALSHI = {"market_uid": "KALSHI:EXAMPLE", "venue": "kalshi", "rules_hash": "k-rules",
          "snapshot_hash": "k-snapshot", "documents": {"rules_primary": "The officer remains in office."}}
POLYUS = {"market_uid": "POLYUS:123", "venue": "polymarket_us", "rules_hash": "p-rules",
          "snapshot_hash": "p-snapshot", "documents": {"description": "The officer leaves office."}}


def field(value=None, status="stated"):
    return {"value": value, "status": status}


def numeric(op=">", strike="60", unit="count", scale="1", grid="1", timing=None):
    return {"outcome_kind": field("numeric"), "operator": field(op), "strike": field(strike),
            "bucket": field(status="inapplicable"), "unit": field({"name": unit, "scale": scale}),
            "grid": field(grid), "side": field({"yes_no": True}),
            "timing": field(timing or {"kind": "moment", "end": "2026-12-12T15:00:00Z"})}


def binary(timing):
    return {**dict.fromkeys(("operator", "strike", "bucket", "unit", "grid"), field(status="inapplicable")),
            "outcome_kind": field("binary"), "side": field({"yes_no": True}), "timing": field(timing)}


def decide(left, right, *, relationship="identical", call=None):
    pair = {**PAIR, "relationship": relationship}
    with patch("verification.outcome.extract", side_effect=[left, right]):
        result = verify_pair(pair, KALSHI, POLYUS, model="test-model", call=call)
    return result, {check["check"]: check for check in result["checks"]}


class OutcomeVerifierTests(unittest.TestCase):
    def test_strict_vs_inclusive_is_one_tick_at_same_strike(self):
        result, checks = decide(numeric(), numeric("≥"))
        self.assertIs(result["passed"], False)
        self.assertEqual(checks["operator"]["status"], "fail")
        self.assertEqual(checks["operator"]["lower_tick_gap"], 1)
        self.assertEqual(checks["strike"]["status"], "pass")

    def test_boundary_only_disagreement_names_the_exact_value(self):
        # No verified grid: the tick gap is unknown, but the sets still differ only at 59.95.
        _, checks = decide(numeric(strike="59.95", grid=None), numeric("≥", "59.95", grid=None))
        self.assertEqual(checks["operator"]["status"], "fail")
        self.assertIs(checks["operator"]["boundary_only"], True)
        self.assertEqual(checks["operator"]["disputed_values"], ["59.95"])
        self.assertIn("only at exactly 59.95", checks["operator"]["reason"])
        self.assertNotIn("lower_tick_gap", checks["operator"])
        self.assertNotIn("boundary_only", checks["strike"])  # The strikes themselves agree.
        # Complement: Kalshi "> 60" against Polymarket US NO on "< 60" leaves 60 on both sides.
        _, checks = decide(numeric(), numeric("<"), relationship="complementary")
        self.assertEqual(checks["operator"]["disputed_values"], ["60"])
        self.assertIs(checks["operator"]["boundary_only"], True)
        # Percent vs basis points: the disputed value is written in the Kalshi unit.
        left = numeric(strike="25", unit="proportion", grid=None, scale="0.0001")
        right = numeric("≥", "0.25", unit="proportion", grid=None, scale="0.01")
        self.assertEqual(decide(left, right)[1]["operator"]["disputed_values"], ["25"])

    def test_range_disagreement_is_not_boundary_only(self):
        _, checks = decide(numeric(strike="60", grid=None), numeric(strike="65", grid=None))
        self.assertIs(checks["strike"]["boundary_only"], False)
        self.assertNotIn("disputed_values", checks["strike"])
        _, checks = decide(numeric(strike="60", grid=None), numeric("≥", "65", grid=None))
        self.assertIs(checks["operator"]["boundary_only"], False)
        self.assertNotIn("disputed_values", checks["operator"])
        # Equal on the verified grid: no disagreement is reported.
        _, checks = decide(numeric(), numeric(">=", "61"))
        self.assertNotIn("boundary_only", checks["operator"])

    def test_shifted_strict_boundary_can_equal_inclusive_boundary_on_verified_grid(self):
        result, _ = decide(numeric(), numeric(">=", "61"))
        self.assertIs(result["passed"], True)

    def test_basis_points_and_percent_agree_exactly(self):
        left = numeric(strike="25", unit="proportion", grid="1", scale="0.0001")
        right = numeric(strike="0.25", unit="proportion", grid="0.01", scale="0.01")
        result, checks = decide(left, right)
        self.assertIs(result["passed"], True)
        self.assertEqual(checks["units"]["status"], "pass")

    def test_bucket_reports_exact_upper_tick(self):
        a = {"low": "5", "high": "9", "low_inclusive": True, "high_inclusive": True}
        b = {**a, "high": "10"}
        left = {**numeric("between"), "bucket": field(a), "strike": field(status="inapplicable")}
        right = {**left, "bucket": field(b)}
        result, checks = decide(left, right)
        self.assertIs(result["passed"], False)
        self.assertEqual(checks["bucket"]["upper_tick_gap"], 1)

    def test_moment_differs_from_deadline_and_matches_an_equivalent_utc_instant(self):
        moment = {"kind": "moment", "end": "2026-12-12T10:00:00-05:00"}
        self.assertIs(decide(numeric(timing=moment), numeric())[0]["passed"], True)
        deadline = {"kind": "deadline", "end": "2026-12-12T15:00:00Z"}
        _, checks = decide(numeric(timing=moment), numeric(timing=deadline))
        self.assertEqual(checks["timing"]["status"], "fail")

    def test_on_trigger_mismatch_is_unverified_but_moment_vs_deadline_fails(self):
        moment = {"kind": "moment", "end": "2026-12-10T13:31:00Z"}
        trigger = {"kind": "on_trigger", "end": None}
        for left, right in ((moment, trigger), (trigger, moment)):
            _, checks = decide(binary(left), binary(right))
            self.assertEqual(checks["timing"]["status"], "unverified")
        deadline = {"kind": "deadline", "end": "2026-12-13T04:59:00Z", "end_inclusive": True}
        _, checks = decide(binary(moment), binary(deadline))
        self.assertEqual(checks["timing"]["status"], "fail")

    def test_named_event_triggers_compare_type_and_reference_period(self):
        def trigger(kind="award_or_selection", period="2027"):
            return {"kind": "on_trigger", "trigger_type": kind, "reference_period": period}

        cases = (
            (trigger(), trigger(), "pass"),
            (trigger(), trigger(period="2026"), "fail"),
            (trigger(period="2026-11"), trigger(period="2026"), "unverified"),
            (trigger(period="2026/2027"), trigger(period="2027"), "unverified"),
            (trigger(), trigger(kind="election"), "unverified"),
            (trigger(), trigger(period=None), "unverified"),
            ({"kind": "on_trigger"}, {"kind": "on_trigger"}, "unverified"),
        )
        for left, right, status in cases:
            with self.subTest(left=left, right=right):
                _, checks = decide(binary(left), binary(right))
                self.assertEqual(checks["timing"]["status"], status)

    def test_deadline_inclusivity_needs_the_same_known_endpoint(self):
        # "before Jan 1" with no zone vs "by Dec 31, 11:59 PM ET": the flags describe different endpoints.
        unknown = {"kind": "deadline", "end": None, "end_inclusive": False}
        known = {"kind": "deadline", "end": "2027-01-01T04:59:00Z", "end_inclusive": True}
        _, checks = decide(binary(unknown), binary(known))
        self.assertEqual(checks["timing"]["status"], "unverified")
        _, checks = decide(binary(known), binary(dict(known)))
        self.assertEqual(checks["timing"]["status"], "pass")

    def test_one_minute_tolerance_and_larger_gaps(self):
        # "by Dec 31, 11:59 PM ET" (inclusive) vs "before Jan 1, 2027 (ET)" (exclusive midnight).
        by_1159 = {"kind": "deadline", "end": "2027-01-01T04:59:00Z", "end_inclusive": True}
        before_midnight = {"kind": "deadline", "end": "2027-01-01T05:00:00Z", "end_inclusive": False}
        _, checks = decide(binary(by_1159), binary(before_midnight))
        self.assertEqual(checks["timing"]["status"], "pass")
        self.assertEqual(checks["timing"]["end_gap_seconds"], 60)
        for late in ("2027-01-01T05:00:01Z", "2027-01-31T05:00:00Z"):
            _, checks = decide(binary(by_1159), binary({**before_midnight, "end": late}))
            self.assertEqual(checks["timing"]["status"], "fail")
        window = {"kind": "window", "start": None, "end": "2027-01-01T05:00:00Z"}
        _, checks = decide(binary(by_1159), binary({**window, "end": "2027-01-02T05:00:00Z"}))
        self.assertEqual(checks["timing"]["status"], "fail")

    def test_numeric_complement_applies_exact_negation(self):
        result, checks = decide(numeric(), numeric("<="), relationship="complementary")
        self.assertIs(result["passed"], True)
        self.assertEqual(checks["side_mapping"]["mapping"]["polyus"], "NO")
        self.assertEqual(checks["complement_polarity"]["scope"], "numeric_direction")

    def test_native_side_mapping_is_separate_from_quote_backed_polarity(self):
        left, right = [binary({"kind": "moment", "end": "2026-12-31T15:00:00Z"}) for _ in range(2)]
        unresolved, checks = decide(left, right, relationship="complementary")
        self.assertIsNone(unresolved["passed"])
        self.assertEqual(checks["side_mapping"]["status"], "pass")
        self.assertEqual(checks["complement_polarity"]["status"], "unverified")

        def quoted(polarity, kalshi_quote):
            return lambda *_: {"polarity": polarity,
                               "kalshi_quotes": [{"document_id": "rules_primary", "quote": kalshi_quote}],
                               "polyus_quotes": [{"document_id": "description", "quote": "leaves office"}]}

        accepted, _ = decide(left, right, relationship="complementary", call=quoted("inverse", "remains in office"))
        invented, _ = decide(left, right, relationship="complementary", call=quoted("inverse", "never printed"))
        rejected, _ = decide(left, right, relationship="complementary", call=quoted("same", "remains in office"))
        self.assertIs(accepted["passed"], True)
        self.assertIsNone(invented["passed"])
        self.assertIs(rejected["passed"], False)

    def test_rule_hash_snapshot_hash_and_relationship_invalidate_record(self):
        record, _ = decide(numeric(), numeric())
        self.assertTrue(is_current(record, PAIR, KALSHI, POLYUS))
        self.assertFalse(is_current(record, PAIR, KALSHI, {**POLYUS, "rules_hash": "new"}))
        self.assertFalse(is_current(record, PAIR, KALSHI, {**POLYUS, "snapshot_hash": "new"}))
        self.assertFalse(is_current(record, {**PAIR, "relationship": "complementary"}, KALSHI, POLYUS))
        self.assertEqual(SOURCE, "rules_review_outcome_verifier")

    def test_replay_preserves_missing_case_and_excludes_it_from_outcomes(self):
        with TemporaryDirectory() as directory:
            manifest = Path(directory) / "manifest.json"
            manifest.write_text(json.dumps({"schema_version": 1, "pairs": [
                {"pair_no": 50, "pair_id": "US50-50", "split": "heldout", "status": "snapshot_missing",
                 "errors": {"kalshi": {"code": "snapshot_missing"}}},
            ]}))
            report = replay(manifest, model="test-model", split="heldout")
        self.assertEqual(report["coverage"]["snapshot_missing"], ["US50-50"])
        self.assertEqual(report["coverage"]["verified"], 0)
        self.assertEqual(report["outcomes"], {"pass": 0, "fail": 0, "unverified": 0})
