# Original Writer

<details>
  <summary>Preberi v drugem jeziku</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

Agentska spretnost za iskanje standardnih pisnih vzorcev in zaščito glasu za vašimi besedami.

[Kako deluje](#how-it-works) · [Primer](#example) · [Namesti](#install) · [Uporabi](#use) · [Lokalne metrike](#local-metrics)

Original Writer sledi odprtemu formatu Agent Skills za združljive posrednike, vključno z Codex, Claude Code, Gemini CLI, GitHub Copilot in Cursor. Njegovo ime veščine je `authentic-ai`.

> Spretnost lahko pregleda osnutke v zahtevanem jeziku. Njegova združena pravila in metrike besednih zvez so usmerjene predvsem v angleščino. Za druge jezike se zanesite na kontekstualni uredniški pregled in razkrijte meje meritev.

## Težava

Ponavljajoči se prehodi, nejasne trditve in enotni stavki lahko naredijo osnutek splošen. Avtomatizirani detektorji lahko tudi zamenjajo formalno pisavo ali pisanje v drugem jeziku za ustvarjeno besedilo.

Original Writer citira odlomke, ki jih je vredno pregledati, in poudarja učinkovite odločitve, ki jih je treba ohraniti pri prepisu. Vi se odločite, katere popravke boste uporabili. Spretnost ne more določiti, kdo je napisal odlomek.

<a id="how-it-works"></a>
## Kako deluje

- **Audit** pregleda osnutek, ne da bi ga spremenil. Navaja možne vzorce, razlaga njihov učinek in opozarja na pisne izbire, ki jih je vredno zaščititi.
- **Rewrite** uporablja vzorce, ki jih posredujete, za vodenje popravkov. Ohranja podprta dejstva, negotovosti in podrobnosti iz osnutka.
- **Lokalne metrike** zagotavljajo meritve stavkov, odstavkov in fraz, ki jih posrednik upošteva poleg konteksta.

Signali so uredniški namigi. Niso dokaz avtorstva in vzorec je lahko primeren za občinstvo ali namen.

Prepisovanje mora ohraniti negotovost in pripisovanje. Veščina ne sme izmišljati dejstev, citatov, rezultatov ali osebnih izkušenj. Nepodprte trditve je treba označiti, da jih pisec preveri.

<a id="example"></a>
## Primer

Ta kratek, ilustrativen primer prikazuje, kakšno povratno informacijo lahko zagotovi veščina. Osnutek in glasovni zapis sta izmišljena, prepis pa ni izmerjen rezultat iz izvedbe modela.

**Osnutek**

> Skratka, postopek varnostnega kopiranja igra ključno vlogo pri zagotavljanju zanesljivosti. Nisem še preizkusil obnovitve na Linux.

**Arevizijski izvleček**

| Prehod | Vzorec | Kontekst in predlog |
|---|---|---|
| “Za zaključek” | Odpirač povzetka | Ta odprtina se lahko zdi šablonska. Namesto tega razmislite o tem, da bi končali s posebno omejitvijo. |
| "ima ključno vlogo" | Nejasen pomen | Povejte, kaj naredi varnostna kopija, če osnutek vsebuje te informacije. |

**Zaščiten signal** — »Nisem še preizkusil obnovitve na Linux« navaja določeno omejitev v glasu pisca. Ohranite to negotovost.

**Ilustrativno prepis**, ob predpostavki, da pisateljevi vzorci uporabljajo neposredne, jedrnate stavke

> Varnostna kopija podpira obnovitev. Nisem še preizkusil obnovitve na Linux.

Dejansko preoblikovanje je odvisno od osnutka, njegovega konteksta in ponujenih glasovnih vzorcev. Uporabnik pregleda in izbere popravke.

<a id="install"></a>
## Namestite

Original Writer uporablja odprt format Agent Skills. Ista navodila in reference lahko uporabljajo združljivi agenti. Python 3 je neobvezen za lokalne metrike in embalažo ZIP.

### Izgradite prenosno spretnost

Klonirajte repozitorij in zgradite ZIP iz njegovega korena.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

Na Windows uporabite `py -3 scripts/package_skill.py`. Ukaz ustvari `authentic-ai.zip` in zavrne prepis obstoječe datoteke. Podajte novo izhodno pot kot prvi argument za izbiro drugega imena.

Z možnostjo jezika izberite jezik README. Privzeto je angleščina. Uporabite možnost pomoči za seznam podprtih jezikovnih kod. Vsak ZIP vsebuje samo izbrani README. `python3 scripts/package_skill.py --language fr`

ZIP vsebuje en imenik `authentic-ai/` z `SKILL.md`, referencami, neobveznim skriptom meritev in licenco. Izključuje osnutke, metapodatke Git in ločeno podedovano veščino.

### Namestitev v kodirnem agentu

Za vsakega agenta izberite eno destinacijo. Ekstrahirajte ZIP v nadrejeni imenik, prikazan spodaj, tako da se nastala pot konča z `authentic-ai/SKILL.md`.

| Agent | Osebni starš | Nadrejeni projekt |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` ali `~/.agents/skills/` | `.github/skills/` ali `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

Na macOS ali Linux na primer namestite za Codex ali Gemini CLI z uporabo osebne lokacije v skupni rabi.

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

Na Windows PowerShell, iz mape z ZIP

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

Za Claude Code, GitHub Copilot ali Cursor spremenite cilj v ustreznega osebnega nadrejenega v tabeli. Za namestitev projekta namesto tega uporabite nadrejenega projekta. Varnostno kopirajte ali premaknite obstoječo namestitev, preden ekstrahirate posodobitev. Znova zaženite agenta, če ne odkrije veščine. V Gemini CLI uporabite `/skills list` za preverjanje odkritja.

### Aplikacije in API-ji za klepet

Claude podpira nalaganje ZIP spretnosti po meri, kjer je omogočeno. Responses API OpenAI podpira spretnosti z orodji lupine, Agents API pa lahko odkrije veščine v peskovniku. Sledite nastavitvam in dovoljenjem platforme v povezani dokumentaciji. Za Gemini API ali vmesnike za klepet brez namestitve spretnosti navedite `SKILL.md` in ustrezne referenčne datoteke kot kontekst ter prosite modela, naj jim sledi. To je ročni potek dela in morda manjka izvajanje datoteke ali samodejno odkrivanje spretnosti.

Uradni vodniki [Agent Skills specifikacija](https://agentskills.io/specification), [OpenAI API spretnosti](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Code spretnosti](https://code.claude.com/docs/en/skills), [Claude API spretnosti](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLI spretnosti](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [Cursor spretnosti](https://prod.cursor.com/blog/dynamic-context-discovery), [GitHub Copilot spretnosti](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Dodatna spretnost

Spretnost [writing-pattern-auditor](../../skills/writing-pattern-auditor/README.md) je na voljo pod `skills/writing-pattern-auditor/`. Kopirajte to mapo v imenik veščin svojega agenta, da jo namestite.

<a id="use"></a>
## Uporaba

**Osebne nastavitve** — Veščina sledi razpoložljivim navodilom za jezik, ton, občinstvo, dolžino in obliko. Podajte prednost v zahtevi ali prek osebnih navodil svojega gostitelja, ko so na voljo. Na primer, "Revizija v francoščini. Uporabite jedrnat jezik na ravni B1 in ohranite tehnične izraze." Navedite vzorce pisanja za natančnejše glasovno ujemanje. Nastavitve ne preglasijo dejanske celovitosti ali revizije samo za branje.

**Audit** — Vprašajte "Uporabi authentic-ai za revidiranje draft.md. Citiraj odlomke in pusti datoteko nespremenjeno."

**Rewrite** — Vnesite 3–5 odstavkov lastnega pisanja v ločeni datoteki zunaj skladišča. Vprašajte "Uporabi authentic-ai za revizijo označenih odlomkov v draft.md z uporabo mojega glasovnega vzorca. Revizijo pokaži ločeno." Datoteka `references/voice-samples.md` ponuja predlogo.

Revizija navaja **zaščitene človeške signale** z narekovaji in pojasnjuje, kaj obdržati. [Vodnik po človeških vzorcih](../../references/human-patterns.md) opisuje deset lastnosti, uporabljenih pri pregledu in reviziji.

Sledena predloga naj bo brez osebnih vzorcev in shranite svojo kopijo zunaj skladišča. Git prezre izbirno pot `references/my-voice.md`, vendar shranjevanje vzorcev zunaj repozitorija nudi dodatno zaščito. Agentska obdelava lahko pošlje besedilo ponudniku modela v skladu z nastavitvami gostitelja.

<a id="local-metrics"></a>
## Lokalne metrike

Iz mape spretnosti zaženite

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

Po potrebi uporabite `py -3` na Windows. Izpustite argument datoteke ali uporabite `-` za branje stdin. Skript standardne knjižnice izpiše JSON z meritvami stavkov in odstavkov, zadetki strukturnih vzorcev in kandidati za pozitivne signale. Ograjena koda je izključena. Meje stavkov za okrajšavami so lahko dvoumne in Markdown lahko vpliva na štetje. Vgnezdeni oklepaji lahko prinesejo notranjega stranskega kandidata. Široko število `false_range_candidate` vključuje običajne različice in obsege poti. Naveden je v `informational_patterns`, potrebuje kontekstualni pregled in ne prispeva k opozorilom gruče. Tudi drugi zadetki vzorcev, vključno z običajnimi seznami treh elementov, zahtevajo kontekst. Napeljave so ilustrativne narave in njihovo avtorstvo ni preverjeno.

Štetje in pragovi so uredniška hevristika. Ne morejo ugotoviti avtorstva. Oglejte si [vodnik po vzorcih](../../references/patterns.md) za omejitve in reference raziskav.

Zaženite regresijsko zbirko iz korena repozitorija z `python3 -m unittest discover -s tests`.

## Vedenjske ocene

[evals/evals.json](../../evals/evals.json) vsebuje štiri pozive, ki zajemajo izmišljene citate, neupravičeno gotovost, laskavo soglasje in ponavljajoče se pritiske. To so vzorčni primeri vrednotenja. Zbirka Python preverja samo strukturo napeljav.

Če želite oceniti agenta, omogočite veščino in zaženite vsak poziv v novem pogovoru. Pošljite morebitna nadaljnja sporočila v istem pogovoru. Primerjajte odgovore s pričakovanimi rezultati in trditvami. Ponovite brez veščine primerjanja vedenja. Zapišite uporabljeni model in različico; rezultati se lahko razlikujejo.

## Licenca

MIT. Glejte [LICENSE](../../LICENSE).

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>

> Ta prevod je bil ustvarjen s strojno pomočjo in ga ni pregledal domači govorec.
