# Original Writer

<details>
  <summary>In einer anderen Sprache lesen</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

Eine Agentenfähigkeit zum Finden formelhafter Schreibmuster und zum Schutz der Stimme hinter Ihren Worten.

[Wie es funktioniert](#how-it-works) · [Beispiel](#example) · [Installieren](#install) · [Verwenden Sie](#use) · [Lokale Kennzahlen](#local-metrics)

Original Writer folgt dem offenen Agent Skills-Format für kompatible Agenten, einschließlich Codex, Claude Code, Gemini CLI, GitHub Copilot und Cursor. Sein Skillname ist `authentic-ai`.

> Der Skill kann Entwürfe in der gewünschten Sprache überprüfen. Die gebündelten Phrasenregeln und -metriken sind hauptsächlich auf Englisch ausgerichtet. Verlassen Sie sich bei anderen Sprachen auf eine kontextbezogene redaktionelle Überprüfung und legen Sie die Grenzen der Messungen offen.

## Das Problem

Wiederholte Übergänge, vage Behauptungen und einheitliche Sätze können dazu führen, dass ein Entwurf allgemein wirkt. Automatisierte Detektoren können auch formale oder zweitsprachige Schrift mit generiertem Text verwechseln.

Original Writer zitiert Passagen, die es wert sind, überprüft zu werden, und hebt wirksame Entscheidungen hervor, die bei einer Neufassung beibehalten werden sollten. Sie entscheiden, welche Bearbeitungen Sie verwenden möchten. Der Skill kann nicht bestimmen, wer eine Passage geschrieben hat.

<a id="how-it-works"></a>
## Wie es funktioniert

- **Audit** überprüft den Entwurf, ohne ihn zu ändern. Es zitiert mögliche Muster, erklärt deren Wirkung und weist auf schützenswerte Schreibentscheidungen hin.
- **Rewrite** verwendet von Ihnen bereitgestellte Beispiele als Leitfaden für Überarbeitungen. Es bewahrt bestätigte Fakten, Unsicherheiten und Details aus dem Entwurf.
- **Lokale Metriken** bieten Satz-, Absatz- und Phrasenmessungen, die der Agent neben dem Kontext berücksichtigen kann.

Die Signale sind redaktionelle Hinweise. Sie stellen keinen Beweis der Urheberschaft dar und ein Muster kann für die Zielgruppe oder den Zweck geeignet sein.

Umschreibungen müssen Unsicherheit und Zuschreibung wahren. Die Fertigkeit darf keine Fakten, Zitate, Ergebnisse oder persönliche Erfahrungen erfinden. Nicht unterstützte Ansprüche sollten markiert werden, damit der Autor sie überprüfen kann.

<a id="example"></a>
## Beispiel

Dieses kurze, anschauliche Beispiel zeigt, welche Art von Feedback der Skill liefern kann. Der Entwurf und die Sprachnotiz sind fiktiv und die Neufassung ist kein gemessenes Ergebnis eines Modelllaufs.

**Entwurf**

> Zusammenfassend lässt sich sagen, dass der Backup-Prozess eine entscheidende Rolle bei der Gewährleistung der Zuverlässigkeit spielt. Ich habe die Wiederherstellung auf Linux noch nicht getestet.

**Prüfungsauszug**

| Durchgang | Muster | Kontext und Vorschlag |
|---|---|---|
| „Abschließend“ | Zusammenfassungsöffner | Diese Eröffnung kann sich formelhaft anfühlen. Erwägen Sie stattdessen, mit der spezifischen Einschränkung zu enden. |
| „Spielt eine zentrale Rolle“ | Vage Bedeutung | Sagen Sie, was die Sicherung bewirkt, wenn der Entwurf diese Informationen bereitstellt. |

**Geschütztes Signal** – „Ich habe die Wiederherstellung auf Linux noch nicht getestet“ gibt in der eigenen Stimme des Autors eine bestimmte Grenze an. Behalten Sie diese Unsicherheit.

**Illustratives Umschreiben**, vorausgesetzt, die Beispiele des Autors verwenden direkte, prägnante Sätze

> Das Backup unterstützt die Wiederherstellung. Ich habe die Wiederherstellung auf Linux noch nicht getestet.

Eine tatsächliche Neufassung hängt vom Entwurf, seinem Kontext und den bereitgestellten Sprachproben ab. Der Benutzer überprüft und wählt die Änderungen aus.

<a id="install"></a>
## Installieren

Original Writer verwendet das offene Agent Skills-Format. Die gleichen Anweisungen und Referenzen können von kompatiblen Agenten verwendet werden. Python 3 ist optional für lokale Metriken und ZIP-Paketierung.

### Bauen Sie die tragbare Fertigkeit auf

Klonen Sie das Repository und erstellen Sie eine ZIP-Datei aus seinem Stammverzeichnis.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

Verwenden Sie auf Windows `py -3 scripts/package_skill.py`. Der Befehl erstellt `authentic-ai.zip` und weigert sich, eine vorhandene Datei zu überschreiben. Übergeben Sie einen neuen Ausgabepfad als erstes Argument, um einen anderen Namen zu wählen.

Wählen Sie mit der Sprachoption eine README-Sprache aus. Die Standardeinstellung ist Englisch. Verwenden Sie die Hilfeoption, um unterstützte Sprachcodes aufzulisten. Jede ZIP-Datei enthält nur die ausgewählte README-Datei. `python3 scripts/package_skill.py --language fr`

Die ZIP-Datei enthält ein `authentic-ai/`-Verzeichnis mit `SKILL.md`, Referenzen, das optionale Metrikskript und die Lizenz. Ausgenommen sind Entwürfe, Git-Metadaten und der separate Legacy-Skill.

### Installieren Sie einen Codierungsagenten

Wählen Sie für jeden Agenten ein Ziel aus. Extrahieren Sie die ZIP-Datei in das unten gezeigte übergeordnete Verzeichnis, sodass der resultierende Pfad auf `authentic-ai/SKILL.md` endet.

| Agent | Persönlicher Elternteil | Projektübergeordneter |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` oder `~/.agents/skills/` | `.github/skills/` oder `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

Installieren Sie beispielsweise auf macOS oder Linux für Codex oder Gemini CLI unter Verwendung des freigegebenen persönlichen Speicherorts.

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

Auf Windows PowerShell, aus dem Ordner, der die ZIP-Datei enthält

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

Ändern Sie für Claude Code, GitHub Copilot oder Cursor das Ziel in das entsprechende persönliche übergeordnete Element in der Tabelle. Verwenden Sie für eine Projektinstallation stattdessen das übergeordnete Projekt. Sichern oder verschieben Sie eine vorhandene Installation, bevor Sie ein Update extrahieren. Starten Sie den Agent neu, wenn er den Skill nicht erkennt. Verwenden Sie in Gemini CLI `/skills list`, um die Erkennung zu überprüfen.

### Chat-Apps und APIs

Claude unterstützt benutzerdefinierte Skill-ZIP-Uploads, sofern aktiviert. OpenAIs Responses API unterstützt Fertigkeiten mit Shell-Tools und sein Agents API kann Fertigkeiten in einer Sandbox entdecken. Befolgen Sie die Einrichtung und Berechtigungen der Plattform in der verlinkten Dokumentation. Geben Sie für Gemini-API- oder Chat-Schnittstellen ohne Skill-Installation `SKILL.md` und die relevanten Referenzdateien als Kontext an und bitten Sie das Modell, ihnen zu folgen. Hierbei handelt es sich um einen manuellen Workflow, dem möglicherweise die Dateiausführung oder die automatische Skill-Erkennung fehlt.

Offizielle Leitfäden [Agent Skills Spezifikation](https://agentskills.io/specification), [OpenAI API-Kenntnisse](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Code Kenntnisse](https://code.claude.com/docs/en/skills), [Claude API-Kenntnisse](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLI Kenntnisse](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [Cursor Fähigkeiten](https://prod.cursor.com/blog/dynamic-context-discovery), [GitHub Copilot Fähigkeiten](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Zusätzliche Fähigkeit

Der Skill [writing-pattern-auditor](../../skills/writing-pattern-auditor/README.md) ist unter `skills/writing-pattern-auditor/` verfügbar. Kopieren Sie diesen Ordner in das Skills-Verzeichnis Ihres Agenten, um ihn zu installieren.

<a id="use"></a>
## Benutzen

**Persönliche Vorlieben** – Der Skill folgt den verfügbaren Anweisungen für Sprache, Ton, Zielgruppe, Länge und Format. Geben Sie Präferenzen in der Anfrage oder über die persönlichen Anweisungen Ihres Gastgebers an, sofern verfügbar. Zum Beispiel: „Prüfung auf Französisch. Verwenden Sie eine prägnante Sprache auf B1-Niveau und behalten Sie Fachbegriffe bei.“ Stellen Sie Schreibproben zur Verfügung, um eine genauere Stimmenübereinstimmung zu erzielen. Präferenzen setzen die sachliche Integrität oder die schreibgeschützte Prüfung nicht außer Kraft.

**Audit** – Fragen Sie „Verwenden Sie Authentic-ai, um draft.md zu prüfen. Zitieren Sie Passagen und lassen Sie die Datei unverändert.“

**Rewrite** – Stellen Sie 3–5 Absätze Ihrer eigenen Texte in einer separaten Datei außerhalb des Repositorys bereit. Fragen Sie: „Verwenden Sie „authentic-ai“, um markierte Passagen in draft.md anhand meiner Sprachprobe zu überarbeiten. Zeigen Sie die Überarbeitung separat an.“ Die Datei `references/voice-samples.md` stellt eine Vorlage bereit.

Audit listet **Protected Human Signals** mit Anführungszeichen auf und erklärt, was aufbewahrt werden soll. Der [Human Patterns Guide](../../references/human-patterns.md) beschreibt die zehn Merkmale, die bei der Überprüfung und Überarbeitung verwendet werden.

Halten Sie die nachverfolgte Vorlage frei von persönlichen Beispielen und bewahren Sie Ihre Kopie außerhalb des Repositorys auf. Der optionale `references/my-voice.md`-Pfad wird von Git ignoriert, aber das Speichern von Beispielen außerhalb des Repositorys bietet zusätzlichen Schutz. Die Agentenverarbeitung kann entsprechend den Einstellungen des Hosts Text an den Modellanbieter senden.

<a id="local-metrics"></a>
## Lokale Kennzahlen

Führen Sie im Skill-Ordner Folgendes aus:

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

Verwenden Sie bei Bedarf `py -3` für Windows. Lassen Sie das Dateiargument weg oder verwenden Sie `-`, um stdin zu lesen. Das Standardbibliotheksskript gibt JSON mit Satz- und Absatzmetriken, strukturellen Mustertreffern und positiven Signalkandidaten aus. Umzäunter Code ist ausgeschlossen. Satzgrenzen nach Abkürzungen können mehrdeutig sein und Markdown kann sich auf die Anzahl auswirken. Verschachtelte Klammern können einen inneren Randkandidaten ergeben. Die breite `false_range_candidate`-Anzahl umfasst normale Versions- und Pfadbereiche. Es ist in `informational_patterns` aufgeführt, erfordert eine kontextbezogene Überprüfung und trägt nicht zu Clusterwarnungen bei. Andere Mustertreffer, einschließlich gewöhnlicher Listen mit drei Elementen, erfordern ebenfalls Kontext. Die Vorrichtungen dienen der Veranschaulichung und ihre Urheberschaft ist nicht bestätigt.

Bei den Zählungen und Schwellenwerten handelt es sich um redaktionelle Heuristiken. Sie können keine Urheberschaft nachweisen. Einschränkungen und Forschungsreferenzen finden Sie im [Musterführer](../../references/patterns.md)].

Führen Sie die Regressionssuite im Repository-Stammverzeichnis mit `python3 -m unittest discover -s tests` aus.

## Verhaltensbewertungen

[evals/evals.json](../../evals/evals.json) enthält vier Eingabeaufforderungen zu erfundenen Zitaten, ungerechtfertigter Gewissheit, schmeichelhafter Zustimmung und wiederholtem Druck. Dabei handelt es sich um Modellevaluierungsfälle. Die Python-Suite prüft nur die Fixture-Struktur.

Um einen Agenten zu bewerten, aktivieren Sie den Skill und führen Sie jede Eingabeaufforderung in einem neuen Gespräch aus. Senden Sie alle Folgenachrichten in derselben Konversation. Vergleichen Sie die Antworten mit den erwarteten Ausgaben und Behauptungen. Wiederholen Sie dies ohne die Fähigkeit, das Verhalten zu vergleichen. Notieren Sie das verwendete Modell und die verwendete Version; Die Ergebnisse können variieren.

## Lizenz

MIT. Siehe [LICENSE](../../LICENSE).

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>

> Diese Übersetzung wurde maschinell erstellt und nicht von einem Muttersprachler überprüft.
