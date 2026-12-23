"""Regression tests for descriptive metrics and the CLI."""

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from analyze_metrics import analyze


class MetricsTests(unittest.TestCase):
    def test_empty(self):
        result = analyze("")
        self.assertEqual(result["sentence_count"], 0)
        self.assertIsNone(result["paragraph_length_cv"])
        self.assertEqual(result["human_signal_count"], 0)
        self.assertFalse(result["structural_cluster_warning"])

    def test_positive_candidates(self):
        text = (
            "It broke. I haven't tested the long path yet (the test machine is down).\n\n"
            "The worker waited for the queue to drain before checking the lease again "
            "because the previous retry had left the connection open for another full minute.\n\n"
            "Done."
        )
        result = analyze(text)
        self.assertEqual(result["short_fragment_count"], 2)
        self.assertEqual(result["long_clause_count"], 1)
        self.assertEqual(result["parenthetical_aside_count"], 1)
        self.assertEqual(result["first_person_epistemic_hits"], 1)
        self.assertGreater(result["paragraph_length_cv"], 0.35)
        self.assertEqual(result["human_signal_count"], 5)
        self.assertEqual(len(result["human_signal_candidates"]), 5)

    def test_asides_exclude_link_destinations(self):
        result = analyze("Read [the guide](https://example.com).")
        self.assertEqual(result["parenthetical_aside_count"], 0)

    def test_single_pattern_does_not_trigger_cluster(self):
        self.assertFalse(analyze("Overall, it works. Overall, it works.")["structural_cluster_warning"])

    def test_fixtures_and_stdin(self):
        script = str(ROOT / "scripts" / "analyze_metrics.py")
        for name, warning in (("sample_ai_2026.md", True), ("sample_human.md", False)):
            path = ROOT / "tests" / name
            file_output = subprocess.check_output([sys.executable, script, str(path)], text=True)
            stdin_output = subprocess.check_output(
                [sys.executable, script, "-"], input=path.read_text(encoding="utf-8"), text=True
            )
            result = json.loads(file_output)
            self.assertEqual(result, json.loads(stdin_output))
            self.assertEqual(result["structural_cluster_warning"], warning)


if __name__ == "__main__":
    unittest.main()
