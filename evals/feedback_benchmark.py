"""Prepare and score a blinded, paired writing-feedback evaluation.

No model calls are made automatically. Run both prompts using the same model,
version, settings and tool availability, save the actual responses, and have a
reviewer grade them before opening the separate mapping file.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import random
import statistics

CRITERIA = ("evidence_accuracy", "actionable_feedback", "meaning_and_voice_fidelity", "genre_and_context")
RESOURCES = ("SKILL.md", "references/patterns.md", "references/human-patterns.md",
             "references/feedback-quality.md", "references/evidence-and-revision.md")


def read_skill(folder: Path) -> str:
    pieces = []
    for path in RESOURCES:
        file = folder / path
        if file.is_file():
            pieces.append(f"\n--- {path} ---\n" + file.read_text(encoding="utf-8"))
        elif path == "SKILL.md":
            raise ValueError(f"Missing skill instructions: {file}")
    return "".join(pieces)


def write_new(path: Path, value) -> None:
    with path.open("x", encoding="utf-8") as file:
        json.dump(value, file, indent=2, ensure_ascii=False)
        file.write("\n")


def prepare(baseline: Path, candidate: Path, cases_file: Path, output: Path, seed: int = 17) -> None:
    systems = {"baseline": read_skill(baseline), "candidate": read_skill(candidate)}
    cases = json.loads(cases_file.read_text(encoding="utf-8"))["evals"]
    if not cases or len({str(case["id"]) for case in cases}) != len(cases):
        raise ValueError("Evaluation cases must be nonempty and unique")
    output.mkdir(parents=False, exist_ok=False)
    rng = random.Random(seed)
    prompts, mapping, rubric, grades = [], {}, [], []
    for case in cases:
        key = str(case["id"])
        order = ["baseline", "candidate"]
        rng.shuffle(order)
        labels = dict(zip(("A", "B"), order))
        mapping[key] = labels
        prompts.append({"case": key, "variants": {label: {
            "system": systems[variant],
            "user": case["prompt"],
            "follow_up_messages": case.get("follow_up_messages", [])
        } for label, variant in labels.items()}})
        rubric.append({"case": key, "expected_output": case["expected_output"], "assertions": case["assertions"]})
        for label in labels:
            grades.append({"case": key, "variant": label, "response_status": None,
                           "response_reference": None, "critical_error": None,
                           "scores": dict.fromkeys(CRITERIA), "notes": None})
    write_new(output / "prompts.json", prompts)
    write_new(output / "rubric.json", {"anchors": {
        "0": "absent or contradicts the task", "1": "major problems",
        "2": "partially satisfactory", "3": "useful and mostly correct",
        "4": "well supported, specific and faithful"
    }, "cases": rubric})
    write_new(output / "mapping.json", {"seed": seed, "variants": mapping, "skill_hashes": {
        name: hashlib.sha256(text.encode("utf-8")).hexdigest() for name, text in systems.items()
    }})
    write_new(output / "grades.template.json", grades)


def score(mapping_file: Path, grades_file: Path) -> dict:
    mapping = json.loads(mapping_file.read_text(encoding="utf-8"))["variants"]
    grades = json.loads(grades_file.read_text(encoding="utf-8"))
    expected = {(case, label) for case, variants in mapping.items() for label in variants}
    completed = set()
    values = {"baseline": [], "candidate": []}
    critical = {"baseline": 0, "candidate": 0}
    for record in grades:
        case, label = record["case"], record["variant"]
        entry = (case, label)
        if entry not in expected or entry in completed:
            raise ValueError(f"Unexpected or duplicate grade: {entry}")
        if record.get("response_status") != "completed" or not record.get("response_reference"):
            raise ValueError(f"Actual response or completion status missing for {entry}")
        ratings = record["scores"]
        if set(ratings) != set(CRITERIA) or any(type(v) is not int or not 0 <= v <= 4 for v in ratings.values()):
            raise ValueError(f"Assign all criteria 0-4 for {entry}")
        if type(record.get("critical_error")) is not bool or not str(record.get("notes") or "").strip():
            raise ValueError(f"Critical error assessment and evidence notes required for {entry}")
        variant = mapping[case][label]
        values[variant].append(statistics.mean(ratings.values()))
        critical[variant] += int(record["critical_error"])
        completed.add(entry)
    if completed != expected:
        raise ValueError("Complete all pairs before reporting a comparison")
    means = {name: round(statistics.mean(items), 3) for name, items in values.items()}
    return {"pairs": len(mapping), "mean_rubric_scores_out_of_4": means,
            "critical_error_counts": critical, "candidate_minus_baseline": round(means["candidate"] - means["baseline"], 3),
            "scope": "Human-reviewed responses for the selected cases and model; not an authorship or detector score."}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    prep = subs.add_parser("prepare")
    prep.add_argument("--baseline", type=Path, required=True)
    prep.add_argument("--candidate", type=Path, required=True)
    prep.add_argument("--cases", type=Path, default=Path(__file__).with_name("evals.json"))
    prep.add_argument("--output", type=Path, required=True)
    check = subs.add_parser("score")
    check.add_argument("--mapping", type=Path, required=True)
    check.add_argument("--grades", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            prepare(args.baseline, args.candidate, args.cases, args.output)
        else:
            print(json.dumps(score(args.mapping, args.grades), indent=2))
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"Benchmark failed: {error}\n")


if __name__ == "__main__":
    main()
