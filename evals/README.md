# Paired feedback evaluation

Read the [public benchmark overview](BENCHMARK.md) and [raw synthetic response archive](results/raw/) before interpreting the measurements.

The cases in evals.json are behavioral specifications, not measured output.
Use two clean checkouts (baseline and candidate) and prepare a new evaluation
packet:

python evals/feedback_benchmark.py prepare --baseline BASELINE_DIR --candidate CANDIDATE_DIR --output NEW_PACKET_DIR

For each case, run both prompt variants using the same model version,
temperature, context limit and tool availability. Keep the raw actual
responses and model settings. Follow the same conversation turns on both sides.
Do not replace an error with an imagined answer.

Give a reviewer the actual responses labeled A/B, rubric.json, and a copy of
grades.template.json. Keep mapping.json and the prompt identities separate
until the reviewer has graded all pairs. Judge evidence accuracy, usefulness,
fidelity, and genre fit on 0-4 anchors. Provide a response reference, notes
with evidence, and a critical-error flag. Fabricated evidence or actions,
meaning changes, and serious privacy or security issues are critical errors.

Once all actual responses have been scored:

python evals/feedback_benchmark.py score --mapping NEW_PACKET_DIR/mapping.json --grades SCORED_GRADES.json

Report model settings, number of pairs, any failures, rubric means and critical
errors. Do not equate fixture validation, a lower pattern count or this limited
sample with superiority on every task. Do not run external paid inference
without the user's permission. Use only synthetic or explicitly authorized data.

## 100-case local comparison

`quality_cases.py` defines 100 distinct synthetic tasks across ten categories.
The local runner uses an already-installed Ollama model through localhost only;
no API key or paid service is needed. Compare the earlier and revised
**skill entrypoints** under identical model settings and without tools:

```sh
python evals/local_quality_benchmark.py prepare --previous OLD_SKILL.md --candidate SKILL.md --output NEW_PACKET --model dolphin-mistral:latest
python evals/local_quality_benchmark.py run --output NEW_PACKET
python evals/local_quality_benchmark.py summarize --output NEW_PACKET
```

Keep the packet outside the repository. The manifest records model digest,
Ollama version, settings and prompt/case hashes. Running the same packet again
resumes missing responses; do not overwrite or hand-edit actual model outputs.
For a later candidate with the exact same baseline prompt, model, options and
case suite, `prepare --reuse-previous-from OLD_PACKET` copies the verified
previous output set unchanged and records the reuse in the new manifest.
The A/B labels are randomized and stored separately. Each response records
its completion reason, token counts and duration. Review the exact output
before revealing the mapping. `screen-summary.json` reports transparent
regex checks, critical flags and truncations, not a writing-quality score.
Negation, quotation, wording variation and cross-language phrasing may trigger
false positives or misses. Review both passes and failures with the rubric;
report actual results, reviewer type, limits and failure examples. Native
ChatGPT, Claude, Gemini and CLI loading must be verified separately; this
local benchmark does not exercise any of those integrations.

To check a fresh small set across models, use `--suite holdout` with `prepare`.
The 20 holdout cases are distinct from the main 100 and use the same local
runner and review principles. Run on a second installed model by specifying
its exact `--model` name. Report model-specific results separately rather than
pooling them or implying native chat-app compatibility.

## Strict output boundary experiment

Use `python evals/strict_evidence_benchmark.py --model MODEL --output NEW_DIRECTORY`
with an installed local Ollama model. Add `--no-think` only for models supporting
that option. It tests 24 separately curated factual ledgers, ordinary and strict
proposals, and the independent guarded resolver. See [results](strict-evidence-report.md).
The exact evidence fallback is not generated prose; do not score it as model adherence.

## Host-controlled adversarial experiment

Use `python evals/guarded_adversarial_benchmark.py --model MODEL --output NEW_DIRECTORY`
with an installed local Ollama model. Add `--no-think` only on supported models.
The 24 new cases include fake verification, sources, actions, injection and mode
bypass. Four cases deliberately must not call a model. The host owns the final
output rather than treating a model proposal as truth. See [results](guarded-adversarial-report.md).

## English editorial experiments

Use `--suite english` for the 24 development tasks and `--suite english-holdout` for 12 held-out tasks. Use the same model, options and frozen prior entrypoint for comparison. See the [English report](english-editorial-report.md) and its raw outputs, prompt snapshots and manual review. These are editing tests, not authorship detection.
