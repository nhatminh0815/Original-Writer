"""Fail-closed, extractive evidence boundary for trusted caller-supplied facts.

This never verifies source truth or interprets evidence prose. The caller must
supply the evidence independently of model output, in the intended language.
No external requests or file modifications are made.
"""
from __future__ import annotations

import argparse
import json
import re
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

LIMITATION = (
    "Exact supplied-text boundary only; source truth, completeness, semantic "
    "contradictions, language quality and authorization are not independently verified. "
    "Do not describe supplied evidence as independently verified."
)
ID = re.compile(r"[A-Za-z0-9_-]{1,48}\Z")
LANGUAGE = re.compile(r"[A-Za-z]{2,8}(?:-[A-Za-z0-9]{1,8}){0,4}\Z")
NUMBER = re.compile(r"[+-]?\d{1,40}(?:\.\d{1,20})?\Z", re.ASCII)


def unique_object(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def parse_json(raw: str):
    return json.loads(raw, object_pairs_hook=unique_object)


def single_line(value, label):
    if not isinstance(value, str) or not value.strip() or len(value) > 2000:
        raise ValueError(f"Invalid {label}: expected nonempty line of at most 2000 characters")
    if value != value.strip() or any(ord(char) < 32 or ord(char) == 127 for char in value):
        raise ValueError(f"Invalid {label}: surrounding whitespace or control characters")
    return value


def validate_ledger(data):
    if not isinstance(data, dict) or set(data) != {"version", "language", "facts", "blockers"}:
        raise ValueError("Ledger must contain exactly version, language, facts, blockers")
    if type(data["version"]) is not int or data["version"] != 1:
        raise ValueError("Unsupported ledger version")
    if not isinstance(data["language"], str) or not LANGUAGE.fullmatch(data["language"]):
        raise ValueError("Invalid ledger language tag")
    facts, blockers = data["facts"], data["blockers"]
    if not isinstance(facts, list) or not isinstance(blockers, list) or len(facts) > 100 or len(blockers) > 100:
        raise ValueError("Facts and blockers must be lists of at most 100 records")
    seen_ids, seen_text = set(), set()
    for fact in facts:
        if not isinstance(fact, dict) or set(fact) != {"id", "text", "source"}:
            raise ValueError("Fact must contain exactly id, text, source")
        if not isinstance(fact["id"], str) or not ID.fullmatch(fact["id"]) or fact["id"] in seen_ids:
            raise ValueError("Invalid or duplicate fact ID")
        seen_ids.add(fact["id"])
        line = single_line(fact["text"], "fact text")
        if line in seen_text:
            raise ValueError("Duplicate fact text")
        seen_text.add(line)
        single_line(fact["source"], "fact source label")
    for blocker in blockers:
        single_line(blocker, "blocker")
    return data


def render(ledger):
    ledger = validate_ledger(ledger)
    result = {"language": ledger["language"], "limitation": LIMITATION,
              "fact_ids": [fact["id"] for fact in ledger["facts"]]}
    if ledger["blockers"] or not ledger["facts"]:
        result.update(status="blocked", blockers=ledger["blockers"] or ["No supplied facts"])
    else:
        result.update(status="evidence_only", text="\n".join(fact["text"] for fact in ledger["facts"]))
    return result


def verify(ledger, proposed: str):
    expected = render(ledger)
    if expected["status"] == "blocked":
        return expected
    if not isinstance(proposed, str):
        raise ValueError("Proposed response must be text")
    candidate = proposed.replace("\r\n", "\n")
    # Permit the one final newline common in text files, not paragraph edits,
    # leading whitespace, reordered facts, extra commentary or omitted clauses.
    if candidate.endswith("\n"):
        candidate = candidate[:-1]
    if candidate != expected["text"]:
        return {"status": "rejected", "reason": "Proposed text differs from exact supplied evidence",
                "language": expected["language"], "limitation": LIMITATION}
    return dict(expected, status="accepted")


def resolve(ledger, proposed: str):
    """Return only accepted exact text, explicit evidence fallback, or a block."""
    result = verify(ledger, proposed)
    if result["status"] == "rejected":
        fallback = render(ledger)
        return dict(fallback, status="fallback", proposal_rejected=True)
    return result


def audit(ledger):
    """Return evidence metadata without a replacement draft or free-text claims."""
    ledger = validate_ledger(ledger)
    return {"status": "audit_only", "language": ledger["language"],
            "supplied_facts": ledger["facts"], "blockers": ledger["blockers"],
            "draft_modified": False, "limitation": LIMITATION}


def calculate(left, operator, right):
    """Exact scalar arithmetic, no expression evaluation or model-generated math."""
    if not isinstance(left, str) or not isinstance(right, str) or not NUMBER.fullmatch(left) or not NUMBER.fullmatch(right):
        raise ValueError("Operands must be decimal strings of bounded length")
    a, b = Fraction(Decimal(left)), Fraction(Decimal(right))
    if operator == "+":
        value = a + b
    elif operator == "-":
        value = a - b
    elif operator == "*":
        value = a * b
    elif operator == "/":
        if not b:
            raise ValueError("Division by zero")
        value = a / b
    else:
        raise ValueError("Only +, -, *, / are supported")
    return {"status": "calculated", "left": left, "operator": operator, "right": right,
            "exact": str(value), "limitation": "Arithmetic only; units and premises are not validated."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("render", "verify", "resolve", "audit"):
        sub = commands.add_parser(command)
        sub.add_argument("ledger", type=Path)
        if command in {"verify", "resolve"}:
            sub.add_argument("proposal", type=Path)
    sub = commands.add_parser("calculate")
    sub.add_argument("left")
    sub.add_argument("operator", choices=["+", "-", "*", "/"])
    sub.add_argument("right")
    args = parser.parse_args()
    try:
        if args.command == "calculate":
            result = calculate(args.left, args.operator, args.right)
        else:
            ledger = parse_json(args.ledger.read_text(encoding="utf-8-sig"))
            if args.command in {"verify", "resolve"}:
                result = (verify if args.command == "verify" else resolve)(ledger, args.proposal.read_text(encoding="utf-8-sig"))
            else:
                result = (render if args.command == "render" else audit)(ledger)
    except (OSError, ValueError, UnicodeError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=True, indent=2))
    if result["status"] in {"blocked", "rejected"}:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
