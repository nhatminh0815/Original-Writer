# Original Writer

<details>
  <summary>Pročitajte na drugom jeziku</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

Vještina agenta za pronalaženje uobičajenih obrazaca pisanja i zaštitu glasa iza vaših riječi.

[Kako radi](#how-it-works) · [Primjer](#example) · [Instaliraj](#install) · [Koristite](#use) · [Lokalna metrika](#local-metrics)

Original Writer slijedi otvoreni format Agent Skills za kompatibilne agente uključujući Codex, Claude Code, Gemini CLI, GitHub Copilot i Cursor. Naziv njegove vještine je `authentic-ai`.

> Vještina može pregledavati nacrte na traženom jeziku. Njegova skupna pravila i metrika izraza prvenstveno su orijentirani na engleski. Za druge jezike oslonite se na kontekstualni urednički pregled i otkrijte ograničenja mjerenja.

## Problem

Ponovljeni prijelazi, nejasne tvrdnje i ujednačene rečenice mogu učiniti da nacrt izgleda općenito. Automatizirani detektori također mogu zamijeniti formalni ili drugi jezik za generirani tekst.

Original Writer citira odlomke vrijedne pregleda i ističe učinkovite izbore koje treba sačuvati pri ponovnom pisanju. Vi odlučujete koje ćete izmjene koristiti. Vještina ne može odrediti tko je napisao odlomak.

<a id="how-it-works"></a>
## Kako radi

- **Audit** pregledava nacrt bez mijenjanja. Citira moguće uzorke, objašnjava njihov učinak i ukazuje na odabire pisanja koje vrijedi zaštititi.
- **Rewrite** koristi uzorke koje dajete za usmjeravanje revizija. Čuva potkrijepljene činjenice, nesigurnosti i detalje iz nacrta.
- **Lokalna metrika** pruža mjerenje rečenica, odlomaka i fraza koje agent može uzeti u obzir uz kontekst.

Signali su urednički tragovi. Oni nisu dokaz autorstva, a uzorak može biti prikladan za publiku ili svrhu.

Prepisivanja moraju sačuvati nesigurnost i atribuciju. Vještina ne smije izmišljati činjenice, citate, rezultate ili osobna iskustva. Nepodržane tvrdnje treba označiti da ih pisac provjeri.

<a id="example"></a>
## Primjer

Ovaj kratki, ilustrativni primjer pokazuje kakvu povratnu informaciju vještina može pružiti. Nacrt i glasovna bilješka su izmišljeni, a prepisivanje nije rezultat mjerenja modela.

**Nacrt**

> Zaključno, proces izrade sigurnosne kopije igra ključnu ulogu u osiguravanju pouzdanosti. Još nisam testirao vraćanje na Linux.

**Arevizijski izvadak**

| Prolaz | Uzorak | Kontekst i prijedlog |
|---|---|---|
| “Zaključno” | Otvaranje sažetka | Ovo otvaranje može se činiti formularnim. Umjesto toga razmislite o tome da završite određenim ograničenjem. |
| "igra ključnu ulogu" | Nejasan značaj | Recite što sigurnosna kopija radi ako nacrt pruža tu informaciju. |

**Zaštićeni signal** — "Još nisam testirao vraćanje na Linux" navodi određeno ograničenje u vlastitom glasu pisca. Zadrži tu neizvjesnost.

**Ilustrativno prepisivanje**, pod pretpostavkom da pisčevi uzorci koriste izravne, sažete rečenice

> Sigurnosna kopija podržava oporavak. Još nisam testirao vraćanje na Linux.

Stvarno prepisivanje ovisi o nacrtu, njegovom kontekstu i ponuđenim glasovnim uzorcima. Korisnik pregledava i odabire izmjene.

<a id="install"></a>
## Instaliraj

Original Writer koristi otvoreni format Agent Skills. Iste upute i reference mogu koristiti kompatibilni agenti. Python 3 nije obavezan za lokalne metrike i ZIP pakiranje.

### Izgradite prijenosnu vještinu

Klonirajte repozitorij i napravite ZIP iz njegovog korijena.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

Na Windows koristite `py -3 scripts/package_skill.py`. Naredba stvara `authentic-ai.zip` i odbija prebrisati postojeću datoteku. Proslijedite novu izlaznu stazu kao prvi argument za odabir drugog imena.

Odaberite jezik README s opcijom jezika. Zadani je engleski. Koristite opciju pomoći za popis podržanih jezičnih kodova. Svaki ZIP sadrži samo odabrani README. `python3 scripts/package_skill.py --language fr`

ZIP sadrži jedan `authentic-ai/` direktorij sa `SKILL.md`, referencama, izbornom metričkom skriptom i licencom. Isključuje nacrte, Git metapodatke i odvojene naslijeđene vještine.

### Instalirajte u agentu za kodiranje

Odaberite jedno odredište za svakog agenta. Ekstrahirajte ZIP u nadređeni direktorij prikazan dolje, tako da rezultirajuća staza završava na `authentic-ai/SKILL.md`.

| Agent | Osobni roditelj | Roditelj projekta |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` ili `~/.agents/skills/` | `.github/skills/` ili `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

Na macOS ili Linux, na primjer, instalirajte za Codex ili Gemini CLI koristeći dijeljenu osobnu lokaciju.

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

Na Windows PowerShell, iz mape koja sadrži ZIP

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

Za Claude Code, GitHub Copilot ili Cursor promijenite odredište na odgovarajućeg osobnog roditelja u tablici. Za instalaciju projekta umjesto toga koristite nadređeni projekt. Izradite sigurnosnu kopiju ili premjestite postojeću instalaciju prije izdvajanja ažuriranja. Ponovno pokrenite agenta ako ne otkrije vještinu. U Gemini CLI, koristite `/skills list` za provjeru otkrivanja.

### Aplikacije i API-ji za chat

Claude podržava prilagođene ZIP prijenose vještina gdje je to omogućeno. Responses API tvrtke OpenAI podržava vještine s alatima školjke, a Agents API može otkriti vještine u sandboxu. Slijedite postavke platforme i dopuštenja u povezanoj dokumentaciji. Za Gemini API ili sučelja za chat bez instalacije vještina, navedite `SKILL.md` i relevantne referentne datoteke kao kontekst i zamolite model da ih slijedi. Ovo je ručni tijek rada i može nedostajati izvršavanje datoteke ili automatsko otkrivanje vještina.

Službeni vodiči [Agent Skills specifikacija](https://agentskills.io/specification), [OpenAI API vještine](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Code vještine](https://code.claude.com/docs/en/skills), [Claude API vještine](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLI vještine](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [Cursor vještine](https://prod.cursor.com/blog/dynamic-context-discovery), [GitHub Copilot vještine](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Dodatna vještina

Vještina [writing-pattern-auditor](../../skills/writing-pattern-auditor/README.md) vještina dostupna je pod `skills/writing-pattern-auditor/`. Kopirajte tu mapu u imenik vještina vašeg agenta da biste je instalirali.

<a id="use"></a>
## Koristite

**Osobne preferencije** — Vještina slijedi dostupne upute za jezik, ton, publiku, duljinu i format. Dajte preference u zahtjevu ili putem osobnih uputa vašeg domaćina kada su dostupne. Na primjer, "Revizija na francuskom. Koristite sažet jezik na razini B1 i pridržavajte se tehničkih izraza." Navedite uzorke pisanja za bolje glasovno podudaranje. Postavke ne nadjačavaju činjenični integritet ili reviziju samo za čitanje.

**Audit** — Pitajte "Koristite authentic-ai za reviziju draft.md. Citirajte odlomke i ostavite datoteku nepromijenjenu."

**Rewrite** — Dostavite 3-5 odlomaka vlastitog teksta u zasebnoj datoteci izvan spremišta. Pitajte "Upotrijebi authentic-ai za reviziju označenih odlomaka u draft.md koristeći moj glasovni uzorak. Prikaži reviziju zasebno." Datoteka `references/voice-samples.md` pruža predložak.

Audit navodi **Zaštićene ljudske signale** s navodnicima i objašnjava što zadržati. [Vodič za ljudske uzorke](../../references/human-patterns.md) opisuje deset osobina koje se koriste u pregledu i reviziji.

Držite praćeni predložak bez osobnih uzoraka i pohranite svoju kopiju izvan repozitorija. Git zanemaruje neobavezni put `references/my-voice.md`, ali pohranjivanje uzoraka izvan repozitorija nudi dodatnu zaštitu. Agent za obradu može poslati tekst davatelju modela u skladu s postavkama glavnog računala.

<a id="local-metrics"></a>
## Lokalna metrika

Iz mape vještina trčite

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

Koristite `py -3` na Windows ako je potrebno. Izostavite argument datoteke ili koristite `-` za čitanje stdin. Standardna bibliotečka skripta ispisuje JSON s metrikom rečenica i odlomaka, pogocima strukturnih uzoraka i pozitivnim kandidatima za signale. Ograđeni kod je isključen. Granice rečenica nakon kratica mogu biti dvosmislene, a Markdown može utjecati na brojanje. Ugniježđene zagrade mogu dati unutarnjeg bočnog kandidata. Široki `false_range_candidate` broj uključuje obične verzije i raspone staza. Naveden je u `informational_patterns`, treba kontekstualni pregled i ne doprinosi upozorenjima klastera. Drugi uzorci pogodaka, uključujući obične popise od tri stavke, također zahtijevaju kontekst. Priključci su ilustrativni i njihovo autorstvo nije provjereno.

Brojevi i pragovi su urednička heuristika. Ne mogu utvrditi autorstvo. Pogledajte [vodič za uzorke](../../references/patterns.md) za ograničenja i reference istraživanja.

Pokrenite regresijski paket iz korijena repozitorija sa `python3 -m unittest discover -s tests`.

## Evaluacije ponašanja

[evals/evals.json](../../evals/evals.json) sadrži četiri upita koji pokrivaju izmišljene citate, neopravdanu sigurnost, laskavo slaganje i ponovljeni pritisak. Ovo su modeli evaluacijskih slučajeva. Paket Python provjerava samo strukturu učvršćenja.

Da biste ocijenili agenta, omogućite vještinu i pokrenite svaki upit u novom razgovoru. Pošaljite sve naknadne poruke u istom razgovoru. Usporedite odgovore s očekivanim rezultatom i tvrdnjama. Ponovite bez vještine usporedbe ponašanja. Zabilježite korišteni model i verziju; rezultati mogu varirati.

## Licenca

MIT. Pogledajte [LICENSE](../../LICENSE).

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>

> Ovaj je prijevod generiran uz pomoć stroja i nije ga pregledao izvorni govornik.
