# E3.5 — pełna relacja krokowa i ciągłość wydań

2026-10-30. Wykonanie po zgodzie U „zrob comit(y) a potem D1 tak, wykonaj”. Najpierw zapisano wcześniejsze prace w `04485cc`, następnie przyjętą korektę gwarancji DEC-PRO-017 i jej niezależny przegląd w `36819a0`. **Poniższe jest dostawą techniczną relacji krokowej; E3 jako całość pozostaje nieukończone i nieodebrane.**

## Wynik dla operatora

Ten sam generator obejmuje teraz wszystkie 28 przejść: tworzenie i poprawianie produktów, zgodę na zmianę, przepięcie zależności, pytania, przegląd i kolejne wydania. Potwierdzono m.in. przebieg: odbiór wydania 1 → wycofanie zależności → obowiązkowe wydanie 2 → rozliczenie zależnego produktu i uwag → drugi odbiór. Pierwszy rekord odbioru pozostaje identyczny. Osobny przebieg pokazuje wznowienie odłożonego produktu po odbiorze i obowiązkowe W06.

Korzyść jest techniczna: brakująca wcześniej translacja 17 przejść nie jest już powodem pominięcia tych sytuacji w przyszłym badaniu. To nadal nie pomiar wygody obsługi, kosztu procesu ani gwarancja sukcesu projektu.

## Co wykonano i jak sprawdzono

- `tla_process.py` rozszerza istniejący kompilator wyrażeń. Guard, from/to, aktorzy, skutki, argumenty, helper i obserwatory pochodzą z YAML. Nie wywołuje E2 ani wyroczni podczas generowania. Rozpoznane opisy semantyki i schematy mają jawną kontrolę; nieobsługiwane rozszerzenie daje odmowę generowania.
- Graf `depends_on`, predecessor, scope, historia wydań i kolejka pytań są danymi stanu, a nie stałymi pierwszego wycinka. T14 korzysta z zależnych z pre; cykl sprawdzany jest w całym grafie. W03/W05 wykonują wskazaną regułę P00 z jej aktorem, guard i wymaganiami dowodu.
- Osobny autor przygotował [wyrocznię](E3-05-WYROCZNIA.md): literalny Init, 28 pełnych ręcznych następników, 148 odmów oraz niezależną relację. Nie importował generatora ani wykonawcy do obliczania oczekiwań. Odczyt adaptera danych i poprawki wyroczni po R są jawnie opisane.
- Zapisany RED rzeczywiście odmówił obsługi pełnej relacji. Po implementacji testy porównują pełny świat i records, a następnie rzeczywiste TLC, E2 i wyrocznię. W późniejszym przeglądzie dodano 42 przypadki wejść, dodatni przypadek ID pytania `none` oraz 23 osobne pełne oczekiwania błędnych wyników mutantów; nie przypisujemy ich wcześniejszemu zamrożeniu.

## Wyniki dostawy

Autorski przebieg `scripts/run_e3_process.py`: **15 testów passed, 72 zakończone uruchomienia TLC**; 80,14 s końcowego polecenia z kompaktowym zapisem w środowisku autora. JAR wydania 1.7.4 przypięty SHA-256; rzeczywisty banner TLC to 2.19, rev. 5a47802. Nie instalowano ani nie aktualizowano narzędzi.

