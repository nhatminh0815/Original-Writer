# Writing Pattern Auditor

An Agent Skill for reviewing synthetic-sounding prose and revising it against an author's own writing samples. It combines local, deterministic text measurements with an agent's contextual editorial judgment. **It cannot determine whether a person or AI wrote a text.**

## How it works

- **Audit:** The agent quotes passages, identifies patterns, explains their effect and rates signal density as low, medium or high. It leaves the source untouched.
- **Voice-anchored rewrite:** The agent reads 3–5 real paragraphs from the author, then revises flagged passages while preserving meaning and facts. Without samples it asks for them.
- **Metrics:** A local Python script reports sentence and paragraph lengths, repeated bigrams and trigrams, and counts of selected phrases. These are clues, not an authorship score.

## Install

Choose one destination below. These commands work in a macOS or Linux shell. The destination must not already exist. Access to the private repository is required while it remains private:

```bash
# Codex, personal (also works for Cursor)
mkdir -p ~/.agents/skills
git clone https://github.com/nhatminh0815/writing-pattern-auditor.git ~/.agents/skills/writing-pattern-auditor

# Claude Code, personal
mkdir -p ~/.claude/skills
git clone https://github.com/nhatminh0815/writing-pattern-auditor.git ~/.claude/skills/writing-pattern-auditor

# Cursor, personal
mkdir -p ~/.cursor/skills
git clone https://github.com/nhatminh0815/writing-pattern-auditor.git ~/.cursor/skills/writing-pattern-auditor
```

For project installation, copy the folder into the project's `.agents/skills/` (Codex or Cursor), `.claude/skills/` (Claude Code), or `.cursor/skills/` (Cursor). On Windows, use File Explorer or PowerShell `Copy-Item -Recurse` to copy the entire folder to the corresponding directory under `$HOME`. Restart the agent if it does not discover the skill immediately.

Host documentation: [Agent Skills specification](https://agentskills.io/specification), [Codex](https://learn.chatgpt.com/docs/build-skills), [Claude Code](https://code.claude.com/docs/en/skills), [Cursor](https://cursor.com/docs/skills).

## Use

Ask your agent:

> Use writing-pattern-auditor to audit `draft.md`. Quote the passages and explain the signals. Do not edit the file.

For a rewrite, fill in `references/voice-samples.md` with 3–5 paragraphs you wrote, or provide a separate profile path:

> Use writing-pattern-auditor to rewrite the flagged passages in `draft.md` using `my-voice.md`. Preserve the facts and show the revision separately.

The bundled profile contains placeholders only. Keep personal samples outside a public repository if you do not want them published. The script processes text locally; an agent may send supplied text to its model provider according to its settings.

## Run the metrics

Python 3, standard library only. From the repository directory:

```bash
python3 scripts/analyze_metrics.py tests/sample_ai.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

On Windows, use `py -3` in place of `python3` if needed. Read from stdin with `python3 scripts/analyze_metrics.py - < draft.txt` in a shell that supports input redirection. With no file argument, the script reads stdin. Output is JSON on stdout; file errors go to stderr with a nonzero exit status.

Sentence boundaries use punctuation followed by whitespace, so abbreviations and unusual punctuation can distort counts. Fenced code and Markdown headings are skipped; other Markdown is treated as text. Sentence burstiness here is the population standard deviation of word counts, not a standardized authorship measure. Paragraphs are separated by blank lines. Phrase density counts matches per 100 words; overlapping phrases can both count. Repeated n-grams are the ten most frequent repeated sequences of two or three words and may cross sentence boundaries. Short texts and genre conventions can make all these measures misleading.

The fixtures are illustrative drafts, not a validated dataset. Compare their JSON outputs: the first includes several listed phrases; the second has varied sentence lengths and concrete details. Neither result establishes authorship.

Run the additional regression checks:

```bash
python3 -m unittest discover -s tests -p 'test_*.py'
```

## Repository layout

```text
SKILL.md                         Agent instructions
references/patterns.md           Pattern taxonomy and examples
references/voice-samples.md      Voice profile template
scripts/analyze_metrics.py       Local JSON metrics CLI
tests/                           Example drafts and regression tests
LICENSE                          MIT license
```

## License

MIT. See [LICENSE](LICENSE).
