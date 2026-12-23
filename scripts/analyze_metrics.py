#!/usr/bin/env python3
"""Describe surface features of prose; never classify authorship."""

import argparse
import json
import re
import statistics
import sys


PHRASES = (
    "in today's rapidly evolving landscape",
    "rapidly evolving landscape",
    "plays a pivotal role",
    "play a pivotal role",
    "innovative solutions",
    "seamless experience",
    "transformative potential",
    "it is important to note",
    "in conclusion",
    "furthermore",
    "moreover",
    "ultimately",
    "not just",
)
WORD = re.compile(r"[^\W_]+(?:['’][^\W_]+)*", re.UNICODE)


def words(text):
    return WORD.findall(text.lower().replace("’", "'"))


def analyze(text):
    # Ignore fenced code and Markdown heading lines in prose measurements.
    prose = re.sub(r"(?ms)^\s*(```|~~~)[^\n]*\n.*?^\s*\1[^\n]*$", "", text)
    prose = re.sub(r"(?m)^\s{0,3}#{1,6}\s+.*$", "", prose).strip()
    tokens = words(prose)
    sentences = [words(part) for part in re.split(r"(?<=[.!?])\s+", prose)]
    lengths = [len(part) for part in sentences if part]
    paragraphs = [words(part) for part in re.split(r"\n\s*\n", prose)]
    paragraph_lengths = [len(part) for part in paragraphs if part]
    count = len(tokens)

    normalized = prose.lower().replace("’", "'")
    hits = {}
    for phrase in PHRASES:
        pattern = r"(?<!\w)" + r"\s+".join(re.escape(w) for w in phrase.split()) + r"(?!\w)"
        matches = len(re.findall(pattern, normalized))
        if matches:
            hits[phrase] = matches

    repeated = []
    for size in (2, 3):
        frequencies = {}
        for i in range(len(tokens) - size + 1):
            gram = " ".join(tokens[i:i + size])
            frequencies[gram] = frequencies.get(gram, 0) + 1
        repeated.extend((gram, n) for gram, n in frequencies.items() if n > 1)
    repeated.sort(key=lambda item: (-item[1], item[0]))
    total_hits = sum(hits.values())
    return {
        "word_count": count,
        "sentence_lengths": {
            "count": len(lengths),
            "mean": round(statistics.mean(lengths), 2) if lengths else None,
            "stddev_population": round(statistics.pstdev(lengths), 2) if lengths else None,
            "min": min(lengths) if lengths else None,
            "max": max(lengths) if lengths else None,
        },
        "paragraph_lengths": {
            "count": len(paragraph_lengths),
            "word_counts": paragraph_lengths,
            "stddev_population": round(statistics.pstdev(paragraph_lengths), 2) if paragraph_lengths else None,
        },
        "phrase_hits": hits,
        "phrase_hits_per_100_words": round(100 * total_hits / count, 2) if count else 0,
        "repeated_ngrams": [{"text": gram, "count": n} for gram, n in repeated[:10]],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", default="-", help="UTF-8 text file, or - for stdin (default)")
    args = parser.parse_args()
    try:
        if args.file == "-":
            text = sys.stdin.read()
        else:
            with open(args.file, encoding="utf-8-sig") as source:
                text = source.read()
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    json.dump(analyze(text), sys.stdout, indent=2, ensure_ascii=True)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
