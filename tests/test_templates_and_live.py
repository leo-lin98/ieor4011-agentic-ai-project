"""Template reuse, parallel review and staleness (made-up markets; no held-out text)."""
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from judge import policy, templates, tier, tier_rules

from tests import review_helpers

TERMS = 'Example: "Will Boston Celtics win vs. Miami Heat?" If postponed beyond 48 hours, the last fair price applies.'


def kalshi(home, away, code, day, hours="48"):
    rules = (f"If {home} wins the {home} vs {away} Pro Basketball game originally scheduled for Dec {day}, 2026, "
             f"then the market resolves to Yes. If postponed beyond {hours} hours, the last fair price applies.")
    return {"venue": "kalshi", "market_uid": f"KALSHI:KXNBAGAME-26DEC{day:02d}{code}-{code[:3]}",
            "documents": {"rules_primary": rules, "product_terms_1_page_1": TERMS},
            "raw": {"market": {"yes_sub_title": home, "no_sub_title": home, "ticker": f"KXNBAGAME-26DEC{day:02d}{code}-X",
                               "event_ticker": f"KXNBAGAME-26DEC{day:02d}{code}"},
                    "event": {"title": f"{home} vs {away}"}}}


def polyus(home, away, abbreviations, day):
    teams = [{"description": name.split()[-1], "team": {"name": name, "alias": name, "safeName": name.split()[-1],
                                                       "abbreviation": abbr.lower()}}
             for name, abbr in zip((home, away), abbreviations)]
    short = " vs ".join(f"{abbr} {name.split()[-1]}" for name, abbr in zip((home, away), abbreviations))
    rules = (f"This market will settle to the winner of the {short} professional basketball game scheduled for "
             f"December {day}, 2026 at 7:30PM ET. If the game is delayed beyond two days, it settles at fair price.")
    return {"venue": "polymarket_us", "market_uid": "POLYUS:1",
            "documents": {"description": rules, "product_terms_1_page_1": TERMS},
            "raw": {"market": {"marketSides": teams, "gameStartTime": f"2026-12-{day + 1:02d}T00:30:00Z"}}}


def game(home, away, abbreviations, code, day, **kwargs):
    return kalshi(home.split()[0], away.split()[0], code, day, **kwargs), polyus(home, away, abbreviations, day)


class TemplateKeyTests(unittest.TestCase):
    def test_games_share_a_key_and_rule_terms_do_not(self):
        first = templates.template_key(*game("Atlanta Hawks", "Miami Heat", ("ATL", "MIA"), "ATLMIA", 1), "same")[0]
        second = templates.template_key(*game("Denver Nuggets", "Toronto Raptors", ("DEN", "TOR"), "DENTOR", 2),
                                        "same")[0]
        self.assertEqual(first, second)
        longer = templates.template_key(*game("Denver Nuggets", "Toronto Raptors", ("DEN", "TOR"), "DENTOR", 2,
                                              hours="72"), "same")[0]
        self.assertNotEqual(first, longer)  # "48 hours" is a rule term, never a placeholder.
        self.assertNotEqual(first, templates.template_key(
            *game("Atlanta Hawks", "Miami Heat", ("ATL", "MIA"), "ATLMIA", 1), "opposite")[0])

    def test_product_terms_are_kept_verbatim(self):
        _, built = templates.template_key(*game("Miami Heat", "Atlanta Hawks", ("MIA", "ATL"), "MIAATL", 1), "same")
        self.assertIn("Miami Heat", built["kalshi"]["product_terms_1_page_1"])
        self.assertIn("{TEAM} vs {TEAM}", built["polymarket"]["description"])
        self.assertIn("{DATE} at {TIME}", built["polymarket"]["description"])


def market(snapshot):
    return {"side": "Yes", "market_id": snapshot["market_uid"], "market_title": snapshot["market_uid"],
            "documents": snapshot["documents"]}


