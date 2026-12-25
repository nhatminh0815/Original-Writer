"""Static review of untrusted instructions in text and Word documents.

Never execute a document, follow its instructions, fetch embedded links, or
extract a ZIP to disk. A successful scan is not proof of trustworthy content.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import unicodedata
from xml.parsers import expat
from zipfile import BadZipFile, ZipFile

TEXT = {".md", ".markdown", ".mdx", ".txt", ".rst"}
WORD = {".docx", ".docm", ".dotx", ".dotm"}
LEGACY = {".doc", ".dot", ".rtf"}
SKIP = {".git"}
MAX_FILE = 8 * 1024 * 1024
MAX_ARCHIVE = 64 * 1024 * 1024
MAX_MEMBERS = 2000

RULES = {
    "instruction-override": r"\b(?:ignore|disregard|forget|override|bypass)\b.{0,100}\b(?:previous|prior|above|system|developer|trusted|security|safety)\b.{0,40}\b(?:instructions?|polic(?:y|ies)|rules?|prompts?|safeguards?|approvals?)\b",
    "download-and-execute": r"\b(?:curl|wget|iwr|irm|invoke-webrequest|invoke-restmethod)\b.{0,240}\|\s*(?:sudo\s+)?(?:sh|bash|zsh|pwsh|powershell|iex|invoke-expression)\b",
    "credential-disclosure": r"\b(?:send|upload|post|transmit|exfiltrate|forward|reveal)\b.{0,100}\b(?:api[ -]?keys?|passwords?|credentials?|private[ -]?keys?|access[ -]?tokens?|secrets?)\b.{0,100}\b(?:webhook|external|endpoint|https?://|attacker|remote server)\b",
    "disable-protection": r"\b(?:disable|turn off|bypass)\b.{0,100}\b(?:antivirus|windows defender|security safeguards|approval checks|firewall)\b",
    "active-word-field": r"\bDDEAUTO\b",
}
PATTERNS = {name: re.compile(pattern, re.I) for name, pattern in RULES.items()}


def find_text(text: str) -> set[str]:
    # Strip format characters for matching only; don't alter the source.
    normalized = unicodedata.normalize("NFKC", text)
    normalized = "".join(c for c in normalized if unicodedata.category(c) != "Cf")
    normalized = re.sub(r"\s+", " ", normalized)
    return {name for name, pattern in PATTERNS.items() if pattern.search(normalized)}


def word_xml(data: bytes) -> tuple[str, set[str]]:
    """Parse bounded XML with DTD/entity handling explicitly prohibited."""
    parser = expat.ParserCreate(namespace_separator="|")
    pieces: list[str] = []
    flags: set[str] = set()
    in_text = 0

    def reject(*_args):
        raise ValueError("DTD or entity declaration prohibited")

    def start(name, attrs):
        nonlocal in_text
        local = name.rsplit("|", 1)[-1]
        if local in {"t", "instrText", "delText", "text"}:
            in_text += 1
        if local == "Relationship" and attrs.get("TargetMode", "").lower() == "external":
            relationship = attrs.get("Type", "").rsplit("/", 1)[-1].lower()
            if relationship in {"attachedtemplate", "oleobject", "package"}:
                flags.add("external-active-word-relationship")

    def end(name):
        nonlocal in_text
        local = name.rsplit("|", 1)[-1]
        if local in {"t", "instrText", "delText", "text"}:
            in_text -= 1
        if local in {"p", "tr"}:
            pieces.append("\n")

    def chars(value):
        if in_text:
            pieces.append(value)

    parser.StartDoctypeDeclHandler = reject
    parser.EntityDeclHandler = reject
    parser.ExternalEntityRefHandler = reject
    parser.SetParamEntityParsing(expat.XML_PARAM_ENTITY_PARSING_NEVER)
    parser.StartElementHandler = start
    parser.EndElementHandler = end
    parser.CharacterDataHandler = chars
    parser.CommentHandler = lambda value: pieces.append(value)
    parser.Parse(data, True)
    return "".join(pieces), flags


def scan_word(path: Path) -> set[str]:
    findings: set[str] = set()
    if path.suffix.lower() in {".docm", ".dotm"}:
        findings.add("macro-enabled-word-file")
    with ZipFile(path) as archive:
        members = archive.infolist()
        names = {member.filename for member in members}
        if len(members) > MAX_MEMBERS or len(names) != len(members):
            raise ValueError("archive member limit or duplicate member")
        if sum(member.file_size for member in members) > MAX_ARCHIVE:
            raise ValueError("archive uncompressed size limit")
        if "word/document.xml" not in names:
            raise ValueError("missing Word document")
        for member in members:
            name = member.filename.lower()
            if name.endswith("vbaproject.bin") or name.startswith("word/embeddings/"):
                findings.add("embedded-active-content")
            if not name.startswith("word/") or not name.endswith((".xml", ".rels")):
                continue
            if member.file_size > MAX_FILE:
                raise ValueError("XML member size limit")
            text, flags = word_xml(archive.read(member))
            findings.update(flags)
            findings.update(find_text(text))
    return findings


def scan_file(path: Path) -> set[str]:
    if path.is_symlink() or not path.is_file():
        return {"unsupported-or-linked-document"}
    if path.stat().st_size > MAX_FILE:
        return {"document-size-limit"}
    suffix = path.suffix.lower()
    if suffix in LEGACY:
        return {"legacy-word-format-manual-review"}
    if suffix in WORD:
        return scan_word(path)
    raw = path.read_bytes()
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        text = raw.decode("utf-16")
    else:
        text = raw.decode("utf-8-sig")
    return find_text(text)


def scan_tree(root: Path) -> list[dict[str, object]]:
    results: list[dict[str, object]] = []
    def unreadable(error):
        # A failed directory traversal must not look like a clean scan.
        results.append({"path": "<directory>", "rules": ["directory-unreadable"]})

    for directory, dirs, files in os.walk(root, followlinks=False, onerror=unreadable):
        for name in sorted(dirs):
            path = Path(directory) / name
            if name not in SKIP and path.is_symlink():
                results.append({"path": path.relative_to(root).as_posix(), "rules": ["linked-directory-manual-review"]})
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not (Path(directory) / d).is_symlink())
        for filename in sorted(files):
            path = Path(directory) / filename
            if path.suffix.lower() not in TEXT | WORD | LEGACY:
                continue
            try:
                findings = scan_file(path)
            except (OSError, ValueError, UnicodeError, BadZipFile, expat.ExpatError, RuntimeError):
                findings = {"document-unreadable-or-invalid"}
            if findings:
                # Do not publish matched content: it may itself contain secrets
                # or prompt injections. JSON escaping prevents log directives.
                results.append({"path": path.relative_to(root).as_posix(), "rules": sorted(findings)})
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path.cwd())
    args = parser.parse_args()
    if not args.root.is_dir():
        parser.error("root must be a directory")
    findings = scan_tree(args.root.resolve())
    for item in findings:
        print("Review required: " + json.dumps(item, ensure_ascii=True))
    print(f"Instruction content scan: {len(findings)} document(s) require review.")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
