# Original Writer — ಕನ್ನಡ

<details>
  <summary>ಬೇರೆ ಭಾಷೆಯಲ್ಲಿ ಓದಿ</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer" width="900">
</p>

## ಸಹಜ ಬರವಣಿಗೆ ಮತ್ತು ಸ್ಪಷ್ಟ ಪ್ರತಿಕ್ರಿಯೆಗಾಗಿ AI ಸಂಪಾದಕ

ಲೇಖಕರ ಭಾಷೆ ಮತ್ತು ಶೈಲಿಯನ್ನು ಗೌರವಿಸಿ. ಓದುಗರಿಗೆ ಮುಖ್ಯವಾದ ಸಮಸ್ಯೆಗಳನ್ನು ಕಾರಣಗಳೊಂದಿಗೆ ವಿವರಿಸಿ ಮತ್ತು ನಿರ್ದಿಷ್ಟ ತಿದ್ದುಪಡಿಗಳನ್ನು ಸೂಚಿಸಿ. ಸತ್ಯಾಂಶಗಳು, ಉಲ್ಲೇಖಗಳು, ಅನಿಶ್ಚಿತತೆ ಮತ್ತು ಲೇಖಕರ ಧ್ವನಿಯನ್ನು ಉಳಿಸಿ. ಬಳಕೆದಾರರನ್ನು ಮೆಚ್ಚಿಸಲು ಮಾಹಿತಿಯನ್ನು ಕಲ್ಪಿಸಬೇಡಿ.

## ಸ್ಥಾಪನೆ

[Original Writer — ಕನ್ನಡ (ZIP)](https://original-writer.github.io/downloads/authentic-ai-kn.zip)

[Agent Skills](https://agentskills.io/specification) · [Codex](https://developers.openai.com/api/docs/guides/tools-skills) · [Claude Code](https://code.claude.com/docs/en/skills) · [Gemini CLI](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md) · [Cursor](https://docs.cursor.com/) · [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)

`authentic-ai/SKILL.md`

| Agent | Personal | Project |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` or `~/.agents/skills/` | `.github/skills/` or `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py authentic-ai-kn.zip --language kn
```

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai-kn.zip -d ~/.agents/skills
```

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai-kn.zip -DestinationPath $destination
```

## ಬಳಕೆ

ಪರಿಶೀಲನೆಯಲ್ಲಿ ಮೂಲ ಕರಡನ್ನು ಬದಲಾಯಿಸಬೇಡಿ. ಚಿಕ್ಕ ಉಲ್ಲೇಖದೊಂದಿಗೆ ಸಮಸ್ಯೆ, ಪರಿಹಾರ ಮತ್ತು ಉಳಿಸಬೇಕಾದ ಉತ್ತಮ ಅಂಶಗಳನ್ನು ತೋರಿಸಿ. ತಿದ್ದಿದ ಕರಡನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ನೀಡಿ; ಮೂಲಗಳು ಅಥವಾ ಅನುಭವಗಳನ್ನು ಕಲ್ಪಿಸಬೇಡಿ. ಕನ್ನಡದ ಶೈಲಿ ಮತ್ತು ಸಂದರ್ಭವನ್ನು ಪರಿಗಣಿಸಿ.

```bash
python3 scripts/analyze_metrics.py draft.md --language kn
```

[Audit / Rewrite](../../SKILL.md) · [Feedback quality](../../references/feedback-quality.md) · [Evidence and revision](../../references/evidence-and-revision.md) · [Voice samples](../../references/voice-samples.md)

## ಭಾಷೆ ಮತ್ತು ಪರಿಶೀಲನೆಯ ಮಿತಿಗಳು

ಈ ಅನುವಾದವನ್ನು AI ಸಹಾಯದಿಂದ ತಯಾರಿಸಲಾಗಿದೆ; ಮಾತೃಭಾಷಿಕರ ಪರಿಶೀಲನೆ ಅಗತ್ಯ. ಸಾಮಾನ್ಯ ಮಾರ್ಗದರ್ಶಿಗಳು ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿವೆ. ಇಂಗ್ಲಿಷ್ ಪದಗುಚ್ಛಗಳ ಮಾಪನಗಳು ಕನ್ನಡಕ್ಕೆ ಅನ್ವಯಿಸುವುದಿಲ್ಲ ಮತ್ತು ಲೇಖಕರನ್ನು ಗುರುತಿಸುವುದಿಲ್ಲ.

[Full documentation (English)](../../README.md) · [MIT License](../../LICENSE)
