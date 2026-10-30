# N3 — próba modelu informacji na zapisach projektu CSV

Data: 2026-10-28. Podstawa: DEC-PRO-014 i polecenie U „wykonaj N3 rzetelnie”. **Dostawa do odbioru pakietu N1–N3 przez U.** Model v0.7, DoD i kolejność E3–E5 pozostają bez zmian. Nie jest to odbiór E3, wdrożenie profilu N2-P1 ani ukończenie pilotażu z karty celu.

## Wynik i znaczenie

Na jednym syntetycznym projekcie wykonano odczyty **12 scenariuszy w 25 wariantach**. Zapisy pozwalają rozróżnić wykonanie pracy od zaliczenia sprawdzenia, ujawnić nieaktualny lub pominięty wynik, ograniczyć zgodę do konkretnej operacji oraz zachować dawny odbiór. Odczyt autora i niezależnego R wskazały te same główne blokady. R znalazł dodatkowe usterki danych, które poprawiono z zachowaniem poprzednich wersji i obu pierwotnych odczytów.

**Najważniejsze ograniczenie:** badano zrozumiałość i spójność zapisów, nie działanie programu CSV lub automatycznego kontrolera procesu. Wszystkie wyniki CSV, role `*-fixture`, cytaty i zgody w danych są fikcyjne. Rzeczywiste wykonanie obejmowało odczyt wariantów, materializację danych, kontrolę hashy/manifestów oraz próbę realnego inwentarza repozytorium. Żaden syntetyczny `approved` nie jest zgodą użytkownika tego repo.

## Jak odtworzyć i czytać dowody

- [case-data.yaml](case-data.yaml): jedno źródło danych bieżącej próby (rewizja 3). `base` i kolejne `patches` definiują warianty; rodzic jest kopiowany, listy zastępowane w całości. `records/materials` to biblioteka badania; wiedzę procesu określają ID danego wariantu. Wszystkie znane wyniki to `run_ids`, a nie wybrana lista `release.evidence`.
- [inspect_data.py](inspect_data.py): pomocniczy, tylko odczytujący skrypt do tego konkretnego zestawu. Z katalogu głównego: `.venv/bin/python docs/preparations/n3/inspect_data.py`. Wypisuje fakty/liczniki i hashe; **nie wydaje decyzji o gotowości ani zgodzie** i nie jest przyszłym CLI produktu.
- [checks.json](checks.json): zachowane fakty, źródłowe hashe, porównanie niezmienności, rzeczywista próba inwentarza 0→1→0 i końcowa kontrola katalogu. Raport określa zakres każdego sprawdzenia.
- [author-readings.md](author-readings.md) i [reviewer-readings.md](reviewer-readings.md): zamrożone pierwsze odczyty danych v1. R miał profil §13.1–13.6/13.8–13.10, lecz **nie** wyrocznię §13.7 ani wyniki autora. Dopiero po zapisaniu własnych ocen dostał dostęp do oczekiwań i porównania.
- [case-data-v1.yaml.gz](case-data-v1.yaml.gz), [case-data-v2.yaml.gz](case-data-v2.yaml.gz): wcześniejsze dane do odtworzenia uwag. Gzip jest wyłącznie archiwum treści YAML; rozpakowanie nie uruchamia kodu.
- [Końcowy przegląd R](../../reviews/N3-PRZEGLAD-2026-10-28.md): weryfikacja korekt, ocena całej dostawy i jej ograniczeń. Odbiór należy do U.

N2 §13.7 jest wyrocznią zapisaną przed próbą; jego hash oraz hash profilu znajdują się w checks.json. Dokładny algorytm wycięcia sekcji (łącznie z białymi znakami i bez otwierającego tokenu nagłówka) podaje pole `section_hash_recipe`; hash nie dotyczy całego pliku przyrostu. Nie zmieniano oczekiwań tak, aby dopasować je do znalezionych usterek danych. Jedyny dodatkowy wariant 04b izoluje brak własnego pokrycia; pozostaje w scenariuszu 04, bez nowego etapu lub funkcji.

## Wyniki scenariuszy i rozstrzygnięcie uwag

