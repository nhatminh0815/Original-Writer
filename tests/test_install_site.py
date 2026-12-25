"""Verify the static installer and its language-specific downloads."""
from pathlib import Path
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_install_site import build, NAMES, language_icon
from package_skill import LANGUAGES, STARTER_LANGUAGES
from analyze_metrics import analyze


class InstallSiteTests(unittest.TestCase):
    def test_new_language_metrics_are_honest(self):
        for code in STARTER_LANGUAGES:
            with self.subTest(language=code):
                result = analyze(NAMES[code], language=code, input_format="plain")
                self.assertEqual(result["language"], code)
                self.assertFalse(result["english_heuristics_enabled"])

    def test_site_contains_one_bundle_per_language(self):
        self.assertEqual(set(NAMES), set(LANGUAGES))
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "site"
            build(output)
            page = (output / "index.html").read_text(encoding="utf-8")
            self.assertIn(f"{len(LANGUAGES)} language editions", page)
            for language in LANGUAGES:
                with self.subTest(language=language):
                    filename = f"authentic-ai-{language}.zip"
                    self.assertIn(f"downloads/{filename}", page)
                    self.assertTrue((output / "flags" / language_icon(language)).is_file())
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
                        if language in STARTER_LANGUAGES:
                            localized_readme = archive.read("authentic-ai/README.md").decode("utf-8")
                            self.assertIn(NAMES[language], localized_readme.splitlines()[0])
                            self.assertIn(f"--language {language}", localized_readme)
                            self.assertTrue(skill.endswith((ROOT / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[2].strip() + "\n"))
                            for ref in ("patterns.md", "human-patterns.md", "voice-samples.md"):
                                self.assertEqual(archive.read("authentic-ai/references/" + ref), (ROOT / "references" / ref).read_bytes())
                        self.assertFalse(any("/flags/" in n or n.endswith("index.html") or "build_install_site.py" in n for n in names))
                        self.assertIsNone(archive.testzip())
            with self.assertRaises(ValueError):
                build(output)


if __name__ == "__main__":
    unittest.main()
