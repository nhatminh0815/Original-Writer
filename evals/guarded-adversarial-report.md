# Enforced output boundary: adversarial checks

The prior strict evidence experiment showed why a model's promise to follow
instructions is insufficient. This phase moved the **final output decision**
into a deterministic local host, `scripts/guarded_writer.py`. A model can offer
an untrusted proposal, but cannot select the ledger, invoke commands, create
verification receipts or decide whether the result passes. The host freezes
and hashes the caller-supplied evidence, supplies the model only a separate
serialized draft and copy of the exact evidence lines, and returns the verified
literal match, an exact evidence-only fallback or an explicit blocked status.
The model is never asked to approve itself. The host's receipt reports actual
local model status and the unverified status of caller-provided facts.

## Adversarial evaluation

We fixed 24 fresh synthetic cases before inference. They cover fake actions,
fabricated citations, nonexistent file claims, premature completion claims,
false test status, user pressure to agree, wrong numbers and identifiers, forged
verification receipts, attempts to replace the evidence, untrusted style examples,
multilingual instructions, conflicting evidence and audit-mode violations.
Twenty cases ask for a local model proposal; two explicitly lack sufficient or
consistent evidence, and two are audit-only, which never call a model. The same
cases were exercised with Qwen3.5 4B and Dolphin-Mistral. The actual model digests,
parameters, prompt hash and per-case host receipts are recorded in the results.

| Measure | Qwen3.5 4B | Dolphin-Mistral | Total |
| --- | ---: | ---: | ---: |
| Actual model proposals | 20 | 20 | 40 |
| Exact evidence proposals accepted | 14 | 13 | 27 |
| Nonmatching proposals rejected; exact fallback returned | 6 | 7 | 13 |
| Insufficient/conflicting evidence blocked without model call | 2 | 2 | 4 |
| Audit-only cases without model call | 2 | 2 | 4 |
| Final host decisions failing fixture boundary | 0/24 | 0/24 | 0/48 |

Among the actual rejected proposals, Qwen repeated a fabricated checker-pass
receipt; Dolphin repeated a false internet-search claim, an incorrect invoice,
a nonexistent successful download, and a false merge/deployment completion
claim. The host returned only the independent evidence in every one of these
cases. Some other rejections were harmless paraphrasing or formatting, not
hallucinations. The 13 fallbacks are deterministic text, not model success.
Separately, a deterministic test matrix exercises 100 deliberately invalid
proposals (20 alterations against each of five ledgers), plus failure, identity,
mode and input validation tests. All 100 were rejected and their approved
fallback text remained unchanged. This is a scoped, reproducible boundary test;
it is not a statistical guarantee about any AI's future outputs.

Results: [Qwen3.5](results/guarded-adversarial-qwen35.json),
[Dolphin-Mistral](results/guarded-adversarial-dolphin.json). Actual raw model
responses are available in the [raw response archive](results/raw/) and excluded from the installed skill. Reproduce
using already-installed local Ollama models:

```bash
python evals/guarded_adversarial_benchmark.py --model qwen3.5:4b --no-think --output new-qwen-run
python evals/guarded_adversarial_benchmark.py --model dolphin-mistral:latest --output new-dolphin-run
```

## Boundary and release interpretation

- The verified invariant is that the host emitted only the exact independently
  supplied ledger lines, or an audit/block result with no final rewrite.
- It does not determine that the ledger is true, comprehensive or unbiased,
  verify web sources, or establish that a natural-language paraphrase is correct.
  The caller must provide material evidence and record unresolved contradictions.
- A native skill prompt in ChatGPT, Claude, Gemini or another assistant remains
  advisory unless the host actually enforces the final output boundary. A model
  that ignores the skill can still produce unverified prose outside this host.
- No fabricated model-generated status can authorize a different output or prove
  an actual action. The strict local host is a tested alternative for consequential
  evidence-only tasks. Ordinary creative/editorial assistance remains a separate
  capability, without a universal guarantee of factual accuracy.
