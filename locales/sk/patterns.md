# Sprievodca redakčnými vzormi

Týchto deväť vzorov je výzva na preskúmanie. Príklady sú vymyslené. Možné príčiny uvedené nižšie sú hypotézy o modelovom správaní a bežných konvenciách písania. Nemôžu založiť tréning alebo posilňovanie učenia z ľudskej spätnej väzby (RLHF) ako dôvod pre akúkoľvek pasáž. Pred priradením vysokej hustoty vyhľadajte tri odlišné vzory v tej istej pasáži.

| Vzor a kategória | Príklad | Možná príčina | Falošne pozitívne riziko | Revízia |
|---|---|---|---|---|
| Negatívny paralelizmus, rétorika | "Nie je to len stôl, je to pohyb." | Kontrastné rámčeky môžu spôsobiť, že odpoveď bude znieť dôrazne. | Stredná | Uveďte skutočný rozdiel. |
| Trojdielna symetria, rétorika | “Rýchle, spoľahlivé a škálovateľné.” | Vyvážené zoznamy sú bežné v leštenej propagačnej próze. | Stredná | Uschovajte si iba zmysluplné položky a poskytnite dôkazy, ak sú k dispozícii. |
| Neprimeraný význam, argument | "Kľúčový dôkaz pokroku." | Pochvala môže nahradiť vysvetlenie dôležitosti. | Stredná | Popíšte konkrétnu zmenu a jej dôsledok. |
| Participálna analýza, syntax | "Otvoril sa v máji, čím zdôraznil svoj záväzok." | Koncové príčastie môže pripojiť nepodporovaný výklad. | Stredná | Vysvetlite súvislosť alebo odstráňte výklad. |
| Falošné rozsahy, rétorika | "Od tichých stolov po globálne pohyby." | Široké rozsahy môžu znamenať šírku bez zdieľanej stupnice. | Stredná | Vymenujte porovnateľné koncové body alebo uveďte skutočné príklady. |
| Nejasné prisudzovanie, dôkazy | "Odborníci sa zhodli, že to funguje." | Všeobecná atribúcia môže vyplniť medzeru v podpore. | Stredná | Opýtajte sa ktorých odborníkov a aké dôkazy ponúkajú. |
| Opätovné zhrnutie, štruktúra | "Na záver, stôl sa zmenil." | Záverečná rekapitulácia môže zopakovať otvorenie bez pridania informácií. | Stredná | Ponechajte si užitočnú implikáciu alebo odstráňte rekapituláciu. |
| Etapové smery, štruktúra | "Tu je vec. Poďme to rozobrať." | Dialóg asistenta často oznamuje ďalší krok. | Stredná | Začnite bodom, pokiaľ konverzačné narážka nezodpovedá publiku. |
| Jednotné mikroodstavce, rytmus | Tri po sebe nasledujúce dvojvetové odseky podobnej dĺžky | Opakované formátovanie môže vytvoriť rovnomernú kadenciu. | Stredná | Zoskupujte nápady podľa účelu a rôznu dĺžku, ak si to vyžaduje význam. |

## Zastarané mýty a vysoké falošne pozitívne pasce

1. Jednoslovné zákazy. „Delve“ a em pomlčky sú bežné voľby jazyka. Preskúmajte ich funkciu v kontexte.
2. Nízka zložitosť a jednoduchá slovná zásoba. Predvídateľný jazyk môže odrážať jasnosť, písanie v druhom jazyku, postihnutie alebo formálny register. Skript nemeria zmätok. Nikdy neodvodzujte identitu spisovateľa zo štýlu.

## Výskumný kontext

Štyri obdobia uvedené nižšie sumarizujú vývoj s približnými hranicami. Deväť pravidiel je redakčná heuristika a nebolo overené ako klasifikátor roku 2026.

- 2014–2018: štatistický výskum autorstva skúma štýlové variácie naprieč textami a žánrami.
- 2019–2022: neurálna generácia motivuje nástroje ako GLTR na vizualizáciu pravdepodobnosti tokenov.
- 2023 – 2024: výskum detekcie veľkých jazykových modelov skúma metódy pravdepodobnosti a zaujatosť voči niektorým autorom v druhom jazyku.
- 2025–2026: rozsiahle štúdie slovnej zásoby a zdieľané úlohy skúmajú meniace sa používanie a robustnosť naprieč modelmi a podmienkami textu.

## Zoznam na čítanie

1. Gehrmann, Strobelt a Rush, 2019, [GLTR](https://aclanthology.org/P19-3019/). Vizualizácia pravdepodobnosti tokenu.
2. Liang a kol., 2023, [Detektory GPT sú zaujaté voči autorom, ktorí nie sú pôvodnými anglickými autormi ](https://arxiv.org/abs/2304.02819). Dôkaz o zaujatosti v skúmaných detektoroch a vzorkách.
3. Mitchell a kol., 2023, [DetectGPT](https://arxiv.org/abs/2301.11305). Zakrivenie pravdepodobnosti pre detekciu.
4. Bao a kol., [Fast-DetectGPT](https://arxiv.org/abs/2310.05130), publikované v ICLR 2024. Podmienené zakrivenie pravdepodobnosti.
5. Kobak a kol., 2025, [Ponorenie sa do písania pomocou LLM v biomedicínskych publikáciách prostredníctvom nadmernej slovnej zásoby](https://pubmed.ncbi.nlm.nih.gov/40601754/). Zmeny slovnej zásoby na úrovni populácie.
6. Kestemont, 2014, [Function Words in Authorship Attribution](https://aclanthology.org/W14-0908/). Funkčné slová a štylistické priraďovanie.
7. Editori Wikipedie, [Znaky písania AI](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Meniaca sa esej o komunite, nie recenzovaná štúdia.
8. [PAN 2026](https://pan.webis.de/clef26/pan26-web/generated-content-analysis.html), úloha Voight-Kampff. Hodnotenie detekcie pri meniacich sa podmienkach.
9. [Zborník SIGHUM LaTeCH-CLfL 2026](https://aclanthology.org/2026.latechclfl-1/). Výskum výpočtovej analýzy literárnych a iných textov.
10. [Praktická skúška textových detektorov generovaných AI pre modely veľkých jazykov](https://aclanthology.org/2025.findings-naacl.271/), 2025. Hodnotenie neviditeľných nastavení.
11. Juzek a Ward, 2025, [Nadužívanie a zarovnávanie slov](https://arxiv.org/abs/2508.01930). Experiment s preferenčným učením a výberom lexiky.

Výskum na detektoroch nepotvrdzuje redakčné pravidlá ani prah 0,35.
