"""Flag possible factual drift in a revision using only supplied local text.

This is a literal-anchor comparison, not a fact checker, authorship detector,
or permission to modify a draft. It never fetches a source or changes a file.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

PATTERNS = {
    "number": re.compile(r"(?<!\w)\d+(?:[.,:/-]\d+)*(?:\s*%)?(?!\w)"),
    "identifier": re.compile(r"\b(?:[A-Z][A-Z0-9]*-\d+[A-Z0-9-]*|10\.\d{4,9}/[^\s<>\"'`]+)\b"),
    "quoted_literal": re.compile(r'"([^"\n]{1,300})"|“([^”\n]{1,300})”|(?<!\w)\'([^\'\n]{1,300})\'(?!\w)|‘([^’\n]{1,300})’|`([^`\n]{1,300})`'),
}


def anchors(text: str) -> dict[str, set[str]]:
    found = {}
    for kind, pattern in PATTERNS.items():
        found[kind] = {next((group for group in m.groups() if group is not None), m.group())
                       for m in pattern.finditer(text)}
    return found


def compare(draft: str, revision: str, evidence: str = "") -> dict:
    original, edited, supplied = map(anchors, (draft, revision, evidence))
    changes = []
    for kind in PATTERNS:
        for value in sorted(edited[kind] - original[kind] - supplied[kind]):
            changes.append({"kind": kind, "change": "new_not_in_supplied_text", "value": value})
        for value in sorted(original[kind] - edited[kind]):
            changes.append({"kind": kind, "change": "missing_from_revision", "value": value})
    return {
        "review_candidates": changes,
        "candidate_count": len(changes),
        "limitation": "Literal comparison only. Reformatting, translation and intentional corrections may be flagged. No findings does not validate facts, citations, meaning or authorship. Review against supplied evidence."
    }


def compare_exact(draft: bytes, revision: bytes) -> dict:
    """Byte-for-byte check for a caller who explicitly expects no changes."""
    return {"identical": draft == revision,
            "limitation": "Exact byte comparison only; it does not judge whether the original needs editing."}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", type=Path)
    parser.add_argument("revision", type=Path)
    parser.add_argument("--evidence", type=Path, help="Optional user-supplied evidence; never downloaded")
    parser.add_argument("--exact", action="store_true", help="Require byte-for-byte identical files when no rewrite is expected")
    args = parser.parse_args()
    if args.exact:
        if args.evidence is not None:
            parser.error("--exact and --evidence are different checks; use separately")
        result = compare_exact(args.draft.read_bytes(), args.revision.read_bytes())
        print(json.dumps(result, ensure_ascii=True, indent=2))
        if not result["identical"]:
            raise SystemExit(2)
        return
    draft, revision = (p.read_text(encoding="utf-8-sig") for p in (args.draft, args.revision))
    evidence = args.evidence.read_text(encoding="utf-8-sig") if args.evidence else ""
    print(json.dumps(compare(draft, revision, evidence), ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