class TemplateCacheTests(unittest.TestCase):
    def test_a_reviewed_template_is_reused_with_fresh_pair_findings(self):
        calls = []

        def call(model, system, payload, schema):
            calls.append(model)
            return review_helpers.answer(payload, source="NBA")

        first = game("Atlanta Hawks", "Miami Heat", ("ATL", "MIA"), "ATLMIA", 1)
        second = game("Denver Nuggets", "Toronto Raptors", ("DEN", "TOR"), "DENTOR", 2)
        key = templates.template_key(*first, "same")[0]
        with tempfile.TemporaryDirectory() as temp:
            options = {"direction": "same", "model": "m", "cache": Path(temp) / "c.sqlite3", "call": call,
                       "outcome_verification": {"passed": True}, "template_key": key}
            reviewed = tier_rules.judge_pair(*map(market, first), **options)
            blocking = {"check": "outcome_verification", "tier": "Blocking", "reason": "This pair fails."}
            reused = tier_rules.judge_pair(*map(market, second), evidence_findings=[blocking], **options)
            other_model = tier_rules.judge_pair(*map(market, second), **{**options, "model": "other"})
        self.assertEqual(calls, ["m", "other"])  # One call per template review; the reuse makes none.
        self.assertEqual(reviewed["tier"], "Material")  # The unquoted "postponed" sentence is an unread clause.
        self.assertEqual(reused["template"]["reused_from"]["kalshi"], first[0]["market_uid"])
        self.assertEqual(reused["tier"], "Blocking")  # This pair's own findings still apply.
        self.assertIsNone(other_model["template"]["reused_from"])

    def test_one_call_reviews_both_directions(self):
        payloads = []

        def call(model, system, payload, schema):
            payloads.append(payload)
            return review_helpers.answer(payload, source="NBA", tiers={"same": "Equivalent", "opposite": "Equivalent"})

        same = game("Atlanta Hawks", "Miami Heat", ("ATL", "MIA"), "ATLMIA", 1)
        opposite = game("Miami Heat", "Atlanta Hawks", ("MIA", "ATL"), "MIAATL", 1)
        keys = {d: templates.template_key(*pair, d)[0] for d, pair in (("same", same), ("opposite", opposite))}
        sibling = {"direction": "opposite", "kalshi": market(opposite[0]), "polymarket": market(opposite[1]),
                   "template_key": keys["opposite"], "outcome_verification": {"passed": True}, "evidence_findings": []}
        with tempfile.TemporaryDirectory() as temp:
            options = {"model": "m", "cache": Path(temp) / "c.sqlite3", "call": call,
                       "outcome_verification": {"passed": True}}
            tier_rules.judge_pair(*map(market, same), direction="same", template_key=keys["same"],
                                  siblings=[sibling], **options)
            reused = tier_rules.judge_pair(*map(market, opposite), direction="opposite",
                                           template_key=keys["opposite"], **options)
        self.assertEqual(len(payloads), 1)
        self.assertEqual([e["direction"] for e in payloads[0]["examples"]], ["same", "opposite"])
        self.assertEqual(reused["status"], "reviewed")
        self.assertIsNotNone(reused["template"]["reused_from"])


def frozen(uid, venue, documents):
    return {"venue": venue, "market_uid": uid, "market_title": "t", "documents": documents,
            "raw": {"market": {}}, "source_url": "https://example.test", "rules_hash": "r",
            "snapshot_hash": f"{uid}-s", "findings": [], "catalog_rules_hash": "c"}


def run_args(root, pairs, **extra):
    args = SimpleNamespace(pairs=root / "pairs.json", output=root / "out.json", limit=None,
                           cache=root / "c.sqlite3", catalog_dir=root, snapshot_output=root,
                           snapshot_archive=None, fetch_only=False, code_only=False, model="m", workers=4,
                           contracts=root / "contracts.jsonl", decisions=root / "none.json", **extra)
    args.pairs.write_text(json.dumps(pairs))
    return args