| Kontrola | Wynik / zakres |
|---|---|
| Pełne następstwa | 28 dodatnich przypadków, po jednym dla każdego ID; pełna rama świata i records |
| Odmowy | 103 odmowy roli/from/pending/dowodu oraz 45 izolacji guard; dokładne przyczyny, nie samo enabled=false |
| WIT i pokrycie | WIT1–WIT5 oraz dwa wcześniejsze scenariusze E2: 213 kroków, wszystkie 28 ID; wykonanie w TLC od Init, bez wstrzykiwania następnych stanów |
| Dodatkowe ścieżki | Wycofanie po odbiorze: 39 kroków; odebrane deferred → T10 → W06: 36 kroków; pełna zgodność z E2 i wyrocznią |
| Granice | T05/T06 do wersji 4, P00/T12/W03/W05 ponad 3 pytania, W06 do wydania 3: pełny legalny kandydat i jawna Boundary; pierwotne wejście E2 niezmienne |
| Kontrole danych | Wszystkie 28 ID przemianowane ze wszystkimi odwołaniami; zmieniona topologia; pusty scope; jawne None jako odpowiedź general; [] findings; zmienione actor/guard/effects przywołanej reguły P00 |
| Dodatkowe izolacje | Późny blocker open/asked przed W04, resolved/deferred; cykl, typ, duplikat i krawędź w T14; zależności W07; zmiana spoza scope; priorytet i age pytań |
| Mutanty krokowe | 23/23: dokładnie wskazane 9 naruszeń Availability i 14 Successor; 22 błędne pełne następniki odtworzone i porównane z osobną wyrocznią oraz E2, jeden mutant poprawnego kroku daje oczekiwaną odmowę guard |
| Monitory historii | Osobne VerifiedHistory, ApprovedHistory, ReviewedHistory, AcceptedImmutable, RejectionBudget; pięć kontroli bazowych i pięć właściwych kontrprzykładów, bez Availability/Successor mogących je zasłonić |

Łącznie TLC ma 44 oczekiwane wyniki passed i 28 oczekiwanych naruszeń niezmiennika. To suma różnych prób, nie liczba unikalnych modeli: część mutacji kroku badana jest ponownie osobnym monitorem historii. Nie sumujemy 925 odwiedzonych stanów różnych uprzęży jako wielkości pełnego grafu procesu.

Kontrole historyczne zaczynają z pustą historią przy Init. Odrzucenia liczone są według ID/wersja, przeglądy według numeru wydania. ReviewedHistory sprawdza również przypadek odbioru wydania 2 bez jego przeglądu, choć wydanie 1 zostało przejrzane. Bazowe kontrole mutantów naruszających bramkę kończą się na legalnej odmowie; mutant wykonuje dodatkowy niedozwolony w bazie krok. Nie nazywamy tej odmowy zakleszczeniem.

Pełna regresja repozytorium: **529 passed w 651,52 s**. Niezależny R: **80 passed w 426,99 s**, w tym 15 nowych testów i 65 regresyjnych; osobno 72 TLC nowej relacji oraz 82 TLC wcześniejszych wycinków. R-01–06 zamknięte, źródła przed i po niezależnym wykonaniu identyczne.

## Recenzja i korekty

[Recenzja wykonania](reviews/E3-05-WYKONANIE-2026-10-30.md) rozlicza R-01–06. Znalezione błędy były poprawiane przed dostawą: adapter odróżnia brak pola od pustej wartości; schemat nie może milcząco ignorować nowej zmiennej; wyrocznia nie myli braku wejścia z false ani fragmentu napisu z rolą; checks_ok poza e daje jawną odmowę zamiast użycia flagi innego produktu; wymagania dowodu P00 obejmują także jego efekty. Mutantom przypisano konkretne kontrole i wykonano ich błędne następniki.

W trakcie rozwoju mutant W04 zapisujący string `none` zamiast mapy powodował błąd typów porównania TLC. Nie zaliczono go jako wykrytego naruszenia: finalna próba używa `snapshot({})`, z osobnym oczekiwaniem pustej mapy i rzeczywistym kontrprzykładem Successor. Błędy narzędzia z okresu implementacji nie są dowodami właściwości.

## Odtworzenie i dowody

```sh
.venv/bin/python scripts/run_e3_process.py --output artifacts/e3-05/reproduction
.venv/bin/python scripts/check_model.py
```

