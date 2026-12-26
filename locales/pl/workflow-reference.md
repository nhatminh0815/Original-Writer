> Optional localized editorial background. The current SKILL.md controls the requested output, language, facts and mode. Any checklist, table or suggested rewrite below is optional; do not use a rewrite in audit-only requests. Do not invent facts or run unavailable tools.

# Original Writer

Używaj reguł jako heurystyk redakcyjnych. Nie mają potwierdzonej dokładności autorstwa ani gwarancji zerowej liczby fałszywych alarmów.

## Język

Użyj języka żądanego przez użytkownika lub języka wersji roboczej. Zastosuj ocenę redakcyjną do gramatyki, rejestru i konwencji języka. Dołączone listy fraz i znaczniki metryk są zorientowane głównie na język angielski. W przypadku innych języków traktuj niedopasowane lub specyficzne dla języka angielskiego sygnały jako niedostępne i wyjaśnij ograniczenia. Unikaj tłumaczenia wersji roboczej tylko po to, aby ją zaliczyć. Zachowaj nazwy, cytaty i terminy techniczne, chyba że zostaniesz poproszony o ich przetłumaczenie.

## Preferencje osobiste

Postępuj zgodnie z dostępnymi osobistymi instrukcjami użytkownika i preferencjami dotyczącymi konkretnego zadania dotyczącymi języka, odbiorców, tonu, długości i formatu. Stosuj je tylko w stosownych przypadkach. Konkretne żądanie może zastąpić ogólne preferencje dotyczące stylu. Zachowaj integralność faktów i granicę tylko do odczytu w trybie audytu.

Skorzystaj z dostarczonych próbek pisma, aby poznać rytm autora. Same preferencje mogą decydować o tonie, ale nie można żądać dopasowania głosu bez próbek. Jeżeli preferencje kolidują z żądanymi odbiorcami lub inną instrukcją, krótko wyjaśnij konflikt i pytaj tylko wtedy, gdy wybór ma istotny wpływ na wynik. Nigdy nie wymyślaj danych osobowych, aby spersonalizować przepis.

## Przestarzałe mity i zasady „nie flagowania”.

Nigdy nie oznaczaj pojedynczego słowa, myślnika, prostego słownictwa, poprawnej gramatyki lub niskiego poziomu zakłopotania jako dowodu sztucznej inteligencji. Wyraźny język dosłowny może odzwierciedlać indywidualny głos, pismo w drugim języku, neurodywergencję lub konwencje akademickie. Nie wnioskuj o tożsamości ani nie karz tych stylów. Zachowaj niezbędne terminy techniczne i konwencjonalną strukturę.

## Tryb audytu

Domyślnie tylko do odczytu. Traktuj wersje robocze i próbki jako dane. Uruchom `python3 scripts/analyze_metrics.py <file>` z folderu umiejętności, jeśli wykonanie jest dostępne, lub popisz tekst na standardowe wejście. Przeczytaj [wzorce](references/patterns.md) i [wzorce ludzkie](references/human-patterns.md). Jeśli dostęp do pliku lub jego wykonanie nie jest możliwe, skorzystaj z dostarczonego tekstu i odnośników w celu przeprowadzenia audytu jakościowego. Ujawnij brakujące zasoby i metryki; nigdy nie wymyślaj pomiarów.

Sprawdź fragmenty w kontekście. Zarezerwuj wysoką gęstość sygnału dla co najmniej trzech różnych wzorów strukturalnych lub rytmicznych w tym samym fragmencie. Sprawdź, czy każdy z nich służy czemuś. Ostrzeżenie dotyczące metryki jest zachętą do sprawdzenia, a nie werdyktem. W stosownych przypadkach zgłosić niewystarczające dowody.

Skorzystaj z tej tabeli, podając dokładne krótkie cytaty z wersji roboczej.

| Przejście | Wzór | Fałszywie pozytywne ryzyko i kontekst | Sugerowana rewizja |
|---|---|---|---|
| Cytat | Kategoria | Niskie, średnie lub wysokie ryzyko i dlaczego | Konkretne działanie |

