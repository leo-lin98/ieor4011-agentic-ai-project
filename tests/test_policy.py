"""PR 6: shared risk policy, judge enforcement, human decisions and the decision contract."""
import copy
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

import yaml

from judge import policy, tier, tier_rules

from tests import review_helpers

POLICY = policy.load()


def with_thresholds(**values):
    changed = copy.deepcopy(POLICY)
    changed["thresholds"].update(values)
    return changed


def divergence(cls="exceptional", loss="1", likelihood="0.01"):
    return {"class": cls, "worst_case_loss_per_dollar": loss, "likelihood": likelihood}


class PolicyFileTests(unittest.TestCase):
    def test_shipped_policy_is_versioned_with_team_placeholders(self):
        self.assertTrue(POLICY["version"])
        self.assertEqual(POLICY["scale"], dict(zip(policy.TIERS, policy.DECISIONS)))
        self.assertEqual(POLICY["thresholds"]["time_tolerance_seconds"], 60)
        for name in ("rare_probability", "max_expected_loss_vs_edge", "size_cap_minor"):
            self.assertIsNone(POLICY["thresholds"][name])
        text = policy.POLICY_PATH.read_text()
        self.assertGreaterEqual(text.count("TODO: team decision"), 3)

    def test_invalid_policies_are_rejected(self):
        broken = (
            {**POLICY, "version": ""},
            {**POLICY, "scale": {**POLICY["scale"], "Minor": "eligible"}},
            {**POLICY, "thresholds": {**POLICY["thresholds"], "invented": 1}},
            {**POLICY, "thresholds": {**POLICY["thresholds"], "rare_probability": "small"}},
        )
        for data in broken:
            with self.subTest(data=data), tempfile.TemporaryDirectory() as temp:
                path = Path(temp) / "policy.yaml"
                path.write_text(yaml.safe_dump(data))
                with self.assertRaises(ValueError):
                    policy.load(path)

    def test_sports_labels_map_both_ways(self):
        mapping = POLICY["sports_mapping"]
        for label, shared in mapping["to_shared"].items():
            with self.subTest(label=label):
                self.assertIn(shared, policy.TIERS)
        for shared in ("Equivalent", "Material", "Blocking"):
            self.assertEqual(mapping["to_shared"][mapping["from_shared"][shared]], shared)

    def test_verifier_tolerance_comes_from_the_policy(self):
        from verification.outcome import TIME_TOLERANCE_SECONDS

        self.assertEqual(TIME_TOLERANCE_SECONDS, POLICY["thresholds"]["time_tolerance_seconds"])


class OutcomeRuleTests(unittest.TestCase):
    @staticmethod
    def verification(*checks):
        statuses = {check["status"] for check in checks}
        passed = False if "fail" in statuses else None if "unverified" in statuses else True
        return {"passed": passed, "checks": list(checks)}

    def test_boundary_only_tie_is_minor_and_capped(self):
        tie = {"check": "operator", "status": "fail", "boundary_only": True, "disputed_values": ["82500"]}
        tier_value, reason = policy.outcome_tier(self.verification(tie), POLICY)
        self.assertEqual(tier_value, "Minor")
        self.assertIn("82500", reason)
        capped = with_thresholds(size_cap_minor=25)
        result = tier._finalize({"pair_id": "P", "status": "reviewed", "tier": "Minor",
                                 "outcome_verification": self.verification(tie)}, capped, [])
        self.assertEqual((result["eligibility"], result["size_cap"]), ("eligible_capped", 25))

    def test_other_failures_stay_blocking_and_unverified_is_material(self):
        gap = {"check": "strike", "status": "fail", "boundary_only": False}
        tie = {"check": "operator", "status": "fail", "boundary_only": True, "disputed_values": ["60"]}
        timing = {"check": "timing", "status": "fail"}
        unknown = {"check": "timing", "status": "unverified"}
        self.assertEqual(policy.outcome_tier(self.verification(gap), POLICY)[0], "Blocking")
        self.assertEqual(policy.outcome_tier(self.verification(tie, timing), POLICY)[0], "Blocking")
        self.assertEqual(policy.outcome_tier(self.verification(tie, unknown), POLICY)[0], "Material")
        self.assertEqual(policy.outcome_tier(self.verification(unknown), POLICY)[0], "Material")
        self.assertEqual(policy.outcome_tier(self.verification({"check": "operator", "status": "pass"}), POLICY)[0], None)


