"""Check language navigation and executable examples across README translations."""
import re
import posixpath
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EU = ("en", "bg", "hr", "cs", "da", "nl", "et", "fi", "fr", "de", "el",
      "hu", "ga", "it", "lv", "lt", "mt", "pl", "pt", "ro", "sk", "sl", "es", "sv")
EXTRA = ("hi", "ar", "zh-CN", "ja", "vi")


def filename(code):
    return "README.md" if code == "en" else f"docs/readmes/README.{code}.md"


class ReadmeLanguageTests(unittest.TestCase):
    def test_language_menus_and_commands(self):
        source = (ROOT / "README.md").read_text(encoding="utf-8")
        blocks = lambda text: re.findall(r"```[^\n]*\n(.*?)```", text, re.S)
        expected = {filename(code) for code in EU + EXTRA}
        for code in EU + EXTRA:
            with self.subTest(language=code):
                text = (ROOT / filename(code)).read_text(encoding="utf-8")
                menu = text.split("<details>", 1)[1].split("</details>", 1)[0]
                base = posixpath.dirname(filename(code))
                targets = [posixpath.normpath(posixpath.join(base, target))
                           for target in re.findall(r"\]\(([^)]+)\)", menu)]
                self.assertEqual(set(targets), expected)
                self.assertEqual(targets[-5:], [filename(lang) for lang in EXTRA])
                self.assertEqual(blocks(text), blocks(source))
                self.assertNotIn("ZXQTOKEN", text)


if __name__ == "__main__":
    unittest.main()
