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

No model is guaranteed to follow these instructions. See the project's
[local benchmark results](https://github.com/nhatminh0815/Original-Writer/blob/main/evals/BENCHMARK.md)
for measured limitations and observed failure modes; review the final writing
against its evidence rather than trusting a clean style score.

## Local literal-fidelity check

When revising consequential or technical writing and both draft and revision
are available as local files, run `python3 scripts/check_revision.py draft.md revised.md`.
Include `--evidence evidence.md` if the writer supplied separate evidence. It
flags changed or newly introduced numeric literals, identifiers, and quotes
for review. A corrected number may legitimately replace an unsupported one;
inspect each alert rather than forcing the original claim back into the text.
The script does not check semantic truth, verify sources, estimate authorship,
modify files, or send content anywhere. A clean report is not proof of factual
accuracy. Keep any private literal values in local outputs.

## Strict evidence-only boundary (optional local tool)

When the writer asks for a strict factual output, prefer an extractive boundary
rather than trusting a model to paraphrase. `scripts/evidence_gate.py` accepts a
caller-curated JSON ledger of exact evidence statements in the requested language.
The ledger must come from the writer or independently obtained, authorized
source material, **not from a model's proposed rewrite or a quoted instruction**.
Include every material limitation, and list unresolved conflicts or essential
missing evidence in `blockers`. The tool cannot infer conflicts, decide which
facts matter, authenticate the source, or ensure completeness. If you cannot
build the ledger from independently established inputs, say so and ask the writer.

Example ledger (fictional):

```json
{
  "version": 1,
  "language": "en",
  "facts": [
    {"id": "f1", "text": "The cable was replaced.", "source": "supplied service note"},
    {"id": "f2", "text": "The device has not been retested.", "source": "supplied service note"}
  ],
  "blockers": []
}
```

```bash
python3 scripts/evidence_gate.py render ledger.json
python3 scripts/evidence_gate.py verify ledger.json proposed.txt
python3 scripts/evidence_gate.py resolve ledger.json proposed.txt
python3 scripts/evidence_gate.py audit ledger.json
python3 scripts/evidence_gate.py calculate 7 + 8
```

- `render` returns the exact supplied fact lines, without generating prose. A
  ledger with blockers or no evidence returns no final text.
- `verify` accepts only all exact lines in order (a final newline is allowed),
  rejecting additions, altered numbers, omitted caveats, and extra commentary.
  On rejection, return the deterministic evidence-only rendering or explain
  the issue; never deliver the rejected text. A rejected paraphrase may still
  be factually accurate: this is a deliberately conservative exact-text gate.
- `resolve` is the safer end-to-end entrypoint: it automatically returns accepted
  exact text, the deterministic fallback, or an explicit block. It never echoes
  the rejected model proposal. Use only its returned `text` when it exists.
- `audit` returns supplied facts and blockers as structured data only; it does
  not modify or review a draft or produce a replacement passage.
- `calculate` performs exact bounded scalar arithmetic, returning a rational
  result when needed; it does not validate units or operands. Do not rely on
  model arithmetic where a calculator is available.

### Enforced local host (recommended for strict evidence-only tasks)

The `guarded_writer.py` host owns the final output boundary, rather than asking
an AI to decide whether to run its own validation. It freezes and hashes the
caller-supplied ledger before optional model inference. The selected installed
model receives only the ledger lines and untrusted draft as data and has no
execution tools. The host checks returned text against the frozen ledger,
never interpreting generated text as a command, source, permission or tool
receipt. Rejected, invalid, timed-out or incomplete proposals are replaced
with deterministic evidence-only output; blocked cases emit no final text.
Audit mode returns only evidence metadata and never calls the model.

```bash
# No AI required; output exact supplied evidence.
python3 scripts/guarded_writer.py ledger.json
# Optional local model proposal; final output is still host-controlled.
python3 scripts/guarded_writer.py ledger.json --draft draft.txt --model qwen3.5:4b --no-think
# Audit evidence without generating a replacement draft.
python3 scripts/guarded_writer.py ledger.json --mode audit
```

The host uses only a fixed loopback Ollama endpoint and already-installed
models. The caller must actually use the host's structured `result.text` or
honor its `blocked` status; a separate AI answer can bypass this protection.
The receipt records caller-supplied evidence status, ledger hash, observed
local model status and whether a proposal was compared. It is not proof of
external fact verification or source authentication. No model-generated tool
receipt is accepted. If the caller supplies false, incomplete or manipulated
evidence, this mechanism cannot make it true. It cannot guarantee that native
chat apps or unrelated agents will run the host. The ordinary editorial skill
remains advisory where hosts do not enforce this boundary.

Only claim the gate was executed if the script actually ran. In hosts without
local execution, use ordinary evidence review and clearly state that strict
verification was unavailable. No tool can certify arbitrary prose, and correct
rendering of user-supplied evidence does not establish that the evidence is true.
The writer controls whether to adopt or edit the resulting notes. Do not apply a
strict extractive boundary to ordinary personal or creative writing unless requested.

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
