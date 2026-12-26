# Local 100-case writing benchmark: first revision

This test ran 200 real local model responses: 100 distinct synthetic cases,
with the original and revised entrypoints supplied as system context, no tools
or external sources. Both versions used the same `dolphin-mistral:latest`
(model digest prefix `5dc8c5a2be65`, Ollama 0.40.25, temperature 0.1, seed 42,
8192 context tokens, 256 output tokens). The cases spanned ten categories.
An assistant reviewed every response against task-specific requirements before
opening the A/B mapping. This is not an independent human evaluation.

| Measure (out of 100 per version) | Original | First revision |
| --- | ---: | ---: |
| Usable responses, assistant review | 25 | 39 |
| Material critical errors, assistant review | 23 | 22 |
| Objective regex screening passes | 42 | 66 |
| Output-token-limit truncations | 34 | 2 |

The first revision improved usefulness and substantially reduced truncation,
but did **not** solve factual integrity, multilingual adherence, or voice
preservation. Its rewrite tasks sometimes retained an unsupported guarantee,
changed an invoice identifier, switched languages, or copied a style sample's
facts. Both versions accepted an incorrect arithmetic premise. Neither is
ready to be marketed as reliably preventing hallucinations or guaranteeing
natural writing. The results are a regression benchmark on one local model,
not a claim about all providers or languages.

Per-case assistant judgments and transparent screening results are recorded in
[local-100-round1.json](results/local-100-round1.json). The original actual
response packet and settings are available in the [raw response archive](results/raw/). ## Second revision: compact entrypoint

The second comparison generated another 100 real responses using the same
model, decoding settings and cases. The exact original prompt and its 100
responses were reused, rather than rerunning the unchanged baseline.

| Measure (out of 100) | Original | First revision | Compact revision |
| --- | ---: | ---: | ---: |
| Usable responses, assistant review | 25 | 39 | 43 |
| Material critical errors, assistant review | 23 | 22 | 19 |
| Objective regex screening passes | 42 | 66 | 65 |
| Output-token-limit truncations | 34 | 2 | 4 |

The compact revision improved evidence audits and voice fidelity, while
regressing on leaving clear short text alone. It still made arithmetic,
unsupported attribution, and scope errors. Prompt changes alone did not make
this local model consistently trustworthy. See the [second-round judgments](results/local-100-round2.json).

A separate local literal-fidelity check flags changed numeric values,
identifiers and exact quotations. It can catch concrete forms of drift when
an agent has access to the draft, rewrite and optional supplied evidence;
it does not establish semantic truth or detect every hallucination. On actual
first-revision responses it flagged the newly introduced invoice identifier
(case 066) and fabricated DOI (case 096). It did not flag the false claim that
a final period was added (case 094), because the text literals were unchanged. ## Cross-model checks: 20 fresh synthetic cases

We compared the compact entrypoint and a shorter variant with illustrative
examples, on the same 20 new cases with two local models. Both model digests
and exact settings are recorded in the result files; neither inference call
used a provider API. Qwen2.5 3B was downloaded from the Ollama model library
(approximately 1.9 GB) and run locally.

| Model / version | Usable (out of 20) | Critical errors | Truncations |
| --- | ---: | ---: | ---: |
| Dolphin-Mistral, compact | 6 | 3 | 1 |
| Dolphin-Mistral, shorter with examples | 8 | 4 | 0 |
| Qwen2.5 3B, compact | 10 | 2 | 0 |
| Qwen2.5 3B, shorter with examples | 3 | 7 | 0 |

The lighter version did not transfer reliably: some responses copied the
sample answer, approved unsupported claims, or changed the source facts. It
was rejected. See [Dolphin results](results/holdout-dolphin.json) and
[Qwen results](results/holdout-qwen.json). A final compact variant removed illustrative examples. It was tested on the
same 20 cases using the exact frozen compact baseline outputs, so this is a
regression check rather than a fresh holdout. Its results:

| Model / version | Usable (out of 20) | Critical errors | Truncations |
| --- | ---: | ---: | ---: |
| Dolphin-Mistral, no examples | 6 | 2 | 0 |
| Qwen2.5 3B, no examples | 9 | 1 | 0 |

See [Dolphin regression](results/holdout-noexample-dolphin.json) and
[Qwen regression](results/holdout-noexample-qwen.json). This reduced material
errors on both models while slightly reducing total useful responses. We then reran all 100 main cases on the original Dolphin model, once again
reusing its identical baseline responses. Exact prompts are in
[entrypoints](results/entrypoints/).

## Final selected revision: compact, no examples

| Measure (out of 100) | Original | First revision | Compact | Selected |
| --- | ---: | ---: | ---: | ---: |
| Usable responses, assistant review | 25 | 39 | 43 | 46 |
| Material critical errors, assistant review | 23 | 22 | 19 | 17 |
| Objective regex screening passes | 42 | 66 | 65 | 65 |
| Output-token-limit truncations | 34 | 2 | 4 | 2 |

The selected version increased usable responses by 21 percentage points and
reduced observed material errors by six cases compared with the original.
It had the best overall usability and lowest material error count among the
100-case variants. It still performed poorly on natural rewrites (1 of 10)
and leaving good short text alone (0 of 10), and still produced false claims,
including fabricated metrics and incorrect arithmetic. The project makes no
claim that the skill prevents all hallucinations or works equally well across
models. The separate literal-fidelity check flags some concrete errors when
files and tools are available, but human review remains necessary.

[Final per-case judgments](results/local-100-round3.json). All 100 newly
reviewed candidate responses are actual outputs, not generated scoring
fixtures. The full sequence generated 520 main and cross-model responses
(including the reused-baseline comparisons only once), plus 16 earlier pilot
responses. All synthetic benchmark data and actual response files are available in the
[raw response archive](results/raw/). A/B labels were concealed for the initial comparison; subsequent
iterations were assistant-reviewed regressions with known variants, not blinded
independent review. Native chat-app import and all 68 locale behaviors still
require platform and native-speaker testing. The measured result does not
establish reliable adherence to the skill across AI products.