| Scenariusz | Wykonane warianty i wynik po korektach | Dowód / granica |
|---|---|---|
| N3-01 poprawny | 01: komplet wymaganych zapisów; brak blokad w świecie danych; `reviewed`, odbiór nieudzielony. | Dwa niezależne odczyty; syntetyczne pass nie dowodzą realnego działania CSV. |
| N3-02 integralność | 02a/b/c: brak definicji, duplikat ID i niedozwolony implements mają konkretną lokalizację i blokują. | R01; żaden brak nie został cicho pominięty. |
| N3-03 inwentarz | Rzeczywisty skrypt N1: przed 0, po utworzeniu własnego nieujętego pliku 1 i wskazanie dokładnej ścieżki, po usunięciu własnej próbki 0; inwentarz przywrócony. | checks.json/inventory_trial; nie jest testem defektu kodu CSV. |
| N3-04 współdzielony DES | 04: brak wymaganego testu UTF-8 i dodatkowe błędy integralności. **04b:** zamknięty wycinek dwóch REQ, wspólnego DES, jednego testu pól i jego Run; REQ-CSV-02/utf8 bez własnego pokrycia. | 04 nie izoluje samego R03, dlatego dodano 04b. Wycinek 04b ocenia pokrycie testami wymaganymi przez plan; nie ignoruje globalnego magazynu przy odbiorze całego wydania. |
| N3-05 przegląd | 05a: właściwy zapis review jest wystarczający dla tego przeglądu bez testu Python. 05b: brak dostępnej checklisty → unknown, bez zielonej bramki. | R03/R04/R11; rola wykonawcy, materiał i checklista są odrębne od nazwy raportu. |
| N3-06 aktualność | 06a/b: pass dla CODE@1 nie dowodzi CODE@2. W poprawionym wycinku @draft1 i @2 mają **ten sam process_version=2**, ale różne hashe. | R04; T13 ma jawne wejście draft/suspect=true i wyjście suspect=false. Wcześniejszy wpływ zależności jest założeniem wejścia; nie dowodzono osiągalności całego prefiksu v0.7. |
| N3-07 późny wynik | 07a: znany niepodpięty fail blokuje; 07b: generacja 4→5 wymaga ponownej oceny przed odbiorem; 07c: późniejszy pass nie usuwa fail. | R05; w 07b dodano brakującą DEC-ACCEPT, aby brak definicji nie przesłaniał wyścigu. To ocena kontraktu na pozycjach dziennika, nie test współbieżnego API. |
| N3-08 kontekst | 08: zmiana NOTE przez references nie daje automatycznej propagacji suspect do DES/CODE. | R06; nową treść należy zachować w nowej rewizji, nie nadpisać starej. |
| N3-09 pozorna naprawa | 09: TASK-FIX done, lecz F-UTF8 awaiting_verification; blokada zostaje. Widok pokazuje 6 bazowych zadań + 1 dodane, nie „projekt ukończony”. | R07/R10; poprawiono źródła operacji i aktualność raportu. |
| N3-10 zgoda | 10a/b/c/d: odmowa, inna wersja, inna operacja i zużyta zgoda nie upoważniają. 10e: dokładna zgoda pozwala na jedno applied; drugi krok jawnego śladu tabletop jest refused i nie zmienia stanu. | R08; dodatni i ujemny krok zapisano w `authorization_trace`. Nie jest to uruchomienie T05 ani dowód atomowości kodu. |
| N3-11 następne wydanie | 11a: po zmianie obowiązkowe otwarcie następnego wydania. 11b: REL2/in_preparation bez odbioru; REL1 identyczne bajtowo w kanonicznej reprezentacji. | R09; porównano cały odebrany rekord, nie tylko stan. W06 nie udziela zgody na dowolny nowy zakres. |
| N3-12 skuteczność i nawrót | 12a: RUN-FIX i ocena R uzasadniają zamknięcie F-UTF8. 12b: nowe fail i F-AGAIN/recurrence_of otwierają odrębną blokadę; dawne zamknięcie zachowane. | R07; zamknięcie jednego ustalenia nie daje aktualności pozostałych testów/przeglądu ani gotowości wydania. Poprawiono nieaktualny tekst postępu. |

Usterki R-N3-01–04 dotyczyły danych przykładów, R-N3-05 — zbyt szerokiego możliwego wniosku o pokryciu. Uzupełnienie wejściowego suspect doprecyzowało granicę przykładu T13. Nie wykazano nowej wady zaakceptowanej reguły v0.7. Historyczne odczyty nie zostały „poprawione wstecz”; końcowe oceny odnoszą się do nowych danych.

## Widok operatora — pięć odpowiedzi bez lektury całego grafu

Poniższe widoki są utrwalonymi odczytami konkretnych wariantów, nie drugim ręcznym rejestrem statusów do dalszej synchronizacji. Można z nich przejść do ID w case-data.yaml. Służą demonstracji; automatyczny generator widoków nie został wdrożony.

