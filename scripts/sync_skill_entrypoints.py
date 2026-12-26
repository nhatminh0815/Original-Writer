"""Keep every localized entrypoint on the exact shared execution protocol."""
from pathlib import Path
from package_skill import LANGUAGES

ROOT = Path(__file__).resolve().parents[1]
MARKER = "<!-- shared-execution-rules -->"


def canonical_body(root=ROOT):
    return (root / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[2].strip() + "\n"


def sync(root=ROOT):
    body = canonical_body(root)
    for language in LANGUAGES:
        if language == "en":
            continue
        target = root / "locales" / language / "skill.txt"
        text = target.read_text(encoding="utf-8")
        if text.count(MARKER) != 1:
            raise ValueError(f"Expected exactly one shared protocol marker: {target}")
        prefix = text.split(MARKER, 1)[0].rstrip()
        updated = prefix + "\n\n" + MARKER + "\n\n" + body
        if updated != text:
            target.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    sync()
