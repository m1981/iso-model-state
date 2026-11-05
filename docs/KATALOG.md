# Katalog dokumentów i artefaktów projektu

Katalog pomaga ustalić, gdzie jest potrzebna informacja, jaki ma status i czego dotyczy. Jest indeksem opisowym; nie zatwierdza treści ani nie zastępuje decyzji U. Pełna lista plików i przypisań: [artifacts.yaml](registers/artifacts.yaml). Zmiana katalogu nie zmienia modelu procesu.

## Zacznij tutaj

| Potrzeba | Źródło |
|---|---|
| Zrozumieć cel i granice | [Karta celu i zakresu](KARTA-CELU-I-ZAKRESU.md) |
| Wznowić pracę, znaleźć decyzję lub sprawę otwartą | [STAN — bieżący punkt wznowienia](STAN.md) |
| Sprawdzić bieżące etapy i DoD | [PLAN](../PLAN.md), [przyjęty profil PY-P1](PROPOZYCJA-KOREKTY-CELU-I-DOD.md) |
| Sprawdzić dostawę i osobny status odbioru N1–N3 | [Plan pakietu](PRZYROST-MODEL-INFORMACJI.md), [rejestr](registers/n1-n3-changes.yaml) |
| Rozstrzygnąć regułę współpracy lub eskalacji | [WSPOLPRACA](WSPOLPRACA.md) |
| Sprawdzić reguły symulacji | [process.yaml](../model/process.yaml), [właściwości](WLASCIWOSCI.md), [interpretacje](INTERPRETACJE.md) |
| Wypróbować lokalne narzędzie Python | [PY-01 — instrukcja i wynik](../PLAN.md#py-01--uruchomienie-i-wynik) |
| Odtworzyć badania | [README — instrukcje](../README.md), [TLA — instrukcje](../tla/README.md) |
| Sprawdzić wykonanie i zakres dowodu | Raport danego E2/E3 i wskazany w nim manifest; patrz grupy poniżej. |

## Moc dokumentów

Źródła wiążące według DEC-PRO-015 obejmują: `docs/WSPOLPRACA.md`, `docs/KARTA-CELU-I-ZAKRESU.md`, `PLAN.md`, `model/process.yaml`, `docs/WLASCIWOSCI.md`, `docs/INTERPRETACJE.md`, `docs/STAN.md` wraz z decyzjami DEC-PRO. Kontrakt współpracy ma pierwszeństwo zgodnie z instrukcją startową. Sprzeczność modelu, właściwości i zaakceptowanej decyzji wymaga wyjaśnienia — nie wybieramy automatycznie najnowszego pliku.

**DEC-PRO-028 przyjmuje profil PY-P1:** [cel, zakres, design i CLI-D1–D8](PROPOZYCJA-KOREKTY-CELU-I-DOD.md) wiążą dalszą dostawę w zakresie tej decyzji. Model v0.7 i WLASCIWOSCI zachowują moc dla referencyjnej symulacji; pełne E3/E4 nie są bramką profilu. Nowy kontrakt komend i implementacja jeszcze nie powstały. Historyczny program w PLAN oraz wcześniejsze polecenia nie uruchamiają automatycznie dawnych badań.

**DEC-PRO-015 rozstrzyga CA-MI-01:** [PROMPT-STARTOWY](../PROMPT-STARTOWY.md) jest instrukcją operacyjną pochodną wobec źródeł wiążących. Nadal prowadzi rozpoczęcie sesji, ale nie może sam zmieniać reguł, zakresu ani odbiorów. [Przyjęte rozstrzygnięcie](preparations/n1/authority-proposal.md). Katalog opisuje istniejącą moc dokumentów; nie nadaje jej przez sam wpis.

Plan N1–N3 jest przyjęty w zakresie DEC-PRO-014. Propozycje przyszłych encji i reguł w tym samym dokumencie nie są automatycznie zatwierdzone. Historyczne sekcje STAN również nie stanowią aktualnych poleceń. Informacyjny materiał może być użyteczny i aktualny; „informacyjny” nie znaczy „niepotrzebny”.

## Jak odczytywać katalog

- `authority` określa rolę: `binding` — źródło wiążące; `scoped` — zakres przyjęty konkretną decyzją; `record` — zapis wykonania/statusu; `operational` — instrukcja pochodna; `disputed` — otwarta sprzeczność; pozostałe role to informacja, źródło zewnętrzne, kod, konfiguracja, weryfikacja lub dowód.
- `status` określa cykl życia: `maintained` — utrzymywany dokument/kod, `snapshot` — zapis konkretnego przedmiotu, `historical` — dawna podstawa, `superseded` — wskazany następca, `deferred` — odłożona propozycja, `working` — praca w toku, `mixed` — treść o różnych statusach z opisanym rozdziałem. Żaden z nich nie znaczy „aktualne testy przeszły”.
- `basis` wyjaśnia wersję/przedmiot lub źródło decyzji. `successor` wskazuje następcę, nie każe usuwać historii. `owner: A` wskazuje opiekuna katalogowania, nie autora wszystkich plików ani uprawnienie do odbioru.
- Stan Git jest oddzielny: plik śledzony może być propozycją, a nieśledzony — wartościową pracą roboczą. Przy dodaniu pliku trzeba jawnie przypisać go do grupy; brak szerokich wzorców automatycznie akceptujących nową zawartość.

## Grupy plików

Tabela jest widokiem `docs/registers/artifacts.yaml`. Pełne członkostwo grup jest zapisane tam przez dokładne ścieżki. W archiwach `.tar.gz`/`.gz` katalogujemy plik archiwum; jego zawartość opisują manifesty, nie osobne wpisy tego katalogu.

| Grupa | Plików | Przeznaczenie | Moc / status | Podstawa |
|---|---:|---|---|---|
| [collaboration](../docs/WSPOLPRACA.md) | 1 | Kontrakt współpracy i eskalacji. | binding / maintained | Dokument kontraktu; pierwszeństwo określa PROMPT-STARTOWY. |
| [intent](../docs/KARTA-CELU-I-ZAKRESU.md) | 1 | Cel użytkowy, granice i kryteria sukcesu. | binding / maintained | DEC-PRO-007 |
| [plan](../PLAN.md) | 1 | Etapy, DoD i uzgodniona kolejność prac. | binding / maintained | DEC-PRO-028 dla bieżącego kierunku; wcześniejsze decyzje dla oznaczonej historii. |
| [model](../model/process.yaml) | 1 | Wiążące reguły referencyjnego automatu v0.7, aktorzy i instancja badania; nie pełny kontrakt CLI. | binding / maintained | v0.7 / DEC-PRO-010 |
| [properties](../docs/WLASCIWOSCI.md) | 1 | Właściwości, założenia, świadkowie i dawny DoD modelu referencyjnego; nie bramka PY-P1. | binding / maintained | DEC-PRO-005–010 |
| [interpretations](../docs/INTERPRETACJE.md) | 1 | Rozstrzygnięcia interpretacyjne dla modelu. | binding / maintained | INT i przypisane decyzje DEC-PRO |
| [state](../docs/STAN.md) | 1 | Bieżący punkt wznowienia, decyzje i oznaczona historia. | binding / maintained | Status sekcji jest istotny: historia nie stanowi aktualnego polecenia. |
| [entry](../PROMPT-STARTOWY.md) | 1 | Kolejność wejścia do sesji i operacyjne wskazówki. | operational / maintained | DEC-PRO-015: instrukcja pochodna wobec źródeł wiążących; nie ustanawia nowych zasad. |
| [readme](../README.md) | 1 | Główne wejście i instrukcje użycia. | informative / maintained | Wejście i opis projektu; katalog opisuje moc dokumentów zgodnie z DEC-PRO-015. |
| [increment](../docs/PRZYROST-MODEL-INFORMACJI.md) | 1 | Przyjęty plan N1–N3, opracowany profil N2 i wynik próby N3; propozycje przyszłego procesu nie są wdrożeniem. | scoped / mixed | DEC-PRO-014 przyjmuje zakres/kolejność; N3 sprawdza propozycję P1 na danych syntetycznych, odbiór pakietu należy do U. |
| [change-register](../docs/registers/n1-n3-changes.yaml) | 1 | Statusy działań i historia zmian N1–N3. | record / maintained | Decyzje U są w STAN; rejestr nie nadaje zgody. |
| [source054](../SWE-054.txt) | 1 | Dostarczona kopia źródła analizy SWE-054, z brakami redakcyjnymi. | external_source / snapshot | SHA-256 i granice kopii w dokumencie przyrostu §8.1; nie obowiązek NASA dla projektu. |
| [e2-report](../docs/E2-RAPORT.md) | 1 | Raport odebranej dostawy E2; historyczny wynik sprzed podpisu i adnotacja odbioru. | evidence / snapshot | v0.7 / DEC-PRO-012; nie wynik nowych uruchomień. |
| [e3-preparation](../docs/E3-PRZYROST-01.md) | 1 | Historyczne przygotowanie pierwszego badania TLA+. | informative / historical | E3.1 wykonane; instrukcje pobrania nie są nowym zleceniem. |
| [e3-01-docs](../docs/E3-01-MAPOWANIE.md) | 2 | Mapowanie, oczekiwania i raport wycinka E3.1; czytać nazwy MAPOWANIE/WYROCZNIA/RAPORT jako role, nie kolejne zamienniki. | evidence / snapshot | Przedmiot i hashe: docs/E3-01-RAPORT.md; nie dowód całego E3. |
| [e3-02-docs](../docs/E3-02-MAPOWANIE.md) | 3 | Mapowanie, oczekiwania i raport wycinka E3.2; czytać nazwy MAPOWANIE/WYROCZNIA/RAPORT jako role, nie kolejne zamienniki. | evidence / snapshot | Przedmiot i hashe: docs/E3-02-RAPORT.md; nie dowód całego E3. |
| [e3-03-docs](../docs/E3-03-MAPOWANIE.md) | 3 | Mapowanie, oczekiwania i raport wycinka E3.3; czytać nazwy MAPOWANIE/WYROCZNIA/RAPORT jako role, nie kolejne zamienniki. | evidence / snapshot | Przedmiot i hashe: docs/E3-03-RAPORT.md; nie dowód całego E3. |
| [e3-04-docs](../docs/E3-04-CZULOSC.md) | 4 | Mapowanie, oczekiwania i raport wycinka E3.4; czytać nazwy MAPOWANIE/WYROCZNIA/RAPORT jako role, nie kolejne zamienniki. | evidence / snapshot | Przedmiot i hashe: docs/E3-04-RAPORT.md; nie dowód całego E3. |
| [e2-early-review](../docs/reviews/E2-AUDYT-2026-10-26.md) | 2 | Historyczne ustalenia przeglądów przed końcową dostawą v0.7. | evidence / historical | Nie aktualna lista otwartych ustaleń. |
| [e2-final-review](../docs/reviews/E2-V07-PRZEGLAD-2026-10-26.md) | 1 | Niezależna recenzja dostawy E2 v0.7. | evidence / snapshot | Przedmiot recenzji identyfikują jej hashe i DEC-PRO-012. |
| [e3-reviews](../docs/reviews/E3-01-MAPOWANIE-2026-10-26.md) | 9 | Recenzje mapowania, przygotowania i wykonania poszczególnych wycinków E3. | evidence / snapshot | Zakres i etap podane w nazwie i treści; recenzja nie jest podpisem U. |
| [e3-preparation-evidence](../docs/preparations/e3-04/README.md) | 11 | Historyczne dane, skrypt i dowody przygotowania E3.4. | evidence / snapshot | docs/preparations/e3-04/manifest.json; nie modyfikować dla bieżących wyników. |
| [examples](../examples/questions/README.md) | 9 | Instrukcje i zapisane raporty WIT1–WIT5. | evidence / mixed | README to instrukcje; report to konkretny przebieg symulacji, nie rzeczywisty odbiór projektu. |
| [informative-index](../informative/README.md) | 1 | Indeks materiałów informacyjnych i istniejąca reguła pierwszeństwa. | informative / maintained | Indeks utrzymywany; datowane materiały pozostają migawkami. DEC-PRO-015. |
| [old-charter](../informative/KARTA-CELU-I-ZAKRESU-2026-10-24.md) | 1 | Historyczna propozycja karty celu. | informative / superseded | DEC-PRO-007 |
| [old-roadmap](../informative/ROADMAPA-2026-10-24.md) | 1 | Historyczna propozycja kolejności dostaw. | informative / historical | Nie bieżący plan. |
| [api-v1](../informative/architecture-2026-10-26/process-api-contract.md) | 2 | Pierwsza propozycja API i jej recenzja; zachowane jako historia. | informative / superseded | API odłożone przez DEC-PRO-011. |
| [api-proposal](../informative/architecture-2026-10-26/example-scenario.json) | 4 | Propozycja API rewizji 2, recenzja i przykład/projekcja; nie implementacja API. | informative / deferred | DEC-PRO-011; verification.json dotyczy opisanej projekcji, nie przyszłego API. |
| [architecture](../informative/architektura-2026-10-27/README.md) | 14 | Objaśnienia architektury i wyjścia py-diagram dla kodu bd98862. | informative / snapshot | Widoki klas nie są pełnym modelem procesu; token to inwentarz kodu. Wersja generatora nieprzypięta. |
| [interviews](../informative/retrospektywa-vcs-lite-2026-10-26/PLAN.md) | 17 | Zapis i dowody wywiadów z agentami vcs-lite. | informative / snapshot | Drugi wywiad ma trzy rundy; czwarta zachowana jako pytanie, nie odpowiedź. |
| [template](../informative/szablon-projektu/PROMPT-STARTOWY.md) | 12 | Historyczny szablon dla przyszłego E5; jego instrukcje dotyczą projektu wzorcowego. | informative / snapshot | Nie obowiązujące reguły tego repozytorium. |
| [visuals04](../informative/WIZUALIZACJA-2026-10-24.md) | 7 | Diagramy i przewodnik modelu v0.4. | informative / snapshot | Nie aktualne odwzorowanie v0.7. |
| [informative-history](../informative/NORMA.md) | 3 | Materiały założycielskie, wskazanie normy i historyczny przegląd vcs-lite. | informative / snapshot | Daty i zakres w nagłówkach; nie aktualny plan. |
| [model-proposals](../model/proposals/change-authorization.md) | 10 | Przyjęte historyczne propozycje i diagnostyki poprzednich modeli. | informative / historical | Źródło aktualnych reguł: model/process.yaml. Diagnostyki odtwarzają także dawne luki. |
| [runtime](../src/isomodel/__init__.py) | 18 | Bieżący wykonawca, parser, kontrola właściwości i translatory badań. | implementation / maintained | Kod nie ustanawia nowych reguł; zgodność badają testy i manifesty. |
| [py02-brief](preparations/py02/BRIEF.md) | 1 | Historyczny materiał przygotowania, nie do przekazania wykonawcom. | operational / historical | DEC-PRO-025; zastąpiony neutralnym TASK, rejestr w PLAN. |
| [py02-bootstrap](preparations/py02/bootstrap.py) | 2 | Jednorazowy adapter rzeczywistych danych i jego testy. | implementation / maintained | DEC-PRO-025; kontrakt PY-02 w PLAN, bez zmiany API. |
| [direction-proposal](PROPOZYCJA-KOREKTY-CELU-I-DOD.md) | 1 | Przyjęty cel i DoD PY-P1, mapa modelu, design docelowy i kroki A–E. | scoped / maintained | DEC-PRO-028: przyjęty profil i krok A; B–E bez automatycznego startu. Nazwa pliku zachowana. |
| [py02-report](PY-02-RAPORT.md) | 1 | Cel, teza, diagramy, wyniki i wnioski do dalszej pracy. | record / snapshot | DEC-PRO-027; synteza prowadzącego, bez zmiany planu lub uruchomienia nowego przyrostu. |
| [py02-review](preparations/py02/REVIEW.md) | 1 | Niezależny przegląd produktu, dowodów i wskazówek procesu. | evidence / snapshot | DEC-PRO-025/026; brak blokera produktu, jeden nieblokujący fałszywy alarm, nie odbiór U. |
| [py01-runtime](../src/isowork/core.py) | 4 | Lokalny prototyp zmiany, przeglądu wpływu i trwałego zapisu; CLI. | implementation / maintained | DEC-PRO-023, kontrakt i instrukcja w PLAN; osobno od modelu v0.7, bez produkcyjnego auth. |
| [tests](../tests/conftest.py) | 45 | Bieżące testy, fixture i wyrocznie. | verification / maintained | Istnienie testu nie jest dowodem aktualnego wykonania. |
| [mutants](../mutants/e2_hardening.json) | 9 | Celowo naruszające reguły dane do oceny czułości sprawdzeń. | verification / maintained | Nie modele dopuszczone do prowadzenia projektu; część nazw zachowuje historyczne przypadki. |
| [scripts](../scripts/check_model.py) | 9 | Lokalne skrypty badań i generowania raportów/widoków. | implementation / maintained | Kod wyjścia nie oznacza odbioru U; ograniczenia w instrukcjach. |
| [tla-instructions](../tla/README.md) | 1 | Instrukcje narzędzi i odtworzenia badań. | informative / maintained | Raporty i manifesty identyfikują konkretne wyniki. |
| [tla-e3-01](../tla/e3-01/evidence.json) | 65 | Archiwum dowodów E3.1: logi, modele, dane i wyniki autora/recenzenta. | evidence / snapshot | tla/e3-01/manifest.json; zachować historyczne bajty, nowe próby do artifacts/. |
| [tla-e3-02](../tla/e3-02/author/acceptance_witness/Loop.cfg) | 264 | Archiwum dowodów E3.2: logi, modele, dane i wyniki autora/recenzenta. | evidence / snapshot | tla/e3-02/manifest.json; zachować historyczne bajty, nowe próby do artifacts/. |
| [tla-e3-03](../tla/e3-03/author-summary.md) | 18 | Archiwum dowodów E3.3: logi, modele, dane i wyniki autora/recenzenta. | evidence / snapshot | tla/e3-03/manifest.json; zachować historyczne bajty, nowe próby do artifacts/. |
| [tla-e3-04](../tla/e3-04/author-final-isolated.log) | 19 | Archiwum dowodów E3.4: logi, modele, dane i wyniki autora/recenzenta. | evidence / snapshot | tla/e3-04/manifest.json; zachować historyczne bajty, nowe próby do artifacts/. |
| [tla-smoke](../tla/smoke/Good.cfg) | 3 | Przykłady kontroli uruchomienia TLC, poprawny i celowo błędny. | verification / snapshot | Sprawdzenie narzędzia, nie dowód właściwości procesu. |
| [toolchain](../tools/tla-toolchain.json) | 1 | Przypięte dane narzędzi formalnych. | configuration / maintained | DEC-PRO-013; binaria lokalne w ignorowanym artifacts/. |
| [environment](../.gitignore) | 3 | Konfiguracja pakietu, zależności i lokalnych wyłączeń Git. | configuration / maintained | Wyłączenie z Git nie jest usunięciem danych; zakres kontroli poniżej. |
| [n1-catalog](../docs/KATALOG.md) | 2 | Opisowy katalog i przewodnik po plikach; nie nadają mocy dokumentom. | informative / maintained | DEC-PRO-014/015; katalog jest opisowy, nie nadaje mocy dokumentom. |
| [n1-evidence](../docs/preparations/n1/REPORT.md) | 5 | Kontrola inwentarza N1, jej wynik, propozycja rozstrzygnięcia i raport prac. | evidence / working | Raport rozróżnia otwartą decyzję, wykonanie kontroli i odbiór. |
| [n3-study](../docs/preparations/n3/REPORT.md) | 8 | Syntetyczna próba N3: dane, odczyty i dowody kontroli; nie pilot produkcyjny ani działający kontroler procesu. | evidence / snapshot | DEC-PRO-014; profil N2-P1 pozostaje propozycją; odbiór pakietu przez U. |
| [n3-review](../docs/reviews/N3-PRZEGLAD-2026-10-28.md) | 1 | Niezależny przegląd N3 po ślepym odczycie i rozliczeniu korekt; nie podpis U. | evidence / snapshot | DEC-PRO-014; dostawa do odbioru całego pakietu, nie E3. |
| [sdlc-discussion-2026-10-28](../informative/ROZWAZANIA-SDLC-2026-10-28.md) | 1 | Dosłowny zapis rozmowy o użyteczności procesu, praktykach małych zespołów i trudnych scenariuszach SDLC. | informative / snapshot | Polecenie U zapisania verbatim od wiadomości o sceptycyzmie; tekst wypowiedzi z zachowaniem pisowni i odnośników. |
| [archive-change-trial](../docs/PROBA-ZMIANY-ARCHIWIZACJA.md) | 1 | Założenia i mierzalny DoD praktycznej próby usuwanie → archiwizacja, z regułami przejścia i oceną narzutu. | informative / working | Polecenie U próby na vcs_lite i utworzenia gałęzi; P0–P4 wykonane technicznie, trial-archive-p4; dopasowanie i ograniczenia jawne, pełny wynik próby częściowy przyjęty przy zamknięciu DEC-PRO-016; powrót do E3. |
| [e3-completion](../docs/E3-KRYTERIA-ODBIORU.md) | 2 | Kryteria odbioru i wykonanie pozostałego E3; mapowanie pełnego procesu i ocena L/F przed kodem. | operational / working | Polecenie U 2026-10-29 kontynuacji E3; DEC-PRO-017 przyjmuje warunkowe gwarancje, bez zmiany relacji v0.7. |
| [e3-05-preflight](../docs/preparations/e3-05/MAPPING-REVIEW.md) | 10 | Odtwarzalne próby L/F, niezależne przeglądy i dowody rozpoczętej kontynuacji E3; nie pełny dowód etapu. | evidence / snapshot | Polecenie U 2026-10-29 kontynuacji E3; E3-AC01–09, E3-DA22. Przyjęty model i L/F bez zmiany. |
| [e3-05-proposal](../docs/preparations/e3-05/PROPOSAL.md) | 1 | Historyczny tekst propozycji przyjętej DEC-PRO-017; aktualne gwarancje zapisuje WLASCIWOSCI. | informative / snapshot | DEC-PRO-017, U 2026-10-30: D1 tak; tekst zachowany bajtowo jako przedmiot zgody. |
| [e3-d1-review](../docs/reviews/E3-D1-2026-10-30.md) | 1 | Niezależny przegląd wdrożenia przyjętej DEC-PRO-017; brak blokerów po korekcie katalogu i opisu F2. | evidence / snapshot | DEC-PRO-017; porównanie z przyjętą propozycją, bez odbioru E3. |
| [e3-05-execution-docs](../docs/E3-05-RAPORT.md) | 3 | Raport i niezależne oczekiwania pełnej relacji krokowej E3.5; nie odbiór ani pełny dowód E3. | evidence / snapshot | DEC-PRO-017; wykonanie E3.5 według mapowania i E3-AC01–09. |
| [e3-05-code](../src/isomodel/tla_process.py) | 3 | Translacja pełnego kroku YAML do TLA+ i odtwarzalny runner badania. | implementation / maintained | E3.5, mapowanie i niezależna wyrocznia; bez semantycznej zmiany modelu v0.7. |
| [e3-05-tests](../tests/test_tla_process.py) | 4 | Ręczne oczekiwania niezależne, testy zgodności E2/TLC, odmów, granic, mutantów i monitorów historii. | verification / maintained | E3.5 RED/GREEN i poprawki R-01–06; źródła oczekiwań opisane w E3-05-WYROCZNIA. |
| [e3-05-evidence](../tla/e3-05/author-evidence.json.gz) | 8 | Kompaktowe wyniki autora i niezależnego R, logi RED i regresji, hashe źródeł; bez kopii odtwarzalnych modułów i dumpów. | evidence / snapshot | E3.5, E3-DA24/25; ograniczenie zapisu na prośbę U 2026-10-30. |
| [e4-report](../docs/E4-RAPORT.md) | 1 | Raport ograniczonej kampanii E4, ustalenia historyczne i reguła stop przed adapterem; bez odbioru E4. | record / maintained | DEC-PRO-020, E4-PLAN-01; źródła i niezależny R, DoD 9 niespełnione. |
| [e4-source-corpus](../replay/e4/corpus.json) | 1 | Sześć opisów przypadków, widoczne wyciągi i manifest pochodzenia; wszystkie wykonania modelu niewykonane. | evidence / snapshot | DEC-PRO-020; ograniczony odczyt źródeł i niezależna weryfikacja; bez kopii całych rozmów. |

## Aktualność i kontrola kompletności

Z katalogu głównego: `.venv/bin/python docs/preparations/n1/check_catalog.py`. Kontrola jest tylko do odczytu. Kod 0 oznacza poprawny inwentarz i metadane, 1 — luki/przypisania, 2 — błąd odczytu lub konfiguracji. Otwarte decyzje o mocy są osobnym polem wyniku; kod 0 nie zamyka CA-MI-01 ani nie odbiera N1.

Zakres obejmuje śledzone oraz nieignorowane nieśledzone pliki Git, także brakujące pliki śledzone. Ignorowane `artifacts/`, `.venv/`, cache i egg-info są lokalnymi wynikami/środowiskiem poza katalogiem. Nie deklarujemy ich kompletności ani autorytatywności. Kontrola nie skanuje zewnętrznych repozytoriów. Nie usuwa żadnych danych.

Aktualność dowodu ustala się przez porównanie jego przedmiotu i hashy z ocenianą wersją, nie przez datę pliku lub zielony wynik katalogu. Zapisane raporty pozostają dowodami dawnych uruchomień. Przy zmianie kodu powstaje nowe badanie — nie aktualizujemy starego manifestu, aby wyglądał na bieżący.

Po zmianie członkostwa lub klasyfikacji zaktualizuj rejestr i ten widok, uruchom kontrolę, zapisz przyczynę w rejestrze zmian pakietu. Rozstrzygnięcia dotyczące przyjętych zasad pozostają w DEC-PRO.