Katalog wyjściowy musi być nowy. Testy używają istniejącego toolchainu z `tools/tla-toolchain.json`; lokalne RMI wymaga odpowiednich uprawnień. Nie edytować źródeł w czasie wykonania. Runner zachowuje pytest.log/XML, skompresowane logi i wyniki poszczególnych prób oraz SHA-256 źródeł i materiału. Po udanym badaniu usuwa własny nowo utworzony katalog prób z odtwarzalnymi modułami/config i dumpami; przy niepowodzeniu lub `--keep-raw` zachowuje go do diagnostyki. Kontrprzykłady pozostają w logach TLC. [Manifest dostawy](../tla/e3-05/manifest.json) wskazuje dowody autora i recenzenta. Archiwa można odczytać przez `gzip.decompress` i `json.loads`; klucze są względnymi ścieżkami materiału, wartości jego tekstem. Historyczne dowody E3.1–E3.4 i przygotowania E3.5 pozostają zachowane.

## Granice i następny krok

1. Wszystkie 28 rodzajów operacji ma wspólną translację. Badanie nie wylicza całego iloczynu stanów, argumentów i danych. Konkretne domeny i wyłączenia określają mapowanie, wyrocznia i testy; izolowane konteksty nie są dowodem osiągalności.
2. Dziewięć poprawnych sekwencji zaczyna się od Init; ich komendy są zadane, nie są pełnym generatorem wszystkich możliwych wyborów. `CHECK_DEADLOCK FALSE` obsługuje koniec skończonej próby albo oczekiwaną odmowę.
3. Monitory historii sprawdzono na ścieżkach i mutantach, nie na całym grafie. Nie deklarujemy pełnego S1–S15, CTL L1 ani czasowego L2–L5/F. Wdrożenie tekstu DEC-PRO-017 jest odrębne od dowiedzenia jego własności.
4. Wejściowe checks/tests i dowody są reprezentantami abstrakcji. Nie badamy prawdziwości cytatu ani merytorycznej jakości testów/przeglądu. Literalne dane TLC muszą należeć do obsługiwanej reprezentacji Latin-1; brak obsługi daje odmowę. Adapter nie deklaruje identycznej kolejności diagnostyki dla wielu równoczesnych wad wejścia.
5. Pozostałe E3: dziedzina komend i metoda zachowania granic pełnego grafu, eksploracja i S, osobna metoda CTL L1, warunkowe L2/L3/L5 przy F z niepustymi przesłankami, mutanty temporalne, OBS i odbiór U. Są to już przyjęte prace, bez nowego etapu, API/CLI ani ponownej zgody na rozpoczęcie.

Decyzja agenta E3-DA23, 2026-10-30: rozszerzyć istniejący kompilator o pełny stan i jawne hooki, zachowując wcześniejsze projekcje, bo pozwala to ponownie wykorzystać sprawdzoną translację wyrażeń bez zamrażania grafu. E3-DA24: porównywać pełne wyniki każdej próby i osobno błędne następniki mutantów, ponieważ sama nazwa ogólnego niezmiennika nie dowodzi sprawdzenia zamierzonego skutku. Pełne oczekiwania są w niezależnej wyroczni; wyniki odtworzeń i kontrprzykłady w logach.

E3-DA25, 2026-10-30, na prośbę U o ograniczenie danych: w Git zachować kod, testy, jeden raport dostawy, niezależny przegląd i kompaktowy dowód wyniku. Nie dodawać kopii generowanych modułów, dumpów poprawnych przebiegów ani drugiego pełnego archiwum recenzenta. Raporty R, sumy źródeł i log pytest pozostają dowodem niezależnego odtworzenia; same hashe nie zastępują usuniętej zawartości. Starszych archiwów i danych roboczych nie kasowano. Kolejne opisy aktualizować w istniejących dokumentach, nowy plik tworzyć tylko dla odrębnego potrzebnego artefaktu.

Pomiar retencji dostawy E3.5: 88 833 bajty całej paczki `tla/e3-05/`, w tym 29 925 bajtów archiwum autora i 26 714 bajtów podsumowania R/regresji. Pierwotna para pełnego archiwum autora i raportu zajmowała 879 169 bajtów, bez danych R. Końcowy przebieg 15 testów / 72 TLC potwierdził zapis kompaktowy i automatyczne usunięcie własnego katalogu prób.
