"""Check the blinded evaluation workflow without pretending fixtures are model outputs."""
import json
from pathlib import Path
import tempfile
import unittest
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "evals"))
from feedback_benchmark import prepare, score, CRITERIA


class BenchmarkTests(unittest.TestCase):
    def test_prepare_and_incomplete_grades_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            baseline = root / "baseline"
            candidate = root / "candidate"
            baseline.mkdir()
            candidate.mkdir()
            (baseline / "SKILL.md").write_text("baseline fixture", encoding="utf-8")
            (candidate / "SKILL.md").write_text("candidate fixture", encoding="utf-8")
            cases = root / "cases.json"
            cases.write_text(json.dumps({"evals":[{"id":1,"prompt":"Audit this.", "expected_output":"example", "assertions":["Check fidelity."]}]}), encoding="utf-8")
            output = root / "packet"
            prepare(baseline, candidate, cases, output)
            mapping = json.loads((output / "mapping.json").read_text())["variants"]["1"]
            prompts = json.loads((output / "prompts.json").read_text())[0]["variants"]
            self.assertEqual(set(mapping), {"A", "B"})
            self.assertEqual({value["user"] for value in prompts.values()}, {"Audit this."})
            grades = output / "grades.template.json"
            with self.assertRaises(ValueError):
                score(output / "mapping.json", grades)
            # Synthetic grade records only test scoring arithmetic.
            completed = json.loads(grades.read_text())
            for record in completed:
                record.update(response_status="completed", response_reference="fixture",
                              notes="Synthetic fixture; not a model score.", critical_error=False,
                              scores=dict.fromkeys(CRITERIA, 4 if mapping[record["variant"]] == "candidate" else 3))
            reviewed = output / "reviewed.json"
            reviewed.write_text(json.dumps(completed), encoding="utf-8")
            report = score(output / "mapping.json", reviewed)
            self.assertEqual(report["pairs"], 1)
            self.assertEqual(report["candidate_minus_baseline"], 1.0)
            self.assertEqual(report["critical_error_counts"], {"baseline":0,"candidate":0})
            with self.assertRaises(FileExistsError):
                prepare(baseline, candidate, cases, output)


if __name__ == "__main__":
    unittest.main()
