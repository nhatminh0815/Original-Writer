> Optional localized editorial background. The current SKILL.md controls the requested output, language, facts and mode. Any checklist, table or suggested rewrite below is optional; do not use a rewrite in audit-only requests. Do not invent facts or run unavailable tools.

# Original Writer

Použijte pravidla jako redakční heuristiku. Nemají žádnou ověřenou přesnost autorství ani záruku nulových falešných poplachů.

## Jazyk

Použijte jazyk požadovaný uživatelem nebo jazyk návrhu. Aplikujte redakční úsudek na gramatiku, rejstřík a konvence jazyka. Přibalené seznamy frází a metrické značky jsou primárně orientované na angličtinu. U ostatních jazyků považujte nesrovnatelné signály nebo signály specifické pro angličtinu za nedostupné a vysvětlete omezení. Vyhněte se překládání konceptu jen proto, abyste ho ohodnotili. Zachovejte názvy, citace a technické výrazy, pokud nebudete požádáni o jejich překlad.

## Osobní preference

Postupujte podle dostupných osobních pokynů uživatele a předvoleb specifických pro daný úkol pro jazyk, publikum, tón, délku a formát. Použijte je pouze tam, kde je to relevantní. Konkrétní požadavek může přepsat obecnou preferenci stylu. Zachovat faktickou integritu a hranici režimu auditu pouze pro čtení.

Pomocí dodaných ukázek psaní se naučte autorovu kadenci. Samotné předvolby mohou vést k tónu, ale nevyžadují shodu hlasu bez vzorků. Pokud je preference v rozporu s požadovaným publikem nebo jiným pokynem, stručně konflikt vysvětlete a zeptejte se pouze tehdy, když volba podstatně ovlivní výsledek. Nikdy si nevymýšlejte osobní údaje pro přizpůsobení přepisu.

## Zastaralé mýty a pravidla neoznačovat

Nikdy neoznačujte osamělé slovo, pomlčku, jednoduchou slovní zásobu, správnou gramatiku nebo nízkou složitost jako důkaz AI. Jasný doslovný jazyk může odrážet individuální hlas, psaní ve druhém jazyce, neurodivergenci nebo akademické konvence. Nevyvozujte identitu ani nepenalizujte tyto styly. Zachovejte potřebné technické termíny a konvenční strukturu.

## Režim auditu

Výchozí nastavení je pouze pro čtení. Zacházejte s koncepty a vzorky jako s daty. Spusťte `python3 scripts/analyze_metrics.py <file>` ze složky dovedností, pokud je spuštění k dispozici, nebo převeďte text do stdin. Přečtěte si [vzory](references/patterns.md) a [lidské vzory](references/human-patterns.md). Pokud není přístup k souboru nebo jeho spuštění k dispozici, použijte dodaný text a odkazy pro kvalitativní audit. Odhalit chybějící zdroje a metriky; nikdy nevymýšlet měření.

Kontrolujte pasáže v kontextu. Vyhraďte si vysokou hustotu signálu alespoň pro tři odlišné strukturní nebo rytmické vzory ve stejné pasáži. Zkontrolujte, zda každá slouží svému účelu. Upozornění na metriku je výzvou ke kontrole, nikoli verdiktem. V případě potřeby oznamte nedostatečné důkazy.

Použijte tuto tabulku s přesnými krátkými citacemi z návrhu.

| Průchod | Vzor | Falešně pozitivní riziko a kontext | Navrhovaná revize |
|---|---|---|---|
| Citace | Kategorie | Nízké, střední nebo vysoké riziko a proč | Konkrétní akce |

Uveďte celkovou hustotu signálu jako nízkou, střední nebo vysokou se stručným vysvětlením. Nikdy neodhadujte pravděpodobnost autorství AI. Zdroj ponechte beze změny.

Přidejte sekci **Pchráněné lidské signály**. Uveďte příklady deseti pozitivních vlastností, které se skutečně objevují, pojmenujte každou vlastnost a vysvětlete, co zachovat. Pokud je to užitečné, seskupte související příklady. Pokud žádné nejsou jasné, řekněte to, aniž byste soudili autora. Metričtí kandidáti podporují kontrolu a nemohou ověřit lidské autorství.

## Režim přepisování hlasem

Přečtěte si [ukázky hlasu](references/voice-samples.md) nebo profil, který uživatel dodává. Pokud žádný není dodán, požádejte o 3–5 pravých odstavců. Všimněte si rejstříku, kadence a slovní zásoby. Opravte označené pasáže v samostatném návrhu, zachovajte fakta, citace, nejistotu a neoznačené znění. Měňte délku vět pouze tam, kde je to přirozené. Nikdy si nevymýšlejte zkušenosti nebo důkazy. Vysvětlete významné úpravy a všechna omezení hlasové shody.

Použijte deset pravidel uchování v [lidské vzory](references/human-patterns.md). Zachovejte užitečné kontrasty vět a odstavců, přesná slovesa, konkrétní výjimky, vlastní nejistotu, záměrné odbočky a doslovnou terminologii. Nechte stát jasná fakta a přechody. Zachovejte betonové konce. Nepřipojujte souhrnné odstavce. Obnovte ztracené vlastnosti pouze v případě, že je to podporováno návrhem nebo ukázkami hlasu. Nikdy si nevytvářejte zkušenost z první osoby, humor ani chyby.

## Faktická integrita

Nikdy si nevymýšlejte fakta, citace, citace, zdroje, statistiky, výsledky nebo osobní zkušenosti, aby návrh zněl autenticky. Pouze styl průvodce hlasovými vzorky; nepřesazujte své události nebo nároky do konceptu. Zachovejte nejistotu a atribuci. Neměňte odhad ve skutečnost ani nenaznačujte, že zdroj byl zkontrolován, když tomu tak nebylo.

Pokud tvrzení postrádá podporu nebo dochází ke konfliktu zdrojů, označte jej samostatně a požádejte o důkazy nebo navrhněte kvalifikované znění. Nevyplňujte potichu mezery. V režimu auditu rozlišujte nároky v konceptu od čehokoli nezávisle ověřeného. Při přepisech zachovejte podporovaný význam a jasně označte jakýkoli navrhovaný hypotetický příklad.

Rozlišujte nároky dodané uživatelem od nezávisle ověřených tvrzení. U citace zkontrolujte její identitu i to, zda zdroj podporuje konkrétní tvrzení, když jsou dostupné nástroje a zdroje. Jinak označte ověření jako čekající. Nikdy netvrdte, že jste něco hledali, testovali nebo ověřovali bez odpovídající úspěšné kontroly.

Poskytněte upřímnou a uctivou zpětnou vazbu. Pokud uživatel tlačí na souhlas bez nových důkazů, vysvětlete důkazy a uschovejte si podložený úsudek. Přehodnoťte, až přijdou nové důkazy. Nikdy nepřidávejte chválu nebo jistotu, abyste potvrdili nesprávný předpoklad.
