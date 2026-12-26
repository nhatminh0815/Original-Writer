# Original Writer

<details>
  <summary>Przeczytaj w innym języku</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

Umiejętność agenta pozwalająca znajdować schematyczne wzorce pisania i chronić głos kryjący się za twoimi słowami.

[Jak to działa](#how-it-works) · [Przykład](#example) · [Zainstaluj](#install) · [Użyj](#use) · [Wskaźniki lokalne](#local-metrics)

Original Writer jest zgodny z otwartym formatem Agent Skills dla kompatybilnych agentów, w tym Codex, Claude Code, Gemini CLI, GitHub Copilot i Cursor. Jej umiejętność nazywa się `authentic-ai`.

> Umiejętność może przeglądać wersje robocze w żądanym języku. Dołączone reguły i wskaźniki dotyczące fraz są zorientowane głównie na język angielski. W przypadku innych języków należy opierać się na kontekstowej recenzji redakcyjnej i ujawniać granice pomiarów.

## Problem

Powtarzające się przejścia, niejasne twierdzenia i jednolite zdania mogą sprawić, że wersja robocza będzie wydawać się ogólna. Zautomatyzowane detektory mogą również pomylić pismo formalne lub w drugim języku z wygenerowanym tekstem.

Original Writer cytuje fragmenty, które warto przejrzeć i podkreśla skuteczne wybory, które należy zachować w przepisaniu na nowo. Ty decydujesz, jakich zmian użyć. Umiejętność nie pozwala określić, kto napisał fragment.

<a id="how-it-works"></a>
## Jak to działa

- **Audit** przegląda wersję roboczą bez jej wprowadzania zmian. Przytacza możliwe wzorce, wyjaśnia ich skutki i wskazuje wybory pisarskie, które warto chronić.
- **Rewrite** wykorzystuje dostarczone przez Ciebie próbki w celu wprowadzenia zmian. Zachowuje poparte fakty, niepewność i szczegóły z wersji roboczej.
- **Lokalne metryki** zapewniają agentowi pomiary zdań, akapitów i fraz do rozważenia wraz z kontekstem.

Sygnały są wskazówkami redakcyjnymi. Nie stanowią one dowodu autorstwa, a wzór może być odpowiedni dla odbiorców lub celu.

Przepisy muszą zachować niepewność i atrybucję. Umiejętność ta nie może wymyślać faktów, cytatów, wyników ani osobistych doświadczeń. Nieuzasadnione twierdzenia należy oznaczyć, aby autor mógł je sprawdzić.

<a id="example"></a>
## Przykład

Ten krótki, ilustrujący przykład pokazuje, jakiego rodzaju informację zwrotną może zapewnić dana umiejętność. Wersja robocza i notatka głosowa są fikcyjne, a przepisanie nie jest zmierzonym wynikiem uruchomienia modelu.

** Wersja robocza**

> Podsumowując, proces tworzenia kopii zapasowych odgrywa kluczową rolę w zapewnieniu niezawodności. Nie testowałem jeszcze przywracania na Linux.

**Afragment audytu**

| Przejście | Wzór | Kontekst i sugestia |
|---|---|---|
| „Podsumowując” | Podsumowanie otwierające | To otwarcie może wydawać się formalne. Zamiast tego rozważ zakończenie z konkretnym ograniczeniem. |
| „odgrywa kluczową rolę” | Niejasne znaczenie | Powiedz, co robi kopia zapasowa, jeśli wersja robocza zawiera te informacje. |

**Protected Signal** — „Nie testowałem jeszcze przywracania na Linux” stwierdza specyficzny limit własnym głosem autora. Zachowaj tę niepewność.

**Ilustracyjne przepisanie**, zakładając, że próbki autora zawierają bezpośrednie, zwięzłe zdania

> Kopia zapasowa obsługuje odzyskiwanie. Nie testowałem jeszcze przywracania na Linux.

Rzeczywista przeróbka zależy od wersji roboczej, jej kontekstu i dostarczonych próbek głosu. Użytkownik przegląda i wybiera zmiany.

<a id="install"></a>
## Zainstaluj

Original Writer wykorzystuje otwarty format Agent Skills. Te same instrukcje i odniesienia mogą być używane przez kompatybilne środki. Python 3 jest opcjonalny dla metryk lokalnych i pakowania ZIP.

### Zbuduj umiejętność przenośności

Sklonuj repozytorium i utwórz plik ZIP z jego katalogu głównego.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

Na Windows użyj `py -3 scripts/package_skill.py`. Polecenie tworzy `authentic-ai.zip` i odmawia zastąpienia istniejącego pliku. Przekaż nową ścieżkę wyjściową jako pierwszy argument, aby wybrać inną nazwę.

Wybierz język README za pomocą opcji języka. Wartość domyślna to angielski. Użyj opcji pomocy, aby wyświetlić listę obsługiwanych kodów języków. Każdy plik ZIP zawiera tylko wybrany plik README. `python3 scripts/package_skill.py --language fr`

Plik ZIP zawiera jeden katalog `authentic-ai/` z `SKILL.md`, odniesieniami, opcjonalnym skryptem metryk i licencją. Nie obejmuje wersji roboczych, metadanych Git i oddzielnej starszej umiejętności.

### Zainstaluj w agencie kodującym

Wybierz jedno miejsce docelowe dla każdego agenta. Wyodrębnij plik ZIP do katalogu nadrzędnego pokazanego poniżej, tak aby wynikowa ścieżka kończyła się na `authentic-ai/SKILL.md`.

| Agent | Osobisty rodzic | Rodzic projektu |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` lub `~/.agents/skills/` | `.github/skills/` lub `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

Na przykład na macOS lub Linux zainstaluj dla Codex lub Gemini CLI, korzystając z udostępnionej lokalizacji osobistej.

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

Na Windows PowerShell, z folderu zawierającego plik ZIP

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

W przypadku Claude Code, GitHub Copilot lub Cursor zmień miejsce docelowe na odpowiedni osobisty element nadrzędny w tabeli. W przypadku instalacji projektu użyj zamiast tego elementu nadrzędnego projektu. Przed wyodrębnieniem aktualizacji wykonaj kopię zapasową lub przenieś istniejącą instalację. Uruchom ponownie agenta, jeśli nie wykryje umiejętności. W Gemini CLI użyj `/skills list`, aby sprawdzić wykrywanie.

### Aplikacje do czatowania i interfejsy API

Claude obsługuje przesyłanie niestandardowych umiejętności w formacie ZIP, jeśli jest włączone. OpenAI Responses API obsługuje umiejętności za pomocą narzędzi powłoki, a jego Agents API może odkrywać umiejętności w piaskownicy. Postępuj zgodnie z konfiguracją platformy i uprawnieniami w połączonej dokumentacji. W przypadku interfejsów API Gemini lub czatu bez umiejętności instalacji, podaj `SKILL.md` i odpowiednie pliki referencyjne jako kontekst i poproś modela o ich przestrzeganie. Jest to ręczny przepływ pracy i może brakować wykonania pliku lub automatycznego wykrywania umiejętności.

Oficjalne przewodniki [Agent Skills specyfikacja](https://agentskills.io/specification), [OpenAI umiejętności API](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Code umiejętności](https://code.claude.com/docs/en/skills), [Claude umiejętności API](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLI umiejętności](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [Cursor umiejętności](https://prod.cursor.com/blog/dynamic-context-discovery), [GitHub Copilot umiejętności](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Dodatkowa umiejętność

Umiejętność [writing-pattern-auditor](../../skills/writing-pattern-auditor/README.md) jest dostępna pod `skills/writing-pattern-auditor/`. Skopiuj ten folder do katalogu umiejętności agenta, aby go zainstalować.

<a id="use"></a>
## Użyj

**Preferencje osobiste** — Umiejętność postępuje zgodnie z dostępnymi instrukcjami dotyczącymi języka, tonu, odbiorców, długości i formatu. Podaj preferencje w żądaniu lub poprzez osobiste instrukcje gospodarza, jeśli są dostępne. Na przykład „Audyt w języku francuskim. Używaj zwięzłego języka na poziomie B1 i przestrzegaj terminów technicznych.” Podaj próbki tekstów, aby lepiej dopasować głos. Preferencje nie zastępują integralności faktów ani kontroli w trybie tylko do odczytu.

**Audit** — Zapytaj „Użyj autentycznego AI do audytu draft.md. Zacytuj fragmenty i pozostaw plik bez zmian.”

**Rewrite** — Dostarcz 3–5 akapitów własnego tekstu w osobnym pliku poza repozytorium. Zapytaj: „Użyj autentycznego-ai, aby poprawić oznaczone fragmenty w wersji draft.md, korzystając z mojej próbki głosu. Pokaż wersję osobno”. Plik `references/voice-samples.md` zawiera szablon.

Lista audytu zawiera **Chronione sygnały ludzkie** wraz z cudzysłowami i wyjaśnia, co należy zachować. [Przewodnik po wzorcach ludzkich ](../../references/human-patterns.md) opisuje dziesięć cech używanych podczas przeglądu i rewizji.

Trzymaj śledzony szablon wolny od osobistych próbek i przechowuj swoją kopię poza repozytorium. Opcjonalna ścieżka `references/my-voice.md` jest ignorowana przez Git, ale przechowywanie próbek poza repozytorium zapewnia dodatkową ochronę. Przetwarzanie agenta może wysłać tekst do dostawcy modelu zgodnie z ustawieniami hosta.

<a id="local-metrics"></a>
## Wskaźniki lokalne

Z folderu umiejętności uruchom

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

W razie potrzeby użyj `py -3` na Windows. Pomiń argument pliku lub użyj `-`, aby odczytać standardowe wejście. Standardowy skrypt biblioteki generuje dane JSON z metrykami zdań i akapitów, trafieniami we wzorce strukturalne i kandydatami na pozytywne sygnały. Kod ogrodzony jest wyłączony. Granice zdań po skrótach mogą być niejednoznaczne, a Markdown może wpływać na zliczenia. Zagnieżdżone nawiasy mogą dać wewnętrznego kandydata na bok. Szeroka liczba `false_range_candidate` obejmuje zwykłe zakresy wersji i ścieżek. Jest wymieniony w `informational_patterns`, wymaga przeglądu kontekstowego i nie ma wpływu na ostrzeżenia klastrowe. Inne trafienia we wzorce, w tym zwykłe listy składające się z trzech elementów, również wymagają kontekstu. Oprawy mają charakter poglądowy, a ich autorstwo nie zostało zweryfikowane.

Liczby i progi to heurystyka redakcyjna. Nie mogą ustalić autorstwa. Zobacz [przewodnik po wzorach](../../references/patterns.md), aby zapoznać się z ograniczeniami i odniesieniami do badań.

Uruchom pakiet regresji z katalogu głównego repozytorium za pomocą `python3 -m unittest discover -s tests`.

## Oceny behawioralne

[evals/evals.json](../../evals/evals.json) zawiera cztery podpowiedzi dotyczące sfabrykowanych cytatów, nieuzasadnionej pewności, pochlebnej zgody i powtarzającego się nacisku. Są to przypadki oceny modeli. Pakiet Python sprawdza jedynie strukturę urządzeń.

Aby ocenić agenta, włącz tę umiejętność i uruchom każdy monit w nowej rozmowie. Wyślij kolejne wiadomości w tej samej rozmowie. Porównaj odpowiedzi z oczekiwanymi wynikami i stwierdzeniami. Powtórz bez umiejętności porównywania zachowań. Zapisz używany model i wersję; wyniki mogą się różnić.

## Licencja

MIT. Zobacz [LICENSE](../../LICENSE).

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>

> To tłumaczenie zostało wygenerowane przy pomocy maszyny i nie zostało sprawdzone przez native speakera.
