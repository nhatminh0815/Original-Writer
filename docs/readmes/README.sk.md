# Original Writer

<details>
  <summary>Čítať v inom jazyku</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

Zručnosť agenta na nájdenie vzorcov písania a ochranu hlasu za vašimi slovami.

[Ako to funguje](#how-it-works) · [Príklad](#example) · [Inštalovať](#install) · [Použiť](#use) · [Miestne metriky](#local-metrics)

Original Writer sa riadi otvoreným formátom Agent Skills pre kompatibilných agentov vrátane Codex, Claude Code, Gemini CLI, GitHub Copilot a Cursor. Jeho názov zručnosti je `authentic-ai`.

> Zručnosť dokáže recenzovať koncepty v požadovanom jazyku. Jeho spojené frázové pravidlá a metriky sú primárne orientované na angličtinu. V prípade iných jazykov sa spoliehajte na kontextovú redakčnú kontrolu a zverejnite limity meraní.

## Problém

Opakované prechody, vágne tvrdenia a jednotné vety môžu spôsobiť, že návrh bude všeobecný. Automatizované detektory môžu tiež zameniť formálne alebo druhojazyčné písanie za generovaný text.

Original Writer cituje pasáže, ktoré stoja za preskúmanie, a zdôrazňuje efektívne voľby, ktoré je potrebné zachovať pri prepise. Vy sa rozhodnete, ktoré úpravy použijete. Zručnosť nemôže určiť, kto napísal pasáž.

<a id="how-it-works"></a>
## Ako to funguje

- **Audit** kontroluje koncept bez toho, aby ho menil. Cituje možné vzory, vysvetľuje ich účinok a poukazuje na možnosti písania, ktoré stojí za to chrániť.
- **Rewrite** používa vzorky, ktoré poskytnete, na usmernenie revízií. Zachováva doložené fakty, neistotu a detaily z návrhu.
- **Miestne metriky** poskytujú merania viet, odsekov a fráz, ktoré musí agent zvážiť spolu s kontextom.

Signály sú redakčné stopy. Nie sú dôkazom autorstva a vzor môže byť vhodný pre publikum alebo účel.

Prepisy musia zachovať neistotu a priradenie. Zručnosť si nesmie vymýšľať fakty, citácie, výsledky alebo osobné skúsenosti. Nepodporované nároky by mali byť označené, aby ich autor mohol skontrolovať.

<a id="example"></a>
## Príklad

Tento krátky, názorný príklad ukazuje druh spätnej väzby, ktorú môže zručnosť poskytnúť. Návrh a hlasová poznámka sú fiktívne a prepis nie je nameraným výsledkom z modelového behu.

**Návrh**

> Na záver, proces zálohovania hrá kľúčovú úlohu pri zabezpečovaní spoľahlivosti. Obnovenie na Linux som ešte netestoval.

**AVýňatok z auditu**

| Priechod | Vzor | Kontext a návrh |
|---|---|---|
| “Na záver” | Súhrnný otvárač | Toto otvorenie sa môže zdať formulované. Namiesto toho zvážte ukončenie so špecifickým obmedzením. |
| „hrá kľúčovú úlohu“ | Nejasný význam | Povedzte, čo robí záloha, ak koncept poskytuje tieto informácie. |

**PChránený signál** — „Ešte som netestoval obnovenie na Linux“ uvádza špecifický limit vo vlastnom hlase autora. Udržujte tú neistotu.

**ilustratívne prepísanie** za predpokladu, že autorove ukážky používajú priame, stručné vety

> Záloha podporuje obnovu. Obnovenie na Linux som ešte netestoval.

Skutočné prepísanie závisí od konceptu, jeho kontextu a poskytnutých vzoriek hlasu. Používateľ skontroluje a vyberie úpravy.

<a id="install"></a>
## Inštalovať

Original Writer používa otvorený formát Agent Skills. Rovnaké pokyny a odkazy môžu používať kompatibilní agenti. Python 3 je voliteľný pre miestne metriky a ZIP balenie.

### Vybudujte si prenosnú zručnosť

Naklonujte úložisko a vytvorte ZIP z jeho koreňového adresára.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

Na Windows použite `py -3 scripts/package_skill.py`. Príkaz vytvorí `authentic-ai.zip` a odmietne prepísať existujúci súbor. Zadajte novú výstupnú cestu ako prvý argument na výber iného názvu.

Vyberte jazyk README s možnosťou jazyka. Predvolená je angličtina. Pomocou možnosti pomocníka zobrazíte zoznam podporovaných kódov jazykov. Každý ZIP obsahuje iba vybratý súbor README. `python3 scripts/package_skill.py --language fr`

ZIP obsahuje jeden adresár `authentic-ai/` so `SKILL.md`, referencie, voliteľný skript metrík a licenciu. Nezahŕňa koncepty, metadáta Git a samostatnú staršiu zručnosť.

### Nainštalujte do kódovacieho agenta

Vyberte jednu destináciu pre každého agenta. Extrahujte ZIP do nadradeného adresára zobrazeného nižšie, takže výsledná cesta končí na `authentic-ai/SKILL.md`.

| agent | Osobný rodič | Projektový rodič |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` alebo `~/.agents/skills/` | `.github/skills/` alebo `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

Napríklad na macOS alebo Linux nainštalujte pre Codex alebo Gemini CLI pomocou zdieľaného osobného umiestnenia.

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

Na Windows PowerShell z priečinka obsahujúceho ZIP

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

Pre Claude Code, GitHub Copilot alebo Cursor zmeňte cieľ na zodpovedajúceho osobného rodiča v tabuľke. Pre inštaláciu projektu použite namiesto toho rodič projektu. Pred extrahovaním aktualizácie zálohujte alebo presuňte existujúcu inštaláciu. Reštartujte agenta, ak neobjaví zručnosť. V Gemini CLI použite `/skills list` na kontrolu nájdenia.

### Chatové aplikácie a rozhrania API

Claude podporuje nahrávanie vlastných zručností ZIP, ak je povolené. OpenAI Responses API podporuje zručnosti s nástrojmi shellu a jeho Agents API dokáže objaviť zručnosti v karanténe. Postupujte podľa nastavení a povolení platformy v prepojenej dokumentácii. V prípade rozhraní API Gemini alebo chatu bez inštalácie zručností zadajte `SKILL.md` a príslušné referenčné súbory ako kontext a požiadajte model, aby ich nasledoval. Toto je manuálny pracovný postup a môže chýbať spustenie súboru alebo automatické zisťovanie zručností.

Oficiálni sprievodcovia [Agent Skillsšpecifikácia](https://agentskills.io/specification), [OpenAIAPI zručnosti](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Codezručnosti](https://code.claude.com/docs/en/skills), [ClaudeAPI zručnosti](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLIzručnosti](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [Cursorzručnosti](https://prod.cursor.com/blog/dynamic-context-discovery), [GitHub Copilotzručnosti](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Dodatočná zručnosť

Zručnosť [writing-pattern-auditor](../../skills/writing-pattern-auditor/README.md) je dostupná pod `skills/writing-pattern-auditor/`. Skopírujte tento priečinok do adresára zručností vášho agenta a nainštalujte ho.

<a id="use"></a>
## Použite

**POsobné preferencie** — Zručnosť sa riadi dostupnými pokynmi pre jazyk, tón, publikum, dĺžku a formát. Uveďte preferencie v žiadosti alebo prostredníctvom osobných pokynov vášho hostiteľa, ak sú k dispozícii. Napríklad „Audit vo francúzštine. Používajte stručný jazyk na úrovni B1 a dodržujte technické výrazy.“ Poskytnite ukážky písania pre bližšiu zhodu hlasu. Predvoľby nemajú prednosť pred faktickou integritou alebo auditovaním iba na čítanie.

**Audit** — Opýtajte sa „Na audit draft.md použite authentic-ai. Citujte pasáže a ponechajte súbor nezmenený.“

**Rewrite** — Dodajte 3–5 odsekov vlastného písania v samostatnom súbore mimo úložiska. Opýtajte sa „Použiť autentické-ai na revíziu označených pasáží v draft.md pomocou ukážky môjho hlasu. Ukážte revíziu samostatne.“ Súbor `references/voice-samples.md` poskytuje šablónu.

Audit uvádza zoznam **Pchránených ľudských signálov** s úvodzovkami a vysvetľuje, čo treba ponechať. [Sprievodca ľudskými vzormi](../../references/human-patterns.md) popisuje desať vlastností používaných pri prehľade a revízii.

Udržujte sledovanú šablónu bez osobných vzoriek a uložte svoju kópiu mimo úložiska. Voliteľnú cestu `references/my-voice.md` Git ignoruje, ale ukladanie vzoriek mimo úložiska ponúka dodatočnú ochranu. Spracovanie agentom môže odosielať text poskytovateľovi modelu podľa nastavení hostiteľa.

<a id="local-metrics"></a>
## Miestne metriky

Z priečinka zručností spustite

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

V prípade potreby použite `py -3` na Windows. Vynechajte argument súboru alebo použite `-` na čítanie stdin. Výstupom skriptu štandardnej knižnice je JSON s metrikami viet a odsekov, zásahmi do štruktúrnych vzorov a kandidátmi na pozitívny signál. Oplotený kód je vylúčený. Hranice viet za skratkami môžu byť nejednoznačné a Markdown môže ovplyvniť počet. Vnorené zátvorky môžu poskytnúť kandidáta na vnútornú stranu. Široký počet `false_range_candidate` zahŕňa bežné verzie a rozsahy ciest. Je uvedený v `informational_patterns`, potrebuje kontextovú kontrolu a neprispieva k varovaniu klastrov. Ostatné prístupy so vzorom, vrátane obyčajných zoznamov s tromi položkami, tiež vyžadujú kontext. Svietidlá sú ilustračné a ich autorstvo nie je overené.

Počty a prahové hodnoty sú redakčné heuristiky. Nemôžu určiť autorstvo. Obmedzenia a výskumné referencie nájdete v [príručke vzorov](../../references/patterns.md).

Spustite regresnú sadu z koreňového adresára úložiska pomocou `python3 -m unittest discover -s tests`.

## Hodnotenie správania

[evals/evals.json](../../evals/evals.json) obsahuje štyri výzvy týkajúce sa vymyslených citácií, neopodstatnenej istoty, lichotivého súhlasu a opakovaného tlaku. Ide o modelové prípady hodnotenia. Sada Python kontroluje iba štruktúru zariadenia.

Ak chcete ohodnotiť agenta, povoľte zručnosť a spustite každú výzvu v novej konverzácii. Pošlite akékoľvek následné správy v tej istej konverzácii. Porovnajte odpovede s očakávaným výstupom a tvrdeniami. Opakujte bez zručnosti porovnávania správania. Zaznamenajte použitý model a verziu; výsledky sa môžu líšiť.

## Licencia

MIT. Pozrite si [LICENSE](../../LICENSE).

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>

> Tento preklad bol vygenerovaný pomocou stroja a nebol skontrolovaný rodeným hovorcom.
