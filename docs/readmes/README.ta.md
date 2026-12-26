# Original Writer — தமிழ்

<details>
  <summary>வேறு மொழியில் படிக்கவும்</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer" width="900">
</p>

## இயல்பான எழுத்துக்கும் குறிப்பான பின்னூட்டத்திற்குமான AI தொகுப்பான்

எழுத்தாளரின் மொழியையும் நடையையும் மதியுங்கள். வாசகரைப் பாதிக்கும் சிக்கல்களை காரணத்துடன் விளக்கி, செயல்படுத்தக்கூடிய திருத்தங்களைக் கூறுங்கள். உண்மைகள், மேற்கோள்கள், உறுதியின்மை ஆகியவற்றைப் பாதுகாக்கவும்; பயனரை மகிழ்விக்க தகவல்களை உருவாக்க வேண்டாம்.

## நிறுவல்

[Original Writer — தமிழ் (ZIP)](https://original-writer.github.io/downloads/authentic-ai-ta.zip)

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
python3 scripts/package_skill.py authentic-ai-ta.zip --language ta
```

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai-ta.zip -d ~/.agents/skills
```

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai-ta.zip -DestinationPath $destination
```

## பயன்பாடு

ஆய்வின்போது மூல வரைவை மாற்ற வேண்டாம். சிறிய மேற்கோள்களுடன் சிக்கல், தீர்வு, பாதுகாக்க வேண்டிய சிறப்புகளைக் குறிப்பிடுங்கள். திருத்தப்பட்ட வரைவைத் தனியாக வழங்குங்கள்; ஆதாரங்களையோ அனுபவங்களையோ கற்பனை செய்ய வேண்டாம். தமிழின் பேச்சு மற்றும் எழுத்து வழக்குகளைச் சூழலுக்கேற்ப அணுகுங்கள்.

```bash
python3 scripts/analyze_metrics.py draft.md --language ta
```

[Audit / Rewrite](../../SKILL.md) · [Feedback quality](../../references/feedback-quality.md) · [Evidence and revision](../../references/evidence-and-revision.md) · [Voice samples](../../references/voice-samples.md)

## மொழி மற்றும் சரிபார்ப்பு வரம்புகள்

இந்த மொழிபெயர்ப்பு AI உதவியுடன் உருவாக்கப்பட்டது; தாய்மொழிப் பயனர்களின் மதிப்பாய்வு தேவை. பொதுக் குறிப்புகள் ஆங்கிலத்தில் உள்ளன. ஆங்கிலச் சொற்றொடர் அளவீடுகள் தமிழுக்குப் பொருந்தாது; அவை எழுதியவரை அடையாளம் காண முடியாது.

[Full documentation (English)](../../README.md) · [MIT License](../../LICENSE)
