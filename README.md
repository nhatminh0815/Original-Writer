# Original Writer

An Agent Skill for reviewing formulaic prose and revising it using an author's own voice samples. The skill is registered as `authentic-ai`. Local metrics support editorial review. The skill cannot establish authorship.

## Install

Clone the repository into one of these locations. Access to the private repository is required. These commands use a Unix shell.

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

The original [writing-pattern-auditor](skills/writing-pattern-auditor/README.md) skill is preserved under `skills/writing-pattern-auditor/`. Clone this repository, then copy that folder into your agent's skills directory to install it. Its original Git history is included.

## Use

**Audit** — Ask “Use authentic-ai to audit draft.md. Quote passages and leave the file unchanged.”

**Rewrite** — Supply 3–5 paragraphs of your own writing in `references/voice-samples.md` or a separate file. Ask “Use authentic-ai to revise flagged passages in draft.md using my-voice.md. Show the revision separately.”

Audit also lists **Protected Human Signals** with quotes and explains what to retain. The [positive baseline guide](references/human-patterns.md) describes ten traits for contextual review and voice preservation. Rewrite uses the draft and voice samples to restore supported traits.

Keep personal samples outside a public repository. Agent processing may send text to the model provider according to the host's settings.

## Local metrics

From the skill folder, run

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

Use `py -3` on Windows if needed. Omit the file argument or use `-` to read stdin. Output is JSON. The script uses the Python standard library only.

Both fixtures are illustrative examples written for this project. The human-style fixture is not a verified sample from a human author.

Sentence splitting uses punctuation followed by whitespace. Abbreviations and Markdown can distort counts. Burstiness is the population standard deviation divided by the mean sentence length. The 0.35 cutoff is an unvalidated heuristic. A cluster warning requires three distinct pattern types within a window of up to three consecutive paragraphs. Regex matches are candidates and may be legitimate. Uniform micro-paragraphs require three consecutive paragraphs with the same count of two or three sentences and a word-count coefficient of variation below 0.35.

## Two editorial baselines

[Pattern rules](references/patterns.md) identify possible formulaic structure. [Human patterns](references/human-patterns.md) guide preservation of effective writing choices. Neither establishes authorship. The analyzer reports both kinds of observations in JSON.

- `short_fragment_count` and `long_clause_count` count sentences with fewer than 6 or more than 25 words. These names do not imply grammatical parsing.
- `paragraph_length_cv` is the population standard deviation of paragraph word counts divided by their mean, or null with fewer than two paragraphs.
- `parenthetical_aside_count` and `first_person_epistemic_hits` count possible asides and first-person markers. Context is needed to interpret them.
- `human_signal_candidates` lists observable categories. `human_signal_count` counts those categories, including short sentences, short/long contrast, paragraph asymmetry, asides and epistemic markers. Categories can overlap. Asymmetry uses an exploratory CV threshold of 0.35 with at least three paragraphs.

The positive count is descriptive. Do not rank writers, demand these features or interpret a low count as evidence of AI use. Flower and Hayes' writing-process theory and Burrows' Delta provide context in the guide. The script does not compute Delta or model perplexity.

Run the regression suite from the repository root with `python3 -m unittest discover -s tests`.

## Research and fairness

The [pattern guide](references/patterns.md) summarizes research from 2014 through 2026. Studies of authorship and model detection motivate caution and contextual review. They do not validate these rules. Clear, simple, formal and second-language prose can share the same features. Neurodivergent writers may prefer literal structure. Never use these metrics to accuse a writer or make decisions about identity.

## License

MIT. See [LICENSE](LICENSE).
