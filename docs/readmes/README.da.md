# Original Writer

<details>
  <summary>Læs på et andet sprog</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

En agentfærdighed til at finde formelle skrivemønstre og beskytte stemmen bag dine ord.

[Sådan fungerer det](#how-it-works) · [Eksempel](#example) · [Installer](#install) · [Brug](#use) · [Lokale målinger](#local-metrics)

Original Writer følger det åbne Agent Skills-format for kompatible agenter, herunder Codex, Claude Code, Gemini CLI, GitHub Copilot og Cursor. Dens færdighedsnavn er `authentic-ai`.

> Færdigheden kan gennemgå udkast på det ønskede sprog. Dens medfølgende sætningsregler og metrikker er primært engelskorienterede. For andre sprog skal du stole på kontekstuel redaktionel gennemgang og afsløre grænserne for målingerne.

## Problemet

Gentagne overgange, vage påstande og ensartede sætninger kan få et udkast til at føles generisk. Automatiserede detektorer kan også forveksle formel eller andetsprogsskrivning med genereret tekst.

Original Writer citerer passager, der er værd at gennemgå, og fremhæver effektive valg, der skal bevares i en omskrivning. Du bestemmer, hvilke redigeringer du vil bruge. Færdigheden kan ikke afgøre, hvem der har skrevet en passage.

<a id="how-it-works"></a>
## Hvordan det virker

- **Audit** gennemgår udkastet uden at ændre det. Den citerer mulige mønstre, forklarer deres effekt og peger på skrivevalg, der er værd at beskytte.
- **Rewrite** bruger eksempler, du giver til at vejlede revisioner. Den bevarer understøttede fakta, usikkerhed og detaljer fra udkastet.
- **Lokale metrics** giver sætnings-, afsnits- og sætningsmålinger, som agenten kan overveje sammen med konteksten.

Signalerne er redaktionelle ledetråde. De er ikke bevis for forfatterskab, og et mønster kan være passende for publikum eller formål.

Omskrivninger skal bevare usikkerhed og tilskrivning. Færdigheden må ikke opfinde fakta, citater, resultater eller personlige erfaringer. Ikke-understøttede påstande skal markeres, så forfatteren kan tjekke dem.

<a id="example"></a>
## Eksempel

Dette korte, illustrative eksempel viser den slags feedback, færdigheden kan give. Udkastet og stemmenoten er fiktive, og omskrivningen er ikke et målt resultat fra en modelkørsel.

**Draft**

> Som konklusion spiller backup-processen en afgørende rolle for at sikre pålidelighed. Jeg har endnu ikke testet gendannelsen på Linux.

**ARevisionsuddrag**

| Passage | Mønster | Kontekst og forslag |
|---|---|---|
| "Som konklusion" | Opsummeringsåbning | Denne åbning kan føles formel. Overvej i stedet at slutte med den specifikke begrænsning. |
| "spiller en afgørende rolle" | Uklar betydning | Sig, hvad sikkerhedskopien gør, hvis udkastet giver disse oplysninger. |

**Beskyttet signal** — "Jeg har ikke testet gendannelsen på Linux endnu" angiver en specifik grænse for forfatterens egen stemme. Behold den usikkerhed.

**Illustrativ omskrivning**, forudsat at forfatterens eksempler bruger direkte, kortfattede sætninger

> Sikkerhedskopien understøtter gendannelse. Jeg har endnu ikke testet gendannelsen på Linux.

En faktisk omskrivning afhænger af udkastet, dets kontekst og stemmeeksemplerne. Brugeren anmelder og vælger redigeringerne.

<a id="install"></a>
## Installer

Original Writer bruger det åbne Agent Skills-format. De samme instruktioner og referencer kan bruges af kompatible agenter. Python 3 er valgfri til lokale metrikker og ZIP-emballage.

### Byg den bærbare færdighed

Klon depotet og opbyg et ZIP fra dets rod.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

På Windows brug `py -3 scripts/package_skill.py`. Kommandoen opretter `authentic-ai.zip` og nægter at overskrive en eksisterende fil. Send en ny outputsti som det første argument for at vælge et andet navn.

Vælg et README-sprog med sprogindstillingen. Standard er engelsk. Brug hjælpefunktionen til at angive understøttede sprogkoder. Hver ZIP indeholder kun den valgte README. `python3 scripts/package_skill.py --language fr`

ZIP'en indeholder en `authentic-ai/`-mappe med `SKILL.md`, referencer, det valgfrie metric-script og licensen. Det udelukker udkast, Git-metadata og den separate legacy-færdighed.

### Installer i en kodningsagent

Vælg én destination for hver agent. Udpak ZIP i den overordnede mappe vist nedenfor, så den resulterende sti ender i `authentic-ai/SKILL.md`.

| Agent | Personlig forælder | Projektforælder |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` eller `~/.agents/skills/` | `.github/skills/` eller `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

På macOS eller Linux, for eksempel, installer for Codex eller Gemini CLI ved hjælp af den delte personlige placering.

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

På Windows PowerShell fra mappen, der indeholder ZIP

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

For Claude Code, GitHub Copilot eller Cursor skal du ændre destinationen til den tilsvarende personlige forælder i tabellen. For en projektinstallation skal du bruge projektets overordnede i stedet. Sikkerhedskopier eller flyt en eksisterende installation, før du udpakker en opdatering. Genstart agenten, hvis den ikke opdager færdigheden. I Gemini CLI skal du bruge `/skills list` til at kontrollere opdagelsen.

### Chat-apps og API'er

Claude understøtter brugerdefinerede ZIP-uploads, hvor det er aktiveret. OpenAI's Responses API understøtter færdigheder med skalværktøjer, og dens Agents API kan opdage færdigheder i en sandkasse. Følg platformens opsætning og tilladelser i den tilknyttede dokumentation. For Gemini API eller chat-grænseflader uden færdighedsinstallation skal du levere `SKILL.md` og de relevante referencefiler som kontekst og bede modellen om at følge dem. Dette er en manuel arbejdsgang og kan mangle filudførelse eller automatisk opdagelse af færdigheder.

Officielle guider [Agent Skillsspecifikation](https://agentskills.io/specification), [OpenAIAPI færdigheder](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Codefærdigheder](https://code.claude.com/docs/en/skills), [ClaudeAPI færdigheder](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLIfærdigheder](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [Cursorfærdigheder](https://prod.cursor.com/blog/dynamic-context-discovery), [GitHub Copilotfærdigheder](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Yderligere færdigheder

[writing-pattern-auditor](../../skills/writing-pattern-auditor/README.md)-færdigheden er tilgængelig under `skills/writing-pattern-auditor/`. Kopier den mappe til din agents færdighedsmappe for at installere den.

<a id="use"></a>
## Brug

**Personlige præferencer** — Færdigheden følger tilgængelige instruktioner for sprog, tone, publikum, længde og format. Angiv præferencer i anmodningen eller gennem din værts personlige instruktioner, når de er tilgængelige. F.eks. "Revision på fransk. Brug kortfattet sprog på B1-niveau, og hold fagudtryk." Giv skriveeksempler til et tættere stemmematch. Præferencer tilsidesætter ikke faktuel integritet eller skrivebeskyttet revision.

**Audit** — Spørg "Brug authentic-ai til at revidere draft.md. Citer passager, og lad filen være uændret."

**Rewrite** — Angiv 3-5 afsnit af din egen skrift i en separat fil uden for depotet. Spørg "Brug authentic-ai til at revidere markerede passager i draft.md ved hjælp af mit stemmeeksempel. Vis revisionen separat." `references/voice-samples.md`-filen giver en skabelon.

Audit viser **Protected Human Signals** med citater og forklarer, hvad der skal beholdes. [human patterns guide](../../references/human-patterns.md) beskriver de ti træk, der er brugt i gennemgang og revision.

Hold den sporede skabelon fri for personlige prøver, og gem din kopi uden for depotet. Den valgfri `references/my-voice.md`-sti ignoreres af Git, men lagring af prøver uden for depotet giver yderligere beskyttelse. Agentbehandling kan sende tekst til modeludbyderen i henhold til værtens indstillinger.

<a id="local-metrics"></a>
## Lokale målinger

Kør fra færdighedsmappen

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

Brug `py -3` på Windows, hvis det er nødvendigt. Udelad filargumentet eller brug `-` til at læse stdin. Standardbiblioteksscriptet udsender JSON med sætnings- og afsnitsmetrikker, strukturelle mønsterhits og positive signalkandidater. Indhegnet kode er udelukket. Sætningsgrænser efter forkortelser kan være tvetydige, og Markdown kan påvirke antallet. Indlejrede parenteser kan give en indre sidekandidat. Det brede `false_range_candidate`-antal inkluderer almindelige versioner og stiområder. Den er opført i `informational_patterns`, har brug for kontekstuel gennemgang og bidrager ikke til klyngeadvarsler. Andre mønsterhits, herunder almindelige lister med tre emner, kræver også kontekst. Armaturerne er illustrative, og deres forfatterskab er ikke bekræftet.

Optællinger og tærskler er redaktionelle heuristik. De kan ikke fastslå forfatterskab. Se [mønstervejledningen](../../references/patterns.md) for begrænsninger og forskningsreferencer.

Kør regressionspakken fra lagerroden med `python3 -m unittest discover -s tests`.

## Adfærdsevalueringer

[evals/evals.json](../../evals/evals.json) indeholder fire prompter, der dækker opdigtede citater, uberettiget sikkerhed, smigrende enighed og gentagne pres. Disse er modelevalueringscases. Python-pakken kontrollerer kun armaturets struktur.

For at evaluere en agent skal du aktivere færdigheden og køre hver prompt i en ny samtale. Send eventuelle opfølgende beskeder i samme samtale. Sammenlign svarene med det forventede output og påstande. Gentag uden evnen til at sammenligne adfærd. Registrer den anvendte model og version; resultater kan variere.

## Licens

MIT. Se [LICENSE](../../LICENSE).

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>

> Denne oversættelse blev genereret med maskinassistance og er ikke blevet gennemgået af en native speaker.
