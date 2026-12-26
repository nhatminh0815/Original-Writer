# Original Writer — မြန်မာ

<details>
  <summary>အခြားဘာသာစကားဖြင့် ဖတ်ရန်</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer" width="900">
</p>

## သဘာဝကျသော အရေးအသားနှင့် တိကျသော အကြံပြုချက်အတွက် AI တည်းဖြတ်ကိရိယာ

စာရေးသူ၏ ဘာသာစကားနှင့် ရေးဟန်ကို လေးစားပါ။ စာဖတ်သူအတွက် အရေးပါသော ပြဿနာများကို အကြောင်းပြချက်နှင့် ဖြေရှင်းနည်းဖြင့် ရှင်းပြပါ။ အချက်အလက်၊ ကိုးကားချက်နှင့် မသေချာမှုကို ထိန်းသိမ်းပါ။ သုံးစွဲသူကို နှစ်သက်စေရန် အချက်အလက် မဖန်တီးပါနှင့်။

## ထည့်သွင်းခြင်း

[Original Writer — မြန်မာ (ZIP)](https://original-writer.github.io/downloads/authentic-ai-my.zip)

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
python3 scripts/package_skill.py authentic-ai-my.zip --language my
```

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai-my.zip -d ~/.agents/skills
```

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai-my.zip -DestinationPath $destination
```

## အသုံးပြုနည်း

စိစစ်ရာတွင် မူရင်းမူကြမ်းကို မပြောင်းလဲပါနှင့်။ ကောက်နုတ်ချက်တိုများဖြင့် ပြဿနာ၊ ပြင်ဆင်နည်းနှင့် ထိန်းသိမ်းသင့်သော အားသာချက်များကို ပြပါ။ ပြင်ဆင်မူကြမ်းကို သီးခြားပေးပါ။ ရင်းမြစ် သို့မဟုတ် အတွေ့အကြုံကို မဖန်တီးပါနှင့်။ မြန်မာဘာသာ၏ အသုံးအနှုန်းနှင့် အခြေအနေကို ထည့်သွင်းစဉ်းစားပါ။

```bash
python3 scripts/analyze_metrics.py draft.md --language my
```

[Audit / Rewrite](../../SKILL.md) · [Feedback quality](../../references/feedback-quality.md) · [Evidence and revision](../../references/evidence-and-revision.md) · [Voice samples](../../references/voice-samples.md)

## ဘာသာစကားနှင့် စိစစ်မှု ကန့်သတ်ချက်များ

ဤဘာသာပြန်သည် AI အကူအညီဖြင့် ပြုလုပ်ထားပြီး မိခင်ဘာသာစကားပြောသူ၏ သုံးသပ်မှု လိုအပ်သည်။ အများသုံး ကိုးကားလမ်းညွှန်များမှာ အင်္ဂလိပ်ဘာသာဖြစ်သည်။ အင်္ဂလိပ်စကားစုများအတွက် တိုင်းတာချက်သည် မြန်မာဘာသာတွင် မသက်ဆိုင်ဘဲ စာရေးသူကို ဖော်ထုတ်နိုင်ခြင်း မရှိပါ။

[Full documentation (English)](../../README.md) · [MIT License](../../LICENSE)
