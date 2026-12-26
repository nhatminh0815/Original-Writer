"""Verify the documented browser installation routes use real portable artifacts."""
import re
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from package_skill import LANGUAGES, STARTER_LANGUAGES, bundled_readme, package
from sync_skill_entrypoints import canonical_body, MARKER


class ChatAppInstallationTests(unittest.TestCase):
    def test_browser_setup_guide_is_discoverable(self):
        path = ROOT / "docs/chat-app-installation.md"
        guide = path.read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        website = (ROOT / "website/index.html").read_text(encoding="utf-8")
        self.assertIn("docs/chat-app-installation.md", readme)
        self.assertIn("https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md", website)
        for lang in LANGUAGES:
            with self.subTest(language=lang):
                self.assertIn("https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md", bundled_readme(lang))
        for host in ("ChatGPT: native Skills", "ChatGPT: personal or project setup", "Claude: native custom Skills", "Gemini: custom Gem", "Other AI assistants and local models"):
            self.assertIn(host, guide)
        for relative in re.findall(r"\]\((\.\./[^)]+)\)", guide):
            self.assertTrue((path.parent / relative).is_file(), relative)
        self.assertIn("not a standalone ChatGPT plugin ZIP", guide)
        self.assertIn("not native skill discovery", guide)

    def test_downloads_match_native_folder_structure(self):
        with tempfile.TemporaryDirectory() as temp:
            for lang in LANGUAGES:
                with self.subTest(language=lang):
                    archive = Path(temp) / f"authentic-ai-{lang}.zip"
                    package(archive, lang)
                    with ZipFile(archive) as zipfile:
                        names = zipfile.namelist()
                        self.assertEqual({name.split('/')[0] for name in names}, {"authentic-ai"})
                        skill = zipfile.read("authentic-ai/SKILL.md").decode("utf-8-sig")
                        frontmatter = skill.split("---", 2)[1]
                        self.assertIn("name: authentic-ai", frontmatter)
                        self.assertRegex(frontmatter, r"(?m)^description:\s*\S")
                        self.assertFalse(any("website/" in name or "chat-app-installation.md" in name for name in names))
                        self.assertIn("authentic-ai/scripts/check_revision.py", names)
                        self.assertIn("authentic-ai/scripts/evidence_gate.py", names)
                        self.assertIn("authentic-ai/scripts/guarded_writer.py", names)
                        self.assertIn("authentic-ai/references/english-editorial.md", names)
                        self.assertIn("authentic-ai/scripts/english_review.py", names)
                        self.assertIn("authentic-ai/PERSONAL-INSTRUCTIONS.md", names)
                        if lang != "en":
                            self.assertEqual(skill.split(MARKER, 1)[1].replace("\r\n", "\n").strip(), canonical_body().strip())
                        localized = lang != "en" and lang not in STARTER_LANGUAGES
                        self.assertEqual("authentic-ai/references/localized-workflow.md" in names, localized)
                        if localized:
                            self.assertIn("shared rules take precedence", skill)
                            self.assertIn("Optional localized editorial background", zipfile.read("authentic-ai/references/localized-workflow.md").decode("utf-8"))
                    archive.unlink()


if __name__ == "__main__":
    unittest.main()
