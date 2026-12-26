# Original Writer

<details>
  <summary>Olvasás más nyelven</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

Ügynöki készség a képletes írási minták megtalálásához és a szavai mögötti hang védelméhez.

[Hogyan működik](#how-it-works) · [Példa](#example) · [Telepítés](#install) · [Használja](#use) · [Helyi mutatók](#local-metrics)

A Original Writer a nyitott Agent Skills formátumot követi a kompatibilis ügynökökhöz, köztük a Codex, Claude Code, Gemini CLI, GitHub Copilot és Cursor. A készség neve `authentic-ai`.

> A készség áttekintheti a piszkozatokat a kívánt nyelven. A csomagban szereplő kifejezésszabályok és metrikák elsősorban angol nyelvűek. Más nyelvek esetén hagyatkozzon a kontextus szerkesztői áttekintésére, és fedje fel a mérések határait.

## A probléma

Az ismételt átmenetek, homályos állítások és egységes mondatok általánossá tehetik a piszkozatot. Az automatizált detektorok összetéveszthetik a formális vagy a második nyelvű írást is a generált szöveggel.

A Original Writer áttekintésre érdemes szövegrészeket idéz, és kiemeli az újraírás során megőrzendő hatékony választási lehetőségeket. Ön dönti el, hogy mely szerkesztéseket használja. A készség nem tudja meghatározni, hogy ki írt egy részt.

<a id="how-it-works"></a>
## Hogyan működik

- A **Audit** változtatás nélkül áttekinti a tervezetet. Idézi a lehetséges mintákat, elmagyarázza hatásukat, és rámutat a védendő írásválasztásokra.
- A **Rewrite** az Ön által megadott mintákat használja a revíziók irányításához. Megőrzi a tervezetből alátámasztott tényeket, bizonytalanságokat és részleteket.
- A **Lokális mérőszámok** mondat-, bekezdés- és kifejezésmérést biztosítanak az ügynök számára, amelyet a kontextus mellett figyelembe kell venni.

A jelek szerkesztői nyomok. Ezek nem a szerzőség bizonyítékai, és egy minta megfelelő lehet a közönségnek vagy a célnak.

Az újraírásoknak meg kell őrizniük a bizonytalanságot és az attribúciót. A készség nem találhat ki tényeket, idézeteket, eredményeket vagy személyes tapasztalatokat. A nem támogatott állításokat meg kell jelölni, hogy az író ellenőrizhesse.

<a id="example"></a>
## Példa

Ez a rövid, szemléltető példa bemutatja, hogy a készség milyen visszajelzést tud adni. A piszkozat és a hangjegyzet kitalált, és az átírás nem egy modellfutás mért eredménye.

**Draft**

> Összefoglalva, a biztonsági mentési folyamat kulcsszerepet játszik a megbízhatóság biztosításában. Még nem teszteltem a Linux visszaállítását.

**Aaudit kivonat**

| Átjáró | Minta | Kontextus és javaslat |
|---|---|---|
| “Befejezésül” | Összefoglaló nyitó | Ez a nyitás képletesnek tűnhet. Fontolja meg, hogy inkább a konkrét korlátozással fejezze be. |
| „döntő szerepet játszik” | Homályos jelentősége | Mondja el, mit csinál a biztonsági másolat, ha a piszkozat tartalmazza ezeket az információkat. |

**Védett jel** — „Még nem teszteltem a visszaállítást a Linux-n” az író saját hangjában meghatározott határértéket jelent. Tartsd meg ezt a bizonytalanságot.

**Illusztratív újraírás**, feltételezve, hogy az író mintái közvetlen, tömör mondatokat használnak

> A biztonsági mentés támogatja a helyreállítást. Még nem teszteltem a Linux visszaállítását.

A tényleges átírás a piszkozattól, annak kontextusától és a megadott hangmintáktól függ. A felhasználó felülvizsgálja és kiválasztja a módosításokat.

<a id="install"></a>
## Telepítés

A Original Writer a nyílt Agent Skills formátumot használja. Ugyanezeket az utasításokat és hivatkozásokat használhatják a kompatibilis ügynökök. A Python 3 opcionális a helyi metrikákhoz és ZIP-csomagoláshoz.

### Építsd fel a hordozható képességet

Klónozza a tárolót, és készítsen ZIP-et a gyökérből.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

A Windows esetén használja a `py -3 scripts/package_skill.py`-t. A parancs létrehozza a `authentic-ai.zip` fájlt, és megtagadja a meglévő fájl felülírását. Adjon meg egy új kimeneti útvonalat első argumentumként egy másik név kiválasztásához.

Válasszon egy README nyelvet a nyelvi opcióval. Az alapértelmezett az angol. A támogatott nyelvkódok felsorolásához használja a súgót. Minden ZIP csak a kiválasztott README-t tartalmazza. `python3 scripts/package_skill.py --language fr`

A ZIP egy `authentic-ai/` könyvtárat tartalmaz `SKILL.md`-vel, hivatkozásokkal, az opcionális metrika parancsfájllal és a licenccel. Kizárja a piszkozatokat, a Git-metaadatokat és a különálló örökölt készségeket.

### Telepítse kódoló ügynökbe

Válasszon egy célt minden ügynök számára. Bontsa ki a ZIP-fájlt az alább látható szülőkönyvtárba, így az eredményül kapott elérési út a `authentic-ai/SKILL.md`-re végződik.

| ügynök | Személyes szülő | Projektszülő |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` vagy `~/.agents/skills/` | `.github/skills/` vagy `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

Például a macOS vagy Linux esetén telepítse a Codex vagy Gemini CLI-t a megosztott személyes hely használatával.

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

A Windows PowerShell oldalon a ZIP-fájlt tartalmazó mappából

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

A Claude Code, GitHub Copilot vagy Cursor esetén módosítsa a célállomást a megfelelő személyes szülőre a táblázatban. Projekttelepítéshez használja helyette a projektszülőt. A frissítés kicsomagolása előtt készítsen biztonsági másolatot vagy helyezzen át egy meglévő telepítést. Indítsa újra az ügynököt, ha nem fedezi fel a képességet. A Gemini CLI-ben használja a `/skills list`-t a felfedezés ellenőrzéséhez.

### Csevegőalkalmazások és API-k

A Claude támogatja az egyéni ZIP-feltöltéseket, ahol engedélyezve van. A OpenAI Responses API héjszerszámokkal támogatja a készségeket, a Agents API pedig homokozóban fedezheti fel a készségeket. Kövesse a platform beállítását és engedélyeit a hivatkozott dokumentációban. A Gemini API vagy csevegési interfészek esetén szakértelem telepítése nélkül adja meg a `SKILL.md`-t és a vonatkozó referenciafájlokat kontextusként, és kérje meg a modellt, hogy kövesse őket. Ez egy manuális munkafolyamat, és előfordulhat, hogy hiányzik a fájl végrehajtása vagy az automatikus készségfelderítés.

Hivatalos útmutatók [Agent Skillsspecifikáció](https://agentskills.io/specification), [OpenAIAPI-készségek](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Codekészségek](https://code.claude.com/docs/en/skills), [ClaudeAPI-készségek](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLIkészségek](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [Cursorkészségek](https://prod.cursor.com/blog/dynamic-context-discovery), [GitHub Copilotkészségek](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## További készség

Az [írási minta-auditor](../../skills/writing-pattern-auditor/README.md) készség a `skills/writing-pattern-auditor/` alatt érhető el. A telepítéshez másolja be ezt a mappát az ügynök képességeinek könyvtárába.

<a id="use"></a>
## Használja

**Személyes beállítások** — A készség követi a nyelvre, hangnemre, közönségre, hosszra és formátumra vonatkozó utasításokat. Adja meg preferenciáit a kérésben vagy a házigazdája személyes utasításaiban, ha elérhető. Például: „Francia auditálás. Használjon tömör B1-szintű nyelvezetet, és tartsa be a szakkifejezéseket.” Adjon írásmintákat a szorosabb hangegyeztetéshez. A beállítások nem írják felül a tényszerű integritást vagy az írásvédett ellenőrzést.

**Audit** — Kérdezze meg: „Használja az authentic-ai-t a draft.md ellenőrzéséhez. Idézze be a szövegrészeket, és hagyja változatlanul a fájlt.”

**Rewrite** — Adjon meg 3–5 bekezdést saját írásából egy külön fájlban a tárolón kívül. Kérdezd meg: „Használja az authentic-ai-t a draft.md megjelölt szövegrészeinek átdolgozásához a hangmintám segítségével. Mutasd meg külön a változatot.” A `references/voice-samples.md` fájl sablont biztosít.

Az ellenőrzés felsorolja a **Védett emberi jeleket** idézőjelekkel és elmagyarázza, mit kell megtartani. Az [emberi minták útmutatója](../../references/human-patterns.md) leírja azt a tíz tulajdonságot, amelyet az áttekintés és a felülvizsgálat során használnak.

Tartsa a nyomon követett sablont személyes mintáktól mentesen, és tárolja a másolatát az adattáron kívül. Az opcionális `references/my-voice.md` elérési utat a Git figyelmen kívül hagyja, de a minták tárolása a tárolón kívül további védelmet kínál. Az ügynökfeldolgozás szöveget küldhet a modellszolgáltatónak a gazdagép beállításai szerint.

<a id="local-metrics"></a>
## Helyi mutatók

A skill mappából futtasd

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

Ha szükséges, használja a `py -3`-t a Windows-n. Hagyja ki a fájl argumentumot, vagy használja a `-` parancsot az stdin olvasásához. A szabványos könyvtári szkript JSON-t ad ki mondat- és bekezdésmutatókkal, strukturális mintatalálatokkal és pozitív jeljelölőkkel. Az elkerített kód kizárva. A rövidítések utáni mondathatárok nem egyértelműek, a Markdown pedig befolyásolhatja a számlálást. A beágyazott zárójelek belső félrevezető jelöltet eredményezhetnek. A széles `false_range_candidate` szám tartalmazza a szokásos verzió- és útvonaltartományokat. A `informational_patterns` listában szerepel, kontextus szerinti felülvizsgálatot igényel, és nem járul hozzá a fürt figyelmeztetésekhez. Más mintatalálatok, beleértve a közönséges háromelemes listákat, szintén kontextust igényelnek. A rögzítések illusztrációk, szerzőjük nem igazolt.

A számok és küszöbértékek szerkesztői heurisztikák. Nem tudnak szerzőséget megállapítani. Tekintse meg a [minta útmutató](../../references/patterns.md) a korlátozásokat és a kutatási hivatkozásokat.

Futtassa a regressziós csomagot a lerakat gyökérből a `python3 -m unittest discover -s tests` paraméterrel.

## Viselkedési értékelések

Az [evals/evals.json](../../evals/evals.json) négy felszólítást tartalmaz, amelyek kitalált idézetekre, indokolatlan bizonyosságra, hízelgő egyetértésre és ismételt nyomásra vonatkoznak. Ezek modellértékelési esetek. A Python programcsomag csak a szerelvényszerkezetet ellenőrzi.

Egy ügynök értékeléséhez engedélyezze a készségeket, és futtassa le az egyes promptokat egy új beszélgetésben. Bármilyen további üzenetet küldhet ugyanabban a beszélgetésben. Hasonlítsa össze a válaszokat a várt kimenettel és állításokkal. Ismételje meg a viselkedés összehasonlításának készsége nélkül. Jegyezze fel a használt modellt és verziót; az eredmények változhatnak.

## Licenc

MIT. Lásd: [LICENSE](../../LICENSE).

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>

> Ezt a fordítást gépi segítséggel hoztuk létre, és anyanyelvi beszélő nem ellenőrizte.
