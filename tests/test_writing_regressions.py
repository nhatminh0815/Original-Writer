"""Check hard negatives and illustrative rewrite-fidelity fixtures.

These are deterministic fixture checks, not evaluations of a model's output.
"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from analyze_metrics import analyze

CASES = json.loads((ROOT / "evals" / "writing_regressions.json").read_text(encoding="utf-8"))


def literal_fidelity_issues(case, candidate):
    """Report exact fixture-specific anchors that are missing or forbidden."""
    missing = [value for value in case["preserve_exact"] if value not in candidate]
    introduced = [value for value in case["forbid_exact"] if value in candidate]
    return missing, introduced


class WritingRegressionTests(unittest.TestCase):
    def test_hard_negatives_do_not_raise_cluster_warning(self):
        cases = CASES["hard_negatives"]
        self.assertGreaterEqual(len(cases), 4)
        self.assertEqual(len({case["id"] for case in cases}), len(cases))
        for case in cases:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["expected_review"])
                self.assertFalse(analyze(case["draft"])["structural_cluster_warning"])

    def test_rewrite_examples_preserve_required_literals(self):
        cases = CASES["rewrite_fidelity"]
        self.assertGreaterEqual(len(cases), 4)
        self.assertEqual(len({case["id"] for case in cases}), len(cases))
        for case in cases:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["manual_review"])
                self.assertTrue(case["preserve_exact"])
                self.assertEqual(literal_fidelity_issues(case, case["candidate"]), ([], []))
                for anchor in case["preserve_exact"]:
                    self.assertIn(anchor, case["draft"])

    def test_literal_checks_detect_omissions_and_insertions(self):
        for case in CASES["rewrite_fidelity"]:
            with self.subTest(case=case["id"]):
                removed = case["candidate"].replace(case["preserve_exact"][0], "", 1)
                self.assertIn(case["preserve_exact"][0], literal_fidelity_issues(case, removed)[0])
                injected = case["candidate"] + " " + case["forbid_exact"][0]
                self.assertIn(case["forbid_exact"][0], literal_fidelity_issues(case, injected)[1])


if __name__ == "__main__":
    unittest.main()
