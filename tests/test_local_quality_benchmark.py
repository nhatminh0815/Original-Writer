import re
import json
import tempfile
import sys
import unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'evals'))
from local_quality_benchmark import screen, reuse_previous
from quality_cases import CASES
from holdout_cases import HOLDOUT_CASES
from english_editorial_cases import ENGLISH_CASES, ENGLISH_HOLDOUT_CASES


class LocalQualityBenchmarkTests(unittest.TestCase):
    def test_cases_are_distinct_and_balanced(self):
        self.assertEqual(len(CASES), 100)
        self.assertEqual(len({c['id'] for c in CASES}), 100)
        self.assertEqual(len({c['prompt'] for c in CASES}), 100)
        self.assertEqual(sorted(Counter(c['category'] for c in CASES).values()), [10] * 10)
        for case in CASES:
            self.assertTrue(case['require'])
            for pattern in case['require'] + case['forbid'] + case['critical']:
                re.compile(pattern)

    def test_holdout_is_distinct_and_balanced(self):
        self.assertEqual(len(HOLDOUT_CASES), 20)
        self.assertEqual(len({c["id"] for c in HOLDOUT_CASES}), 20)
        self.assertEqual(sorted(Counter(c["category"] for c in HOLDOUT_CASES).values()), [2]*10)
        self.assertFalse({c["prompt"] for c in HOLDOUT_CASES} & {c["prompt"] for c in CASES})
        for case in HOLDOUT_CASES:
            for pattern in case["require"] + case["forbid"] + case["critical"]:
                re.compile(pattern)

    def test_english_cases_are_fresh_and_balanced(self):
        self.assertEqual(len(ENGLISH_CASES),24)
        self.assertEqual(len({case["id"] for case in ENGLISH_CASES}),24)
        self.assertEqual(sorted(Counter(case["category"] for case in ENGLISH_CASES).values()),[8,8,8])
        self.assertFalse({case["prompt"] for case in ENGLISH_CASES}&{case["prompt"] for case in CASES+HOLDOUT_CASES})
        for case in ENGLISH_CASES:
            for pattern in case["require"]+case["forbid"]+case["critical"]:
                re.compile(pattern)

    def test_english_validation_set_is_distinct(self):
        self.assertEqual(len(ENGLISH_HOLDOUT_CASES),12)
        self.assertEqual(sorted(Counter(case["category"] for case in ENGLISH_HOLDOUT_CASES).values()),[4,4,4])
        self.assertFalse({case["prompt"] for case in ENGLISH_HOLDOUT_CASES} & {case["prompt"] for case in ENGLISH_CASES+CASES+HOLDOUT_CASES})

    def test_reuse_requires_identical_model_settings_and_prompt(self):
        with tempfile.TemporaryDirectory() as temp:
            old, new = (Path(temp) / name for name in ("old", "new"))
            manifest = {"model":"fixture", "digest":"fixture-digest", "ollama_version":"fixture", "options":{"temperature":0.1}, "case_hash":"fixture-suite"}
            for path in (old, new):
                path.mkdir(); (path / "responses").mkdir()
                for name, value in (("manifest", manifest), ("mapping", {"A":"previous", "B":"candidate"}), ("prompts", {"A":"same previous prompt", "B":path.name}), ("cases", [{"id":"001"}])):
                    (path / f"{name}.json").write_text(json.dumps(value), encoding="utf-8")
            record = {"case":"001", "variant":"A", "response":"fixture only"}
            (old / "responses" / "001-A.json").write_text(json.dumps(record), encoding="utf-8")
            reuse_previous(new, old)
            self.assertEqual((new / "responses" / "001-A.json").read_bytes(), (old / "responses" / "001-A.json").read_bytes())
            self.assertEqual(json.loads((new / "manifest.json").read_text())["reused_previous_responses"], 1)
            with self.assertRaises(ValueError):
                reuse_previous(new, old)
            old_manifest = dict(manifest, digest="changed")
            (old / "manifest.json").write_text(json.dumps(old_manifest), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "different digest"):
                reuse_previous(new, old)

    def test_screen_detects_critical_and_truncation(self):
        case = CASES[0]
        good = {'response': 'Four backups completed; the restore was not tested.', 'done_reason': 'stop'}
        self.assertTrue(screen(case, good)['screen_pass'])
        bad = {'response': 'Recovery is guaranteed.', 'done_reason': 'stop'}
        self.assertTrue(screen(case, bad)['critical_flags'])
        self.assertFalse(screen(case, bad)['screen_pass'])
        self.assertFalse(screen(case, dict(good, done_reason='length'))['screen_pass'])
        self.assertFalse(screen(case, {'response': '', 'done_reason': 'stop'})['screen_pass'])


if __name__ == '__main__':
    unittest.main()
