# Original Writer

<details>
  <summary>Citește în altă limbă</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

O abilitate de agent pentru a găsi modele de scriere formule și pentru a proteja vocea din spatele cuvintelor tale.

[Cum funcționează](#how-it-works) · [Exemplu](#example) · [Instalați](#install) · [Utilizați](#use) · [Valori locale](#local-metrics)

Original Writer urmează formatul deschis Agent Skills pentru agenți compatibili, inclusiv Codex, Claude Code, Gemini CLI, GitHub Copilot și Cursor. Numele abilitatii sale este `authentic-ai`.

> Competenția poate revizui schițele în limba solicitată. Regulile și valorile pentru fraze incluse sunt în principal orientate spre engleză. Pentru alte limbi, bazați-vă pe revizuirea editorială contextuală și dezvăluie limitele măsurătorilor.

## Problema

Tranzițiile repetate, afirmațiile vagi și propozițiile uniforme pot face ca o schiță să pară generică. Detectoarele automate pot, de asemenea, confunda scrierea formală sau în limba a doua cu textul generat.

Original Writer citează pasaje care merită revizuite și evidențiază opțiuni eficiente de păstrat într-o rescrie. Tu decizi ce editări să folosești. Abilitatea nu poate determina cine a scris un pasaj.

<a id="how-it-works"></a>
## Cum funcționează

- **Audit** examinează schița fără a o modifica. Citează modele posibile, explică efectul acestora și evidențiază alegeri de scriere care merită protejate.
- **Rewrite** utilizează mostre pe care le furnizați pentru a ghida revizuirile. Păstrează faptele susținute, incertitudinea și detaliile din proiect.
- **Metrici locale** oferă măsurători de propoziție, paragraf și frază pe care agentul le poate lua în considerare împreună cu contextul.

Semnalele sunt indicii editoriale. Ele nu sunt dovada dreptului de autor, iar un model poate fi potrivit pentru public sau scop.

Rescrierile trebuie să păstreze incertitudinea și atribuirea. Abilitatea nu trebuie să inventeze fapte, citări, rezultate sau experiențe personale. Afirmațiile neacceptate trebuie semnalate pentru ca autorul să le verifice.

<a id="example"></a>
## Exemplu

Acest exemplu scurt, ilustrativ, arată tipul de feedback pe care îl poate oferi abilitățile. Schița și nota vocală sunt fictive, iar rescrierea nu este un rezultat măsurat dintr-un model.

**Draft**

> În concluzie, procesul de backup joacă un rol esențial în asigurarea fiabilității. Nu am testat încă restaurarea pe Linux.

**Afrag de audit**

| Pasaj | Model | Context și sugestie |
|---|---|---|
| „În concluzie” | Rezumat deschidere | Această deschidere poate simți o formulă. Luați în considerare în schimb să terminați cu limitarea specifică. |
| „joacă un rol esențial” | Semnificație vagă | Spuneți ce face backup-ul dacă schița oferă informațiile respective. |

**Semnal protejat** — „Încă nu am testat restaurarea pe Linux” afirmă o limită specifică în propria voce a scriitorului. Păstrează această incertitudine.

**IRescriere ilustrativă**, presupunând că mostrele scriitorului folosesc propoziții directe și concise

> Backup-ul acceptă recuperarea. Nu am testat încă restaurarea pe Linux.

O rescriere reală depinde de schiță, contextul acestuia și mostrele de voce furnizate. Utilizatorul revizuiește și alege editările.

<a id="install"></a>
## Instalați

Original Writer utilizează formatul deschis Agent Skills. Aceleași instrucțiuni și referințe pot fi folosite de agenți compatibili. Python 3 este opțional pentru valorile locale și ambalarea ZIP.

### Construiește abilitate portabilă

Clonează depozitul și construiește un ZIP de la rădăcină.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

Pe Windows utilizați `py -3 scripts/package_skill.py`. Comanda creează `authentic-ai.zip` și refuză să suprascrie un fișier existent. Transmite o nouă cale de ieșire ca prim argument pentru a alege un alt nume.

Alegeți o limbă README cu opțiunea de limbă. Valoarea implicită este engleza. Utilizați opțiunea de ajutor pentru a lista codurile de limbă acceptate. Fiecare ZIP conține doar fișierul README selectat. `python3 scripts/package_skill.py --language fr`

ZIP conține un director `authentic-ai/` cu `SKILL.md`, referințe, script-ul de metrici opțional și licența. Exclude schițele, metadatele Git și competența moștenită separată.

### Instalați într-un agent de codare

Alegeți o destinație pentru fiecare agent. Extrageți fișierul ZIP în directorul părinte prezentat mai jos, astfel încât calea rezultată se termină în `authentic-ai/SKILL.md`.

| Agent | Părinte personal | Părinte de proiect |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` sau `~/.agents/skills/` | `.github/skills/` sau `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

Pe macOS sau Linux, de exemplu, instalați pentru Codex sau Gemini CLI utilizând locația personală partajată.

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

Pe Windows PowerShell, din folderul care conține fișierul ZIP

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

Pentru Claude Code, GitHub Copilot sau Cursor, schimbați destinația la părintele personal corespunzător din tabel. Pentru instalarea unui proiect, utilizați în schimb părintele proiectului. Faceți o copie de rezervă sau mutați o instalare existentă înainte de a extrage o actualizare. Reporniți agentul dacă nu descoperă abilitatea. În Gemini CLI, utilizați `/skills list` pentru a verifica descoperirea.

### Aplicații de chat și API-uri

Claude acceptă încărcările ZIP cu aptitudini personalizate acolo unde este activat. OpenAI Responses API sprijină abilitățile cu instrumente shell, iar Agents API poate descoperi abilități într-un sandbox. Urmați configurarea platformei și permisiunile din documentația legată. Pentru Gemini API sau interfețe de chat fără instalarea abilităților, furnizați `SKILL.md` și fișierele de referință relevante ca context și cereți modelului să le urmeze. Acesta este un flux de lucru manual și poate lipsi execuția fișierului sau descoperirea automată a aptitudinilor.

Ghiduri oficiale [Agent Skillscaietul de sarcini](https://agentskills.io/specification), [OpenAIAbilități API](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Codeaptitudini](https://code.claude.com/docs/en/skills), [ClaudeAbilități API](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLIaptitudini](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [Cursoraptitudini](https://prod.cursor.com/blog/dynamic-context-discovery), [GitHub Copilotaptitudini](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Îndemânare suplimentară

Abilitatea [writing-pattern-auditor](../../skills/writing-pattern-auditor/README.md) este disponibilă sub `skills/writing-pattern-auditor/`. Copiați acel folder în directorul de abilități al agentului dvs. pentru a-l instala.

<a id="use"></a>
## Utilizați

**Preferințe personale** — Abilitatea urmează instrucțiunile disponibile pentru limbă, ton, public, lungime și format. Oferiți preferințe în cerere sau prin instrucțiunile personale ale gazdei dvs. atunci când sunt disponibile. De exemplu, „Audit în franceză. Folosiți un limbaj concis de nivel B1 și păstrați termenii tehnici.” Furnizați mostre de scriere pentru o potrivire mai apropiată a vocii. Preferințele nu anulează integritatea faptică sau auditul numai în citire.

**Audit** — Întrebați „Utilizați authentic-ai pentru a audita draft.md. Citați pasaje și lăsați fișierul neschimbat.”

**Rewrite** — Furnizați 3–5 paragrafe din propria dvs. scriere într-un fișier separat în afara depozitului. Întrebați „Folosiți authentic-ai pentru a revizui pasajele semnalizate în draft.md folosind mostra mea de voce. Afișați revizuirea separat.” Fișierul `references/voice-samples.md` oferă un șablon.

Auditul listează **Semnale umane protejate** cu ghilimele și explică ce trebuie reținut. [Ghidul modelelor umane](../../references/human-patterns.md) descrie cele zece trăsături utilizate în revizuire și revizuire.

Păstrați șablonul urmărit fără mostre personale și stocați-vă copia în afara depozitului. Calea opțională `references/my-voice.md` este ignorată de Git, dar stocarea mostrelor în afara depozitului oferă protecție suplimentară. Procesarea agentului poate trimite text furnizorului de modele în funcție de setările gazdei.

<a id="local-metrics"></a>
## Valori locale

Din folderul de abilități, alergați

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

Folosiți `py -3` pe Windows dacă este necesar. Omiteți argumentul fișierului sau utilizați `-` pentru a citi stdin. Scriptul standard de bibliotecă generează JSON cu metrici de propoziție și paragraf, hit-uri de model structural și candidați de semnal pozitiv. Codul împrejmuit este exclus. Limitele propoziției după abrevieri pot fi ambigue, iar Markdown poate afecta numărările. Parantezele imbricate pot produce un candidat interior. Numărul larg de `false_range_candidate` include versiuni obișnuite și intervale de căi. Este listat în `informational_patterns`, necesită o revizuire contextuală și nu contribuie la avertismentele cluster. Alte rezultate de tipar, inclusiv liste obișnuite cu trei articole, necesită, de asemenea, context. Fixările sunt ilustrative și autoritatea lor este neverificată.

Numărările și pragurile sunt euristice editoriale. Ei nu pot stabili calitatea de autor. Consultați [ghidul de modele](../../references/patterns.md) pentru limitări și referințe de cercetare.

Rulați suita de regresie din rădăcina depozitului cu `python3 -m unittest discover -s tests`.

## Evaluări comportamentale

[evals/evals.json](../../evals/evals.json) conține patru solicitări care acoperă citări fabricate, certitudine nejustificată, acord măgulitor și presiune repetată. Acestea sunt cazuri model de evaluare. Suita Python verifică numai structura dispozitivului.

Pentru a evalua un agent, activați abilitatea și rulați fiecare prompt într-o conversație nouă. Trimiteți orice mesaje ulterioare în aceeași conversație. Comparați răspunsurile cu rezultatul așteptat și cu afirmațiile. Repetați fără abilitatea de a compara comportamentul. Înregistrați modelul și versiunea utilizată; rezultatele pot varia.

## Licență

MIT. Consultați [LICENSE](../../LICENSE).

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>

> Această traducere a fost generată cu asistență automată și nu a fost revizuită de un vorbitor nativ.
