# Leitfaden für redaktionelle Muster

Diese neun Muster sind Überprüfungsaufforderungen. Beispiele werden erfunden. Die folgenden möglichen Ursachen sind Hypothesen über Modellverhalten und gängige Schreibkonventionen. Sie können für keine Passage einen Trainings- oder Reinforcement-Learning-by-Human-Feedback-Anlass (RLHF) begründen. Suchen Sie nach drei unterschiedlichen Mustern in derselben Passage, bevor Sie eine hohe Dichte zuweisen.

| Muster und Kategorie | Beispiel | Mögliche Ursache | Falsch-positives Risiko | Überarbeitung |
|---|---|---|---|---|
| Negativer Parallelismus, Rhetorik | „Es ist nicht nur ein Schreibtisch, es ist eine Bewegung.“ | Kontrastrahmen können eine Antwort nachdrücklich klingen lassen. | Mittel | Nennen Sie den tatsächlichen Unterschied. |
| Dreiteilige Symmetrie, Rhetorik | „Schnell, zuverlässig und skalierbar.“ | Ausgewogene Listen sind in ausgefeilter Werbeprosa üblich. | Mittel | Bewahren Sie nur aussagekräftige Gegenstände auf und liefern Sie Beweise, sofern verfügbar. |
| Unangemessene Bedeutung, Argument | „Ein entscheidender Beweis für den Fortschritt.“ | Lob kann die Erklärung der Wichtigkeit ersetzen. | Mittel | Beschreiben Sie die konkrete Änderung und ihre Folgen. |
| Partizipative Analyse, Syntax | „Die Eröffnung erfolgte im Mai, was ihr Engagement unterstreicht.“ | Ein abschließendes Partizip kann eine nicht unterstützte Interpretation anhängen. | Mittel | Erklären Sie den Zusammenhang oder entfernen Sie die Interpretation. |
| Falsche Reichweiten, Rhetorik | „Von stillen Schreibtischen zu globalen Bewegungen.“ | Breite Bereiche können ohne eine gemeinsame Skala Breite bedeuten. | Mittel | Nennen Sie vergleichbare Endpunkte oder listen Sie konkrete Beispiele auf. |
| Vage Zuschreibung, Beweis | „Experten sind sich einig, dass es funktioniert.“ | Eine generische Namensnennung kann eine Unterstützungslücke schließen. | Mittel | Fragen Sie, welche Experten und welche Beweise sie anbieten. |
| Zusammenfassungen und Struktur neu formulieren | „Zusammenfassend lässt sich sagen, dass sich der Schreibtisch verändert hat.“ | Eine abschließende Zusammenfassung kann die Eröffnung wiederholen, ohne Informationen hinzuzufügen. | Mittel | Behalten Sie eine nützliche Implikation bei oder entfernen Sie die Zusammenfassung. |
| Regieanweisungen, Aufbau | „Hier ist die Sache. Lassen Sie uns das aufschlüsseln.“ | Der Assistentendialog kündigt oft den nächsten Schritt an. | Mittel | Beginnen Sie mit dem Punkt, es sei denn, der Gesprächshinweis passt zum Publikum. |
| Einheitliche Mikroabsätze, Rhythmus | Drei aufeinanderfolgende Absätze mit zwei Sätzen von ähnlicher Länge | Wiederholte Formatierungen können zu einer gleichmäßigen Kadenz führen. | Mittel | Gruppieren Sie Ideen nach Zweck und variieren Sie die Länge, wenn die Bedeutung dies erfordert. |

## Veraltete Mythen und hohe Falsch-Positiv-Fallen

1. Verbote einzelner Wörter. „Delve“ und Gedankenstriche sind gewöhnliche Sprachwahlen. Überprüfen Sie ihre Funktion im Kontext.
2. Geringe Ratlosigkeit und einfacher Wortschatz. Vorhersehbare Sprache kann Klarheit, das Schreiben in der zweiten Sprache, eine Behinderung oder ein formelles Register widerspiegeln. Das Drehbuch misst Ratlosigkeit nicht. Schließen Sie niemals aus dem Stil auf die Identität eines Autors.

## Forschungskontext

Die folgenden vier Zeiträume fassen die Entwicklungen mit ungefähren Grenzen zusammen. Die neun Regeln sind redaktionelle Heuristiken und wurden nicht als Klassifikator für 2026 validiert.

- 2014–2018: Statistische Autorenforschung untersucht stilistische Variationen zwischen Texten und Genres.
- 2019–2022: Die neuronale Generierung motiviert Tools wie GLTR, Token-Wahrscheinlichkeiten zu visualisieren.
- 2023–2024: Forschung zur Erkennung großer Sprachmodelle untersucht Wahrscheinlichkeitsmethoden und Voreingenommenheit gegenüber einigen Zweitsprachenautoren.
- 2025–2026: Groß angelegte Vokabelstudien und gemeinsame Aufgaben untersuchen die sich ändernde Verwendung und Robustheit über Modelle und Textbedingungen hinweg.

## Leseliste

1. Gehrmann, Strobelt und Rush, 2019, [GLTR](https://aclanthology.org/P19-3019/). Visualisierung der Token-Wahrscheinlichkeit.
2. Liang et al., 2023, [GPT-Detektoren sind voreingenommen gegenüber nicht-muttersprachlichen englischen Autoren](https://arxiv.org/abs/2304.02819). Hinweise auf eine Verzerrung der untersuchten Detektoren und Proben.
3. Mitchell et al., 2023, [DetectGPT](https://arxiv.org/abs/2301.11305). Wahrscheinlichkeitskrümmung für die Erkennung.
4. Bao et al., [Fast-DetectGPT](https://arxiv.org/abs/2310.05130), veröffentlicht auf der ICLR 2024. Bedingte Wahrscheinlichkeitskrümmung.
5. Kobak et al., 2025, [Eintauchen in LLM-unterstütztes Schreiben in biomedizinischen Publikationen durch überschüssiges Vokabular](https://pubmed.ncbi.nlm.nih.gov/40601754/). Veränderungen des Vokabulars auf Bevölkerungsebene.
6. Kestemont, 2014, [Funktionswörter in der Urheberschaftsnennung](https://aclanthology.org/W14-0908/). Funktionswörter und stilistische Zuschreibung.
7. Wikipedia-Redakteure, [Zeichen des KI-Schreibens](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Ein sich verändernder Community-Aufsatz, keine peer-reviewte Studie.
8. [PAN 2026](https://pan.webis.de/clef26/pan26-web/generated-content-analysis.html), Voight-Kampff-Aufgabe. Auswertung der Erkennung unter wechselnden Bedingungen.
9. [SIGHUM LaTeCH-CLfL 2026 Tagungsband](https://aclanthology.org/2026.latechclfl-1/). Forschung zur Computeranalyse literarischer und anderer Texte.
10. [Eine praktische Untersuchung von KI-generierten Textdetektoren für große Sprachmodelle](https://aclanthology.org/2025.findings-naacl.271/), 2025. Bewertung unbekannter Einstellungen.
11. Juzek und Ward, 2025, [Word Overuse and Alignment](https://arxiv.org/abs/2508.01930). Ein Experiment zum Präferenzlernen und lexikalischen Entscheidungen.

Untersuchungen zu Detektoren validieren weder die redaktionellen Regeln noch den Schwellenwert von 0,35.
