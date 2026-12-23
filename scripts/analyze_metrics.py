#!/usr/bin/env python3
"""Report descriptive prose metrics. No authorship classification."""

import argparse
import json
import re
import statistics
import sys


PATTERNS = {
    "stage_direction": r"\b(?:here(?:'s| is) the thing|let(?:'s| us) break (?:this|it) down)\b",
    "negative_parallelism": r"\bnot (?:just|only)\b[^.!?\n]{1,120}?\b(?:but|it(?:'s| is))\b",
    "participial_tail": r",\s*(?:highlighting|underscoring|illustrating|showcasing)\b",
    "summary_opener": r"\b(?:in conclusion|overall|to sum up|in summary)\b",
    "significance": r"\b(?:pivotal|powerful|proud) testament\b|\btestament to\b",
    "triad": r"\b\w+\s*,\s*\w+\s*,?\s+and\s+\w+\b",
    "false_range_candidate": r"\bfrom\s+[^.!?\n]{1,60}?\s+to\s+[^.!?\n]{1,60}",
    "vague_attribution": r"\b(?:experts agree|studies show|research suggests)\b",
}


def word_count(text):
    return len(re.findall(r"[^\W_]+(?:['’][^\W_]+)*", text))


def analyze(text):
    text = text.replace("’", "'")
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if word_count(p)]
    sizes = [len([s for s in re.split(r"(?<=[.!?])\s+", p) if word_count(s)]) for p in paragraphs]
    lengths = [word_count(s) for p in paragraphs for s in re.split(r"(?<=[.!?])\s+", p) if word_count(s)]
    mean = statistics.mean(lengths) if lengths else 0
    deviation = statistics.pstdev(lengths) if lengths else 0
    cv = deviation / mean if mean else 0
    hits = {name: 0 for name in PATTERNS}
    windows = []
    for i, paragraph in enumerate(paragraphs):
        found = set()
        for name, pattern in PATTERNS.items():
            matches = len(re.findall(pattern, paragraph, re.IGNORECASE))
            hits[name] += matches
            if matches:
                found.add(name)
        if i >= 2 and sizes[i] in (2, 3) and sizes[i - 1] == sizes[i] == sizes[i - 2]:
            counts = [word_count(p) for p in paragraphs[i - 2:i + 1]]
            if statistics.pstdev(counts) / statistics.mean(counts) < 0.35:
                found.add("uniform_micro_paragraphs")
        # A window includes the current paragraph and up to two preceding ones.
        windows.append(found)
    clusters = []
    for i in range(len(windows)):
        names = set().union(*windows[max(0, i - 2):i + 1])
        if len(names) >= 3:
            clusters.append({"ending_paragraph": i + 1, "patterns": sorted(names)})
    return {
        "sentence_count": len(lengths),
        "sentence_length_mean": round(mean, 2) if lengths else None,
        "sentence_length_stddev": round(deviation, 2) if lengths else None,
        "burstiness_cv": round(cv, 3) if lengths else None,
        "low_variance_candidate": len(lengths) >= 3 and cv < 0.35,
        "paragraph_sentence_counts": sizes,
        "pattern_hits": hits,
        "structural_cluster_warning": bool(clusters),
        "cluster_windows": clusters,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", default="-", help="UTF-8 file or - for stdin")
    args = parser.parse_args()
    try:
        if args.file == "-":
            text = sys.stdin.read()
        else:
            with open(args.file, encoding="utf-8-sig") as source:
                text = source.read()
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    json.dump(analyze(text), sys.stdout, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
