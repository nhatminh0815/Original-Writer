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
        result = analyze("Read [the guide](https://example.com). See ![diagram](arch.png).")
        self.assertEqual(result["parenthetical_aside_count"], 0)

    def test_title_and_decimal_sentence_boundaries(self):
        result = analyze("Dr. Smith used version 2.5. Next, Prof. Jones checked it.")
        self.assertEqual(result["sentence_count"], 2)

    def test_abbreviations_and_initials(self):
        for text in ("Use e.g. a queue. Next step.", "J. R. Tolkien wrote books. Next step.",
                     "Dr. Prof. Smith arrived. Next step."):
            with self.subTest(text=text):
                self.assertEqual(analyze(text)["sentence_count"], 2)

    def test_sentences_with_url_decimal_and_single_letter(self):
        for text in ("Visit example.com. Next.", "The result is 2.5. Next.",
                     "So did I. Then I left.", "Choose a. Then continue."):
            with self.subTest(text=text):
                self.assertEqual(analyze(text)["sentence_count"], 2)

    def test_nested_parentheses_count_inner_candidate(self):
        self.assertEqual(analyze("Note (outer (inner)).")["parenthetical_aside_count"], 1)

    def test_ordinary_range_does_not_trigger_cluster(self):
        result = analyze("Here's the thing. Overall, migrate from v1 to v2.")
        self.assertEqual(result["pattern_hits"]["false_range_candidate"], 1)
        self.assertIn("false_range_candidate", result["informational_patterns"])
        self.assertFalse(result["structural_cluster_warning"])

    def test_version_and_path_ranges_are_informational(self):
        result = analyze("Here's the thing. Overall, migrate from v1 to v2. Copy from /a to /b.")
        self.assertEqual(result["pattern_hits"]["false_range_candidate"], 2)
        self.assertIn("false_range_candidate", result["informational_patterns"])
        self.assertFalse(result["structural_cluster_warning"])

    def test_single_pattern_does_not_trigger_cluster(self):
        self.assertFalse(analyze("Overall, it works. Overall, it works.")["structural_cluster_warning"])

    def test_uniform_paragraphs_do_not_extend_cluster_window(self):
        text = ("Rain falls. Wind blows.\n\n" * 3
                + "Here's the thing.\n\nOverall, it works.")
        self.assertFalse(analyze(text)["structural_cluster_warning"])

    def test_fenced_code_is_excluded(self):
        text = "Before.\n\n````python\nnot just x but y\n```\nOverall, it works.\n````\n\nAfter."
        result = analyze(text)
        self.assertEqual(result["sentence_count"], 2)
        self.assertEqual(result["pattern_hits"]["negative_parallelism"], 0)
        self.assertEqual(result["pattern_hits"]["summary_opener"], 0)

    def test_unclosed_fence_is_excluded(self):
        self.assertEqual(analyze("Before.\n\n~~~\nOverall, it works.")["sentence_count"], 1)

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

    def test_example_metrics_match_fixtures(self):
        for stem in ("sample_ai_2026", "sample_human"):
            with self.subTest(stem=stem):
                text = (ROOT / "tests" / (stem + ".md")).read_text(encoding="utf-8-sig")
                expected = json.loads((ROOT / "tests" / (stem + ".metrics.json")).read_text(encoding="utf-8"))
                self.assertEqual(analyze(text), expected)


if __name__ == "__main__":
    unittest.main()
