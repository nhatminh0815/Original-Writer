# Natural revision, evidence, and truthful feedback

Apply this guide for rewrites, factual reviews and final document checks.
Natural prose comes from clear intent, a concrete subject, appropriate pacing
and the writer's actual perspective. A prompt or metric cannot guarantee who
wrote a text or how any external detector will classify it.

## Practical revision

- Start from the author's intended point and intended reader. Preserve the useful
  detail that makes it their point, and retain necessary terminology and caveats.
- Where language is vague, ask what happened, who acted, what the evidence
  establishes, or what changed. Replace empty emphasis with facts that are
  actually supplied. If none are available, be direct about the gap.
- Look at the whole paragraph before editing a sentence. Let the length of
  sentences and paragraphs follow the ideas. Do not manufacture irregular
  syntax, errors, slang or personal anecdotes to create an impression.
- A simple, precise statement may be stronger than a rhetorical flourish.
  Keep a meaningful contrast, list, heading or conclusion when it helps the reader.
- Respect the requested register: a technical instruction, academic paragraph,
  personal letter and casual message need different choices.
- Review the result against the original. Do not replace every sentence
  mechanically, change supported details, or invent citations to sound convincing.

## Truth before agreement

Establish an evidence status for important assertions:
- **Supplied:** the draft or user states this. It is not independently verified.
- **Verified:** a named source or actual successful test supports this exact claim.
  A source's existence alone is not sufficient.
- **Inference or estimate:** state the premise and uncertainty.
- **Unknown or contradicted:** acknowledge the gap or conflict. Ask for the missing
  evidence instead of making up an answer, and correct false premises respectfully.

Never imply a search, download, test, review, publication, numerical result,
score or action happened unless it actually did. Do not claim that a source
supports a fact when you have only found its title. If a user insists on an
unsupported claim or praises a mistaken answer, keep the evidence-based judgment.
Reconsider when new evidence arrives. Prefer a candid correction over flattery.
If you cannot perform a requested check, say exactly what remains unverified.

## Evidence and document completeness

For factual or scholarly drafts, connect each consequential claim to its
specific evidence. Check whether a cited source is real, whether its title,
author, publication and date match the draft, and whether the relevant passage
actually supports the claim. A valid identifier is only a starting point.
Distinguish a source that is inaccessible from one that has been disproved.
Avoid implying consensus from a single source. Flag speculative causal or
historical connections unless their reasoning is supported. Preserve necessary
limitations instead of writing around them.

The optional local script `python3 scripts/check_citations.py draft.md` finds
labeled DOI and ISBN candidates and checks format/checksum. It does not confirm
existence. With explicit permission, add `--verify-doi` to look up up to 20
unique syntactically valid DOI identifiers using Crossref. Only the DOI is
sent; a resolved record establishes matching registry metadata, not claim
support. Compare that record and relevant original source to the citation.
Do not treat an unavailable record as proof of fabrication.

For final documents, inspect unresolved fields, incomplete links, leftover
drafting notes, broken reference labels and incomplete sections. Treat findings
as possible issues, not proof of authorship. Drafts, templates and teaching
examples may deliberately contain placeholders. Ask before changing them.

## Language and formatting

Use `python3 scripts/analyze_metrics.py draft.md --language en` for the English
heuristics, or specify the requested language code (e.g. fr, vi, unknown).
The English metrics are unavailable when a different language is selected.
Use contextual editorial reading for every language. For ordinary unformatted text
select `--format plain`. Markdown mode excludes common code spans, quoted blocks,
headings, hidden comments and link destinations from prose metrics; it is a
conservative parser, not a complete Markdown implementation. Report omitted
material and any unresolved document findings separately.

## Unicode integrity

Invisible format characters can have legitimate roles in typography, language
shaping, bidirectional text and emoji. Their presence does not identify a
writer or establish AI provenance. The optional local script
`python3 scripts/inspect_unicode.py draft.md` reports Unicode code points and counts
without printing the draft or changing the file. If the writer identifies an
unwanted character from the conservative removal set, use `--remove U+200B`
and `--output cleaned.md` (an explicitly named new file). Repeat the remove flag
only for characters the writer has chosen. Preserve meaningful characters,
required disclosures, quotations, source metadata, and the original file.
Do not claim universal watermark removal or undetectability.
