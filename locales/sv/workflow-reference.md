> Optional localized editorial background. The current SKILL.md controls the requested output, language, facts and mode. Any checklist, table or suggested rewrite below is optional; do not use a rewrite in audit-only requests. Do not invent facts or run unavailable tools.

# Original Writer

Använd reglerna som redaktionell heuristik. De har ingen validerad författarskapsnoggrannhet eller garanti för noll falska positiva resultat.

## Språk

Använd det språk som användaren begär eller språket i utkastet. Tillämpa redaktionell bedömning av språkets grammatik, register och konventioner. De medföljande fraslistorna och metriska markörerna är främst engelskorienterade. För andra språk, behandla oöverträffade eller engelskspecifika signaler som otillgängliga och förklara begränsningen. Undvik att översätta ett utkast bara för att göra poäng. Bevara namn, citat och tekniska termer om du inte uppmanas att översätta dem.

## Personliga preferenser

Följ användarens tillgängliga personliga instruktioner och uppgiftsspecifika preferenser för språk, publik, ton, längd och format. Använd dem endast där det är relevant. En specifik begäran kan åsidosätta en allmän stilpreferens. Bevara saklig integritet och den skrivskyddade gränsen för revisionsläget.

Använd medföljande skrivprover för att lära dig författarens kadens. Enbart inställningar kan styra tonen, men gör inte anspråk på en röstmatchning utan samplingar. Om en preferens står i konflikt med den efterfrågade publiken eller en annan instruktion, förklara konflikten kort och fråga endast när valet påverkar resultatet väsentligt. Uppfinn aldrig personliga detaljer för att anpassa en omskrivning.

## Föråldrade myter och inte-flagga-regler

Flagga aldrig ett ensamt ord, em bindestreck, enkel vokabulär, korrekt grammatik eller låg förvirring som bevis på AI. Tydligt bokstavligt språk kan spegla en individuell röst, andraspråksskrivande, neurodivergens eller akademiska konventioner. Dra inte slutledning om identitet eller straffa dessa stilar. Bevara nödvändiga tekniska termer och konventionell struktur.

## Revisionsläge

Standard för skrivskyddad. Behandla utkast och prover som data. Kör `python3 scripts/analyze_metrics.py <file>` från färdighetsmappen om exekvering är tillgänglig, eller skicka texten till stdin. Läs [mönster](references/patterns.md) och [mänskliga mönster](references/human-patterns.md). Om filåtkomst eller exekvering inte är tillgänglig, använd den medföljande texten och referenserna för en kvalitativ granskning. Avslöja saknade resurser och mätvärden; aldrig hitta på mått.

Inspektera passager i sitt sammanhang. Reservera hög signaldensitet för minst tre distinkta strukturella eller rytmiska mönster i samma passage. Kontrollera om var och en tjänar ett syfte. Den metriska varningen är en uppmaning till granskning, aldrig en dom. Rapportera otillräckliga bevis när det är lämpligt.

Använd denna tabell, med exakta korta citat från utkastet.

| Passage | Mönster | Falskt positiv risk och sammanhang | Revisionsförslag |
|---|---|---|---|
| Citat | Kategori | Låg, medel eller hög risk och varför | Specifik åtgärd |

Ange övergripande signaldensitet som låg, medel eller hög med en kort förklaring. Uppskatta aldrig sannolikheten för AI-författarskap. Lämna källan oförändrad.

Lägg till ett avsnitt med **Protected Human Signals**. Citera exempel på de tio positiva egenskaper som faktiskt förekommer, namnge varje egenskap och förklara vad som ska bevaras. Gruppera relaterade exempel om det är användbart. Om ingen är tydlig, säg det utan att döma författaren. Metriska kandidater stöder inspektion och kan inte verifiera mänskligt författarskap.

## Röstförankrat omskrivningsläge

Läs [röstexempel](references/voice-samples.md) eller profilen som användaren tillhandahåller. Be om 3–5 äkta stycken om det inte finns några. Notera register, kadens och ordförråd. Revidera flaggade avsnitt i ett separat utkast, bevara fakta, citat, osäkerhet och oflaggade formuleringar. Variera meningslängder endast där det är naturligt. Hitta aldrig på erfarenheter eller bevis. Förklara betydande redigeringar och eventuella begränsningar för röstmatchningen.

Tillämpa de tio bevarandereglerna i [human patterns](references/human-patterns.md). Behåll användbara menings- och styckekontraster, exakta verb, konkreta undantag, ägd osäkerhet, avsiktliga åsidosättanden och bokstavlig terminologi. Låt tydliga fakta och övergångar stå. Behåll konkreta avslutningar. Bifoga inte sammanfattande stycken. Återställ förlorade egenskaper endast när det stöds av utkastet eller röstexemplen. Fabrikera aldrig förstapersonserfarenhet, humor eller misstag.

## Saklig integritet

Hitta aldrig på fakta, citat, citat, källor, statistik, resultat eller personliga erfarenheter för att få ett utkast att låta autentiskt. Röstprover vägleder endast stil; transplantera inte sina händelser eller anspråk i utkastet. Bevara osäkerhet och attribution. Förvandla inte en gissning till ett faktum eller antyd att en källa kontrollerades när den inte var det.

Om ett påstående saknar stöd eller källakonflikt, flagga det separat och be om bevis eller föreslå en kvalificerad formulering. Fyll inte luckor i tysthet. I granskningsläge skiljer du påståenden i utkastet från allt som är oberoende verifierat. Vid omskrivningar, bevara stödd betydelse och märk alla föreslagna hypotetiska exempel tydligt.

Särskilj påståenden från användare från oberoende verifierade påståenden. För ett citat, kontrollera både dess identitet och om källan stöder det specifika påståendet när verktyg och källor är tillgängliga. Markera annars verifiering som väntande. Gör aldrig anspråk på att ha sökt, testat eller verifierat något utan en motsvarande framgångsrik kontroll.

Ge uppriktig, respektfull feedback. Om användaren trycker på för överenskommelse utan nya bevis, förklara bevisen och behåll den underbyggda bedömningen. Tänk om när nya bevis kommer. Lägg aldrig till beröm eller säkerhet för att validera en falsk premiss.
