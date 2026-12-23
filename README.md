# Original Writer

An Agent Skill for reviewing formulaic prose and revising it using an author's own voice samples. The skill is registered as `authentic-ai`.

## The problem

Repeated transitions, vague claims and uniform sentences can make a draft feel generic. Automated detectors can also mistake formal or second-language writing for generated text.

Original Writer quotes passages worth reviewing and highlights effective choices to preserve in a rewrite. You decide which edits to use. The skill cannot determine who wrote a passage.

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

## License

MIT. See [LICENSE](LICENSE).