| Sytuacja | Co obowiązuje i co wykonano | Co blokuje / decyzja | Następny krok i właściciel |
|---|---|---|---|
| **Przed odbiorem — 01** | PLAN-CSV@1: id,title i UTF-8. Sześć zadań bazowych done; cztery wymagane wyniki pass dla @1. | Brak blokady w danych; REL1 reviewed, brak podpisu odbioru. DEC-VALIDATE zatwierdza walidację, nie wydanie. | U-fixture może rozstrzygnąć odbiór dokładnego manifestu. |
| **Późny fail — 07a** | Ten sam zakres i sześć zadań done. Magazyn ma RUN-LATE na pozycji 5. | RUN-LATE fail mimo pominięcia w release.evidence; stan „przegląd był” nie wystarcza. Nie ma gotowej podstawy odbioru. | A rejestruje i analizuje problem; R ocenia przyczynę i korektę. U nie musi teraz rozstrzygać kolejnej ogólnej zgody. |
| **Odmowa — 10a** | REQ-CSV-02@1 nadal obowiązuje; DEC-NO mówi rejected dla T05. | Brak prawa do tej zmiany. Brak wykonania operacji i zużycia pozytywnej zgody. | A zachowuje dotychczasowy zakres; nowy wniosek tylko gdy istnieje uzasadniona potrzeba. |
| **Poprawka zapisana — 09** | CODE@2 w draft; 6 bazowych zadań + TASK-FIX done. Raport odnosi się do generacji 5. | F-UTF8 awaiting_verification, brak Run skuteczności; stare pass są dla @1. | A dostarcza sprawdzenie nowego materiału; R weryfikuje skuteczność. |
| **Korekta sprawdzona — 12a** | RUN-FIX i closure F-UTF8 dla @2 zapisane; raport generacja 7. | Sam F-UTF8 zamknięty, ale pozostałe testy/review/validation i kontrola magazynu wymagają oceny dla aktualnego pakietu. | A kompletuje dowody; R ocenia aktualność. Nie przedstawiać U przedwczesnego odbioru. |
| **Zmiana po odbiorze — 11b** | REL1 nadal accepted z dawnym manifestem; REL2 in_preparation, zakres skopiowany. | Nowe wydanie bez odbioru. Ukończone zadania starego planu nie dowodzą wykonania nowej pracy. | A przygotowuje zakres pracy i dowody REL2, U rozstrzyga wymagane zmiany/odbiór na właściwej bramce. |

## Koszt informacji i minimalność

Pomiar dotyczy zapisów tego **syntetycznego** przykładu, nie czasu pracy człowieka ani osiągniętej oszczędności. Liczymy rekordy logiczne mające ręcznie dobraną treść; fakt, że pomocniczy skrypt ułatwił ich zapis do YAML, nie usuwa kosztu ich wymyślenia i utrzymania.

| Miara | Wynik i sposób liczenia |
|---|---|
| Bazowe rekordy źródłowe | **43:** 10 Product + 10 Revision + 6 Task + 4 Run + 3 Decision + 1 Operation + 6 relacji + 1 Release + 1 Progress + 1 opis magazynu. CheckSpec jest widokiem 4 rewizji, nie czterema dodatkowymi rekordami. |
| Treść dowodowa | W bibliotece wszystkich wariantów 26 bloków materiału. Dla bazy 17 użytych materiałów: 10 rewizji, 4 Run, 3 Decision. Lokalizatory i hashe są metadanymi tych zapisów; nie liczymy ich ponownie jako osobnych czynności operatora. |
| Zmiany danych prób | 71 jawnych przypisań w patches, 25 wariantów, z czego część dziedziczy stan rodzica. To liczba specyfikacji zmian w doświadczeniu, **nie** liczba edycji wymagana przy każdej realnej zmianie projektu. |
| Korekta w przykładzie | 09 względem 01: m.in. nowe rewizje/operacje, wynik fail, Finding, Task-FIX, zmiana manifestu/raportu. 12a dodaje wynik skuteczności, rewizję closure i aktualizację postępu. Każda grupa informacji odpowiada innemu pytaniu; brak jednej ujawnił R. |
| Powtórzenia faktów | **19 powtórzonych członkostw w trzech parach list bazy:** 4 wyniki run_ids↔release.evidence, 6 zadań task_ids↔progress.baseline_tasks i 9 produktów scope↔product_id(manifest). To wąski miernik zgodności ręcznie zadanych list, nie 19 zbędnych rekordów ani pomiar wszystkich duplikacji semantycznych. Jedna definicja materiału w materials; widoki odnoszą się przez ID/hash. Manifest wykonania i manifest odbioru celowo utrwalają wcześniejsze wybory. Listy Task/Run w postępie i wydaniu można wyprowadzać, ale w tej próbie były zadawane ręcznie — nie deklarujemy zerowej duplikacji ani wdrożonej automatyzacji. |
| Praca U | W świecie bazy trzy decyzje dotyczą zakresu, wymagań i walidacji; odbiór byłby czwartą. To wybrane zdarzenia przykładu, nie wymóg czterech podpisów w każdym projekcie. Bieżące działania A/R nie potrzebują nowego zatwierdzenia każdego pola. |
| Czego nie zmierzono | Czasu realnego operatora, kosztu względem poprzedniego procesu, fałszywych alarmów na rzeczywistej historii i progu akceptowalności. Brak danych → brak deklaracji spełnienia użytkowego kryterium kosztu. |

