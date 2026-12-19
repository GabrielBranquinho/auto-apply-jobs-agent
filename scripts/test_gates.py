#!/usr/bin/env python3
"""Tests for gates.py — the decision rule, case by case.

Run: python3 -m unittest test_gates -v   (from the scripts/ directory)
"""

import unittest

from gates import Posting, Profile, deduplicate, evaluate, run_check


def profile(**overrides):
    base = dict(
        accepted_roles={"warehouse assistant", "store attendant"},
        salary_floor=1800,
        accepted_locations={"Example City"},
        disqualifiers={"driver's license"},
    )
    base.update(overrides)
    return Profile(**base)


class TestGates(unittest.TestCase):
    def test_all_gates_pass_applies(self):
        p = Posting("Warehouse assistant", "Example Omega Inc.", "Example City",
                    None, {"stock experience": True})
        self.assertEqual(evaluate(p, profile()).outcome, "applied")

    def test_high_score_never_overrides_gate(self):
        p = Posting("Warehouse assistant", "Example Logistics", "Example City",
                    None, {"driver's license": False}, score=99)
        d = evaluate(p, profile())
        self.assertEqual(d.outcome, "rejected")
        self.assertIn("disqualifier", d.reason)

    def test_salary_below_floor_rejected(self):
        p = Posting("Store attendant", "Example Retail Co.", "Example City", 1500)
        self.assertEqual(evaluate(p, profile()).outcome, "rejected")

    def test_unstated_salary_passes_by_default(self):
        p = Posting("Store attendant", "Example Retail Co.", "Example City", None)
        self.assertEqual(evaluate(p, profile()).outcome, "applied")

    def test_unstated_salary_blocks_when_configured(self):
        p = Posting("Store attendant", "Example Retail Co.", "Example City", None)
        d = evaluate(p, profile(unstated_salary_blocks=True))
        self.assertEqual(d.outcome, "rejected")

    def test_unverifiable_held_not_applied(self):
        p = Posting("Store attendant", "Confidential", None, None,
                    verifiable=False)
        self.assertEqual(evaluate(p, profile()).outcome, "to-verify")

    def test_paywall_blocked_never_applied(self):
        p = Posting("Warehouse assistant", "Example Foods", "Example City",
                    None, {}, paywalled=True)
        self.assertEqual(evaluate(p, profile()).outcome, "blocked")

    def test_requirement_not_stated_holds(self):
        p = Posting("Warehouse assistant", "Example Omega Inc.", "Example City",
                    None, {"forklift certificate": None})
        self.assertEqual(evaluate(p, profile()).outcome, "to-verify")

    def test_disqualifier_not_stated_holds(self):
        p = Posting("Warehouse assistant", "Example Omega Inc.", "Example City",
                    None, {"driver's license": None})
        self.assertEqual(evaluate(p, profile()).outcome, "to-verify")

    def test_location_not_stated_holds(self):
        p = Posting("Warehouse assistant", "Example Omega Inc.", None, None, {})
        self.assertEqual(evaluate(p, profile()).outcome, "to-verify")

    def test_schedule_gate(self):
        prof = profile(accepted_schedules={"day shift"})
        ok = Posting("Warehouse assistant", "Example Omega Inc.",
                     "Example City", None, {}, schedule="day shift")
        bad = Posting("Warehouse assistant", "Example Omega Inc.",
                      "Example City", None, {}, schedule="night shift")
        unknown = Posting("Warehouse assistant", "Example Omega Inc.",
                          "Example City", None, {})
        self.assertEqual(evaluate(ok, prof).outcome, "applied")
        self.assertEqual(evaluate(bad, prof).outcome, "rejected")
        self.assertEqual(evaluate(unknown, prof).outcome, "to-verify")

    def test_refused_role_rejected(self):
        p = Posting("Delivery driver", "Example Logistics", "Example City", 3000)
        d = evaluate(p, profile(refused_roles={"delivery driver"}))
        self.assertEqual(d.outcome, "rejected")


class TestDedupAndReconciliation(unittest.TestCase):
    def test_same_job_two_sources_one_record(self):
        postings = [
            Posting("Warehouse assistant", "Example Omega Inc.", "Example City",
                    origins=["talent community alert"]),
            Posting("warehouse assistant", "example omega inc.", "Example City",
                    origins=["board A"]),
        ]
        unique = deduplicate(postings)
        self.assertEqual(len(unique), 1)
        self.assertEqual(unique[0].origins,
                         ["talent community alert", "board A"])

    def test_totals_reconcile(self):
        postings = [
            Posting("Warehouse assistant", "Example Omega Inc.", "Example City",
                    None, {"stock experience": True}),
            Posting("Store attendant", "Example Retail Co.", "Example City", 1500),
            Posting("Store attendant", "Confidential", None, None,
                    verifiable=False),
            Posting("Warehouse assistant", "Example Foods", "Example City",
                    None, {}, paywalled=True),
        ]
        result = run_check(postings, profile())
        self.assertEqual(result["unique"], 4)
        self.assertEqual(sum(result["counts"].values()), 4)


if __name__ == "__main__":
    unittest.main()
