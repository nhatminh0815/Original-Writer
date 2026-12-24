# Redaktionell mönsterguide

Dessa nio mönster är granskningsuppmaningar. Exempel är uppfunna. De möjliga orsakerna nedan är hypoteser om modellbeteende och vanliga skrivkonventioner. De kan inte fastställa en tränings- eller förstärkning som lär sig av mänsklig feedback (RLHF) för någon passage. Leta efter tre distinkta mönster i samma passage innan du tilldelar hög densitet.

| Mönster och kategori | Exempel | Möjlig orsak | Falsk-positiv risk | Revision |
|---|---|---|---|---|
| Negativ parallellism, retorik | "Det är inte bara ett skrivbord, det är en rörelse." | Kontrastramar kan få ett svar att låta eftertryckligt. | Medium | Ange den faktiska skillnaden. |
| Tredelad symmetri, retorik | "Snabb, pålitlig och skalbar." | Balanserade listor är vanliga i polerad reklamprosa. | Medium | Behåll endast meningsfulla föremål och tillhandahåll bevis där sådana finns. |
| Otillbörlig betydelse, argument | "Ett avgörande bevis på framsteg." | Beröm kan ersätta att förklara vikt. | Medium | Beskriv den specifika förändringen och dess konsekvens. |
| Deltagande analys, syntax | "Det öppnade i maj, vilket visar på dess engagemang." | En efterföljande particip kan bifoga en tolkning som inte stöds. | Medium | Förklara sambandet eller ta bort tolkningen. |
| Falska intervall, retorik | "Från tysta skrivbord till globala rörelser." | Breda intervall kan innebära bredd utan en delad skala. | Medium | Nämn jämförbara slutpunkter eller ange faktiska exempel. |
| Vaga tillskrivning, bevis | "Experter är överens om att det fungerar." | Generisk attribution kan fylla en lucka i stödet. | Medium | Fråga vilka experter och vilka bevis de erbjuder. |
| Omformulering av sammanfattningar, struktur | "Sammanfattningsvis har skrivbordet förändrats." | En avslutande sammanfattning kan upprepa öppningen utan att lägga till information. | Medium | Behåll en användbar antydan eller ta bort sammanfattningen. |
| Scenanvisningar, struktur | "Här är grejen. Låt oss bryta ner det här." | Assistentdialog meddelar ofta nästa steg. | Medium | Börja med poängen om inte samtalssignalen passar publiken. |
| Enhetliga mikrostycken, rytm | Tre på varandra följande stycken med två meningar av liknande längd | Upprepad formatering kan ge en jämn kadens. | Medium | Gruppera idéer efter syfte och variera längden där meningen kräver det. |

## Föråldrade myter och höga falska positiva fällor

1. Enordsförbud. ”Delve” och em-streck är vanliga språkval. Se över deras funktion i sitt sammanhang.
2. Låg förvirring och enkel vokabulär. Förutsägbart språk kan spegla klarhet, andraspråksskrivning, funktionshinder eller ett formellt register. Manuset mäter inte förvirring. Anslut aldrig en författares identitet från stil.

## Forskningskontext

De fyra perioderna nedan sammanfattar utvecklingen, med ungefärliga gränser. De nio reglerna är redaktionell heuristik och har inte validerats som klassificerare för 2026.

- 2014–2018: statistisk författarskapsforskning undersöker stilistisk variation mellan texter och genrer.
- 2019–2022: neural generation motiverar verktyg som GLTR för att visualisera tokens sannolikheter.
- 2023–2024: forskning om upptäckt av stora språkmodeller undersöker sannolikhetsmetoder och partiskhet mot vissa andraspråksskribenter.
- 2025–2026: storskaliga ordförrådsstudier och delade uppgifter utforskar förändrad användning och robusthet över modeller och textförhållanden.

## Läslista

1. Gehrmann, Strobelt och Rush, 2019, [GLTR](https://aclanthology.org/P19-3019/). Token sannolikhetsvisualisering.
2. Liang et al., 2023, [GPT-detektorer är partiska mot icke-infödda engelska författare](https://arxiv.org/abs/2304.02819). Bevis på bias i de studerade detektorerna och proverna.
3. Mitchell et al., 2023, [DetectGPT](https://arxiv.org/abs/2301.11305). Sannolikhetskurvatur för detektion.
4. Bao et al., [Fast-DetectGPT](https://arxiv.org/abs/2310.05130), publicerad på ICLR 2024. Villkorlig sannolikhetskurvatur.
5. Kobak et al., 2025, [Gräver in LLM-assisterat skrivande i biomedicinska publikationer genom överflödigt ordförråd](https://pubmed.ncbi.nlm.nih.gov/40601754/). Ordförråd på befolkningsnivå förändras.
6. Kestemont, 2014, [Function Words in Authorship Attribution](https://aclanthology.org/W14-0908/). Funktionsord och stilistisk tillskrivning.
7. Wikipedia-redaktörer, [Tecken på AI-skrivning](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). En föränderlig samhällsuppsats, inte en peer-reviewed studie.
8. [PAN 2026](https://pan.webis.de/clef26/pan26-web/generated-content-analysis.html), Voight-Kampff-uppgift. Utvärdering av detektion under föränderliga förhållanden.
9. [SIGHUM LaTeCH-CLfL 2026 processer](https://aclanthology.org/2026.latechclfl-1/). Forskning om beräkningsanalys av litterära och andra texter.
10. [En praktisk undersökning av AI-genererade textdetektorer för stora språkmodeller](https://aclanthology.org/2025.findings-naacl.271/), 2025. Utvärdering av osynliga inställningar.
11. Juzek och Ward, 2025, [Word Overuse and Alignment](https://arxiv.org/abs/2508.01930). Ett experiment om preferensinlärning och lexikaliska val.

Forskning om detektorer validerar inte de redaktionella reglerna eller tröskeln 0,35.
