"""Regression checks for the metrics CLI and its analysis."""

import json
import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from analyze_metrics import analyze


class MetricsTests(unittest.TestCase):
    def test_empty(self):
        result = analyze("")
        self.assertEqual(result["word_count"], 0)
        self.assertIsNone(result["sentence_lengths"]["mean"])
        self.assertEqual(result["phrase_hits_per_100_words"], 0)

    def test_lengths_and_phrases(self):
        result = analyze("Moreover, we wait. Go!")
        self.assertEqual(result["sentence_lengths"]["min"], 1)
        self.assertEqual(result["sentence_lengths"]["max"], 3)
        self.assertEqual(result["sentence_lengths"]["stddev_population"], 1)
        self.assertEqual(result["phrase_hits"], {"moreover": 1})

    def test_repetition_and_markdown(self):
        result = analyze("# Heading\n\nBlue sky. Blue sky.\n\n```\nMoreover\n```")
        self.assertEqual(result["word_count"], 4)
        self.assertEqual(result["phrase_hits"], {})
        self.assertIn({"text": "blue sky", "count": 2}, result["repeated_ngrams"])

    def test_cli_files_and_stdin(self):
        script = str(ROOT / "scripts" / "analyze_metrics.py")
        results = []
        for fixture in ("sample_ai.md", "sample_human.md"):
            path = ROOT / "tests" / fixture
            file_result = subprocess.run([sys.executable, script, str(path)], capture_output=True, text=True, check=True)
            stdin_result = subprocess.run([sys.executable, script, "-"], input=path.read_text(encoding="utf-8"), capture_output=True, text=True, check=True)
            self.assertEqual(json.loads(file_result.stdout), json.loads(stdin_result.stdout))
            results.append(json.loads(file_result.stdout))
        self.assertGreater(results[0]["phrase_hits_per_100_words"], results[1]["phrase_hits_per_100_words"])

    def test_missing_file_fails(self):
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "analyze_metrics.py"), str(ROOT / "tests" / "missing.txt")], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