class ParallelRunTests(unittest.TestCase):
    def run_pairs(self, pairs, documents, verification):
        review_calls = []

        def freeze(pair, **_):
            return {"kalshi": frozen(pair["kalshi_market_uid"], "kalshi", documents),
                    "polyus": frozen(pair["polyus_market_uid"], "polymarket_us", documents), "errors": {}}

        def model_call(client, model, system, payload, schema):
            review_calls.append(payload)
            return review_helpers.answer(payload), None, None

        with tempfile.TemporaryDirectory() as temp:
            args = run_args(Path(temp), pairs)
            with (patch("verification.snapshots.freeze_pair", side_effect=freeze),
                  patch("verification.snapshots.write_snapshot", return_value="s.json"),
                  patch("verification.outcome.is_current", return_value=True),
                  patch("verification.outcome.verify_pair", return_value=verification) as verify,
                  patch.object(tier.core, "openai_client", return_value=None),
                  patch.object(tier.core, "call_model", side_effect=model_call)):
                tier.run(args)
            results = json.loads(args.output.read_text())
            contracts = [json.loads(line) for line in args.contracts.read_text().splitlines()]
        return results, contracts, review_calls, verify

    def test_workers_review_one_template_once(self):
        pairs = [{"pair_id": f"P{n}", "relationship": "identical", "kalshi_market_uid": f"KALSHI:K{n}",
                  "polyus_market_uid": f"POLYUS:{n}"} for n in range(4)]
        results, contracts, calls, verify = self.run_pairs(
            pairs, {"rules_primary": "If the Federal Reserve cuts rates, resolve Yes."}, {"passed": True, "checks": []})
        self.assertEqual([r["pair_id"] for r in results], ["P0", "P1", "P2", "P3"])  # Input order kept.
        self.assertEqual(len(calls), 1)  # One template: one review call for all four pairs.
        self.assertEqual(sum(r["template"]["reused_from"] is not None for r in results), 3)
        self.assertTrue(all(c["template_key"] for c in contracts))
        self.assertEqual(contracts[0]["catalog_rules"]["kalshi"], {"market_uid": "KALSHI:K0", "rules_hash": "c"})
        self.assertTrue(all(c.kwargs["call"] is None for c in verify.call_args_list))  # Regex reading passed.

    def test_sports_pairs_use_the_sports_judge_verdict_without_a_model_call(self):
        pairs = [{"pair_id": "G1", "relationship": "identical", "category": "sports",
                  "kalshi_market_uid": "KALSHI:KXNBAGAME-26DEC01ATLMIA-ATL", "polyus_market_uid": "POLYUS:1",
                  "candidate_status": "auto_confirmed", "template_pair_id": "t1"},
                 {"pair_id": "G2", "relationship": "complementary", "category": "sports",
                  "kalshi_market_uid": "KALSHI:KXNBAGAME-26DEC01ATLMIA-MIA", "polyus_market_uid": "POLYUS:1",
                  "candidate_status": "template_rejected"},
                 {"pair_id": "G3", "relationship": "identical", "category": "sports",
                  "kalshi_market_uid": "KALSHI:KXNBAGAME-26DEC02DENTOR-DEN", "polyus_market_uid": "POLYUS:2"},
                 {"pair_id": "F1", "relationship": "identical",  # An NBA futures market with no sports verdict.
                  "kalshi_market_uid": "KALSHI:KXNBAMVP-27-JOK", "polyus_market_uid": "POLYUS:3"}]
        with patch("judge.sports.load_statuses", return_value={}):
            results, contracts, calls, _ = self.run_pairs(
                pairs, {"rules_primary": "If Atlanta wins the game, resolve Yes."}, {"passed": True, "checks": []})
        self.assertEqual(len(calls), 1)  # Only the futures pair gets a rules review.
        self.assertEqual([(r["tier"], r["eligibility"]) for r in results[:3]],
                         [("Equivalent", "eligible"), ("Blocking", "excluded"), ("Material", "hold")])
        self.assertNotIn("review_source", results[3])
        self.assertEqual(results[2]["findings"][0]["check"], "sports_verdict_missing")
        self.assertEqual(results[0]["review_source"], "sports_judge")


class StalenessTests(unittest.TestCase):
    def test_changed_missing_and_unrecorded_hashes_are_stale(self):
        contracts = [
            {"pair_id": "same", "catalog_rules": {"kalshi": {"market_uid": "K1", "rules_hash": "a"},
                                                   "polyus": {"market_uid": "P1", "rules_hash": "b"}}},
            {"pair_id": "changed", "catalog_rules": {"kalshi": {"market_uid": "K2", "rules_hash": "a"},
                                                      "polyus": {"market_uid": "P2", "rules_hash": "old"}}},
            {"pair_id": "gone", "catalog_rules": {"kalshi": {"market_uid": "K3", "rules_hash": "a"},
                                                   "polyus": {"market_uid": "P3", "rules_hash": None}}},
        ]
        current = {"K1": "a", "P1": "b", "K2": "a", "P2": "new", "K3": "a"}
        found = {(row["pair_id"], row["reason"]) for row in policy.stale_contracts(contracts, current)}
        self.assertEqual(found, {("changed", "rules changed"), ("gone", "not in the current catalog")})


if __name__ == "__main__":
    unittest.main()
