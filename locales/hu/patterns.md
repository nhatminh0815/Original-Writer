# Szerkesztői mintaútmutató

Ez a kilenc minta felülvizsgálati felszólítás. A példákat kitalálták. Az alábbi lehetséges okok a modell viselkedésére és a gyakori írási konvenciókra vonatkozó hipotézisek. Nem tudnak képzési vagy megerősítési okot létrehozni az emberi visszacsatolásból (RLHF) tanulva egyetlen átmenethez sem. Keressen három különböző mintát ugyanabban a szakaszban, mielőtt nagy sűrűséget rendel hozzá.

| Minta és kategória | Példa | Lehetséges ok | Hamis pozitív kockázat | Revízió |
|---|---|---|---|---|
| Negatív párhuzamosság, retorika | "Ez nem csak egy íróasztal, hanem egy mozgás." | A kontrasztos keretek nyomatékossá tehetik a választ. | Közepes | Mondja el a tényleges különbségtételt. |
| Háromrészes szimmetria, retorika | "Gyors, megbízható és skálázható." | A kiegyensúlyozott listák gyakoriak a csiszolt promóciós prózában. | Közepes | Csak értelmes tárgyakat őrizzen meg, és adjon bizonyítékot, ha rendelkezésre áll. |
| Indokolatlan jelentőség, érvelés | "A haladás sarkalatos bizonyítéka." | A dicséret helyettesítheti a fontosság magyarázatát. | Közepes | Ismertesse a konkrét változást és annak következményeit! |
| Részvételi elemzés, szintaxis | „Májusban nyílt meg, hangsúlyozva elkötelezettségét.” | A záró igenév nem támogatott értelmezést is csatolhat. | Közepes | Explain the connection or remove the interpretation. |
| Hamis tartományok, retorika | „A csendes íróasztaloktól a globális mozgalmakig.” | A széles tartományok szélességet jelenthetnek megosztott skála nélkül. | Közepes | Name comparable endpoints or list actual examples. |
| Homályos tulajdonítás, bizonyíték | "A szakértők egyetértenek abban, hogy működik." | Az általános forrásmegjelölés pótolhatja a támogatás hiányát. | Közepes | Kérdezze meg, mely szakértők és milyen bizonyítékokat kínálnak. |
| Összefoglalók, szerkezet újbóli megfogalmazása | – Összefoglalva, az íróasztal megváltozott. | A záró összefoglaló megismételheti a nyitást információ hozzáadása nélkül. | Közepes | Tartsa meg a hasznos implikációt, vagy távolítsa el az összefoglalót. |
| Színpadi irányok, szerkezet | “Here’s the thing. Let’s break this down.” | Assistant dialogue often announces the next step. | Közepes | Start with the point unless the conversational cue fits the audience. |
| Egységes mikrobekezdések, ritmus | Three successive two-sentence paragraphs of similar length | Az ismételt formázás egyenletes ütemet eredményezhet. | Közepes | Group ideas by purpose and vary length where meaning calls for it. |

## Elavult mítoszok és magas hamis pozitív csapdák

1. Egyszavas tiltások. A „Delve” és az em kötőjelek hétköznapi nyelvi választások. Tekintse át a funkciójukat összefüggésben.
2. Alacsony tanácstalanság és egyszerű szókincs. A kiszámítható nyelv tükrözheti a világosságot, a második nyelvű írást, a fogyatékosságot vagy a formális regisztert. A szkript nem méri a zavarodottságot. Soha ne következtess egy író kilétére a stílusból.

## Kutatási kontextus

Az alábbi négy időszak a fejleményeket foglalja össze, hozzávetőleges határokkal. A kilenc szabály szerkesztői heurisztika, és nem érvényesült 2026-os osztályozóként.

- 2014–2018: a szerzői statisztikai kutatás a szövegek és műfajok stílusbeli eltéréseit vizsgálja.
- 2019–2022: A neurális generálás arra ösztönzi az olyan eszközöket, mint a GLTR, hogy vizualizálják a token valószínűségeket.
- 2023–2024: A nagy nyelvi modell-detektálási kutatás valószínűségi módszereket és elfogultságot vizsgál egyes második nyelvű írókkal szemben.
- 2025–2026: nagyszabású szókincstanulmányok és megosztott feladatok feltárják a változó használatot és robusztusságot a modellek és a szövegfeltételek között.

## Olvasólista

1. Gehrmann, Strobelt and Rush, 2019, [GLTR](https://aclanthology.org/P19-3019/). Token valószínűségi vizualizáció.
2. Liang et al., 2023, [A GPT-detektorok elfogultak a nem anyanyelvű angol írókkal szemben](https://arxiv.org/abs/2304.02819). A vizsgált detektorok és minták torzításának bizonyítéka.
3. Mitchell et al., 2023, [DetectGPT](https://arxiv.org/abs/2301.11305). Valószínűségi görbület az észleléshez.
4. Bao et al., [Fast-DetectGPT](https://arxiv.org/abs/2310.05130), közzétéve: ICLR 2024. Feltételes valószínűségi görbület.
5. Kobak et al., 2025, [Mélyedés az LLM által segített írásba orvosbiológiai kiadványokban a túlzott szókincsen keresztül](https://pubmed.ncbi.nlm.nih.gov/40601754/). Népességi szintű szókincs változás.
6. Kestemont, 2014, [Function Words in Authorship Attribution](https://aclanthology.org/W14-0908/). Funkciószavak és stilisztikai hozzárendelés.
7. A Wikipédia szerkesztői, [A mesterséges intelligencia írásának jelei](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Változó közösségi esszé, nem lektorált tanulmány.
8. [PAN 2026](https://pan.webis.de/clef26/pan26-web/generated-content-analysis.html), Voight-Kampff feladat. Az észlelés értékelése változó körülmények között.
9. [SIGHUM LaTeCH-CLfL 2026 eljárás](https://aclanthology.org/2026.latechclfl-1/). Irodalmi és egyéb szövegek számítógépes elemzésének kutatása.
10. [A MI által generált szövegdetektorok gyakorlati vizsgálata nagy nyelvi modellekhez](https://aclanthology.org/2025.findings-naacl.271/), 2025. Nem látott beállítások értékelése.
11. Juzek és Ward, 2025, [Word Overuse and Alignment](https://arxiv.org/abs/2508.01930). Kísérlet a preferencia tanulásról és a lexikális választásokról.

A detektorokkal kapcsolatos kutatások nem igazolják a szerkesztési szabályokat vagy a 0,35-ös küszöböt.
