# Průvodce redakčními vzory

Těchto devět vzorů je výzvami ke kontrole. Příklady jsou vymyšlené. Možné příčiny níže jsou hypotézy o chování modelu a běžných konvencích psaní. Nemohou vytvořit důvod pro výcvik nebo posilování učení z lidské zpětné vazby (RLHF) pro jakýkoli průchod. Před přiřazením vysoké hustoty vyhledejte tři odlišné vzory ve stejné pasáži.

| Vzor a kategorie | Příklad | Možná příčina | Falešně pozitivní riziko | Revize |
|---|---|---|---|---|
| Negativní paralelismus, rétorika | "Není to jen stůl, je to pohyb." | Kontrastní rámečky mohou způsobit, že odpověď zní důrazně. | Střední | Uveďte skutečný rozdíl. |
| Třídílná symetrie, rétorika | “Rychlé, spolehlivé a škálovatelné.” | Vyvážené seznamy jsou běžné v leštěné propagační próze. | Střední | Uchovávejte pouze smysluplné položky a poskytujte důkazy, pokud jsou k dispozici. |
| Zbytečný význam, argument | "Klíčový důkaz pokroku." | Pochvala může nahradit vysvětlení důležitosti. | Střední | Popište konkrétní změnu a její důsledek. |
| Participální analýza, syntaxe | "Otevřeno v květnu, což zdůrazňuje jeho závazek." | Koncové příčestí může připojit nepodporovaný výklad. | Střední | Vysvětlete souvislost nebo odstraňte výklad. |
| Falešné rozsahy, rétorika | "Od tichých stolů po globální pohyby." | Široké rozsahy mohou znamenat šířku bez sdíleného měřítka. | Střední | Pojmenujte srovnatelné koncové body nebo uveďte skutečné příklady. |
| Nejasná atribuce, důkazy | "Odborníci se shodují, že to funguje." | Obecná atribuce může vyplnit mezeru v podpoře. | Střední | Zeptejte se, které experty a jaké důkazy nabízejí. |
| Přepracování souhrnů, struktura | "Na závěr, stůl se změnil." | Závěrečná rekapitulace může opakovat otevření bez přidání informací. | Střední | Ponechte si užitečnou implikaci nebo odstraňte rekapitulaci. |
| Scénické směry, struktura | "Tady to je. Pojďme to rozebrat." | Dialog asistenta často oznamuje další krok. | Střední | Začněte bodem, pokud konverzační narážka nezapadá do publika. |
| Jednotné mikroodstavce, rytmus | Tři po sobě jdoucí odstavce o dvou větách podobné délky | Opakované formátování může vytvořit rovnoměrnou kadenci. | Střední | Seskupte nápady podle účelu a různou délku, pokud to smysl vyžaduje. |

## Zastaralé mýty a vysoké falešně pozitivní pasti

1. Jednoslovné zákazy. „Delve“ a em pomlčky jsou běžné volby jazyka. Zhodnoťte jejich funkci v kontextu.
2. Nízká složitost a jednoduchá slovní zásoba. Předvídatelný jazyk může odrážet srozumitelnost, psaní ve druhém jazyce, postižení nebo formální rejstřík. Skript neměří zmatek. Nikdy neodvozujte identitu spisovatele ze stylu.

## Kontext výzkumu

Čtyři níže uvedená období shrnují vývoj s přibližnými hranicemi. Těchto devět pravidel je redakční heuristika a nebyla ověřena jako klasifikátor pro rok 2026.

- 2014–2018: Statistický výzkum autorství zkoumá stylistické variace napříč texty a žánry.
- 2019–2022: neurální generace motivuje nástroje jako GLTR k vizualizaci pravděpodobností tokenů.
- 2023–2024: Velký výzkum detekce jazykových modelů zkoumá pravděpodobnostní metody a zaujatost vůči některým autorům ve druhém jazyce.
- 2025–2026: rozsáhlé studie slovní zásoby a sdílené úkoly zkoumají měnící se použití a robustnost napříč modely a podmínkami textu.

## Seznam četby

1. Gehrmann, Strobelt a Rush, 2019, [GLTR](https://aclanthology.org/P19-3019/). Vizualizace pravděpodobnosti tokenu.
2. Liang et al., 2023, [Detektory GPT jsou zaujaté proti nerodilým anglickým autorům ](https://arxiv.org/abs/2304.02819). Důkaz zkreslení ve studovaných detektorech a vzorcích.
3. Mitchell a kol., 2023, [DetectGPT](https://arxiv.org/abs/2301.11305). Zakřivení pravděpodobnosti pro detekci.
4. Bao a kol., [Fast-DetectGPT](https://arxiv.org/abs/2310.05130), publikováno v ICLR 2024. Zakřivení podmíněné pravděpodobnosti.
5. Kobak et al., 2025, [Ponoření se do psaní pomocí LLM v biomedicínských publikacích prostřednictvím nadměrné slovní zásoby](https://pubmed.ncbi.nlm.nih.gov/40601754/). Změny slovní zásoby na úrovni populace.
6. Kestemont, 2014, [Function Words in Authorship Attribution](https://aclanthology.org/W14-0908/). Funkční slova a stylistická atribuce.
7. Redaktoři Wikipedie, [Znaky psaní AI](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Měnící se komunitní esej, nikoli recenzovaná studie.
8. [PAN 2026](https://pan.webis.de/clef26/pan26-web/generated-content-analysis.html), úloha Voight-Kampff. Hodnocení detekce za měnících se podmínek.
9. [Sborník SIGHUM LaTeCH-CLfL 2026](https://aclanthology.org/2026.latechclfl-1/). Výzkum v oblasti výpočetní analýzy literárních a jiných textů.
10. [Praktická zkouška textových detektorů generovaných umělou inteligencí pro velké jazykové modely](https://aclanthology.org/2025.findings-naacl.271/), 2025. Hodnocení neviditelných nastavení.
11. Juzek a Ward, 2025, [Nadužívání a zarovnání slov](https://arxiv.org/abs/2508.01930). Experiment s preferenčním učením a lexikálními volbami.

Výzkum na detektorech nepotvrzuje redakční pravidla ani práh 0,35.
