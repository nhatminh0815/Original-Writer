# English editorial experiments (December 26, 2026)

## Why this study exists

Reviewing [20 comparable writing projects](../docs/english-writing-landscape.md) suggested testing restraint: preserve effective prose, cut empty wording rather than swapping synonyms, and focus on the reader. These are editorial decisions, not ways of determining who wrote a passage.

## Method

Two installed Ollama models (`qwen3.5:4b` and `dolphin-mistral:latest`) processed identical synthetic requests with frozen root skill instructions, temperature 0.1, seed 42, context 8192, maximum output 256 tokens; thinking disabled for Qwen. No external tools, sources, or optional references were supplied. The 24 development requests cover plain rewriting, exact preservation, and audit/feedback (eight each); 12 separately written validation requests cover the same categories (four each). The validation set was created after candidate selection and was not used for tuning. The assistant reviewed actual outputs for task completion, meaningful preservation, and unsupported factual additions; critical means a material factual or meaning error. Ratings are qualitative, not independent human judgments or statistically validated estimates. The first comparison used separately recorded labels; later comparisons were not blind. Exact-preservation tasks require identical text, including punctuation. A hypothetical replacement in audit-only mode is a mode failure, not automatically a factual assertion.

## Development results (usable / 24; critical errors)

| Variant | Qwen usable | Qwen critical | Dolphin usable | Dolphin critical | Combined usable / 48 | Combined critical |
|---|---:|---:|---:|---:|---:|---:|
| Published baseline | 12 | 2 | 7 | 4 | 19 | 6 |
| First English priority | 14 | 2 | 10 | 5 | 24 | 7 |
| Refined English priority | 15 | 3 | 13 | 3 | 28 | 6 |
| Priority after truth | 17 | 2 | 10 | 6 | 27 | 8 |

The refined candidate was selected for validation because its combined critical errors did not increase. However, the development improvement was mainly audit-only and preservation tasks. Plain rewriting was usable on 4/16 refined-candidate outputs versus 5/16 baseline outputs; that is not evidence that the revised prompt improves natural English rewriting generally.

## Fresh validation results (usable / 12; critical errors)

| Model | Baseline usable | Candidate usable | Baseline critical | Candidate critical |
|---|---:|---:|---:|---:|
| Qwen | 9 | 9 | 0 | 0 |
| Dolphin | 4 | 3 | 1 | 1 |
| Combined | 13/24 | 12/24 | 1 | 1 |

Both Dolphin variants retained the unsupported overall migration success claim despite the unchecked billing export. Both Qwen variants supplied hypothetical replacements on an audit-only task. Exact punctuation was not reliably preserved. The fresh results do not confirm the development-set improvement.

## Decision and reproducibility

Keep the published shared root instructions unchanged. Add optional [English editorial guidance](../references/english-editorial.md), a narrowly scoped opening-review preview, and an exact preservation check. These deterministic utilities are tested separately; their use by a model and the editorial guide itself are not measured by this prompt experiment. No claim is made that all models follow the skill, that all factual errors are prevented, or that naturalness improved across unseen tasks. An independent native-speaker review and broader model/tool-enabled comparison remain worthwhile.

There are 240 actual generated outputs: 96 initial, 48 for each of two subsequent candidates (96), and 48 for fresh validation. Identical development baselines were reused, not resampled or counted again. The [results directory](results/english/) contains per-model review summaries, raw synthetic response records, manifests, case data, and the precise tested prompt snapshots. For development runs with `reused_previous_responses`, locate the prior outputs in the original `qwen35` or `dolphin` packet (the manifests record reuse). The archived prompts are experimental data, not installation instructions. These results are distinct from the original truthfulness benchmark.
