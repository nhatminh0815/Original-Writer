# Original Writer

<details>
  <summary>Skaityti kita kalba</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

Agento įgūdis, leidžiantis rasti formulinius rašymo būdus ir apsaugoti balsą už jūsų žodžių.

[Kaip tai veikia](#how-it-works) · [Pavyzdys](#example) · [Įdiegti](#install) · [Naudokite](#use) · [Vietinė metrika](#local-metrics)

Original Writer atitinka atvirą Agent Skills formatą suderinamiems agentams, įskaitant Codex, Claude Code, Gemini CLI, GitHub Copilot ir Cursor. Jo įgūdžių pavadinimas yra `authentic-ai`.

> Įgūdžiai gali peržiūrėti juodraščius norima kalba. Jo susietos frazių taisyklės ir metrika pirmiausia yra orientuotos į anglų kalbą. Jei naudojate kitas kalbas, pasikliaukite kontekstine redakcine peržiūra ir atskleiskite matavimų ribas.

## Problema

Dėl pasikartojančių perėjimų, neaiškių teiginių ir vienodų sakinių juodraštis gali atrodyti bendras. Automatiniai detektoriai taip pat gali klaidingai supainioti formalų ar antrosios kalbos rašymą su generuotu tekstu.

Original Writer cituoja ištraukas, kurias verta peržiūrėti, ir pabrėžia veiksmingus pasirinkimus, kuriuos reikia išsaugoti perrašant. Jūs nuspręsite, kuriuos pakeitimus naudoti. Įgūdžiai negali nustatyti, kas parašė ištrauką.

<a id="how-it-works"></a>
## Kaip tai veikia

- **Audit** peržiūri juodraštį jo nekeisdamas. Jame cituojami galimi modeliai, paaiškinamas jų poveikis ir nurodomi rašymo pasirinkimai, kuriuos verta saugoti.
- **Rewrite** naudoja jūsų pateiktus pavyzdžius, kad vadovautųsi taisymais. Jame išsaugomi paremti faktai, netikrumas ir detalės iš juodraščio.
- **Vietinė metrika** pateikia sakinių, pastraipų ir frazių matavimus, kuriuos agentas gali apsvarstyti kartu su kontekstu.

Signalai yra redakciniai patarimai. Jie nėra autorystės įrodymas, o modelis gali būti tinkamas auditorijai ar tikslui.

Perrašant turi būti išsaugotas neapibrėžtumas ir priskyrimas. Įgūdis neturi sugalvoti faktų, citatų, rezultatų ar asmeninės patirties. Nepagrįsti teiginiai turėtų būti pažymėti, kad rašytojas galėtų juos patikrinti.

<a id="example"></a>
## Pavyzdys

Šis trumpas iliustruojantis pavyzdys parodo, kokį grįžtamąjį ryšį gali suteikti įgūdžiai. Juodraštis ir balso pastaba yra išgalvoti, o perrašymas nėra išmatuotas modelio rezultatas.

**Draft**

> Apibendrinant galima pasakyti, kad atsarginės kopijos kūrimo procesas atlieka pagrindinį vaidmenį užtikrinant patikimumą. Dar neišbandžiau Linux atkūrimo.

**Aaudito ištrauka**

| Praėjimas | Šablonas | Kontekstas ir pasiūlymas |
|---|---|---|
| „Pabaigoje“ | Santraukos atidarytojas | Šis atidarymas gali atrodyti formalus. Apsvarstykite galimybę baigti konkrečiu apribojimu. |
| „atlieka pagrindinį vaidmenį“ | Neaiški reikšmė | Pasakykite, ką daro atsarginė kopija, jei juodraštyje pateikiama tokia informacija. |

**Apsaugotas signalas** — „Dar neišbandžiau Linux atkūrimo“ nurodo konkrečią paties rašytojo balso ribą. Išsaugokite tą neapibrėžtumą.

**Iliustratyvus perrašymas**, darant prielaidą, kad rašytojo pavyzdžiuose naudojami tiesioginiai, glausti sakiniai

> Atsarginė kopija palaiko atkūrimą. Dar neišbandžiau Linux atkūrimo.

Tikrasis perrašymas priklauso nuo juodraščio, jo konteksto ir pateiktų balso pavyzdžių. Vartotojas peržiūri ir pasirenka pakeitimus.

<a id="install"></a>
## Įdiegti

Original Writer naudoja atvirą Agent Skills formatą. Tas pačias instrukcijas ir nuorodas gali naudoti suderinami agentai. Python 3 yra neprivalomas vietinei metrikai ir ZIP pakavimui.

### Sukurkite nešiojamus įgūdžius

Klonuokite saugyklą ir sukurkite ZIP iš jos šaknies.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

Windows naudokite `py -3 scripts/package_skill.py`. Komanda sukuria `authentic-ai.zip` ir atsisako perrašyti esamą failą. Perduokite naują išvesties kelią kaip pirmąjį argumentą, kad pasirinktumėte kitą pavadinimą.

Pasirinkite README kalbą su kalbos parinktimi. Numatytoji reikšmė yra anglų kalba. Norėdami išvardyti palaikomus kalbos kodus, naudokite pagalbos parinktį. Kiekviename ZIP yra tik pasirinktas README. `python3 scripts/package_skill.py --language fr`

ZIP yra vienas `authentic-ai/` katalogas su `SKILL.md`, nuorodomis, pasirenkamu metrikos scenarijumi ir licencija. Tai neapima juodraščių, „Git“ metaduomenų ir atskirų pasenusių įgūdžių.

### Įdiekite į kodavimo agentą

Kiekvienam agentui pasirinkite vieną paskirties vietą. Ištraukite ZIP į pirminį katalogą, parodytą žemiau, kad gautas kelias baigtųsi `authentic-ai/SKILL.md`.

| Agentas | Asmeninis tėvas | Projekto tėvas |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` arba `~/.agents/skills/` | `.github/skills/` arba `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

Pavyzdžiui, macOS arba Linux įdiekite Codex arba Gemini CLI naudodami bendrinamą asmeninę vietą.

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

Windows PowerShell iš aplanko, kuriame yra ZIP

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

Jei naudojate Claude Code, GitHub Copilot arba Cursor, pakeiskite paskirties vietą į atitinkamą asmeninį pirminį lentelėje. Įdiegę projektą naudokite pirminį projekto elementą. Prieš ištraukdami naujinimą, sukurkite atsarginę esamo įrenginio atsarginę kopiją arba perkelkite ją. Iš naujo paleiskite agentą, jei jis neatranda įgūdžių. Gemini CLI aptikimui patikrinti naudokite `/skills list`.

### Pokalbių programos ir API

Claude palaiko pasirinktinių įgūdžių ZIP įkėlimus, kai jie įgalinti. OpenAI Responses API palaiko įgūdžius su apvalkalo įrankiais, o jo Agents API gali atrasti įgūdžius smėlio dėžėje. Vadovaukitės platformos sąranka ir leidimais susietoje dokumentacijoje. Jei naudojate Gemini API arba pokalbių sąsajas be įgūdžių įdiegimo, pateikite `SKILL.md` ir atitinkamus nuorodos failus kaip kontekstą ir paprašykite modelio jų laikytis. Tai yra rankinė darbo eiga ir gali trūkti failų vykdymo arba automatinio įgūdžių aptikimo.

Oficialūs vadovai [Agent Skillsspecifikacija](https://agentskills.io/specification), [OpenAIAPI įgūdžiai](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Codeįgūdžių](https://code.claude.com/docs/en/skills), [ClaudeAPI įgūdžiai](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLIįgūdžių](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [Cursorįgūdžių](https://prod.cursor.com/blog/dynamic-context-discovery), [GitHub Copilotįgūdžių](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Papildomas įgūdis

[Writing-pattern-auditor](../../skills/writing-pattern-auditor/README.md) įgūdis pasiekiamas `skills/writing-pattern-auditor/`. Nukopijuokite tą aplanką į agento įgūdžių katalogą, kad jį įdiegtumėte.

<a id="use"></a>
## Naudokite

**Asmeninės nuostatos** — Įgūdžiai atitinka turimas kalbos, tono, auditorijos, ilgio ir formato instrukcijas. Nurodykite pageidavimus užklausoje arba per asmenines šeimininko instrukcijas, kai tokios yra. Pavyzdžiui, „Auditas prancūzų kalba. Naudokite glaustą B1 lygio kalbą ir laikykitės techninių terminų“. Pateikite rašymo pavyzdžius, kad būtų galima tiksliau suderinti balsą. Nuostatos nepaiso faktinio vientisumo arba tik skaitymo audito.

**Audit** — Paklauskite „Naudokite autentiką, kad patikrintumėte draft.md. Cituokite ištraukas ir palikite failą nepakeistą“.

**Rewrite** – pateikite 3–5 savo rašto pastraipas atskirame faile už saugyklos ribų. Paklauskite „Naudoti autentišką-ai peržiūrėti pažymėtas ištraukas draft.md naudojant mano balso pavyzdį. Rodyti peržiūrą atskirai“. `references/voice-samples.md` faile pateikiamas šablonas.

Audito sąraše pateikiami **apsaugoti žmogaus signalai** su kabutėmis ir paaiškinama, ką saugoti. [Žmogaus modelių vadovas](../../references/human-patterns.md) aprašo dešimt bruožų, naudojamų peržiūrai ir peržiūrai.

Laikykite stebimą šabloną be asmeninių pavyzdžių ir laikykite savo kopiją už saugyklos ribų. Git ignoruoja pasirenkamą `references/my-voice.md` kelią, tačiau mėginių saugojimas už saugyklos ribų suteikia papildomą apsaugą. Agento apdorojimas gali siųsti tekstą modelio teikėjui pagal pagrindinio kompiuterio nustatymus.

<a id="local-metrics"></a>
## Vietinė metrika

Iš įgūdžių aplanko paleiskite

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

Jei reikia, naudokite `py -3` ant Windows. Praleiskite failo argumentą arba naudokite `-`, kad skaitytumėte stdin. Standartinis bibliotekos scenarijus išveda JSON su sakinių ir pastraipų metrika, struktūrinių šablonų smūgiais ir teigiamo signalo kandidatais. Aptvertas kodas neįtraukiamas. Sakinio ribos po sutrumpinimų gali būti dviprasmiškos, o žymėjimas gali turėti įtakos skaičiui. Įterpti skliaustai gali pateikti vidinį nuošalį kandidatą. Platus `false_range_candidate` skaičius apima įprastas versijas ir kelių diapazonus. Jis įtrauktas į `informational_patterns`, jį reikia peržiūrėti pagal kontekstą ir jis neprisideda prie grupių įspėjimų. Kiti šablono atitikimai, įskaitant įprastus trijų elementų sąrašus, taip pat reikalauja konteksto. Šviestuvai yra iliustratyvūs, o jų autorystė nepatikrinta.

Skaičiai ir slenksčiai yra redakcinė euristika. Jie negali nustatyti autorystės. Apribojimų ir tyrimų nuorodų rasite [pavyzdžio vadove](../../references/patterns.md).

Paleiskite regresijos rinkinį iš saugyklos šaknies naudodami `python3 -m unittest discover -s tests`.

## Elgesio vertinimai

[evals/evals.json](../../evals/evals.json) yra keturi raginimai, apimantys išgalvotas citatas, nepagrįstą tikrumą, glostantį susitarimą ir pakartotinį spaudimą. Tai modelio vertinimo atvejai. Python komplektas tikrina tik armatūros struktūrą.

Norėdami įvertinti agentą, įgalinkite įgūdžius ir paleiskite kiekvieną raginimą naujame pokalbyje. Siųskite visus tolesnius pranešimus tame pačiame pokalbyje. Palyginkite atsakymus su laukiama produkcija ir tvirtinimais. Pakartokite be įgūdžių lyginti elgesį. Užrašykite naudojamą modelį ir versiją; rezultatai gali skirtis.

## Licencija

MIT. Žr. [LICENSE](../../LICENSE).

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>

> Šis vertimas buvo sukurtas naudojant mašinos pagalbą ir jo neperžiūrėjo gimtoji kalba.
