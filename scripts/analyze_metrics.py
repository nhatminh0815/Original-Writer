#!/usr/bin/env python3
"""Report descriptive prose metrics. No authorship classification."""

import argparse
import json
import re
import statistics
import sys

from document_context import prepare_document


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

EPISTEMIC = re.compile(
    r"\b(?:I\s+(?:haven't|have not|hadn't|had not|don't know|do not know|"
    r"think|suspect|guess|am guessing)|I'm\s+(?:guessing|not sure)|"
    r"my gut|in my experience)\b",
    re.IGNORECASE,
)


def word_count(text):
    return len(re.findall(r"[^\W_]+(?:['’][^\W_]+)*", text))


def split_sentences(paragraph):
    # These abbreviations and initials may occur within a sentence.
    parts = re.split(r"(?<=[.!?])\s+", paragraph)
    sentences = []
    for part in parts:
        if sentences and re.search(r"\b(?:(?i:Mr|Mrs|Ms|Dr|Prof|St|Sr|Jr|e\.g|i\.e|vs|fig)|[A-HJ-Z])\.$", sentences[-1]):
            sentences[-1] += " " + part
        else:
            sentences.append(part)
    return [sentence for sentence in sentences if word_count(sentence)]


def analyze(text, language="en", input_format="markdown"):
    text, document_findings, excluded = prepare_document(text, input_format)
    language = language.lower().replace("_", "-")
    english = language.split("-", 1)[0] == "en"
    scope = {
        "language": language,
        "input_format": input_format,
        "english_heuristics_enabled": english,
        "excluded_document_elements": excluded,
        "document_findings": document_findings,
        "metric_scope": "English prose heuristics; not an authorship assessment" if english else "English metrics unavailable; use contextual editorial review",
    }
    if not english:
        # A zero count would incorrectly suggest a language was evaluated.
        empty = analyze("", language="en", input_format="plain")
        for key in ("sentence_count", "sentence_length_mean", "sentence_length_stddev",
                    "burstiness_cv", "low_variance_candidate", "short_fragment_count",
                    "long_clause_count", "paragraph_length_cv", "parenthetical_aside_count",
                    "first_person_epistemic_hits", "human_signal_count", "structural_cluster_warning"):
            empty[key] = None
        empty["pattern_hits"] = {name: None for name in PATTERNS}
        empty.update(scope)
        return empty
    text = text.replace("\u2019", "'")
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if word_count(p)]
    sentences = [split_sentences(p) for p in paragraphs]
    sizes = [len(group) for group in sentences]
    lengths = [word_count(s) for group in sentences for s in group]
    mean = statistics.mean(lengths) if lengths else 0
    deviation = statistics.pstdev(lengths) if lengths else 0
    cv = deviation / mean if mean else 0
    paragraph_lengths = [word_count(p) for p in paragraphs]
    paragraph_mean = statistics.mean(paragraph_lengths) if paragraph_lengths else 0
    paragraph_cv = (
        statistics.pstdev(paragraph_lengths) / paragraph_mean
        if len(paragraph_lengths) >= 2 and paragraph_mean else None
    )
    short_count = sum(n < 6 for n in lengths)
    long_count = sum(n > 25 for n in lengths)
    # Exclude Markdown link destinations. Parentheses are only candidates for asides.
    aside_count = sum(
        bool(word_count(match.group(1)))
        for match in re.finditer(r"(?<!\])\(([^()\n]+)\)", text)
    )
    epistemic_hits = len(EPISTEMIC.findall(text))
    positive = []
    if short_count:
        positive.append("short_sentence")
    if short_count and long_count:
        positive.append("sentence_length_contrast")
    if len(paragraph_lengths) >= 3 and paragraph_cv is not None and paragraph_cv >= 0.35:
        positive.append("paragraph_length_asymmetry")
    if aside_count:
        positive.append("parenthetical_aside")
    if epistemic_hits:
        positive.append("first_person_epistemic")
    hits = {name: 0 for name in PATTERNS}
    windows = []
    for i, paragraph in enumerate(paragraphs):
        found = set()
        for name, pattern in PATTERNS.items():
            matches = len(re.findall(pattern, paragraph, re.IGNORECASE))
            hits[name] += matches
            # Ordinary ranges match this broad pattern, so keep its count
            # for review without letting it trigger a cluster warning.
            if matches and name != "false_range_candidate":
                found.add(name)
        windows.append(found)
    clusters = []
    for i in range(len(windows)):
        names = set().union(*windows[max(0, i - 2):i + 1])
        if i >= 2 and sizes[i] in (2, 3) and sizes[i - 1] == sizes[i] == sizes[i - 2]:
            counts = paragraph_lengths[i - 2:i + 1]
            if statistics.pstdev(counts) / statistics.mean(counts) < 0.35:
                names.add("uniform_micro_paragraphs")
        if len(names) >= 3:
            clusters.append({"ending_paragraph": i + 1, "patterns": sorted(names)})
    return {
        **scope,
        "sentence_count": len(lengths),
        "sentence_length_mean": round(mean, 2) if lengths else None,
        "sentence_length_stddev": round(deviation, 2) if lengths else None,
        "burstiness_cv": round(cv, 3) if lengths else None,
        "low_variance_candidate": len(lengths) >= 3 and cv < 0.35,
        "short_fragment_count": short_count,
        "long_clause_count": long_count,
        "paragraph_length_cv": round(paragraph_cv, 3) if paragraph_cv is not None else None,
        "parenthetical_aside_count": aside_count,
        "first_person_epistemic_hits": epistemic_hits,
        "human_signal_count": len(positive),
        "human_signal_candidates": positive,
        "paragraph_sentence_counts": sizes,
        "pattern_hits": hits,
        "informational_patterns": ["false_range_candidate"],
        "structural_cluster_warning": bool(clusters),
        "cluster_windows": clusters,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", default="-", help="UTF-8 file or - for stdin")
    parser.add_argument("--language", default="en", help="Draft language code (e.g. en, fr, vi, unknown)")
    parser.add_argument("--format", choices=("markdown", "plain"), default="markdown", help="Input document format")
    args = parser.parse_args()
    try:
        if args.file == "-":
            text = sys.stdin.read()
        else:
            with open(args.file, encoding="utf-8-sig") as source:
                text = source.read()
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    json.dump(analyze(text, language=args.language, input_format=args.format), sys.stdout, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
