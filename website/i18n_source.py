"""Canonical English copy for the static site's translation catalogs."""
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from package_skill import LANGUAGES

# Brand names, code paths, section labels, and placeholders remain literal.
LITERAL = {
    "Original Writer", "Original Writer.", "Original Writer. ", "GitHub", "AI Truthfulness Benchmark",
    "Codex", "Claude Code", "Gemini CLI", "Copilot", "Cursor", "GitHub Copilot",
    "ChatGPT · Claude · Gemini", "Codex, Gemini CLI", "English", "English (US)", "EN", "OPTIONS", "CHOICES", "LINKS",
    "authentic-ai/SKILL.md", "~/.agents/skills/", "~/.claude/skills/",
    "~/.copilot/skills/", "~/.cursor/skills/", "A", "R", "E",
}
DYNAMIC = [
    "Select language edition: {name}", "Language edition: {name}",
    "Localized quickstart; shared references in English.",
    "Language edition; shared guidance may be in English.",
    "Read the draft.", "Start with the exact words before proposing changes.",
    "Keep the limitation.", "It tells the reader exactly what hasn't been verified.",
    "Preserve the meaning.", "The revision cuts vague wording and keeps the untested limitation.",
    "Draft", "Audit", "Revision", "Copy", "Copied", "Retry", "Copied: {text}",
    "Could not copy. Select the text manually.",
    "Website translation could not be loaded. English is shown.",
    "Website translations are machine-assisted and may need native-speaker review.",
]
def translatable(value):
    return value not in LITERAL and any(c.isalpha() for c in value) and not re.fullmatch(r"OW / \d+|\d+ / [A-Z]", value)

class CopyParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.keys = {}
    def add(self, raw):
        if not raw:
            return
        key = raw.strip()
        if translatable(key):
            self.keys[key] = key
    def handle_data(self, data):
        self.add(data)
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        for key in ("aria-label", "title", "placeholder"):
            self.add(values.get(key))
        if tag == "meta" and (values.get("name") == "description" or values.get("property") in {"og:title", "og:description"}):
            self.add(values.get("content"))

def source_catalog():
    parser = CopyParser()
    parser.feed((ROOT / "website/index.html").read_text(encoding="utf-8").replace("LANGUAGE_COUNT", str(len(LANGUAGES))))
    for key in DYNAMIC:
        parser.add(key)
    return parser.keys

if __name__ == "__main__":
    print(json.dumps(source_catalog(), ensure_ascii=True, indent=2))
