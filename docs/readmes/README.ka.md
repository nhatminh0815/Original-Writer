# Original Writer — ქართული

<details>
  <summary>წაიკითხეთ სხვა ენაზე</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer" width="900">
</p>

## AI რედაქტორი ბუნებრივი წერისა და კონკრეტული უკუკავშირისთვის

პატივი ეცით ავტორის ენასა და სტილს. ახსენით მკითხველისთვის მნიშვნელოვანი პრობლემები და შესთავაზეთ კონკრეტული შესწორებები. შეინარჩუნეთ ფაქტები, ციტატები, გაურკვევლობა და ავტორის ხმა. ნუ გამოიგონებთ ინფორმაციას მომხმარებლის მოსაწონად.

## დაყენება

[Original Writer — ქართული (ZIP)](https://original-writer.github.io/downloads/authentic-ai-ka.zip)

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
python3 scripts/package_skill.py authentic-ai-ka.zip --language ka
```

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai-ka.zip -d ~/.agents/skills
```

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai-ka.zip -DestinationPath $destination
```

## გამოყენება

შემოწმებისას არ შეცვალოთ საწყისი ტექსტი. მოკლე ციტატით აჩვენეთ პრობლემა, გამოსავალი და შესანარჩუნებელი ძლიერი მხარეები. შესწორებული ვერსია ცალკე წარადგინეთ; ნუ გამოიგონებთ წყაროებს ან გამოცდილებას. გაითვალისწინეთ ქართული ენის სტილი და კონტექსტი.

```bash
python3 scripts/analyze_metrics.py draft.md --language ka
```

[Audit / Rewrite](../../SKILL.md) · [Feedback quality](../../references/feedback-quality.md) · [Evidence and revision](../../references/evidence-and-revision.md) · [Voice samples](../../references/voice-samples.md)

## ენისა და გადამოწმების შეზღუდვები

თარგმანი მომზადებულია AI-ის დახმარებით და მშობლიური ენის მცოდნეთა გადამოწმებას საჭიროებს. საერთო სახელმძღვანელოები ინგლისურ ენაზეა. ინგლისური ფრაზების საზომები ქართულზე არ ვრცელდება და ავტორს ვერ ადგენს.

[Full documentation (English)](../../README.md) · [MIT License](../../LICENSE)
