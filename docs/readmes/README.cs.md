# Original Writer

<details>
  <summary>Přečíst v jiném jazyce</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

Dovednost agenta pro hledání vzorců psaní a ochranu hlasu za vašimi slovy.

[Jak to funguje](#how-it-works) · [Příklad](#example) · [Instalovat](#install) · [Použijte](#use) · [Místní metriky](#local-metrics)

Original Writer následuje otevřený formát Agent Skills pro kompatibilní agenty včetně Codex, Claude Code, Gemini CLI, GitHub Copilot a Cursor. Její název dovednosti je `authentic-ai`.

> Dovednost může recenzovat koncepty v požadovaném jazyce. Jeho přibalená pravidla frází a metriky jsou primárně orientované na angličtinu. U ostatních jazyků se spolehněte na kontextovou redakční recenzi a odhalte limity měření.

## Problém

Opakované přechody, vágní tvrzení a jednotné věty mohou způsobit, že koncept bude obecný. Automatizované detektory mohou také zaměnit formální nebo druhojazyčné psaní za generovaný text.

Original Writer cituje pasáže, které stojí za přezkoumání, a zdůrazňuje efektivní volby, které je třeba zachovat při přepisu. Vy rozhodnete, které úpravy použijete. Dovednost nemůže určit, kdo napsal pasáž.

<a id="how-it-works"></a>
## Jak to funguje

- **Audit** kontroluje koncept, aniž by jej měnil. Cituje možné vzory, vysvětluje jejich účinek a poukazuje na možnosti psaní, které stojí za to chránit.
- **Rewrite** používá vzorky, které poskytnete, jako vodítko pro revize. Zachovává podporovaná fakta, nejistotu a detaily z návrhu.
- **Místní metriky** poskytují měření vět, odstavců a frází, které může agent zvážit spolu s kontextem.

Signály jsou redakční vodítka. Nejsou důkazem autorství a vzor může být vhodný pro publikum nebo účel.

Přepisy musí zachovat nejistotu a přiřazení. Dovednost si nesmí vymýšlet fakta, citace, výsledky nebo osobní zkušenosti. Nepodporované nároky by měly být označeny, aby je autor mohl zkontrolovat.

<a id="example"></a>
## Příklad

Tento krátký, názorný příklad ukazuje, jaký druh zpětné vazby může dovednost poskytnout. Návrh a hlasová poznámka jsou fiktivní a přepis není naměřeným výsledkem běhu modelu.

**Návrh**

> Závěrem lze říci, že proces zálohování hraje klíčovou roli při zajišťování spolehlivosti. Obnovení na Linux jsem zatím netestoval.

**Audit úryvek**

| Průchod | Vzor | Kontext a návrh |
|---|---|---|
| “Na závěr” | Souhrnný otvírák | Toto otevření se může zdát vzorové. Zvažte místo toho ukončení s konkrétním omezením. |
| „hraje klíčovou roli“ | Nejasný význam | Řekněte, co záloha dělá, pokud koncept tyto informace poskytuje. |

**PChráněný signál** — „Ještě jsem netestoval obnovu na Linux“ uvádí konkrétní limit ve vlastním hlase autora. Udržujte tu nejistotu.

**Ilustrativní přepsání** za předpokladu, že autorovy ukázky používají přímé, výstižné věty

> Záloha podporuje obnovu. Obnovení na Linux jsem zatím netestoval.

Skutečný přepis závisí na konceptu, jeho kontextu a poskytnutých hlasových vzorcích. Uživatel zkontroluje a vybere úpravy.

<a id="install"></a>
## Instalovat

Original Writer používá otevřený formát Agent Skills. Stejné pokyny a odkazy mohou používat kompatibilní agenti. Python 3 je volitelný pro místní metriky a ZIP balení.

### Vybudujte si přenosnou dovednost

Naklonujte úložiště a vytvořte ZIP z jeho kořenového adresáře.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

Na Windows použijte `py -3 scripts/package_skill.py`. Příkaz vytvoří `authentic-ai.zip` a odmítne přepsat existující soubor. Předejte novou výstupní cestu jako první argument pro výběr jiného názvu.

Vyberte jazyk README pomocí volby jazyka. Výchozí nastavení je angličtina. Pomocí možnosti nápovědy zobrazíte seznam podporovaných kódů jazyků. Každý ZIP obsahuje pouze vybrané README. `python3 scripts/package_skill.py --language fr`

ZIP obsahuje jeden adresář `authentic-ai/` se `SKILL.md`, referencemi, volitelným skriptem metrik a licencí. Nezahrnuje koncepty, metadata Git a samostatnou starší dovednost.

### Nainstalujte do kódovacího agenta

Vyberte jednu destinaci pro každého agenta. Extrahujte ZIP do nadřazeného adresáře zobrazeného níže, takže výsledná cesta končí `authentic-ai/SKILL.md`.

| Agent | Osobní rodič | Rodič projektu |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` nebo `~/.agents/skills/` | `.github/skills/` nebo `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

Například na macOS nebo Linux nainstalujte Codex nebo Gemini CLI pomocí sdíleného osobního umístění.

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

Na Windows PowerShell ze složky obsahující ZIP

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

Pro Claude Code, GitHub Copilot nebo Cursor změňte cíl na odpovídající osobní rodič v tabulce. Pro instalaci projektu použijte místo toho nadřazený projekt. Před extrahováním aktualizace zálohujte nebo přesuňte existující instalaci. Restartujte agenta, pokud neobjeví dovednost. V Gemini CLI použijte `/skills list` ke kontrole zjišťování.

### Chatovací aplikace a rozhraní API

Claude podporuje nahrávání vlastních dovedností ZIP, pokud je povoleno. OpenAI Responses API podporuje dovednosti s nástroji shellu a jeho Agents API může objevovat dovednosti v karanténě. Postupujte podle nastavení a oprávnění platformy v propojené dokumentaci. Pro rozhraní API Gemini nebo chat bez instalace dovedností dodejte `SKILL.md` a příslušné referenční soubory jako kontext a požádejte model, aby se jimi řídil. Toto je ruční pracovní postup a může postrádat spuštění souboru nebo automatické zjišťování dovedností.

Oficiální průvodce [Agent Skillsspecifikace](https://agentskills.io/specification), [OpenAIAPI dovednosti](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Codedovednosti](https://code.claude.com/docs/en/skills), [ClaudeAPI dovednosti](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLIdovednosti](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [Cursordovednosti](https://prod.cursor.com/blog/dynamic-context-discovery), [GitHub Copilotdovednosti](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Další dovednost

Dovednost [writing-pattern-auditor](../../skills/writing-pattern-auditor/README.md) je dostupná pod `skills/writing-pattern-auditor/`. Zkopírujte tuto složku do adresáře dovedností vašeho agenta a nainstalujte ji.

<a id="use"></a>
## Použijte

**POsobní preference** — Dovednost se řídí dostupnými pokyny pro jazyk, tón, publikum, délku a formát. Uveďte preference v žádosti nebo prostřednictvím osobních pokynů hostitele, pokud jsou k dispozici. Například „Audit ve francouzštině. Používejte stručný jazyk na úrovni B1 a dodržujte technické termíny.“ Poskytněte vzorky psaní pro bližší shodu hlasu. Předvolby nepřepisují faktickou integritu nebo auditování pouze pro čtení.

**Audit** — Zeptejte se „Použijte authentic-ai k auditu draft.md. Citujte pasáže a ponechte soubor beze změny.“

**Rewrite** — Dodejte 3–5 odstavců vlastního psaní v samostatném souboru mimo úložiště. Zeptejte se „Use authentic-ai k revizi označených pasáží v draft.md pomocí mého hlasového vzorku. Ukažte revizi samostatně.“ Soubor `references/voice-samples.md` poskytuje šablonu.

Audit uvádí **Pchráněné lidské signály** s uvozovkami a vysvětluje, co je třeba zachovat. [Průvodce lidskými vzory](../../references/human-patterns.md) popisuje deset vlastností používaných při kontrole a revizi.

Udržujte sledovanou šablonu bez osobních vzorků a uložte svou kopii mimo úložiště. Volitelná cesta `references/my-voice.md` je Git ignorována, ale ukládání vzorků mimo úložiště nabízí další ochranu. Zpracování agentem může odeslat text poskytovateli modelu podle nastavení hostitele.

<a id="local-metrics"></a>
## Místní metriky

Ze složky dovedností spusťte

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

V případě potřeby použijte `py -3` na Windows. Vynechejte argument souboru nebo použijte `-` ke čtení stdin. Standardní knihovní skript vydává JSON s metrikami vět a odstavců, strukturovanými vzorci a kandidáty na pozitivní signál. Oplocený kód je vyloučen. Hranice vět za zkratkami mohou být nejednoznačné a Markdown může ovlivnit počty. Vnořené závorky mohou poskytnout kandidáta na vnitřní stranu. Široký počet `false_range_candidate` zahrnuje běžné verze a rozsahy cest. Je uveden v `informational_patterns`, vyžaduje kontextovou kontrolu a nepřispívá k varováním clusteru. Další shody se vzorem, včetně běžných seznamů tří položek, také vyžadují kontext. Svítidla jsou ilustrativní a jejich autorství není ověřeno.

Počty a prahové hodnoty jsou redakční heuristiky. Nemohou stanovit autorství. Omezení a odkazy na výzkum naleznete v [průvodci vzorem](../../references/patterns.md).

Spusťte regresní sadu z kořenového adresáře úložiště pomocí `python3 -m unittest discover -s tests`.

## Hodnocení chování

[evals/evals.json](../../evals/evals.json) obsahuje čtyři výzvy týkající se smyšlených citací, neodůvodněné jistoty, lichotivé dohody a opakovaného nátlaku. Jedná se o modelové případy hodnocení. Sada Python kontroluje pouze strukturu zařízení.

Chcete-li agenta vyhodnotit, povolte dovednost a spusťte každou výzvu v nové konverzaci. Odešlete jakékoli následné zprávy ve stejné konverzaci. Porovnejte odpovědi s očekávaným výstupem a tvrzeními. Opakujte bez dovednosti porovnávat chování. Zaznamenejte použitý model a verzi; výsledky se mohou lišit.

## Licence

MIT. Viz [LICENSE](../../LICENSE).

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>

> Tento překlad byl vytvořen se strojovou pomocí a nebyl zkontrolován rodilým mluvčím.
