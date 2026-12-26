# Original Writer

<details>
  <summary>Läs på ett annat språk</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

En agentfärdighet för att hitta formulerade skrivmönster och skydda rösten bakom dina ord.

[Hur det fungerar](#how-it-works) · [Exempel](#example) · [Installera](#install) · [Använd](#use) · [Lokal statistik](#local-metrics)

Original Writer följer det öppna Agent Skills-formatet för kompatibla agenter inklusive Codex, Claude Code, Gemini CLI, GitHub Copilot och Cursor. Dess färdighetsnamn är `authentic-ai`.

> Färdigheten kan granska utkast på det begärda språket. Dess medföljande frasregler och mätvärden är främst engelskorienterade. För andra språk, lita på kontextuell redaktionell granskning och avslöja gränserna för mätningarna.

## Problemet

Upprepade övergångar, vaga påståenden och enhetliga meningar kan få ett utkast att kännas generiskt. Automatiserade detektorer kan också missta formell eller andraspråksskrivning för genererad text.

Original Writer citerar avsnitt som är värda att granska och lyfter fram effektiva val att bevara i en omskrivning. Du bestämmer vilka redigeringar som ska användas. Färdigheten kan inte avgöra vem som skrev ett avsnitt.

<a id="how-it-works"></a>
## Hur det fungerar

- **Audit** granskar utkastet utan att ändra det. Den citerar möjliga mönster, förklarar deras effekt och pekar ut skrivval värda att skydda.
- **Rewrite** använder exempel som du tillhandahåller för att vägleda revisioner. Den bevarar underbyggda fakta, osäkerhet och detaljer från utkastet.
- **Lokala mätvärden** tillhandahåller menings-, stycke- och frasmätningar som agenten kan överväga tillsammans med sammanhanget.

Signalerna är redaktionella ledtrådar. De är inte bevis på författarskap, och ett mönster kan vara lämpligt för publiken eller syftet.

Omskrivningar måste bevara osäkerhet och tillskrivning. Färdigheten får inte hitta på fakta, citat, resultat eller personliga erfarenheter. Påståenden som inte stöds bör flaggas så att författaren kan kontrollera dem.

<a id="example"></a>
## Exempel

Detta korta, illustrativa exempel visar vilken typ av feedback färdigheten kan ge. Utkastet och röstanteckningen är fiktiva, och omskrivningen är inte ett uppmätt resultat från en modellkörning.

**Draft**

> Sammanfattningsvis spelar säkerhetskopieringsprocessen en avgörande roll för att säkerställa tillförlitlighet. Jag har inte testat återställningen på Linux än.

**AGranska utdrag**

| Passage | Mönster | Sammanhang och förslag |
|---|---|---|
| "Sammanfattningsvis" | Sammanfattningsöppnare | Denna öppning kan kännas formellt. Överväg att avsluta med den specifika begränsningen istället. |
| "spelar en avgörande roll" | Vaga betydelse | Säg vad säkerhetskopian gör om utkastet ger den informationen. |

**Protected signal** — "Jag har inte testat återställningen på Linux ännu" anger en specifik gräns i skribentens egen röst. Behåll den osäkerheten.

**Illustrativ omskrivning**, förutsatt att författarens prover använder direkta, koncisa meningar

> Säkerhetskopieringen stöder återställning. Jag har inte testat återställningen på Linux än.

En faktisk omskrivning beror på utkastet, dess sammanhang och de röstprover som tillhandahålls. Användaren granskar och väljer redigeringarna.

<a id="install"></a>
## Installera

Original Writer använder det öppna Agent Skills-formatet. Samma instruktioner och referenser kan användas av kompatibla agenter. Python 3 är valfritt för lokala mätvärden och ZIP-förpackningar.

### Bygg upp den bärbara skickligheten

Klona förvaret och bygg ett ZIP från dess rot.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

På Windows använd `py -3 scripts/package_skill.py`. Kommandot skapar `authentic-ai.zip` och vägrar att skriva över en befintlig fil. Skicka en ny utdatasökväg som det första argumentet för att välja ett annat namn.

Välj ett README-språk med språkalternativet. Standard är engelska. Använd hjälpalternativet för att lista språkkoder som stöds. Varje ZIP innehåller endast den valda README. `python3 scripts/package_skill.py --language fr`

ZIP innehåller en `authentic-ai/`-katalog med `SKILL.md`, referenser, det valfria måttenhetsskriptet och licensen. Det exkluderar utkast, Git-metadata och den separata äldre färdigheten.

### Installera i en kodningsagent

Välj en destination för varje agent. Extrahera ZIP till den överordnade katalogen som visas nedan, så att den resulterande sökvägen slutar i `authentic-ai/SKILL.md`.

| Agent | Personlig förälder | Projektförälder |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` eller `~/.agents/skills/` | `.github/skills/` eller `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

På macOS eller Linux, till exempel, installera för Codex eller Gemini CLI med den delade personliga platsen.

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

På Windows PowerShell, från mappen som innehåller ZIP

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

För Claude Code, GitHub Copilot eller Cursor, ändra destinationen till motsvarande personliga förälder i tabellen. För en projektinstallation, använd projektets överordnade istället. Säkerhetskopiera eller flytta en befintlig installation innan du extraherar en uppdatering. Starta om agenten om den inte upptäcker färdigheten. I Gemini CLI, använd `/skills list` för att kontrollera upptäckten.

### Chattappar och API:er

Claude stöder anpassade ZIP-uppladdningar av färdigheter där det är aktiverat. OpenAI:s Responses API stöder färdigheter med skalverktyg, och dess Agents API kan upptäcka färdigheter i en sandlåda. Följ plattformens inställningar och behörigheter i den länkade dokumentationen. För Gemini API eller chattgränssnitt utan färdighetsinstallation, tillhandahåll `SKILL.md` och relevanta referensfiler som sammanhang och be modellen följa dem. Detta är ett manuellt arbetsflöde och kan sakna filkörning eller automatisk upptäckt av färdigheter.

Officiella guider [Agent Skillsspecifikation](https://agentskills.io/specification), [OpenAIAPI-kunskaper](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Codefärdigheter](https://code.claude.com/docs/en/skills), [ClaudeAPI-kunskaper](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLIfärdigheter](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [Cursorfärdigheter](https://prod.cursor.com/blog/dynamic-context-discovery), [GitHub Copilotfärdigheter](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Ytterligare färdighet

Färdigheten [writing-pattern-auditor](../../skills/writing-pattern-auditor/README.md) är tillgänglig under `skills/writing-pattern-auditor/`. Kopiera den mappen till din agents kompetenskatalog för att installera den.

<a id="use"></a>
## Använd

**Personliga preferenser** — Färdigheten följer tillgängliga instruktioner för språk, ton, publik, längd och format. Ge preferenser i förfrågan eller genom din värds personliga instruktioner när de är tillgängliga. Till exempel "Revision på franska. Använd ett kortfattat språk på B1-nivå och behåll tekniska termer." Ge skrivprover för en närmare röstmatchning. Inställningar åsidosätter inte faktisk integritet eller skrivskyddad granskning.

**Audit** — Fråga "Använd authentic-ai för att granska draft.md. Citera passager och lämna filen oförändrad."

**Rewrite** — Ange 3–5 stycken av ditt eget skrivande i en separat fil utanför arkivet. Fråga "Använd authentic-ai för att revidera flaggade passager i draft.md med mitt röstexempel. Visa versionen separat." Filen `references/voice-samples.md` tillhandahåller en mall.

Granskningen listar **Protected Human Signals** med citat och förklarar vad som ska behållas. [human patterns guide](../../references/human-patterns.md) beskriver de tio egenskaper som används vid granskning och revision.

Håll den spårade mallen fri från personliga prover och lagra din kopia utanför förvaret. Den valfria `references/my-voice.md`-sökvägen ignoreras av Git, men lagring av prover utanför förvaret erbjuder ytterligare skydd. Agentbearbetning kan skicka text till modellleverantören enligt värdens inställningar.

<a id="local-metrics"></a>
## Lokal statistik

Kör från färdighetsmappen

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

Använd `py -3` på Windows om det behövs. Utelämna filargumentet eller använd `-` för att läsa stdin. Standardbiblioteksskriptet matar ut JSON med menings- och styckemått, strukturmönsterträffar och positiva signalkandidater. Inhägnad kod är undantagen. Meningsgränser efter förkortningar kan vara tvetydiga, och Markdown kan påverka antalet. Kapslade parenteser kan ge en inre sidakandidat. Det breda antalet `false_range_candidate` inkluderar vanliga versioner och sökvägsintervall. Den är listad i `informational_patterns`, behöver kontextuell granskning och bidrar inte till klustervarningar. Andra mönsterträffar, inklusive vanliga trepostslistor, kräver också sammanhang. Inventarierna är illustrativa och deras författarskap är overifierat.

Antalet och tröskelvärdena är redaktionell heuristik. De kan inte fastställa författarskap. Se [mönsterguiden](../../references/patterns.md) för begränsningar och forskningsreferenser.

Kör regressionssviten från förvarsroten med `python3 -m unittest discover -s tests`.

## Beteendeutvärderingar

[evals/evals.json](../../evals/evals.json) innehåller fyra uppmaningar som täcker påhittade citat, omotiverad säkerhet, smickrande överenskommelse och upprepade påtryckningar. Dessa är modellutvärderingsfall. Python-sviten kontrollerar endast fixturstrukturen.

För att utvärdera en agent, aktivera färdigheten och kör varje prompt i en ny konversation. Skicka eventuella uppföljningsmeddelanden i samma konversation. Jämför svaren med förväntad produktion och påståenden. Upprepa utan förmåga att jämföra beteende. Anteckna modellen och versionen som används; resultaten kan variera.

## Licens

MIT. Se [LICENSE](../../LICENSE).

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>

> Den här översättningen skapades med maskinassistans och har inte granskats av en infödd talare.
