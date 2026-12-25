"""Extract prose conservatively and identify unfinished-document candidates.

This is not a full Markdown or citation parser. No links are fetched.
"""
from __future__ import annotations

import re

FENCE = re.compile(r"^ {0,3}([\x60~]{3,})(.*)$")
HEADING = re.compile(r"^ {0,3}#{1,6}\s+")
SETEXT = re.compile(r"^ {0,3}(?:=+|-+)\s*$")
RULE = re.compile(r"^ {0,3}(?:(?:\*\s*){3,}|(?:-\s*){3,}|(?:_\s*){3,})$")
DEFINITION = re.compile(r"^ {0,3}\[([^\]\n]+)\]:\s*\S")
INLINE_CODE = re.compile(r"(?<!\x60)(\x60+)(?!\x60)[^\n]*?(?<!\x60)\1(?!\x60)")
INLINE_LINK = re.compile(r"(!?)\[([^\]\n]*)\]\((?:[^()\n]|\([^()\n]*\))*\)")
REFERENCE = re.compile(r"(!?)\[([^\]\n]+)\]\[([^\]\n]*)\]")
URL = re.compile(r"https?://[^\s<>()]+", re.I)
PLACEHOLDER = re.compile(
    r"\[(?:DATE|NAME|SOURCE(?:_URL)?|URL|TITLE|INSERT[^\]\n]{0,80}|"
    r"PLACEHOLDER|TBD|TODO)\]|\{\{(?:PLACEHOLDER|INSERT[^}\n]{0,80})\}\}"
    r"|\b(?:YYYY-MM-DD|20\d\d-[xX]{2}-[xX]{2}|INSERT_SOURCE_URL(?:_\d+)?)\b", re.I
)
DRAFT_NOTE = re.compile(r"\b(?:TODO|TBD|FIXME)\b")


def normalized_label(label: str) -> str:
    return " ".join(label.casefold().split())


def prepare_document(text: str, input_format: str = "markdown") -> tuple[str, list[dict], dict]:
    """Return prose and advisory document findings, leaving input untouched."""
    if input_format not in {"markdown", "plain"}:
        raise ValueError("input format must be markdown or plain")
    flags: list[dict] = []
    counts: dict[str, int] = {}
    seen: set[tuple[int, str]] = set()

    def flag(line: int, kind: str):
        if (line, kind) not in seen:
            flags.append({"line": line, "kind": kind})
            seen.add((line, kind))

    def excluded(kind: str, amount: int = 1):
        counts[kind] = counts.get(kind, 0) + amount

    lines = text.splitlines(keepends=True)
    comment_line: int | None = None
    comment_note = False
    definitions: set[str] = set()
    retained: list[tuple[int, str]] = []
    fence: tuple[str, int] | None = None

    for idx, line in enumerate(lines):
        n = idx + 1
        raw = line.rstrip("\r\n")
        if input_format == "markdown":
            marker = FENCE.match(raw)
            if marker and len(set(marker.group(1))) != 1:
                marker = None
            if fence:
                if marker and marker.group(1)[0] == fence[0][0] and len(marker.group(1)) >= len(fence[0]) and not marker.group(2).strip():
                    fence = None
                excluded("fenced_code_lines")
                retained.append((n, "\n"))
                continue
            if marker and comment_line is None:
                fence = (marker.group(1), n)
                excluded("fenced_code_lines")
                retained.append((n, "\n"))
                continue

            # Treat inline code as data before checking for hidden comments.
            line, removed = INLINE_CODE.subn(" ", line)
            if removed:
                excluded("inline_code", removed)
            chunks: list[str] = []
            remaining = line
            while remaining:
                if comment_line is None:
                    prefix, marker, tail = remaining.partition("<!--")
                    chunks.append(prefix)
                    if not marker:
                        break
                    comment_line, comment_note = n, False
                    excluded("html_comments")
                    remaining = tail
                else:
                    part, marker, tail = remaining.partition("-->")
                    comment_note |= bool(DRAFT_NOTE.search(part))
                    if not marker:
                        break
                    if comment_note:
                        flag(comment_line, "editor_note_candidate")
                    comment_line, comment_note = None, False
                    remaining = tail
            line = "".join(chunks).rstrip("\r\n") + ("\n" if line.endswith(("\n", "\r")) else "")
            raw = line.rstrip("\r\n")
            definition = DEFINITION.match(raw)
            if definition:
                if PLACEHOLDER.search(raw):
                    flag(n, "placeholder_candidate")
                definitions.add(normalized_label(definition.group(1)))
                excluded("reference_definitions")
                retained.append((n, "\n"))
                continue
            if re.match(r"^ {0,3}>", raw):
                excluded("blockquote_lines")
                retained.append((n, "\n"))
                continue
            next_setext = (
                idx + 1 < len(lines) and bool(raw.strip())
                and bool(SETEXT.match(lines[idx + 1].rstrip("\r\n")))
                and not RULE.match(raw)
            )
            if HEADING.match(raw) or RULE.match(raw) or next_setext:
                excluded("headings_or_rules")
                retained.append((n, "\n"))
                continue
            if idx and SETEXT.match(raw) and lines[idx - 1].strip():
                excluded("headings_or_rules")
                retained.append((n, "\n"))
                continue
        retained.append((n, line))

    if fence:
        flag(fence[1], "unclosed_code_fence")
    if comment_line is not None:
        flag(comment_line, "unclosed_html_comment")
        if comment_note:
            flag(comment_line, "editor_note_candidate")

    prose: list[str] = []
    for n, line in retained:
        if input_format == "markdown":
            line, removed = INLINE_CODE.subn(" ", line)
            if removed:
                excluded("inline_code", removed)

            def link(match):
                if PLACEHOLDER.search(match.group()):
                    flag(n, "placeholder_candidate")
                excluded("link_destinations")
                return " " if match.group(1) else match.group(2)

            line = INLINE_LINK.sub(link, line)

            def reference(match):
                ref = normalized_label(match.group(3) or match.group(2))
                if ref not in definitions:
                    flag(n, "unresolved_reference_candidate")
                excluded("reference_markers")
                return " " if match.group(1) else match.group(2)

            line = REFERENCE.sub(reference, line)

            def url(match):
                excluded("bare_urls")
                value = match.group()
                trimmed = value.rstrip(".,;:!?")
                return " " + value[len(trimmed):]

            line = URL.sub(url, line)
        if PLACEHOLDER.search(line):
            flag(n, "placeholder_candidate")
        if DRAFT_NOTE.search(line):
            flag(n, "editor_note_candidate")
        prose.append(line)
    return "".join(prose), sorted(flags, key=lambda x: (x["line"], x["kind"])), counts
