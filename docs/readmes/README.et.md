# Original Writer

<details>
  <summary>Loe teises keeles</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

Agendioskus valemite kirjutamismustrite leidmiseks ja sõnade taga oleva hääle kaitsmiseks.

[Kuidas see töötab](#how-it-works) · [Näide](#example) · [Installi](#install) · [Kasuta](#use) · [Kohalikud mõõdikud](#local-metrics)

Original Writer järgib avatud vormingut Agent Skills ühilduvate agentide jaoks, sealhulgas Codex, Claude Code, Gemini CLI, GitHub Copilot ja Cursor. Selle oskuse nimi on `authentic-ai`.

> Oskus saab vaadata mustandeid soovitud keeles. Selle komplekteeritud fraasireeglid ja mõõdikud on peamiselt inglise keelele orienteeritud. Teiste keelte puhul tuginege kontekstipõhisele toimetuse ülevaatele ja avaldage mõõtmiste piirid.

## Probleem

Korduvad üleminekud, ebamäärased väited ja ühtsed laused võivad muuta mustandi üldiseks. Automaatdetektorid võivad formaalset või teises keeles kirjutamist ka loodud tekstiga ekslikult pidada.

Original Writer tsiteerib läbivaatamist väärt lõike ja toob esile tõhusad valikud, mida ümberkirjutamisel säilitada. Teie otsustate, milliseid muudatusi kasutada. Oskus ei suuda kindlaks teha, kes lõigu kirjutas.

<a id="how-it-works"></a>
## Kuidas see toimib

- **Audit** vaatab mustandi üle seda muutmata. See tsiteerib võimalikke mustreid, selgitab nende mõju ja juhib tähelepanu kaitsmist väärivatele kirjutamisvalikutele.
- **Rewrite** kasutab muudatuste tegemiseks teie esitatud näidiseid. See säilitab mustandi toetatud faktid, ebakindluse ja üksikasjad.
- **Kohalikud mõõdikud** pakuvad lausete, lõikude ja fraaside mõõtmisi, mida agent saab konteksti kõrval arvestada.

Signaalid on toimetuslikud vihjed. Need ei ole autorsuse tõendid ja muster võib olla sihtrühma või eesmärgi jaoks sobiv.

Ümberkirjutamine peab säilitama ebakindluse ja omistamise. Oskus ei tohi välja mõelda fakte, tsitaate, tulemusi ega isiklikke kogemusi. Toetuseta väited tuleks märgistada, et kirjutaja saaks neid kontrollida.

<a id="example"></a>
## Näide

See lühike illustreeriv näide näitab, millist tagasisidet oskus võib pakkuda. Must ja häälmärkus on väljamõeldud ning ümberkirjutamine ei ole mudeli käivitamise mõõdetud tulemus.

**Draft**

> Kokkuvõtteks võib öelda, et varundusprotsess mängib usaldusväärsuse tagamisel keskset rolli. Ma pole Linux taastamist veel testinud.

**Aauditi väljavõte**

| Läbipääs | Muster | Kontekst ja soovitus |
|---|---|---|
| "Kokkuvõtteks" | Kokkuvõtte avaja | See avamine võib tunduda vormiline. Kaaluge selle asemel konkreetse piiranguga lõpetamist. |
| "mängib keskset rolli" | Ebamäärane tähendus | Öelge, mida varukoopia teeb, kui mustand sisaldab seda teavet. |

**Kaitstud signaal** — "Ma pole veel Linux taastamist testinud" määrab konkreetse piirangu kirjutaja enda hääles. Hoidke seda ebakindlust.

**Illustratiivne ümberkirjutamine**, eeldades, et kirjutaja näidised kasutavad otseseid, kokkuvõtlikke lauseid

> Varukoopia toetab taastamist. Ma pole Linux taastamist veel testinud.

Tegelik ümberkirjutamine sõltub mustandist, selle kontekstist ja pakutavatest häälenäidistest. Kasutaja vaatab üle ja valib muudatused.

<a id="install"></a>
## Installige

Original Writer kasutab avatud vormingut Agent Skills. Ühilduvad agendid võivad kasutada samu juhiseid ja viiteid. Python 3 on kohalike mõõdikute ja ZIP-pakendi jaoks valikuline.

### Ehitage kaasaskantav oskus

Kloonige hoidla ja looge selle juurtest ZIP.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

Seadmel Windows kasutage `py -3 scripts/package_skill.py`. Käsk loob `authentic-ai.zip` ja keeldub olemasolevat faili üle kirjutamast. Esitage uue nime valimiseks esimese argumendina uus väljundtee.

Valige keelevalikuga REAADME keel. Vaikimisi on inglise keel. Kasutage toetatud keelekoodide loetlemiseks spikri valikut. Iga ZIP sisaldab ainult valitud README. `python3 scripts/package_skill.py --language fr`

ZIP sisaldab ühte `authentic-ai/` kataloogi koos `SKILL.md`, viidete, valikulise mõõdikute skripti ja litsentsiga. See välistab mustandid, Giti metaandmed ja eraldi pärandoskused.

### Paigaldage kodeerimisagendisse

Valige iga agendi jaoks üks sihtkoht. Ekstraheerige ZIP allpool näidatud emakataloogi, nii et tulemuseks olev tee lõpeb numbriga `authentic-ai/SKILL.md`.

| Agent | Isiklik vanem | Projekti vanem |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` või `~/.agents/skills/` | `.github/skills/` või `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

Näiteks seadmetele macOS või Linux installige jaoks Codex või Gemini CLI, kasutades jagatud isiklikku asukohta.

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

Windows PowerShell ZIP-faili sisaldavast kaustast

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

Claude Code, GitHub Copilot või Cursor puhul muutke sihtkoht tabelis vastavaks isiklikuks vanemaks. Projekti installimiseks kasutage selle asemel projekti vanemat. Enne värskenduse ekstraktimist varundage või teisaldage olemasolev install. Taaskäivitage agent, kui see oskust ei avasta. Funktsioonis Gemini CLI kasutage avastamise kontrollimiseks `/skills list`.

### Vestlusrakendused ja API-d

Claude toetab kohandatud oskuste ZIP-üleslaadimist, kui see on lubatud. OpenAI Responses API toetab kestatööriistade oskusi ja selle Agents API saab oskusi liivakastis avastada. Järgige lingitud dokumentatsioonis platvormi seadistust ja õigusi. Gemini API või vestlusliideste jaoks ilma oskuste installimiseta esitage kontekstina `SKILL.md` ja asjakohased viitefailid ning paluge mudelil neid järgida. See on käsitsi töövoog ja võib puududa faili täitmine või automaatne oskuste leidmine.

Ametlikud juhendid [Agent Skillsspetsifikatsioon](https://agentskills.io/specification), [OpenAIAPI oskused](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Codeoskusi](https://code.claude.com/docs/en/skills), [ClaudeAPI oskused](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLIoskusi](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [Cursoroskusi](https://prod.cursor.com/blog/dynamic-context-discovery), [GitHub Copilotoskusi](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Lisaoskus

Oskus [kirjutusmuster-audiitor](../../skills/writing-pattern-auditor/README.md) on saadaval jaotises `skills/writing-pattern-auditor/`. Installimiseks kopeerige see kaust oma agendi oskuste kataloogi.

<a id="use"></a>
## Kasuta

**Isiklikud eelistused** — oskus järgib saadaolevaid juhiseid keele, tooni, vaatajaskonna, pikkuse ja vormingu kohta. Esitage eelistused taotluses või hosti isiklike juhiste kaudu, kui need on saadaval. Näiteks "Audit prantsuse keeles. Kasutage kokkuvõtlikku B1-taseme keelt ja hoidke tehnilisi termineid." Esitage kirjutamisnäidised täpsemaks häälesobitamiseks. Eelistused ei alista faktilist terviklikkust ega kirjutuskaitstud auditeerimist.

**Audit** — küsige "Kasuta draft.md auditeerimiseks autenti-ai-d. Tsiteeri lõigud ja jätke fail muutmata."

**Rewrite** — sisestage 3–5 lõiku enda kirjutatud tekstist eraldi failis väljaspool hoidlat. Küsige "Kasutage autentimist-ai-d faili draft.md märgistatud lõikude muutmiseks minu häälenäidise abil. Kuvage redaktsioon eraldi." Fail `references/voice-samples.md` pakub malli.

Auditi loendis on **Kaitstud inimsignaalid** koos jutumärkidega ja selgitatakse, mida säilitada. [Inimeste mustrite juhend](../../references/human-patterns.md) kirjeldab kümmet läbivaatamisel ja läbivaatamisel kasutatud tunnust.

Hoidke jälgitav mall isiklikest näidistest vaba ja säilitage oma koopia väljaspool hoidlast. Git ignoreerib valikulist `references/my-voice.md` teed, kuid proovide hoidmine väljaspool hoidlat pakub täiendavat kaitset. Agendi töötlemine võib vastavalt hosti seadetele saata teksti mudelipakkujale.

<a id="local-metrics"></a>
## Kohalikud mõõdikud

Käivitage oskuste kaustast

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

Vajadusel kasutage mudelil Windows `py -3`. Jätke faili argument välja või kasutage stdin lugemiseks `-`. Standardne teegi skript väljastab JSON-i koos lausete ja lõikude mõõdikute, struktuurmustri tabamuste ja positiivse signaali kandidaatidega. Tarastatud kood on välistatud. Lausepiirid pärast lühendeid võivad olla mitmetähenduslikud ja Markdown võib loendeid mõjutada. Pesastatud sulud võivad anda sisemise kõrvalkandidaadi. Lai `false_range_candidate` arv sisaldab tavalisi versioone ja teevahemikke. See on loetletud jaotises `informational_patterns`, vajab kontekstipõhist ülevaatamist ega aita kaasa klastri hoiatustele. Konteksti nõuavad ka muud mustrilöögid, sealhulgas tavalised kolmeelemendilised loendid. Armatuurid on illustratiivsed ja nende autorsus on kontrollimata.

Loendused ja läved on toimetuse heuristika. Nad ei saa luua autorsust. Piirangute ja uurimistöö viiteid leiate [mustrijuhendist](../../references/patterns.md).

Käivitage regressioonikomplekt hoidla juurest koos `python3 -m unittest discover -s tests`-ga.

## Käitumishinnangud

[evals/evals.json](../../evals/evals.json) sisaldab nelja viipa, mis hõlmavad väljamõeldud tsitaate, põhjendamatut kindlust, meelitavat kokkulepet ja korduvat survet. Need on mudeli hindamise juhtumid. Python komplekt kontrollib ainult kinnitusdetailide struktuuri.

Agendi hindamiseks lubage oskus ja käivitage iga viip uues vestluses. Saatke kõik sama vestluse järelteated. Võrrelge vastuseid eeldatava väljundi ja väidetega. Korrake ilma käitumise võrdlemise oskuseta. Salvestage kasutatud mudel ja versioon; tulemused võivad erineda.

## Litsents

MIT. Vt [LICENSE](../../LICENSE).

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>

> See tõlge loodi masinabiga ja emakeelena kõneleja pole seda üle vaadanud.