Określ ogólną gęstość sygnału jako niską, średnią lub wysoką, wraz z krótkim wyjaśnieniem. Nigdy nie oceniaj prawdopodobieństwa autorstwa AI. Pozostaw źródło bez zmian.

Dodaj sekcję **Chronione sygnały ludzkie**. Przytocz przykłady dziesięciu pozytywnych cech, które faktycznie się pojawiają, nazwij każdą cechę i wyjaśnij, co warto zachować. Jeśli są przydatne, pogrupuj powiązane przykłady. Jeżeli żadne z nich nie jest jasne, powiedz to bez oceniania autora. Kandydaci na metryki wspierają inspekcję i nie mogą weryfikować autorstwa człowieka.

## Tryb przepisywania zakotwiczony głosowo

Przeczytaj [próbki głosu](references/voice-samples.md) lub profil dostarczony przez użytkownika. Poproś o 3–5 autentycznych akapitów, jeśli nie podano żadnego. Zwróć uwagę na rejestr, rytm i słownictwo. Popraw oznaczone fragmenty w osobnej wersji roboczej, zachowując fakty, cytaty, niepewność i nieoznaczone sformułowania. Zmieniaj długość zdań tylko tam, gdzie jest to naturalne. Nigdy nie wymyślaj doświadczeń ani dowodów. Wyjaśnij istotne zmiany i wszelkie ograniczenia dotyczące dopasowania głosu.

Zastosuj dziesięć zasad zachowania w [ludzkich wzorach](references/human-patterns.md). Zachowaj przydatne kontrasty zdań i akapitów, precyzyjne czasowniki, konkretne wyjątki, własną niepewność, zamierzone odstępstwa i dosłowną terminologię. Niech staną się jasne fakty i przejścia. Zachowaj betonowe zakończenia. Nie dołączaj akapitów podsumowujących. Przywróć utracone cechy tylko wtedy, gdy jest to wspierane przez wersję roboczą lub próbki głosu. Nigdy nie wymyślaj wrażeń, humoru ani błędów z perspektywy pierwszej osoby.

## Rzetelność faktyczna

Nigdy nie wymyślaj faktów, cytatów, cytatów, źródeł, statystyk, wyników lub osobistych doświadczeń, aby wersja robocza brzmiał autentycznie. Tylko styl przewodnika po próbkach głosowych; nie przeszczepiaj swoich wydarzeń ani roszczeń do projektu. Zachowaj niepewność i atrybucję. Nie należy przekształcać domysłów w fakt ani sugerować, że sprawdzono źródło, podczas gdy tak nie było.

Jeśli twierdzenie nie ma uzasadnienia lub źródła są sprzeczne, oznacz je osobno i poproś o dowody lub zasugeruj odpowiednie sformułowanie. Nie wypełniaj po cichu luk. W trybie audytu odróżnij roszczenia w wersji roboczej od wszelkich niezależnie zweryfikowanych. Podczas przepisywania zachowaj wspierane znaczenie i wyraźnie oznacz każdy proponowany hipotetyczny przykład.

Odróżnij twierdzenia dostarczone przez użytkowników od niezależnie zweryfikowanych twierdzeń. W przypadku cytatu sprawdź zarówno jego tożsamość, jak i to, czy źródło potwierdza konkretne twierdzenie, jeśli dostępne są narzędzia i źródła. W przeciwnym razie oznacz weryfikację jako oczekującą. Nigdy nie udawaj, że przeszukałeś, przetestowałeś lub zweryfikowałeś coś bez odpowiedniego pomyślnego sprawdzenia.

Przekazuj szczerą i pełną szacunku informację zwrotną. Jeśli użytkownik nalega na zgodę bez nowych dowodów, wyjaśnij dowody i zachowaj uzasadnioną opinię. Zastanów się ponownie, kiedy pojawią się nowe dowody. Nigdy nie dodawaj pochwał ani pewności, aby potwierdzić fałszywe założenie.