class EnforcementTests(unittest.TestCase):
    def test_divergence_rules_in_order(self):
        cases = [
            (divergence("normal_course", likelihood="0.0001"), POLICY, None, "Blocking"),
            (divergence(loss=None), POLICY, None, "Material"),
            (divergence(loss="0"), POLICY, None, "Equivalent"),
            (divergence(likelihood="cannot_estimate"), POLICY, None, "Material"),
            (divergence(), POLICY, "0.02", "Material"),  # rare_probability is a TODO.
            (divergence(likelihood="0.2"), with_thresholds(rare_probability=0.05), "0.02", "Blocking"),
            (divergence(), with_thresholds(rare_probability=0.05), "0.02", "Material"),  # Ratio is a TODO.
            (divergence(), with_thresholds(rare_probability=0.05, max_expected_loss_vs_edge=0.1), None, "Material"),
            (divergence(), with_thresholds(rare_probability=0.05, max_expected_loss_vs_edge=0.1), "0.02", "Blocking"),
            (divergence(likelihood="0.001"), with_thresholds(rare_probability=0.05, max_expected_loss_vs_edge=0.1),
             "0.02", "Minor"),
        ]
        for item, rules, edge, expected in cases:
            with self.subTest(item=item, edge=edge):
                self.assertEqual(policy.divergence_tier(item, rules, edge)[0], expected)

    def test_minor_needs_a_size_cap(self):
        self.assertEqual(policy.decide("Minor", POLICY)[:2], ("hold", None))
        self.assertEqual(policy.decide("Minor", with_thresholds(size_cap_minor=50))[:2], ("eligible_capped", 50))
        self.assertEqual(policy.decide("Equivalent", POLICY)[:2], ("eligible", None))
        self.assertEqual(policy.decide("Blocking", POLICY)[:2], ("excluded", None))

    def test_hedge_loss_uses_the_side_mapping(self):
        self.assertEqual(tier_rules.hedge_loss("1", "0", "same"), "1")
        self.assertEqual(tier_rules.hedge_loss("0.5", "0.5", "same"), "0")
        self.assertEqual(tier_rules.hedge_loss("1", "0", "opposite"), "0")  # Complementary legs: 1 + 0 = $1.
        self.assertEqual(tier_rules.hedge_loss("0.5", "1", "opposite"), "0.5")
        self.assertIsNone(tier_rules.hedge_loss(None, "1", "same"))


def market(text, market_id):
    return {"side": "Yes", "market_id": market_id, "market_title": market_id, "documents": {"rules": text}}


class JudgeEnforcementTests(unittest.TestCase):
    def run_judge(self, answers, *, rules=POLICY, evidence_findings=()):
        """answers: one function per model call, each building an answer from that call's payload."""
        answers, self.calls = iter(answers), 0

        def call(model, system, payload, schema):
            self.calls += 1
            return next(answers)(payload)

        with tempfile.TemporaryDirectory() as temp:
            return tier_rules.judge_pair(
                market("The Federal Reserve announces a cut.", "KALSHI:FED"),
                market("If the Federal Reserve cuts, resolve Yes.", "POLYUS:1"),
                direction="same", model="m", cache=Path(temp) / "c.sqlite3", call=call,
                outcome_verification={"passed": True}, policy=rules, evidence_findings=list(evidence_findings))

    def test_one_call_when_the_first_answer_finds_nothing_material(self):
        result = self.run_judge([lambda p: review_helpers.answer(p)])
        self.assertEqual((self.calls, result["status"], result["tier"], result["judge_run_tiers"]),
                         (1, "reviewed", "Equivalent", ["Equivalent"]))
        self.assertFalse(result["extraction_runs"]["second_opinion"])

    def test_second_opinion_always_runs_when_the_policy_says_so(self):
        always = copy.deepcopy(POLICY)
        always["review"]["second_opinion"] = "always"
        result = self.run_judge([lambda p: review_helpers.answer(p)] * 2, rules=always)
        self.assertEqual((self.calls, result["judge_run_tiers"]), (2, ["Equivalent", "Equivalent"]))

    def test_normal_course_divergence_blocks_after_a_second_opinion(self):
        split = lambda p: review_helpers.answer(  # noqa: E731
            p, tiers={"same": "Blocking"}, divergences=[review_helpers.divergence(p, cls="normal_course")])
        result = self.run_judge([split, split])
        self.assertEqual((self.calls, result["tier"]), (2, "Blocking"))
        self.assertIn("divergence_normal_course", [f["check"] for f in result["findings"]])

    def test_runs_that_disagree_go_to_a_human(self):
        edge = lambda p: review_helpers.answer(p, divergences=[review_helpers.divergence(p, cls="edge")])  # noqa: E731
        result = self.run_judge([edge, lambda p: review_helpers.answer(p)])
        self.assertEqual(result["judge_run_tiers"], ["Material", "Equivalent"])
        self.assertIn("judge_disagreement", [f["check"] for f in result["findings"]])
        self.assertTrue(result["needs_human"])

    def test_judge_cannot_lower_and_cannot_raise_without_quoted_support(self):
        floor = {"check": "outcome_verification", "tier": "Material", "reason": "Unverified."}
        lowered = self.run_judge([lambda p: review_helpers.answer(p)], evidence_findings=[floor])
        self.assertEqual((lowered["code_tier"], lowered["tier"]), ("Material", "Material"))
        unsupported = self.run_judge([lambda p: review_helpers.answer(p, tiers={"same": "Blocking"})])
        self.assertEqual((self.calls, unsupported["tier"]), (1, "Equivalent"))

    def test_a_divergence_with_equal_payouts_is_never_dropped(self):
        # US50-25: the judge called a normal-course split but reported equal payouts.
        same = lambda p: review_helpers.answer(  # noqa: E731
            p, divergences=[review_helpers.divergence(p, cls="normal_course", kalshi="0", polyus="0")])
        result = self.run_judge([same, same])
        self.assertEqual(result["tier"], "Material")
        reasons = [f["reason"] for f in result["findings"] if f["check"] == "divergence_normal_course"]
        self.assertTrue(reasons and all("do not differ" in reason for reason in reasons))

    def test_a_contradictory_divergence_cannot_support_a_higher_tier(self):
        # US50-02: payouts under which the hedge pays $1, reported as a divergence with a Blocking proposal.
        same = lambda p: review_helpers.answer(  # noqa: E731
            p, tiers={"same": "Blocking"}, divergences=[review_helpers.divergence(p, kalshi="1", polyus="1")])
        result = self.run_judge([same, same])
        self.assertEqual(result["judge_run_tiers"], ["Material", "Material"])

    def test_an_answer_with_unknown_ids_gets_one_retry(self):
        def bad(p):  # A Kalshi passage cited for the Polymarket payout.
            item = review_helpers.divergence(p)
            item["polymarket_yes_payout"]["span_ids"] = [review_helpers.first_span(p, "a", "kalshi")]
            return review_helpers.answer(p, divergences=[item])

        result = self.run_judge([bad, lambda p: review_helpers.answer(p)])
        self.assertEqual((result["status"], self.calls), ("reviewed", 2))
        failed = self.run_judge([bad, bad])
        self.assertEqual(failed["status"], "incomplete")


