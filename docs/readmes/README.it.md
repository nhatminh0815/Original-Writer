# Original Writer

<details>
  <summary>Leggi in un’altra lingua</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

Un'abilità agente per trovare schemi di scrittura stereotipati e proteggere la voce dietro le tue parole.

[Come funziona](#how-it-works) · [Esempio](#example) · [Installa](#install) · [Utilizzare](#use) · [Metriche locali](#local-metrics)

Original Writer segue il formato aperto Agent Skills per agenti compatibili tra cui Codex, Claude Code, Gemini CLI, GitHub Copilot e Cursor. Il nome della sua abilità è `authentic-ai`.

> La competenza può rivedere le bozze nella lingua richiesta. Le regole e le metriche delle frasi in bundle sono principalmente orientate all'inglese. Per le altre lingue, fare affidamento sulla revisione editoriale contestuale e divulgare i limiti delle misurazioni.

## Il problema

Transizioni ripetute, affermazioni vaghe e frasi uniformi possono far sembrare una bozza generica. I rilevatori automatizzati possono anche confondere la scrittura formale o quella di una seconda lingua con il testo generato.

Original Writer cita passaggi che vale la pena rivedere ed evidenzia scelte efficaci da preservare in una riscrittura. Sei tu a decidere quali modifiche utilizzare. L'abilità non può determinare chi ha scritto un passaggio.

<a id="how-it-works"></a>
## Come funziona

- **Audit** rivede la bozza senza modificarla. Cita possibili schemi, ne spiega gli effetti e segnala le scelte di scrittura che vale la pena tutelare.
- **Rewrite** utilizza gli esempi forniti per guidare le revisioni. Conserva i fatti supportati, l'incertezza e i dettagli della bozza.
- **Le metriche locali** forniscono misurazioni di frasi, paragrafi e frasi che l'agente può considerare insieme al contesto.

I segnali sono indizi editoriali. Non costituiscono una prova della paternità e uno schema potrebbe essere appropriato per il pubblico o lo scopo.

Le riscritture devono preservare l’incertezza e l’attribuzione. La competenza non deve inventare fatti, citazioni, risultati o esperienze personali. Le affermazioni non supportate dovrebbero essere contrassegnate affinché lo scrittore possa verificarle.

<a id="example"></a>
## Esempio

Questo breve esempio illustrativo mostra il tipo di feedback che l'abilità può fornire. La bozza e la nota vocale sono fittizie e la riscrittura non è il risultato misurato di un modello eseguito.

**Bozza**

> In conclusione, il processo di backup svolge un ruolo fondamentale nel garantire l'affidabilità. Non ho ancora testato il ripristino su Linux.

**Astratto di controllo**

| Passaggio | Modello | Contesto e suggestione |
|---|---|---|
| “In conclusione” | Apertura riepilogativa | Questa apertura può sembrare una formula stereotipata. Considera invece la possibilità di terminare con la limitazione specifica. |
| “gioca un ruolo fondamentale” | Significato vago | Spiega cosa fa il backup se la bozza fornisce tali informazioni. |

**Segnale protetto** — "Non ho ancora testato il ripristino su Linux" indica un limite specifico nella voce dello scrittore. Mantieni quell'incertezza.

**Riscrittura illustrativa**, presupponendo che gli esempi dello scrittore utilizzino frasi dirette e concise

> Il backup supporta il ripristino. Non ho ancora testato il ripristino su Linux.

Una riscrittura effettiva dipende dalla bozza, dal suo contesto e dai campioni vocali forniti. L'utente esamina e sceglie le modifiche.

<a id="install"></a>
## Installa

Original Writer utilizza il formato aperto Agent Skills. Le stesse istruzioni e riferimenti possono essere utilizzati dagli agenti compatibili. Python 3 è facoltativo per le metriche locali e il packaging ZIP.

### Sviluppa l'abilità portatile

Clona il repository e crea uno ZIP dalla sua radice.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

Su Windows utilizzare `py -3 scripts/package_skill.py`. Il comando crea `authentic-ai.zip` e rifiuta di sovrascrivere un file esistente. Passa un nuovo percorso di output come primo argomento per scegliere un altro nome.

Scegli una lingua README con l'opzione lingua. L'impostazione predefinita è l'inglese. Utilizza l'opzione di aiuto per elencare i codici delle lingue supportate. Ogni ZIP contiene solo il README selezionato. `python3 scripts/package_skill.py --language fr`

Lo ZIP contiene una directory `authentic-ai/` con `SKILL.md`, riferimenti, lo script di metriche opzionale e la licenza. Sono escluse le bozze, i metadati Git e la competenza legacy separata.

### Installare in un agente di codifica

Scegli una destinazione per ciascun agente. Estrai lo ZIP nella directory principale mostrata di seguito, quindi il percorso risultante termina con `authentic-ai/SKILL.md`.

| Agente | Genitore personale | Genitore del progetto |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` o `~/.agents/skills/` | `.github/skills/` o `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

Su macOS o Linux, ad esempio, installa Codex o Gemini CLI utilizzando la posizione personale condivisa.

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

Su Windows PowerShell, dalla cartella contenente lo ZIP

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

Per Claude Code, GitHub Copilot o Cursor, modificare la destinazione con il genitore personale corrispondente nella tabella. Per l'installazione di un progetto, utilizzare invece il progetto padre. Eseguire il backup o spostare un'installazione esistente prima di estrarre un aggiornamento. Riavviare l'agente se non rileva la specialità. In Gemini CLI, utilizzare `/skills list` per verificare il rilevamento.

### App e API di chat

Claude supporta i caricamenti ZIP di competenze personalizzate ove abilitato. Responses API di OpenAI supporta le abilità con strumenti shell e Agents API può scoprire abilità in una sandbox. Segui la configurazione e le autorizzazioni della piattaforma nella documentazione collegata. Per l'API Gemini o le interfacce chat senza installazione di competenze, fornire `SKILL.md` e i relativi file di riferimento come contesto e chiedere al modello di seguirli. Si tratta di un flusso di lavoro manuale e potrebbe non essere disponibile nell'esecuzione dei file o nel rilevamento automatico delle competenze.

Guide ufficiali [Specifiche Agent Skills](https://agentskills.io/specification), [OpenAI Competenze API](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Code Competenze](https://code.claude.com/docs/en/skills), [Claude Competenze API](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLI competenze](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [Cursor competenze](https://prod.cursor.com/blog/dynamic-context-discovery), [GitHub Copilot competenze](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Abilità aggiuntiva

La competenza [writing-pattern-auditor](../../skills/writing-pattern-auditor/README.md) è disponibile in `skills/writing-pattern-auditor/`. Copia quella cartella nella directory delle competenze del tuo agente per installarla.

<a id="use"></a>
## Utilizzare

**Preferenze personali** — La skill segue le istruzioni disponibili per lingua, tono, pubblico, durata e formato. Fornisci le tue preferenze nella richiesta o tramite le istruzioni personali del tuo host quando disponibili. Ad esempio: "Audit in francese. Utilizza un linguaggio conciso di livello B1 e mantieni termini tecnici". Fornisci campioni di scrittura per una corrispondenza vocale più ravvicinata. Le preferenze non prevalgono sull'integrità fattuale o sul controllo di sola lettura.

**Audit** - Chiedi "Utilizza authentic-ai per controllare draft.md. Cita i passaggi e lascia il file invariato".

**Rewrite** — Fornisci 3-5 paragrafi di tua scrittura in un file separato all'esterno del repository. Chiedi "Utilizza authentic-ai per rivedere i passaggi contrassegnati in draft.md utilizzando il mio campione vocale. Mostra la revisione separatamente". Il file `references/voice-samples.md` fornisce un modello.

Il controllo elenca **Segnali umani protetti** con virgolette e spiega cosa conservare. La [guida ai modelli umani](../../references/human-patterns.md) descrive i dieci tratti utilizzati nella revisione e nella revisione.

Mantieni il modello tracciato libero da campioni personali e archivia la tua copia fuori dal repository. Il percorso opzionale `references/my-voice.md` viene ignorato da Git, ma l'archiviazione di campioni all'esterno del repository offre una protezione aggiuntiva. L'elaborazione dell'agente può inviare testo al fornitore del modello in base alle impostazioni dell'host.

<a id="local-metrics"></a>
## Metriche locali

Dalla cartella delle abilità, esegui

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

Se necessario, utilizzare `py -3` su Windows. Omettere l'argomento file o utilizzare `-` per leggere stdin. Lo script della libreria standard restituisce JSON con metriche di frasi e paragrafi, risultati di modelli strutturali e candidati di segnale positivi. Il codice recintato è escluso. I confini delle frasi dopo le abbreviazioni possono essere ambigui e Markdown può influenzare i conteggi. Le parentesi nidificate possono produrre un candidato interno. L'ampio numero di `false_range_candidate` include versioni ordinarie e gamme di percorsi. È elencato in `informational_patterns`, necessita di revisione contestuale e non contribuisce agli avvisi del cluster. Anche altri modelli di successo, inclusi i normali elenchi di tre elementi, richiedono contesto. Gli apparecchi sono illustrativi e la loro paternità non è verificata.

I conteggi e le soglie sono euristiche editoriali. Non possono stabilire la paternità. Consulta la [guida ai modelli](../../references/patterns.md) per limitazioni e riferimenti di ricerca.

Esegui la suite di regressione dalla radice del repository con `python3 -m unittest discover -s tests`.

## Valutazioni comportamentali

[evals/evals.json](../../evals/evals.json) contiene quattro suggerimenti che riguardano citazioni inventate, certezze ingiustificate, accordi lusinghieri e pressioni ripetute. Questi sono casi di valutazione modello. La suite Python controlla solo la struttura delle apparecchiature.

Per valutare un agente, abilita la capacità ed esegui ogni richiesta in una nuova conversazione. Invia eventuali messaggi di follow-up nella stessa conversazione. Confrontare le risposte con i risultati e le asserzioni attesi. Ripeti senza la capacità di confrontare il comportamento. Registrare il modello e la versione utilizzata; i risultati possono variare.

## Licenza

MIT. Vedere [LICENZA](../../LICENSE).

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>

> Questa traduzione è stata generata con l'ausilio di una macchina e non è stata rivista da un madrelingua.
