"""Inspect invisible Unicode in UTF-8 text and optionally remove selected marks.

Format/control characters do not establish authorship or watermark provenance.
The original file is never overwritten. Preserve language shaping, direction,
variation selectors, and required disclosures.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import sys
import unicodedata

# These may be unwanted paste artifacts but have legitimate typographic uses.
REVIEWABLE = {"\u200b", "\u2060", "\ufeff", "\u00ad"}
# These affect scripts, language direction, emoji or presentation.
PROTECTED = {"\u200c", "\u200d", "\u061c", "\u200e", "\u200f", "\u202a", "\u202b",
             "\u202c", "\u202d", "\u202e", "\u2066", "\u2067", "\u2068", "\u2069"}


def codepoint(char: str) -> str:
    return f"U+{ord(char):04X}"


def inspect(text: str) -> list[dict]:
    seen = Counter(c for c in text if unicodedata.category(c) in {"Cf", "Cc"} and c not in "\r\n\t")
    return [
        {"codepoint": codepoint(c), "name": unicodedata.name(c, "UNNAMED CONTROL"), "count": n,
         "status": "review_before_removal" if c in REVIEWABLE else "preserve_or_manual_review"}
        for c, n in sorted(seen.items())
    ]


def clean_selected(text: str, selected: set[str]) -> tuple[str, dict[str, int]]:
    if selected - REVIEWABLE or selected & PROTECTED:
        raise ValueError("Only explicitly selected reviewable format characters can be removed")
    removed = {codepoint(c): text.count(c) for c in sorted(selected) if c in text}
    return "".join(c for c in text if c not in selected), removed


def parse_codepoint(value: str) -> str:
    try:
        if not value.upper().startswith("U+"):
            raise ValueError()
        char = chr(int(value[2:], 16))
    except (ValueError, OverflowError):
        raise argparse.ArgumentTypeError("Use a Unicode code point such as U+200B") from None
    if char not in REVIEWABLE:
        raise argparse.ArgumentTypeError("Character is not in the conservative removal set")
    return char


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--remove", action="append", type=parse_codepoint, default=[])
    parser.add_argument("--output", type=Path, help="New UTF-8 file; never overwritten")
    args = parser.parse_args()
    if bool(args.remove) != bool(args.output):
        parser.error("--remove and --output must be used together")
    try:
        # Preserve line endings exactly and include a possible leading BOM.
        text = args.file.read_bytes().decode("utf-8")
        report = {"observed": inspect(text), "removed": {}, "provenance_claim": "none"}
        if args.remove:
            clean, removed = clean_selected(text, set(args.remove))
            with args.output.open("xb") as target:
                target.write(clean.encode("utf-8"))
            report["removed"] = removed
        print(json.dumps(report, indent=2, ensure_ascii=True))
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Unicode inspection failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