class HumanDecisionAndContractTests(unittest.TestCase):
    def reviewed(self, tier_value="Material", passed=True):
        return {"pair_id": "P1", "status": "reviewed", "tier": tier_value, "outcome_verification": {"passed": passed},
                "snapshots": {"kalshi": {"snapshot_hash": "k1"}, "polyus": {"snapshot_hash": "p1"}},
                "findings": [{"check": "unread_clause", "tier": "Material", "reason": "Read this.", "key": "unread|x"},
                             {"check": "unread_clause", "tier": "Material", "reason": "Read this.", "key": "unread|x"}]}

    def test_decision_contract_has_exactly_the_a8_fields(self):
        result = tier._finalize(self.reviewed(), POLICY, [])
        a8 = {"pair_id", "tier", "decision", "size_cap", "findings", "questions", "template_key", "kalshi_snapshot",
              "polymarket_snapshot", "policy_version", "agent_version", "decided_at", "decided_by"}
        self.assertEqual(set(result["contract"]), a8 | {"catalog_rules"})
        self.assertEqual((result["contract"]["decision"], result["contract"]["decided_by"]), ("hold", "judge"))
        self.assertEqual(len(result["contract"]["questions"]), 1)  # One question per key.
        self.assertEqual(result["contract"]["policy_version"], POLICY["version"])

    def test_eligibility_needs_a_passing_outcome_verification(self):
        self.assertEqual(tier._finalize(self.reviewed("Equivalent"), POLICY, [])["eligibility"], "eligible")
        self.assertEqual(tier._finalize(self.reviewed("Equivalent", None), POLICY, [])["eligibility"], "hold")

    def test_human_decision_is_bound_to_both_snapshots(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "decisions.json"
            policy.record_decision(path, pair_id="P1", tier="Equivalent", reviewer="reviewer-a", reason_code="read_terms",
                                   reason="The clause does not apply to this event.", kalshi_snapshot="k1",
                                   polymarket_snapshot="p1", policy_version=POLICY["version"])
            decisions = policy.load_decisions(path)
        current = tier._finalize(self.reviewed(), POLICY, decisions)
        self.assertEqual((current["tier"], current["reviewed_tier"], current["decided_by"], current["eligibility"]),
                         ("Equivalent", "Material", "human", "eligible"))
        changed = self.reviewed()
        changed["snapshots"]["polyus"]["snapshot_hash"] = "p2"
        expired = tier._finalize(changed, POLICY, decisions)
        self.assertEqual((expired["tier"], expired["decided_by"]), ("Material", "judge"))
        self.assertEqual(len(expired["expired_human_decisions"]), 1)

    def test_heldout_manifest_review_needs_an_explicit_flag(self):
        with tempfile.TemporaryDirectory() as temp:
            manifest = Path(temp) / "manifest.json"
            manifest.write_text(json.dumps({"schema_version": 1, "pairs": []}))
            args = SimpleNamespace(manifest=manifest, split="heldout", allow_heldout=False, outcomes=None)
            with self.assertRaises(ValueError):
                tier._manifest_rows(args)
            self.assertEqual(tier._manifest_rows(SimpleNamespace(**{**vars(args), "allow_heldout": True}))[0], [])


if __name__ == "__main__":
    unittest.main()
