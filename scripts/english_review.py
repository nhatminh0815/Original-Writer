"""Suggest narrow English opening cuts; never change a file or infer authorship.

This is not a prose rewriter or grammar checker. The preview only removes an
exact generic opening or stock framing phrase, preserving the remaining text.
A writer must review whether the opening serves their audience or meaning.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

STARTS = (
    ("generic announcement", re.compile(r"\AWe(?: are|['’]re) (?:thrilled|excited|delighted|proud) to announce (?:a |another )(?:significant |major |new )?(?:milestone|achievement|development)\.\s+", re.I)),
    ("generic product praise", re.compile(r"\AThis (?:robust|powerful|innovative) (?:feature|enhancement|update|change) (?:represents a major leap forward|transforms your workflow|marks a significant milestone)\.\s+", re.I)),
    ("optional greeting", re.compile(r"\AI hope this message finds you well\.\s+", re.I)),
    ("stock framing", re.compile(r"\A(?:In conclusion|To sum up|At the end of the day|In summary|In short),\s+", re.I)),
    ("announcement of importance", re.compile(r"\A(?:It is|It['’]s|It should be) (?:worth noting|noted) that\s+", re.I)),
    ("self-announcement", re.compile(r"\AI am writing to inform you that\s+", re.I)),
)
LIMITATION = ("English opening review only. These are optional editorial candidates, not an AI detector, "
              "fact check, or universal word ban. Review the intended tone and meaning before using the preview.")


def preview(text: str) -> dict:
    if not isinstance(text, str):
        raise ValueError("Expected text")
    if len(text) > 200_000:
        raise ValueError("Text too large for this narrow preview")
    result = {"status":"review_only", "suggestions":[], "preview":text, "limitation":LIMITATION}
    # Do not try to edit Markdown structures or quoted passages at the opening.
    if re.match(r"\s*(?:[>#`\"'“‘]|[-*+]\s|\d+\.\s)", text) or '```' in text or '~~~' in text:
        return result
    for label, pattern in STARTS:
        match = pattern.match(text)
        if match is None:
            continue
        tail = text[match.end():]
        # Avoid creating an empty result or editing a new-line code/quote block.
        if not tail.strip() or not re.match(r"[A-Za-z]", tail):
            continue
        proposed = tail[0].upper() + tail[1:] if tail[0].isascii() and tail[0].islower() else tail
        result['suggestions'].append({'kind':label,'start':0,'end':match.end(),'removed':match.group(0)})
        result['preview'] = proposed
        break  # one conservative opening suggestion, not a cascade of edits
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('draft',type=Path)
    parser.add_argument('--language',default='en',choices=['en','en-US','en-GB'],help='English only')
    args=parser.parse_args()
    print(json.dumps(preview(args.draft.read_text(encoding='utf-8-sig')),ensure_ascii=True,indent=2))


if __name__=='__main__':
    main()
