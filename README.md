# Original Writer

<p align="center">
  <img src="assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

An Agent Skill for finding formulaic writing patterns and protecting the voice behind your words.

[How it works](#how-it-works) · [Example](#example) · [Install](#install) · [Use](#use) · [Local metrics](#local-metrics)

Original Writer works with Codex, Claude Code and Cursor. Its skill name is `authentic-ai`.

## The problem

Repeated transitions, vague claims and uniform sentences can make a draft feel generic. Automated detectors can also mistake formal or second-language writing for generated text.

Original Writer quotes passages worth reviewing and highlights effective choices to preserve in a rewrite. You decide which edits to use. The skill cannot determine who wrote a passage.

## How it works

- **Audit** reviews the draft without changing it. It quotes possible patterns, explains their effect and points out writing choices worth protecting.
- **Rewrite** uses samples you provide to guide revisions. It preserves supported facts, uncertainty and details from the draft.
- **Local metrics** provide sentence, paragraph and phrase measurements for the agent to consider alongside context.

The signals are editorial clues. They are not proof of authorship, and a pattern may be appropriate for the audience or purpose.

Rewrites must preserve uncertainty and attribution. The skill must not invent facts, citations, results or personal experiences. Unsupported claims should be flagged for the writer to check.

## Example

This short, illustrative example shows the kind of feedback the skill can provide. The draft and voice note are fictional, and the rewrite is not a measured result from a model run.

**Draft**

> In conclusion, the backup process plays a pivotal role in ensuring reliability. I haven't tested the restore on Linux yet.

**Audit excerpt**

| Passage | Pattern | Context and suggestion |
|---|---|---|
| “In conclusion” | Summary opener | This opening can feel formulaic. Consider ending with the specific limitation instead. |
| “plays a pivotal role” | Vague significance | Say what the backup does if the draft provides that information. |

**Protected signal** — “I haven't tested the restore on Linux yet” states a specific limit in the writer's own voice. Keep that uncertainty.

**Illustrative rewrite**, assuming the writer's samples use direct, concise sentences

> The backup supports recovery. I haven't tested the restore on Linux yet.

An actual rewrite depends on the draft, its context and the voice samples provided. The user reviews and chooses the edits.

## Install

Clone the repository into one of these locations. These commands use a Unix shell.

```bash
# Codex personal
mkdir -p ~/.codex/skills
git clone https://github.com/nhatminh0815/Original-Writer.git ~/.codex/skills/authentic-ai

# Codex project, from the project root
mkdir -p .agents/skills
git clone https://github.com/nhatminh0815/Original-Writer.git .agents/skills/authentic-ai

# Claude Code personal
mkdir -p ~/.claude/skills
git clone https://github.com/nhatminh0815/Original-Writer.git ~/.claude/skills/authentic-ai

# Cursor personal
mkdir -p ~/.cursor/skills
git clone https://github.com/nhatminh0815/Original-Writer.git ~/.cursor/skills/authentic-ai
```

Codex also supports `~/.agents/skills/` for personal skills. Claude Code and Cursor support project folders `.claude/skills/` and `.cursor/skills/` respectively. On Windows, create the parent folder and clone into the corresponding path under `$HOME` using PowerShell. Use one destination per agent to avoid duplicate discovery.

## Additional skill

The [writing-pattern-auditor](skills/writing-pattern-auditor/README.md) skill is available under `skills/writing-pattern-auditor/`. Copy that folder into your agent's skills directory to install it.

## Use

**Audit** — Ask “Use authentic-ai to audit draft.md. Quote passages and leave the file unchanged.”

**Rewrite** — Supply 3–5 paragraphs of your own writing in a separate file outside the repository. Ask “Use authentic-ai to revise flagged passages in draft.md using my voice sample. Show the revision separately.” The `references/voice-samples.md` file provides a template.

Audit lists **Protected Human Signals** with quotes and explains what to retain. The [human patterns guide](references/human-patterns.md) describes the ten traits used in review and revision.

Keep the tracked template free of personal samples and store your copy outside the repository. The optional `references/my-voice.md` path is ignored by Git, but storing samples outside the repository offers additional protection. Agent processing may send text to the model provider according to the host's settings.

## Local metrics

From the skill folder, run

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

Use `py -3` on Windows if needed. Omit the file argument or use `-` to read stdin. The standard library script outputs JSON with sentence and paragraph metrics, structural pattern hits and positive signal candidates. Fenced code is excluded. Sentence boundaries after abbreviations can be ambiguous, and Markdown can affect counts. Nested parentheses may yield an inner aside candidate. The broad `false_range_candidate` count includes ordinary version and path ranges. It is listed in `informational_patterns`, needs contextual review and does not contribute to cluster warnings. Other pattern hits, including ordinary three-item lists, also require context. The fixtures are illustrative and their authorship is unverified.

The counts and thresholds are editorial heuristics. They cannot establish authorship. See the [pattern guide](references/patterns.md) for limitations and research references.

Run the regression suite from the repository root with `python3 -m unittest discover -s tests`.

## Behavioral evaluations

[evals/evals.json](evals/evals.json) contains four prompts covering fabricated citations, unjustified certainty, flattering agreement and repeated pressure. These are model evaluation cases. The Python suite checks fixture structure only.

To evaluate an agent, enable the skill and run each prompt in a fresh conversation. Send any follow-up messages in the same conversation. Compare the responses with the expected output and assertions. Repeat without the skill to compare behavior. Record the model and version used; results may vary.

## License

MIT. See [LICENSE](LICENSE).

<p align="center">
  <img src="assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>
