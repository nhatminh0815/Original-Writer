"""Verify the static installer and its language-specific downloads."""
import json
from html.parser import HTMLParser
import re
import unicodedata
from pathlib import Path
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_install_site import build, NAMES, ENGLISH_NAMES, language_icon
from package_skill import LANGUAGES, STARTER_LANGUAGES
sys.path.insert(0, str(ROOT / "website"))
from i18n_source import source_catalog
from analyze_metrics import analyze


class InstallSiteTests(unittest.TestCase):
    def test_asset_urls_are_static_and_complete(self):
        app = (ROOT / "website/app.js").read_text(encoding="utf-8")
        match = re.search(r"const editionAssets = Object\.freeze\((\{.*?\})\);", app, re.S)
        self.assertIsNotNone(match)
        assets = json.loads(match.group(1))
        expected = {code: [f"downloads/authentic-ai-{code}.zip", f"flags/{language_icon(code)}"] for code in LANGUAGES}
        expected["en-us"] = ["downloads/authentic-ai-en.zip", "flags/us.svg"]
        self.assertEqual(assets, expected)
        self.assertIn("Object.hasOwn(editionAssets, code)", app)
        self.assertIn("const defaultEdition = 'en-us';", app)
        self.assertIn("language.value = defaultEdition;", app)
        self.assertNotIn("navigator.language", app)
        self.assertIn("download.href = downloadPath;", app)
        self.assertNotIn("download.href = 'downloads/", app)

    def test_no_executable_inline_or_external_assets(self):
        class SiteParser(HTMLParser):
            def __init__(self):
                super().__init__()
                self.script_sources = []
                self.policy = None
            def handle_starttag(self, tag, attrs):
                values = dict(attrs)
                if tag == 'meta' and values.get('http-equiv', '').lower() == 'content-security-policy':
                    self.policy = values['content']
                if tag == 'script':
                    if self.policy is None:
                        raise AssertionError('CSP must precede scripts')
                    self.script_sources.append(values.get('src'))
                if any(key.startswith('on') or key == 'style' for key in values):
                    raise AssertionError('Inline event or style attribute')
                if tag in ('iframe', 'object', 'embed', 'base', 'form'):
                    raise AssertionError(f'Unexpected active element: {tag}')
        parser = SiteParser()
        parser.feed((ROOT / 'website/index.html').read_text(encoding='utf-8'))
        self.assertEqual(parser.script_sources, ['theme.js', 'i18n.js', 'app.js'])
        for rule in ("default-src 'none'", "script-src 'self'", "script-src-attr 'none'", "object-src 'none'", "base-uri 'none'", "form-action 'none'", "frame-src 'none'", "connect-src 'self'"):
            self.assertIn(rule, parser.policy)
        self.assertNotIn('unsafe-inline', parser.policy)
        self.assertNotIn('unsafe-eval', parser.policy)

    def test_new_language_metrics_are_honest(self):
        for code in STARTER_LANGUAGES:
            with self.subTest(language=code):
                result = analyze(NAMES[code], language=code, input_format="plain")
                self.assertEqual(result["language"], code)
                self.assertFalse(result["english_heuristics_enabled"])

    def test_website_translation_catalog_integrity(self):
        source = source_catalog()
        protected = ("Original Writer", "authentic-ai", "Linux", "GitHub", "ZIP", "MIT", "68")
        scripts = {
            "ar": "ARABIC", "fa": "ARABIC", "ur": "ARABIC", "ps": "ARABIC", "sd": "ARABIC",
            "he": "HEBREW", "bg": "CYRILLIC", "ru": "CYRILLIC", "kk": "CYRILLIC", "ky": "CYRILLIC",
            "mn": "CYRILLIC", "tg": "CYRILLIC", "hy": "ARMENIAN", "ka": "GEORGIAN", "el": "GREEK",
            "hi": "DEVANAGARI", "mr": "DEVANAGARI", "ne": "DEVANAGARI", "bn": "BENGALI", "as": "BENGALI",
            "gu": "GUJARATI", "ta": "TAMIL", "te": "TELUGU", "kn": "KANNADA", "ml": "MALAYALAM",
            "pa": "GURMUKHI", "or": "ORIYA", "si": "SINHALA", "km": "KHMER", "lo": "LAO", "my": "MYANMAR",
            "th": "THAI", "ko": "HANGUL", "zh-cn": "CJK", "zh-tw": "CJK", "ja": ("HIRAGANA", "KATAKANA", "CJK"),
        }
        for code in LANGUAGES:
            with self.subTest(language=code):
                file = ROOT / "website/i18n" / f"{code}.json"
                data = json.loads(file.read_text(encoding="utf-8"))
                self.assertEqual(set(data), set(source))
                for key, value in data.items():
                    self.assertTrue(any(c.isalpha() for c in value), (code, key))
                    self.assertEqual(set(re.findall(r"\{(name|text)\}", key)), set(re.findall(r"\{(name|text)\}", value)), (code, key))
                    for token in protected:
                        if token in key:
                            self.assertIn(token, value, (code, key))
                if code in scripts:
                    names = scripts[code] if isinstance(scripts[code], tuple) else (scripts[code],)
                    count = sum(any(any(name in unicodedata.name(c, "") for name in names) for c in value) for value in data.values())
                    self.assertGreater(count, len(data) * .75, (code, count))

    def test_site_contains_one_bundle_per_language(self):
        self.assertEqual(set(NAMES), set(LANGUAGES))
        self.assertEqual(set(ENGLISH_NAMES), set(LANGUAGES))
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "site"
            build(output)
            page = (output / "index.html").read_text(encoding="utf-8")
            self.assertIn(f"{len(LANGUAGES)} language editions", page)
            self.assertIn('id="header-language"', page)
            self.assertEqual(page.count('id="language-search"'), 1)
            self.assertLess(page.index('value="en-us"'), page.index('value="en"'))
            self.assertIn('English (US)', page)
            self.assertIn('<html lang="en-US">', page)
            self.assertIn('id="header-flag" class="flag" src="flags/us.svg"', page)
            self.assertIn('id="selected-flag" src="flags/us.svg"', page)
            self.assertIn('English (UK)', page)
            us_flag = (output / 'flags/us.svg').read_text(encoding='utf-8')
            self.assertIn('viewBox="0 0 160 120"', us_flag)
            self.assertEqual(us_flag.count('<polygon '), 50)
            self.assertEqual(us_flag.count('fill="#b31942"'), 7)
            self.assertEqual(len(list((output / 'downloads').glob('*.zip'))), len(LANGUAGES))
            self.assertLess((output / "logo.png").stat().st_size, (ROOT / "assets/original-writer-logo.png").stat().st_size)
            for filename in ("styles.css", "theme.js", "i18n.js", "app.js"):
                self.assertIn(filename, page)
                self.assertEqual((output / filename).read_bytes(), (ROOT / "website" / filename).read_bytes())
            self.assertIn('<title>Original Writer | AI Writing Editor &amp; Agent Skill</title>', page)
            self.assertIn('<link rel="canonical" href="https://original-writer.github.io/">', page)
            self.assertIn('itemtype="https://schema.org/WebSite"', page)
            self.assertIn('itemprop="codeRepository" href="https://github.com/nhatminh0815/Original-Writer"', page)
            self.assertIn('Sitemap: https://original-writer.github.io/sitemap.xml', (output / "robots.txt").read_text(encoding="utf-8"))
            from xml.etree import ElementTree
            sitemap = ElementTree.parse(output / "sitemap.xml")
            self.assertEqual([x.text for x in sitemap.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")], ["https://original-writer.github.io/"])
            self.assertNotIn("LANGUAGE_COUNT", page)
            original_copy = source_catalog()
            self.assertEqual(json.loads((output / "i18n/en.json").read_text(encoding="utf-8")), original_copy)
            self.assertEqual({f.stem for f in (output / "i18n").glob("*.json")}, set(LANGUAGES))
            for code in LANGUAGES:
                translated = json.loads((output / f"i18n/{code}.json").read_text(encoding="utf-8"))
                self.assertEqual(set(translated), set(original_copy))
                self.assertTrue(all(isinstance(value, str) and any(c.isalpha() for c in value) for value in translated.values()))
                if code != "en":
                    self.assertGreater(sum(key != value for key, value in translated.items()), len(translated) // 2, code)

            for theme in ("system", "light", "dark"):
                self.assertIn(f'name="theme" id="theme-{theme}" value="{theme}"', page)
            self.assertNotIn('<select id="theme"', page)
            self.assertIn('id="replay-edit" hidden', page)
            self.assertIn('id="replay-status"', page)
            self.assertLess(page.index('id="example"'), page.index('id="modes"'))
            self.assertLess(page.index('id="modes"'), page.index('id="installer"'))
            for stage in ("draft", "audit", "revision"):
                self.assertIn(f'name="example-stage" id="stage-{stage}" value="{stage}"', page)
            for agent in ("codex", "claude", "gemini", "copilot", "cursor"):
                self.assertIn(f'name="agent" id="agent-{agent}" value="{agent}"', page)
            self.assertIn("~/.copilot/skills/", page)
            self.assertIn('data-copy="agent-path" hidden', page)
            self.assertIn('id="copy-status"', page)
            self.assertIn("prefers-reduced-motion", (output / "styles.css").read_text(encoding="utf-8"))
            for language in LANGUAGES:
                with self.subTest(language=language):
                    filename = f"authentic-ai-{language}.zip"
                    self.assertIn(f"downloads/{filename}", page)
                    self.assertIn(f'data-search="{ENGLISH_NAMES[language]}"', page)
                    self.assertTrue((output / "flags" / language_icon(language)).is_file())
                    self.assertNotEqual(language_icon(language), "globe.svg")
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
                        self.assertFalse(any("/flags/" in n or n.endswith(("index.html", "styles.css", "theme.js", "i18n.js", "app.js")) or "/i18n/" in n or "build_install_site.py" in n for n in names))
                        self.assertIsNone(archive.testzip())
            with self.assertRaises(ValueError):
                build(output)


if __name__ == "__main__":
    unittest.main()
