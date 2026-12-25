"""Check the portable bundle contents and overwrite protection."""
import subprocess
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
                self.assertEqual(len(names), 14)
                self.assertEqual([name for name in names if name.endswith(".md") and
                                  name.rsplit("/", 1)[-1].startswith("README")],
                                 ["authentic-ai/README.md"])
                self.assertNotIn("<details>", archive.read("authentic-ai/README.md").decode())
                self.assertIsNone(archive.testzip())
            original = output.read_bytes()
            result = subprocess.run(command, capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(output.read_bytes(), original)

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
