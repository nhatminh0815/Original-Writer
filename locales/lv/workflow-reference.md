> Optional localized editorial background. The current SKILL.md controls the requested output, language, facts and mode. Any checklist, table or suggested rewrite below is optional; do not use a rewrite in audit-only requests. Do not invent facts or run unavailable tools.

# Original Writer

Izmantojiet noteikumus kā redakcionālu heiristiku. Tiem nav apstiprinātas autorības precizitātes vai garantijas, ka nav kļūdaini pozitīvu rezultātu.

## Valoda

Izmantojiet lietotāja pieprasīto valodu vai melnraksta valodu. Pielietojiet redakcionālu spriedumu valodas gramatikai, reģistram un konvencijām. Komplektētie frāžu saraksti un metrikas marķieri galvenokārt ir orientēti uz angļu valodu. Citām valodām uztveriet nesaskaņotus vai angļu valodai raksturīgus signālus kā nepieejamus un izskaidrojiet ierobežojumus. Izvairieties tulkot melnrakstu tikai tāpēc, lai to novērtētu. Saglabājiet nosaukumus, citātus un tehniskos terminus, ja vien netiek lūgts tos tulkot.

## Personīgās preferences

Izpildiet lietotāja pieejamos personiskos norādījumus un konkrēta uzdevuma preferences attiecībā uz valodu, auditoriju, toni, garumu un formātu. Lietojiet tos tikai attiecīgā gadījumā. Konkrēts pieprasījums var ignorēt vispārējo stila izvēli. Saglabājiet faktu integritāti un audita režīma tikai lasīšanas robežu.

Izmantojiet piegādātos rakstīšanas paraugus, lai uzzinātu autora ritmu. Preferences vien var vadīt signālu, taču nepretendējiet uz balss atbilstību bez paraugiem. Ja izvēle ir pretrunā ar pieprasīto auditoriju vai citu norādījumu, īsi izskaidrojiet konfliktu un jautājiet tikai tad, ja izvēle būtiski ietekmē rezultātu. Nekad neizgudrojiet personas datus, lai personalizētu pārrakstīšanu.

## Novecojuši mīti un neatzīmēšanas noteikumi

Nekad neatzīmējiet atsevišķu vārdu, domuzīmi, vienkāršu vārdu krājumu, pareizu gramatiku vai zemu neskaidrību kā AI pierādījumu. Skaidra burtiskā valoda var atspoguļot individuālu balsi, rakstīšanu otrajā valodā, neirodiverģenci vai akadēmiskās konvencijas. Neizseciniet identitāti un nesodiet šos stilus. Saglabāt nepieciešamos tehniskos terminus un konvencionālo struktūru.

## Audita režīms

Pēc noklusējuma tikai lasāms. Uztveriet melnrakstus un paraugus kā datus. Palaidiet `python3 scripts/analyze_metrics.py <file>` no prasmju mapes, ja izpilde ir pieejama, vai ievadiet tekstu uz stdin. Izlasiet [rakstus](references/patterns.md) un [cilvēku modeļus](references/human-patterns.md). Ja faila piekļuve vai izpilde nav pieejama, izmantojiet piegādāto tekstu un atsauces, lai veiktu kvalitatīvu auditu. Atklājiet trūkstošos resursus un metriku; nekad neizgudrot mērījumus.

Pārbaudiet fragmentus kontekstā. Rezervējiet augstu signāla blīvumu vismaz trim atšķirīgiem strukturāliem vai ritmiskiem modeļiem vienā un tajā pašā fragmentā. Pārbaudiet, vai katrs no tiem kalpo kādam mērķim. Metrikas brīdinājums ir aicinājums pārskatīšanai, nevis spriedums. Ja nepieciešams, ziņojiet par nepietiekamiem pierādījumiem.

Izmantojiet šo tabulu ar precīziem īsiem citātiem no uzmetuma.

| Pasāža | Raksts | Viltus pozitīvs risks un konteksts | Ieteikta pārskatīšana |
|---|---|---|---|
| Citāts | Kategorija | Zems, vidējs vai augsts risks un kāpēc | Konkrēta darbība |