**Wniosek:** rozróżnienia pojęć są przydatne, ale pełny ręczny zapis profilu P1 jest zbyt rozbudowany, aby teraz zalecać go jako domyślny formularz małego projektu. Liczba 43 nie jest empirycznym dowodem nieopłacalności — jest sygnałem ryzyka, potwierdzonym konkretnymi pomyłkami autora. N3 zamyka analizę; nie uzasadnia następnego projektu narzędziowego.

## Rekomendacja do podpisu i najmniejszy przyszły zakres

**Rekomenduję odebrać ograniczony pakiet N1–N3 jako uporządkowanie repozytorium i sprawdzoną propozycję informacyjną, a następnie wrócić bezpośrednio do E3.** Nie przyjmować całego P1 jako obowiązkowego formatu prowadzenia projektu ani nie rozpoczynać teraz CLI/API.

Utrzymujemy wdrożony katalog N1. Do późniejszego doboru w E4/E5 zachowujemy cztery podstawowe grupy informacji: (1) element i dokładny materiał, (2) decyzja z zakresem operacji i jej użycie, (3) metoda/wynik z materiałem, (4) otwarte ustalenie z następnym krokiem i dowodem zamknięcia. Zadania/postęp pozostają potrzebnym widokiem; ich minimalny zapis należy dobrać na podstawie rzeczywistej historii E4, bez migracji całego repo do 43-rekordowego wzorca. Pierwszym kandydatem do automatyzacji jest wykrycie braku/nieaktualności dowodu z komunikatem „co poprawić”; to kandydat, nie nowy przyjęty zakres implementacji.

Skutek odmowy odbioru pakietu: pozostaje otwarta wskazana przez U korekta N1–N3; nie uznajemy analizy za przyjętą ani nie rozszerzamy jej samodzielnie o N4. Odbiór analizy nie zatwierdza wszystkich przyszłych reguł adaptera ani nie odbiera całego E3.

## Kryteria zamknięcia i punkt wznowienia

| Kryterium pakietu | Dowód / stan |
|---|---|
| Orientacja i kompletność katalogu, CA01–03 | N1, DEC-PRO-015, zachowany przegląd; nowe pliki N3 jawnie sklasyfikowane. |
| Wszystkie wskazane WP, zadania/postęp, CA04 | N2 §13; 12 jawnie wskazanych ID. Pomyłka „13” opisana, bez dopisywania zakresu. |
| Profil, oczekiwania i wykonana próba, CA05 | Niniejszy raport, dane, pierwotne odczyty, checks.json i końcowy R; ograniczenia jawne. |
| Recenzent bez historii odtwarza orientację i blokady | reviewer-readings.md: źródła wiążące, PROMPT, E2/E3, zakres CSV, blokady i działania; porównanie z wyrocznią dopiero po zamrożeniu. |
| Pomiar narzutu i jedna rekomendacja | 43 rekordy, 71 przypisań wariantów; brak deklaracji akceptowalności kosztu; rekomendacja powrotu do E3. |
| Stop, odbiór i powrót, CA06 | Dostawa przygotowana; **oczekuje podpisu U**. Nie oznaczamy CA06 ani całego pakietu jako odebranego. |

Decyzje agenta, 2026-10-28: **MI-DA11** — próba tabletop na jawnie fikcyjnych zapisach zamiast budowy eksportera/kontrolera, bo przedmiotem N3 jest model informacji; **MI-DA12** — oddzielny ślepy odczyt R przed wyrocznią, aby ujawnić wspólne błędy autora i danych; **MI-DA13** — zachowanie wejść v1/v2 i odczytów przy korektach, aby nie przepisywać dowodu recenzji; **MI-DA14** — nie rekomendować pełnego ręcznego P1 do wdrożenia po ujawnionym narzucie, tylko zachować wnioski do istniejących E4/E5.

Następny krok U: odbiór tego pakietu z powyższymi granicami. Następny krok A po odbiorze: mapowanie T06–T10/T14 oraz W/P i pełnego cyklu wydań w ramach istniejącego E3. Pozostałe pełne S/L/F, L1 i OBS pozostają w PLAN; żadnego N4.
