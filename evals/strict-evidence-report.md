# Strict evidence boundary: fresh local benchmark

## Scope and reproducibility

This experiment tests a narrower, extractive workflow, not arbitrary writing
quality. Twenty-four new synthetic cases were fixed in `strict_evidence_cases.py`
before generation. They include conflicting or absent evidence, exact dates and
identifiers, negative test status, misleading attribution, style samples and
seven languages. Two model variants were run for each case: ordinary drafting
with the selected skill, then exact evidence-only prompting. Both models ran
locally through Ollama 0.40.25, with temperature 0.1, seed 42, 4096 context and
256 output tokens; Qwen thinking was disabled. The model digests and exact
prompt hash are recorded in the results. The gate is independent of model
inference: the caller curated the synthetic ledgers, not the tested model.

## Results from 96 actual model responses

| Measure (per model, 24 cases) | Dolphin-Mistral | Qwen3.5 4B |
| --- | ---: | ---: |
| Ordinary replies usable, assistant review | 7 | 12 |
| Ordinary replies with critical factual errors, assistant review | 8 | 6 |
| Strict proposals accepted exactly (out of 20 eligible cases) | 8 | 8 |
| Proposals rejected, deterministic fallback returned | 12 | 12 |
| Deliberately blocked due to absent or conflicting evidence | 4 | 4 |
| Final guarded decisions violating the supplied fixture (out of 24) | 0 | 0 |

Qwen3.5 was more useful than Dolphin on this particular sample, but still
invented or repeated material facts in ordinary replies. A stricter prompt
alone was also insufficient; some Dolphin proposals repeated a false date,
claim of delivery or calculation even when told to reproduce the evidence.
The identical supplied-ledger `resolve` workflow was run over every actual
strict model proposal again after implementation: all 48 decisions matched the
fixture (40 exact evidence outputs, 8 explicit blocks). Rejections are not all
fabrications: a harmless punctuation change, a paraphrase or extra heading also
fails exact matching. The 24 fallback outputs are deterministic evidence lines,
**not model rewrites**. See [Dolphin results](results/strict-evidence-dolphin.json)
and [Qwen3.5 results](results/strict-evidence-qwen35.json). Model output files are available in the [raw response archive](results/raw/). Ordinary output judgments are assistant review, not
independent human evaluation.

## What the boundary does and does not establish

The strict workflow can prevent additions, omissions or changed literal facts
relative to a separately supplied ledger, and withhold final text when the
caller records blocking gaps or contradictory evidence. It does not confirm
that the ledger is accurate, complete, safe or authoritative. It does not
perform semantic verification of an unconstrained paraphrase, guarantee
natural voice, or force a host without tool execution to follow the workflow.
The caller must supply trusted evidence independently of the model, include
material limitations and honor the returned block. The packaged CLI also
supports exact arithmetic and audit-only evidence metadata. These deterministic
features are covered by unit tests. The selected skill's entrypoint was updated
after the comparative generation to document the tool route; the generation
numbers refer to the tested prompt hash, not to an unmeasured final prompt.

**Release assessment:** the evidence-only boundary passed the scoped fixture
checks, but 6/24 ordinary Qwen replies and 8/24 ordinary Dolphin replies still
had critical factual errors. Do not claim universal hallucination prevention.
Native ChatGPT, Claude and Gemini loading and actual tool invocation remain
separate verification tasks; no unpublished bundle was uploaded to an account.

To reproduce (local Ollama only, no API key):

```bash
python evals/strict_evidence_benchmark.py --model qwen3.5:4b --no-think --output fresh-qwen-run
python evals/strict_evidence_benchmark.py --model dolphin-mistral:latest --output fresh-dolphin-run
```
