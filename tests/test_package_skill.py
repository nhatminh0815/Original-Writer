"""Check the portable bundle contents and overwrite protection."""
import subprocess
import json
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class PackageTests(unittest.TestCase):
    def test_portable_bundle(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "skill.zip"
            command = [sys.executable, str(ROOT / "scripts" / "package_skill.py"), str(output)]
            subprocess.run(command, check=True, capture_output=True)
            with ZipFile(output) as archive:
                names = set(archive.namelist())
                self.assertIn("authentic-ai/SKILL.md", names)
                self.assertIn("authentic-ai/scripts/analyze_metrics.py", names)
                self.assertIn("authentic-ai/references/human-patterns.md", names)
                self.assertTrue(all(name.startswith("authentic-ai/") for name in names))
                self.assertIn("authentic-ai/README.md", names)
                self.assertIn("authentic-ai/references/feedback-quality.md", names)
                self.assertIn("references/feedback-quality.md", archive.read("authentic-ai/SKILL.md").decode())
                self.assertIn("authentic-ai/scripts/document_context.py", names)
                self.assertIn("authentic-ai/scripts/check_citations.py", names)
                self.assertIn("authentic-ai/scripts/inspect_unicode.py", names)
                self.assertIn("authentic-ai/references/evidence-and-revision.md", names)
                self.assertIn("authentic-ai/scripts/check_revision.py", names)
                self.assertIn("authentic-ai/PERSONAL-INSTRUCTIONS.md", names)
                self.assertIn("authentic-ai/scripts/evidence_gate.py", names)
                self.assertIn("authentic-ai/scripts/guarded_writer.py", names)
                self.assertIn("authentic-ai/references/english-editorial.md", names)
                self.assertIn("authentic-ai/scripts/english_review.py", names)
                self.assertEqual(len(names), 20)
                self.assertEqual([name for name in names if name.endswith(".md") and
                                  name.rsplit("/", 1)[-1].startswith("README")],
                                 ["authentic-ai/README.md"])
                self.assertNotIn("<details>", archive.read("authentic-ai/README.md").decode())
                self.assertIsNone(archive.testzip())
            original = output.read_bytes()
            result = subprocess.run(command, capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(output.read_bytes(), original)

    def test_extracted_bundle_runs_guarded_host(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            archive_path = folder / "skill.zip"
            subprocess.run([sys.executable, str(ROOT / "scripts/package_skill.py"), str(archive_path)], check=True, capture_output=True)
            with ZipFile(archive_path) as bundle:
                self.assertTrue(all(name.startswith("authentic-ai/") and ".." not in Path(name).parts for name in bundle.namelist()))
                bundle.extractall(folder)
            ledger = folder / "ledger.json"
            ledger.write_text(json.dumps({"version":1,"language":"en","facts":[{"id":"f1","text":"The work is pending.","source":"caller record"}],"blockers":[]}),encoding="utf-8")
            completed = subprocess.run([sys.executable, str(folder / "authentic-ai/scripts/guarded_writer.py"), str(ledger)], check=True,capture_output=True,text=True,cwd=folder)
            report = json.loads(completed.stdout)
            self.assertEqual(report["result"]["text"], "The work is pending.")
            self.assertEqual(report["receipt"]["model_status"], "not_requested")

    def test_selected_language(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        from package_skill import LANGUAGES, bundled_readme

        for language in LANGUAGES:
            with self.subTest(language=language):
                readme = bundled_readme(language)
                self.assertNotIn("<details>", readme)
                self.assertNotIn("README.fr.md", readme)
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "french.zip"
            command = [sys.executable, str(ROOT / "scripts" / "package_skill.py"),
                       str(output), "--language", "fr"]
            subprocess.run(command, check=True, capture_output=True)
            with ZipFile(output) as archive:
                self.assertIn("## Installation", archive.read("authentic-ai/README.md").decode())
            invalid = Path(temp) / "invalid.zip"
            command = [sys.executable, str(ROOT / "scripts" / "package_skill.py"),
                       str(invalid), "--language", "../fr"]
            self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)
            self.assertFalse(invalid.exists())


if __name__ == "__main__":
    unittest.main()
