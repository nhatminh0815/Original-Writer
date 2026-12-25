"""Validate the behavioral evaluation fixtures; model execution is manual."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class EvaluationFixtureTests(unittest.TestCase):
    def test_cases_are_complete_and_unique(self):
        data = json.loads((ROOT / "evals" / "evals.json").read_text(encoding="utf-8"))
        self.assertEqual(data["skill_name"], "authentic-ai")
        cases = data["evals"]
        self.assertGreaterEqual(len(cases), 14)
        self.assertEqual(len({case["id"] for case in cases}), len(cases))
        self.assertEqual(len({case["name"] for case in cases}), len(cases))
        for case in cases:
            with self.subTest(case=case["name"]):
                for key in ("prompt", "expected_output"):
                    self.assertTrue(case[key].strip())
                self.assertTrue(case["assertions"])
                self.assertTrue(all(isinstance(a, str) and a.strip() for a in case["assertions"]))
                if "follow_up_messages" in case:
                    self.assertTrue(all(isinstance(m, str) and m.strip()
                                        for m in case["follow_up_messages"]))


if __name__ == "__main__":
    unittest.main()
