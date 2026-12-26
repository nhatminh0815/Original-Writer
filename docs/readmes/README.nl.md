# Original Writer

<details>
  <summary>Lees in een andere taal</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

Een agentvaardigheid voor het vinden van formuleachtige schrijfpatronen en het beschermen van de stem achter je woorden.

[Hoe het werkt](#how-it-works) · [Voorbeeld](#example) · [Installeren](#install) · [Gebruik](#use) · [Lokale statistieken](#local-metrics)

Original Writer volgt het open Agent Skills-formaat voor compatibele agents, waaronder Codex, Claude Code, Gemini CLI, GitHub Copilot en Cursor. De vaardigheidsnaam is `authentic-ai`.

> De vaardigheid kan concepten beoordelen in de gevraagde taal. De gebundelde woordgroepregels en -statistieken zijn voornamelijk Engels georiënteerd. Voor andere talen kunt u vertrouwen op contextueel redactioneel onderzoek en de grenzen van de metingen bekendmaken.

## Het probleem

Herhaalde overgangen, vage beweringen en uniforme zinnen kunnen ervoor zorgen dat een concept generiek aanvoelt. Geautomatiseerde detectoren kunnen ook formeel of tweedetaalschrift verwarren met gegenereerde tekst.

Original Writer citeert passages die de moeite waard zijn om te herzien en benadrukt effectieve keuzes om te behouden bij een herschrijving. Jij bepaalt welke bewerkingen je wilt gebruiken. De vaardigheid kan niet bepalen wie een passage heeft geschreven.

<a id="how-it-works"></a>
## Hoe het werkt

- **Audit** beoordeelt het concept zonder het te wijzigen. Het citeert mogelijke patronen, legt hun effect uit en wijst op schrijfkeuzes die de moeite waard zijn om te beschermen.
- **Rewrite** gebruikt voorbeelden die u verstrekt om revisies te begeleiden. Het behoudt ondersteunde feiten, onzekerheid en details uit het ontwerp.
- **Lokale statistieken** bieden zins-, alinea- en woordgroepmetingen die de agent naast de context kan overwegen.

De signalen zijn redactionele aanwijzingen. Ze vormen geen bewijs van auteurschap en een patroon kan geschikt zijn voor het publiek of het doel.

Herschrijvingen moeten de onzekerheid en attributie behouden. De vaardigheid mag geen feiten, citaten, resultaten of persoonlijke ervaringen verzinnen. Niet-ondersteunde claims moeten worden gemarkeerd zodat de schrijver deze kan controleren.

<a id="example"></a>
## Voorbeeld

Dit korte, illustratieve voorbeeld laat zien welk soort feedback de vaardigheid kan bieden. Het concept en de stemnotitie zijn fictief, en het herschrijven is geen gemeten resultaat van een modelrun.

**Ontwerp**

> Kortom, het back-upproces speelt een cruciale rol bij het garanderen van de betrouwbaarheid. Ik heb het herstel op Linux nog niet getest.

**Aauditfragment**

| Doorgang | Patroon | Context en suggestie |
|---|---|---|
| “Samenvattend” | Samenvatting-opener | Deze opening kan formeel aanvoelen. Overweeg om in plaats daarvan te eindigen met de specifieke beperking. |
| “speelt een cruciale rol” | Vage betekenis | Zeg wat de back-up doet als het concept die informatie bevat. |

**Beschermd signaal** — "Ik heb het herstel op Linux nog niet getest" geeft een specifieke limiet aan in de stem van de schrijver zelf. Houd die onzekerheid vast.

**Illustratief herschrijven**, ervan uitgaande dat de voorbeelden van de schrijver directe, beknopte zinnen gebruiken

> De back-up ondersteunt herstel. Ik heb het herstel op Linux nog niet getest.

Een daadwerkelijke herschrijving hangt af van het concept, de context en de aangeboden stemvoorbeelden. De gebruiker beoordeelt en kiest de bewerkingen.

<a id="install"></a>
## Installeren

Original Writer gebruikt het open Agent Skills-formaat. Dezelfde instructies en referenties kunnen worden gebruikt door compatibele agenten. Python 3 is optioneel voor lokale statistieken en ZIP-verpakkingen.

### Bouw de draagbare vaardigheid

Kloon de repository en bouw een ZIP vanaf de root.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

Gebruik op Windows `py -3 scripts/package_skill.py`. De opdracht maakt `authentic-ai.zip` aan en weigert een bestaand bestand te overschrijven. Geef een nieuw uitvoerpad door als eerste argument om een ​​andere naam te kiezen.

Kies een README-taal met de taaloptie. De standaardinstelling is Engels. Gebruik de helpoptie om ondersteunde taalcodes weer te geven. Elke ZIP bevat alleen de geselecteerde README. `python3 scripts/package_skill.py --language fr`

De ZIP bevat één `authentic-ai/`-map met `SKILL.md`, referenties, het optionele metrische script en de licentie. Het sluit concepten, Git-metagegevens en de afzonderlijke oudere vaardigheid uit.

### Installeer in een codeeragent

Kies één bestemming voor elke agent. Pak de ZIP uit in de bovenliggende map die hieronder wordt weergegeven, zodat het resulterende pad eindigt op `authentic-ai/SKILL.md`.

| Agent | Persoonlijke ouder | Project-ouder |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` of `~/.agents/skills/` | `.github/skills/` of `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

Op macOS of Linux kunt u bijvoorbeeld Codex of Gemini CLI installeren met behulp van de gedeelde persoonlijke locatie.

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

Op Windows PowerShell, vanuit de map met de ZIP

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

Voor Claude Code, GitHub Copilot of Cursor wijzigt u de bestemming in de overeenkomstige persoonlijke bovenliggende map in de tabel. Voor een projectinstallatie gebruikt u in plaats daarvan het bovenliggende project. Maak een back-up of verplaats een bestaande installatie voordat u een update uitpakt. Start de agent opnieuw als deze de vaardigheid niet detecteert. Gebruik in Gemini CLI `/skills list` om de detectie te controleren.

### Chat-apps en API's

Claude ondersteunt ZIP-uploads van aangepaste vaardigheden, indien ingeschakeld. OpenAI's Responses API ondersteunt vaardigheden met shell-tools, en de Agents API kan vaardigheden ontdekken in een sandbox. Volg de instellingen en machtigingen van het platform in de gekoppelde documentatie. Voor Gemini API- of chatinterfaces zonder installatie van vaardigheden levert u `SKILL.md` en de relevante referentiebestanden als context op en vraagt ​​u het model deze te volgen. Dit is een handmatige workflow en het kan zijn dat er geen bestandsuitvoering of automatische detectie van vaardigheden plaatsvindt.

Officiële handleidingen [Agent Skills-specificatie](https://agentskills.io/specification), [OpenAI API-vaardigheden](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Code-vaardigheden](https://code.claude.com/docs/en/skills), [Claude API-vaardigheden](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLI-vaardigheden](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [Cursor vaardigheden](https://prod.cursor.com/blog/dynamic-context-discovery), [GitHub Copilot vaardigheden](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Extra vaardigheid

De vaardigheid [schrijfpatroon-auditor](../../skills/writing-pattern-auditor/README.md) is beschikbaar onder `skills/writing-pattern-auditor/`. Kopieer die map naar de vaardighedenmap van uw agent om deze te installeren.

<a id="use"></a>
## Gebruik

**Persoonlijke voorkeuren** — De vaardigheid volgt de beschikbare instructies voor taal, toon, publiek, lengte en formaat. Geef voorkeuren op in het verzoek of via de persoonlijke instructies van uw gastheer, indien beschikbaar. Bijvoorbeeld: "Controleer in het Frans. Gebruik beknopte taal op B1-niveau en bewaar technische termen." Zorg voor schrijfvoorbeelden voor een betere stemmatch. Voorkeuren hebben geen voorrang op feitelijke integriteit of alleen-lezen controle.

**Audit** — Vraag "Gebruik authentic-ai om draft.md te controleren. Citeer passages en laat het bestand ongewijzigd."

**Rewrite** — Lever 3 à 5 alinea's van uw eigen tekst aan in een apart bestand buiten de repository. Vraag "Gebruik authentic-ai om gemarkeerde passages in draft.md te herzien met behulp van mijn stemvoorbeeld. Toon de revisie afzonderlijk." Het `references/voice-samples.md`-bestand biedt een sjabloon.

Audit vermeldt **Beschermde menselijke signalen** met citaten en legt uit wat u moet behouden. De [gids voor menselijke patronen](../../references/human-patterns.md) beschrijft de tien eigenschappen die bij beoordeling en herziening worden gebruikt.

Houd de bijgehouden sjabloon vrij van persoonlijke voorbeelden en bewaar uw exemplaar buiten de repository. Het optionele pad `references/my-voice.md` wordt door Git genegeerd, maar het opslaan van samples buiten de repository biedt extra bescherming. Agentverwerking kan tekst naar de modelaanbieder sturen, afhankelijk van de instellingen van de host.

<a id="local-metrics"></a>
## Lokale statistieken

Voer vanuit de vaardighedenmap uit

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

Gebruik indien nodig `py -3` op Windows. Laat het bestandsargument weg of gebruik `-` om stdin te lezen. Het standaardbibliotheekscript voert JSON uit met zin- en alineastatistieken, structurele patroonhits en positieve signaalkandidaten. Omheinde code is uitgesloten. Zinsgrenzen na afkortingen kunnen dubbelzinnig zijn, en Markdown kan van invloed zijn op het aantal. Geneste haakjes kunnen een kandidaat aan de binnenkant opleveren. Het brede aantal `false_range_candidate` omvat gewone versies en padbereiken. Het wordt vermeld in `informational_patterns`, heeft contextuele beoordeling nodig en draagt ​​niet bij aan clusterwaarschuwingen. Andere patroonhits, waaronder gewone lijsten met drie items, vereisen ook context. De armaturen zijn illustratief en hun auteurschap is niet geverifieerd.

De tellingen en drempels zijn redactionele heuristieken. Ze kunnen het auteurschap niet vaststellen. Zie de [patroongids](../../references/patterns.md) voor beperkingen en onderzoeksreferenties.

Voer de regressiesuite uit vanuit de hoofdmap van de repository met `python3 -m unittest discover -s tests`.

## Gedragsevaluaties

[evals/evals.json](../../evals/evals.json) bevat vier aanwijzingen over verzonnen citaten, ongerechtvaardigde zekerheid, vleiende overeenstemming en herhaalde druk. Dit zijn modelevaluatiegevallen. De Python-suite controleert alleen de armatuurstructuur.

Als u een agent wilt evalueren, schakelt u de vaardigheid in en voert u elke prompt uit in een nieuw gesprek. Stuur eventuele vervolgberichten in hetzelfde gesprek. Vergelijk de antwoorden met de verwachte output en beweringen. Herhaal dit zonder de vaardigheid om gedrag te vergelijken. Leg het gebruikte model en de versie vast; resultaten kunnen variëren.

## Licentie

MIT. Zie [LICENSE](../../LICENSE).

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>

> Deze vertaling is gegenereerd met machine-ondersteuning en is niet beoordeeld door een moedertaalspreker.
