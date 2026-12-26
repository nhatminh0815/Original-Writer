# Original Writer — AI writing editor and Agent Skill

Original Writer is a free, open-source AI writing editor and [Agent Skill](https://agentskills.io/). It helps you cut filler, clarify a draft and keep the writer’s voice without changing the facts. Use it with Codex, Claude Code, Gemini CLI, GitHub Copilot or Cursor. For ChatGPT, Claude and Gemini chat, follow the [browser setup guide](docs/chat-app-installation.md).

**[Official website and language-specific skill downloads](https://original-writer.github.io/)** · [Installation guide](#install)

<details>
  <summary>Read in another language</summary>

[English](README.md) · [Français](docs/readmes/README.fr.md) · [Español](docs/readmes/README.es.md) · [Български](docs/readmes/README.bg.md) · [Hrvatski](docs/readmes/README.hr.md) · [Čeština](docs/readmes/README.cs.md) · [Dansk](docs/readmes/README.da.md) · [Nederlands](docs/readmes/README.nl.md) · [Eesti](docs/readmes/README.et.md) · [Suomi](docs/readmes/README.fi.md) · [Deutsch](docs/readmes/README.de.md) · [Ελληνικά](docs/readmes/README.el.md) · [Magyar](docs/readmes/README.hu.md) · [Gaeilge](docs/readmes/README.ga.md) · [Italiano](docs/readmes/README.it.md) · [Latviešu](docs/readmes/README.lv.md) · [Lietuvių](docs/readmes/README.lt.md) · [Malti](docs/readmes/README.mt.md) · [Polski](docs/readmes/README.pl.md) · [Português](docs/readmes/README.pt.md) · [Română](docs/readmes/README.ro.md) · [Slovenčina](docs/readmes/README.sk.md) · [Slovenščina](docs/readmes/README.sl.md) · [Svenska](docs/readmes/README.sv.md)

[हिन्दी](docs/readmes/README.hi.md) · [العربية](docs/readmes/README.ar.md) · [中文](docs/readmes/README.zh-CN.md) · [日本語](docs/readmes/README.ja.md) · [Tiếng Việt](docs/readmes/README.vi.md)

[한국어](docs/readmes/README.ko.md) · [繁體中文](docs/readmes/README.zh-TW.md) · [ไทย](docs/readmes/README.th.md) · [Bahasa Indonesia](docs/readmes/README.id.md) · [Bahasa Melayu](docs/readmes/README.ms.md) · [Filipino](docs/readmes/README.fil.md) · [বাংলা](docs/readmes/README.bn.md) · [اردو](docs/readmes/README.ur.md) · [فارسی](docs/readmes/README.fa.md) · [Türkçe](docs/readmes/README.tr.md) · [עברית](docs/readmes/README.he.md) · [தமிழ்](docs/readmes/README.ta.md) · [తెలుగు](docs/readmes/README.te.md) · [नेपाली](docs/readmes/README.ne.md) · [සිංහල](docs/readmes/README.si.md) · [ភាសាខ្មែរ](docs/readmes/README.km.md) · [ລາວ](docs/readmes/README.lo.md) · [မြန်မာ](docs/readmes/README.my.md) · [Монгол](docs/readmes/README.mn.md) · [Қазақша](docs/readmes/README.kk.md) · [O‘zbekcha](docs/readmes/README.uz.md) · [Кыргызча](docs/readmes/README.ky.md) · [Тоҷикӣ](docs/readmes/README.tg.md) · [Türkmençe](docs/readmes/README.tk.md) · [Azərbaycanca](docs/readmes/README.az.md) · [Հայերեն](docs/readmes/README.hy.md) · [ქართული](docs/readmes/README.ka.md) · [Русский](docs/readmes/README.ru.md) · [پښتو](docs/readmes/README.ps.md) · [मराठी](docs/readmes/README.mr.md) · [ગુજરાતી](docs/readmes/README.gu.md) · [ಕನ್ನಡ](docs/readmes/README.kn.md) · [മലയാളം](docs/readmes/README.ml.md) · [ਪੰਜਾਬੀ](docs/readmes/README.pa.md) · [ଓଡ଼ିଆ](docs/readmes/README.or.md) · [অসমীয়া](docs/readmes/README.as.md) · [Tetun](docs/readmes/README.tet.md) · [سنڌي](docs/readmes/README.sd.md) · [Kurdî (Kurmancî)](docs/readmes/README.ku.md)

</details>

<p align="center">
  <img src="assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

[How it works](#how-it-works) · [Example](#example) · [Install](#install) · [Use](#use) · [Local metrics](#local-metrics)

Original Writer follows the open Agent Skills format for compatible agents including Codex, Claude Code, Gemini CLI, GitHub Copilot and Cursor. Its skill name is `authentic-ai`.

If your AI product supports personal or custom instructions instead of Agent
Skills, use the [personal instructions template](PERSONAL-INSTRUCTIONS.md).
It provides a shorter writing workflow without installing the skill or metrics.

> The skill can review drafts in the requested language. Its bundled phrase rules and metrics are primarily English-oriented. For other languages, rely on contextual editorial review and disclose the limits of the measurements.

Read the [English editorial playbook](references/english-editorial.md) and [comparison with other writing skills](docs/english-writing-landscape.md). See the [English editorial experiments](evals/english-editorial-report.md) for measured results and limitations.

**Public study:** [AI truthfulness and instruction adherence benchmark](evals/BENCHMARK.md). See actual local model errors, raw synthetic outputs, and the limits of the enforced evidence workflow.

## The problem

Repeated transitions, vague claims and uniform sentences can make a draft feel generic. Automated detectors can also mistake formal or second-language writing for generated text.

Original Writer quotes passages worth reviewing and highlights effective choices to preserve in a rewrite. You decide which edits to use. The skill cannot determine who wrote a passage.

## What can you use Original Writer for?

- Review AI-assisted articles, blog posts, emails and technical documentation for vague wording, repetitive sentence patterns and unnecessary filler.
- Revise text in your own voice using actual writing samples, while keeping technical terms, facts, citations and uncertainty intact.
- Check whether a claim needs evidence; optionally run local citation and writing-analysis tools.

The skill itself is free and MIT-licensed. Your chosen AI agent or model provider may have its own costs. Original Writer does not promise to identify AI-generated text, bypass detectors, or verify every claim automatically. Model adherence varies: see the [measured local benchmark results](evals/local-100-report.md) and [strict evidence boundary results](evals/strict-evidence-report.md) and [host-controlled adversarial checks](evals/guarded-adversarial-report.md) for observed successes and failures. There are 68 downloadable language editions; coverage and translation limitations are documented in the [language coverage matrix](docs/language-coverage.md).

## How it works

- **Audit** reviews the draft without changing it. It prioritizes material issues, quotes evidence, explains the effect on the reader, and suggests specific revisions or questions. It also identifies writing choices worth protecting. See the [shared feedback protocol](references/feedback-quality.md), which applies to every language package.
- **Rewrite** uses samples you provide to guide revisions. It preserves supported facts, uncertainty and details from the draft.
- **Local metrics** provide language-scoped prose measurements and document-completeness candidates for contextual review. Separate optional tools inspect citation identifiers, changed literal facts and invisible Unicode without altering the source. The optional strict evidence-only host enforces the gate independently of the model, returning exact supplied evidence or an explicit block; it does not certify external source truth or arbitrary prose. See [natural revision and evidence](references/evidence-and-revision.md).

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

[Open the language picker and download your skill](https://original-writer.github.io/)

Choose one language to download a ZIP containing its skill instructions, references,
and README. The installer is published through GitHub Pages when the Pages workflow
is enabled. Translations are machine-assisted and would benefit from native-speaker
review. The new Asian language editions provide localized quickstarts and skill
entrypoints with shared English reference guides. They are not fully translated
reference suites or proof of model quality in each language. See the [language coverage matrix](docs/language-coverage.md). The local metrics script uses English-oriented phrase heuristics.

Original Writer uses the open Agent Skills format. The same instructions and references can be used by compatible agents. Python 3 is optional for local metrics and ZIP packaging.

### Build the portable skill

Clone the repository and build a ZIP from its root.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

On Windows use `py -3 scripts/package_skill.py`. The command creates `authentic-ai.zip` and refuses to overwrite an existing file. Pass a new output path as the first argument to choose another name.

Choose a README language with the language option. The default is English. Use the help option to list supported language codes. Each ZIP contains only the selected README. `python3 scripts/package_skill.py --language fr`

The ZIP contains one `authentic-ai/` directory with `SKILL.md`, references, the optional metrics script and the license. It excludes drafts, Git metadata and the separate legacy skill.

### Install in a coding agent

Choose one destination for each agent. Extract the ZIP into the parent directory shown below, so the resulting path ends in `authentic-ai/SKILL.md`.

| Agent | Personal parent | Project parent |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` or `~/.agents/skills/` | `.github/skills/` or `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

On macOS or Linux, for example, install for Codex or Gemini CLI using the shared personal location.

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

On Windows PowerShell, from the folder containing the ZIP

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

For Claude Code, GitHub Copilot or Cursor, change the destination to the corresponding personal parent in the table. For a project install, use the project parent instead. Back up or move an existing installation before extracting an update. Restart the agent if it does not discover the skill. In Gemini CLI, use `/skills list` to check discovery.

### Chat apps and APIs

Use the [chat-app setup guide](docs/chat-app-installation.md) to add Original Writer to Claude's native custom Skills, eligible ChatGPT workspace Skills, personal ChatGPT Projects, or Gemini Gems. The same ZIP is suitable for the documented Agent Skills folder structure; native upload availability and acceptance depend on the host. Personal Projects, Gems, and [portable instructions](PERSONAL-INSTRUCTIONS.md) provide a manual alternative for models without native skill discovery. These alternatives do not install the optional scripts.

For developers, OpenAI's Responses API supports skills with shell tools, and its Agents API can discover skills in a sandbox. Claude also documents skill support through its API. In other APIs, supply `SKILL.md` and relevant reference files as context. Follow the host's setup, plan limits and permissions.

Official guides [Agent Skills specification](https://agentskills.io/specification), [OpenAI API skills](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Code skills](https://code.claude.com/docs/en/skills), [Claude API skills](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLI skills](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [Cursor skills](https://prod.cursor.com/blog/dynamic-context-discovery), [GitHub Copilot skills](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Additional skill

The [writing-pattern-auditor](skills/writing-pattern-auditor/README.md) skill is available under `skills/writing-pattern-auditor/`. Copy that folder into your agent's skills directory to install it.

## Use

**Personal preferences** — The skill follows available instructions for language, tone, audience, length and format. Give preferences in the request or through your host’s personal instructions when available. For example, “Audit in French. Use concise B1-level language and keep technical terms.” Provide writing samples for a closer voice match. Preferences do not override factual integrity or read-only auditing.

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

[evals/writing_regressions.json](evals/writing_regressions.json) adds technical,
academic, plain-English and code-fence hard negatives, plus illustrative rewrite
pairs covering uncertainty, figures, citations, causality and voice samples.
The test suite checks the analyzer's cluster warning and fixture-specific exact
phrases. It does not execute an AI model or prove semantic fidelity, voice match,
fairness, or a false-positive rate. Review actual model responses against each
case's guidance, including the `manual_review` field.

To evaluate an agent, enable the skill and run each prompt in a fresh conversation. Send any follow-up messages in the same conversation. Compare the responses with the expected output and assertions. Repeat without the skill to compare behavior. Record the model and version used; results may vary.

## License

MIT. See [LICENSE](LICENSE).

<p align="center">
  <img src="assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>

## Repository quality and security checks

Pull requests run the test suite on Linux and Windows, static Python security
analysis, and the instruction-content scanner. The scanner inspects Markdown,
text, and supported Word files without executing them or following embedded
links. It flags suspicious instruction combinations, active Word content, and
documents it cannot safely inspect. It deliberately omits matched text from
logs. A flag requires human review; a clean result does not prove a document is
safe or detect every language, obfuscation technique, or malicious intent.

From the repository checkout (not the portable skill ZIP), run the local instruction scan with `python3 scripts/scan_instruction_content.py .`.

Dependency updates arrive as Dependabot pull requests and go through the same
checks. The website publishing workflow remains separate from PR validation.
