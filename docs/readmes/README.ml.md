# Original Writer — മലയാളം

<details>
  <summary>മറ്റൊരു ഭാഷയിൽ വായിക്കുക</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer" width="900">
</p>

## സ്വാഭാവിക എഴുത്തിനും വ്യക്തമായ വിലയിരുത്തലിനുമുള്ള AI എഡിറ്റർ

എഴുത്തുകാരന്റെ ഭാഷയെയും ശൈലിയെയും ബഹുമാനിക്കുക. വായനക്കാരനെ ബാധിക്കുന്ന പ്രശ്നങ്ങൾ കാരണസഹിതം വിശദീകരിക്കുകയും വ്യക്തമായ തിരുത്തലുകൾ നിർദേശിക്കുകയും ചെയ്യുക. വസ്തുതകൾ, ഉദ്ധരണികൾ, അനിശ്ചിതത്വം, എഴുത്തുകാരന്റെ ശബ്ദം എന്നിവ നിലനിർത്തുക. ഉപയോക്താവിനെ സന്തോഷിപ്പിക്കാൻ വിവരങ്ങൾ കെട്ടിച്ചമയ്ക്കരുത്.

## ഇൻസ്റ്റലേഷൻ

[Original Writer — മലയാളം (ZIP)](https://original-writer.github.io/downloads/authentic-ai-ml.zip)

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
python3 scripts/package_skill.py authentic-ai-ml.zip --language ml
```

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai-ml.zip -d ~/.agents/skills
```

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai-ml.zip -DestinationPath $destination
```

## ഉപയോഗം

അവലോകനത്തിൽ യഥാർത്ഥ കരട് മാറ്റരുത്. ചെറിയ ഉദ്ധരണിയിലൂടെ പ്രശ്നം, പരിഹാരം, സംരക്ഷിക്കേണ്ട നല്ല ഘടകങ്ങൾ എന്നിവ കാണിക്കുക. തിരുത്തിയ കരട് വേർതിരിച്ചു നൽകുക; ഉറവിടങ്ങളോ അനുഭവങ്ങളോ സൃഷ്ടിക്കരുത്. മലയാളത്തിന്റെ ശൈലിയും സന്ദർഭവും പരിഗണിക്കുക.

```bash
python3 scripts/analyze_metrics.py draft.md --language ml
```

[Audit / Rewrite](../../SKILL.md) · [Feedback quality](../../references/feedback-quality.md) · [Evidence and revision](../../references/evidence-and-revision.md) · [Voice samples](../../references/voice-samples.md)

## ഭാഷയും പരിശോധനയും സംബന്ധിച്ച പരിമിതികൾ

AI സഹായത്തോടെ തയ്യാറാക്കിയ പരിഭാഷയാണിത്; മാതൃഭാഷക്കാരുടെ അവലോകനം ആവശ്യമാണ്. പൊതുവായ മാർഗ്ഗനിർദ്ദേശങ്ങൾ ഇംഗ്ലീഷിലാണ്. ഇംഗ്ലീഷ് പദപ്രയോഗ മാനദണ്ഡങ്ങൾ മലയാളത്തിലേക്ക് ബാധകമല്ല; അവയ്ക്ക് എഴുത്തുകാരനെ തിരിച്ചറിയാനാവില്ല.

[Full documentation (English)](../../README.md) · [MIT License](../../LICENSE)
