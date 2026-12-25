# Paired feedback evaluation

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