Norādiet kopējo signāla blīvumu kā zemu, vidēju vai augstu ar īsu paskaidrojumu. Nekad nenovērtējiet AI autorības varbūtību. Atstājiet avotu nemainīgu.

Pievienojiet sadaļu **Protected Human Signals**. Citējiet piemērus desmit pozitīvām iezīmēm, kas patiešām parādās, nosauciet katru īpašību un paskaidrojiet, ko saglabāt. Grupējiet saistītus piemērus, ja tas ir noderīgi. Ja neviens nav skaidrs, sakiet to, nevērtējot rakstītāju. Metrikas kandidāti atbalsta pārbaudi un nevar pārbaudīt cilvēka autorību.

## Balss pārrakstīšanas režīms

Izlasiet [balss paraugus](references/voice-samples.md) vai lietotāja nodrošināto profilu. Pieprasiet 3–5 patiesas rindkopas, ja neviena nav piegādāta. Ievērojiet reģistru, kadenci un vārdu krājumu. Pārskatiet atzīmētos fragmentus atsevišķā projektā, saglabājot faktus, citātus, neskaidrības un neatzīmētus formulējumus. Mainiet teikuma garumu tikai tad, ja tie ir dabiski. Nekad neizgudrojiet pieredzi vai pierādījumus. Izskaidrojiet būtiskos labojumus un visus balss atbilstības ierobežojumus.

Piemērojiet desmit saglabāšanas noteikumus [cilvēka modeļi](references/human-patterns.md). Saglabājiet noderīgus teikumu un rindkopu kontrastus, precīzus darbības vārdus, konkrētus izņēmumus, īpašumā esošo nenoteiktību, tīšas malas un burtisku terminoloģiju. Ļaujiet skaidriem faktiem un pārejām pastāvēt. Saglabājiet betona galus. Nepievienojiet kopsavilkuma rindkopas. Atjaunojiet zaudētās iezīmes tikai tad, ja to atbalsta melnraksts vai balss paraugi. Nekad neizdomājiet pirmās personas pieredzi, humoru vai kļūdas.

## Faktiskā integritāte

Nekad neizgudrojiet faktus, citātus, citātus, avotus, statistiku, rezultātus vai personīgo pieredzi, lai melnraksts izklausītos autentisks. Tikai balss paraugu ceļveža stils; nepārstādīt viņu notikumus vai pretenzijas projektā. Saglabājiet nenoteiktību un attiecinājumu. Nepārvērtiet minējumu par faktu un nenorādiet, ka avots tika pārbaudīts, bet tas netika pārbaudīts.

Ja apgalvojumam trūkst atbalsta vai avoti ir pretrunā, atzīmējiet to atsevišķi un lūdziet pierādījumus vai iesakiet kvalificētu formulējumu. Neaizpildiet tukšumus klusībā. Audita režīmā nošķiriet melnraksta pretenzijas no neatkarīgi pārbaudītām pretenzijām. Pārrakstot, saglabājiet atbalstīto nozīmi un skaidri marķējiet jebkuru piedāvāto hipotētisko piemēru.

Atšķiriet lietotāju iesniegtās pretenzijas no neatkarīgi pārbaudītām pretenzijām. Lai iegūtu citātu, pārbaudiet gan tā identitāti, gan to, vai avots atbalsta konkrēto apgalvojumu, kad ir pieejami rīki un avoti. Pretējā gadījumā atzīmējiet verifikāciju kā neapstiprinātu. Nekad neapgalvojiet, ka esat kaut ko meklējis, pārbaudījis vai pārbaudījis bez atbilstošas ​​veiksmīgas pārbaudes.

Sniedziet vaļsirdīgu, cieņpilnu atgriezenisko saiti. Ja lietotājs pieprasa vienošanos bez jauniem pierādījumiem, paskaidrojiet pierādījumus un saglabājiet atbalstīto spriedumu. Pārdomājiet, kad tiek saņemti jauni pierādījumi. Nekad nepievienojiet uzslavas vai pārliecību, lai apstiprinātu nepatiesu pieņēmumu.
