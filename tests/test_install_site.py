"""Verify the static installer and its language-specific downloads."""
from pathlib import Path
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_install_site import build, NAMES
from package_skill import LANGUAGES


class InstallSiteTests(unittest.TestCase):
    def test_site_contains_one_bundle_per_language(self):
        self.assertEqual(set(NAMES), set(LANGUAGES))
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "site"
            build(output)
            page = (output / "index.html").read_text(encoding="utf-8")
            for language in LANGUAGES:
                with self.subTest(language=language):
                    filename = f"authentic-ai-{language}.zip"
                    self.assertIn(f"downloads/{filename}", page)
                    with ZipFile(output / "downloads" / filename) as archive:
                        names = archive.namelist()
                        self.assertEqual([n for n in names if "/README" in n],
                                         ["authentic-ai/README.md"])
                        skill = archive.read("authentic-ai/SKILL.md").decode("utf-8").replace("\r\n", "\n")
                        self.assertTrue(skill.startswith("---\nname: authentic-ai\n"))
                        self.assertIn("references/feedback-quality.md", skill)
                        self.assertIn("references/evidence-and-revision.md", skill)
                        for entry in ("references/evidence-and-revision.md", "scripts/document_context.py", "scripts/check_citations.py", "scripts/inspect_unicode.py"):
                            self.assertIn("authentic-ai/" + entry, archive.namelist())
                        self.assertEqual(archive.read("authentic-ai/references/feedback-quality.md"),
                                         (ROOT / "references" / "feedback-quality.md").read_bytes())
                        if language != "en":
                            local = ROOT / "locales" / language / "skill.txt"
                            self.assertEqual(skill, local.read_text(encoding="utf-8"))
                        self.assertIsNone(archive.testzip())
            with self.assertRaises(ValueError):
                build(output)


if __name__ == "__main__":
    unittest.main()
