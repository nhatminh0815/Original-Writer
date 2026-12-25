"""Check citation identifiers; optional DOI metadata lookup, never claim verification."""
from __future__ import annotations

import argparse
import http.client
import json
from pathlib import Path
import re
import sys
from urllib.parse import quote

DOI = re.compile(r"(?:\bdoi\s*:\s*|https?://(?:dx\.)?doi\.org/)([^\s<>\]\)]+)", re.I)
ISBN = re.compile(r"\bISBN(?:-1[03])?\s*:?\s*([0-9Xx][0-9Xx -]{8,29})", re.I)


def valid_doi(value: str) -> bool:
    return bool(re.fullmatch(r"10\.\d{4,9}/[^\s<>]+", value, re.I))


def valid_isbn(value: str) -> bool:
    digits = value.replace("-", "").replace(" ", "").upper()
    if re.fullmatch(r"\d{9}[\dX]", digits):
        return sum((10 - i) * (10 if ch == "X" else int(ch)) for i, ch in enumerate(digits)) % 11 == 0
    if re.fullmatch(r"\d{13}", digits):
        return sum(int(ch) * (1 if i % 2 == 0 else 3) for i, ch in enumerate(digits)) % 10 == 0
    return False


def inspect_identifiers(text: str) -> list[dict]:
    results = []
    for line_number, line in enumerate(text.splitlines(), 1):
        for kind, pattern, validator in (("DOI", DOI, valid_doi), ("ISBN", ISBN, valid_isbn)):
            for match in pattern.finditer(line):
                value = match.group(1).rstrip(".,;: ")
                results.append({"line": line_number, "kind": kind, "identifier": value,
                                "format_status": "valid" if validator(value) else "review",
                                "metadata_status": "not_checked", "claim_support": "not_checked"})
    return results


def crossref_lookup(doi: str) -> dict:
    """Only sends a syntactically valid DOI to Crossref's fixed HTTPS host."""
    if not valid_doi(doi):
        return {"metadata_status": "invalid_identifier"}
    connection = http.client.HTTPSConnection("api.crossref.org", timeout=10)
    try:
        connection.request("GET", "/works/" + quote(doi, safe=""),
                           headers={"User-Agent": "OriginalWriter/1.0 (DOI metadata audit)"})
        response = connection.getresponse()
        if response.status != 200:
            return {"metadata_status": "not_found_in_crossref" if response.status == 404 else "lookup_unavailable",
                    "http_status": response.status}
        data = response.read(1024 * 1024 + 1)
        if len(data) > 1024 * 1024:
            return {"metadata_status": "response_size_limit"}
        message = json.loads(data)["message"]
        if message.get("DOI", "").casefold() != doi.casefold():
            return {"metadata_status": "identifier_mismatch"}
        author = message.get("author", [])
        first = author[0].get("family") if author else None
        return {"metadata_status": "resolved_in_crossref", "title": (message.get("title") or [""])[0],
                "first_author": first, "published": message.get("published", {}).get("date-parts"),
                "claim_support": "not_checked"}
    except (OSError, ValueError, KeyError, TypeError, http.client.HTTPException):
        return {"metadata_status": "lookup_unavailable"}
    finally:
        connection.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--verify-doi", action="store_true", help="Send only DOI identifiers to Crossref (maximum 20 unique identifiers)")
    args = parser.parse_args()
    try:
        results = inspect_identifiers(args.file.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError) as error:
        print(f"Citation inspection failed: {error}", file=sys.stderr)
        return 1
    if args.verify_doi:
        cache = {}
        for record in results:
            if record["kind"] != "DOI" or record["format_status"] != "valid":
                continue
            doi = record["identifier"]
            if doi not in cache:
                if len(cache) >= 20:
                    record["metadata_status"] = "lookup_limit"
                    continue
                cache[doi] = crossref_lookup(doi)
            record.update(cache[doi])
    print(json.dumps({"identifiers": results, "scope": "Identifier format and optional metadata only; review original sources for factual support."}, indent=2, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
