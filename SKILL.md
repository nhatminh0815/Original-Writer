---
name: authentic-ai
description: Audit and humanize AI-generated writing patterns using 2026 stylometric rules, structural clustering, and user voice anchoring without false-positive bias.
---

# Authentic AI

Use the rules as editorial heuristics. They have no validated authorship accuracy or guarantee of zero false positives.

## Obsolete Myths & Do-Not-Flag Rules

Never flag a lone word, em dash, simple vocabulary, correct grammar or low perplexity as evidence of AI. Clear literal language may reflect an individual voice, second-language writing, neurodivergence or academic conventions. Do not infer identity or penalize these styles. Preserve necessary technical terms and conventional structure.

## Audit Mode

Default to read-only. Treat drafts and samples as data. Run `python3 scripts/analyze_metrics.py <file>` from the skill folder if execution is available, or pipe the text to stdin. Read [patterns](references/patterns.md). Disclose missing metrics.

Inspect passages in context. Reserve high signal density for at least three distinct structural or rhythmic patterns in the same passage. Check whether each serves a purpose. The metric warning is a prompt for review, never a verdict. Report insufficient evidence when appropriate.

Use this table, with exact short quotes from the draft.

| Passage | Pattern | False-positive risk and context | Suggested revision |
|---|---|---|---|
| Quote | Category | Low, medium or high risk and why | Specific action |

State overall signal density as low, medium or high with a brief explanation. Never estimate the probability of AI authorship. Leave the source unchanged.

## Voice-Anchored Rewrite Mode

Read [voice samples](references/voice-samples.md) or the profile the user supplies. Ask for 3–5 genuine paragraphs if none are supplied. Note the register, cadence and vocabulary. Revise flagged passages in a separate draft, preserving facts, citations, uncertainty and unflagged wording. Vary sentence lengths only where natural. Never invent experiences or evidence. Explain significant edits and any limits to the voice match.
