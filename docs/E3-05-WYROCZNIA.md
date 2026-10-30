# E3.5 — niezależne oczekiwania krokowe

2026-10-30. Oczekiwania zapisane przed implementacją wspólnego generatora przez osobny przebieg autora. Źródła: [model v0.7](../model/process.yaml), [mapowanie](E3-05-MAPOWANIE.md), [właściwości](WLASCIWOSCI.md). Nie zmieniają reguł T/P/W ani nie dowodzą żywotności. Przyjęta korekta D1 L/F nie zmienia tej relacji.

Artefakt: [process_oracle.py](../tests/fixtures/e3/process_oracle.py). Autor nie czytał generatora `tla_process.py`, nie importuje `isomodel`, nie wywołuje `execute_step`, parsera wyrażeń ani predykatów zależności wykonawcy. Odczytał wzorzec wcześniejszej wyroczni E3.4 oraz deklaracje adaptera wejść/dowodów wykonawcy (zakresy wskazane przez A: `_check_evidence`, `_question_subject`, `_bind_arguments`, początek `execute_step` do identyfikacji podmiotu). Oczekiwania skutków, guard i grafu pochodzą z YAML/mapowania. `evidence.py` okazało się raportem E2 i nie było źródłem oczekiwanych następników.

## API i semantyka wyniku

- `initial_world()` zwraca literalny pełny Init ośmiu produktów, bez pytań, z jednym wydaniem i pustymi migawką/protokołem. Nie wnioskuje historii z pól stanu.
- `expected_step(model, before, event, inputs=None, *, bounds=None)` zwraca `outcome`, `after`, `records`, `code`.
- `expected_enabled(...)` bada dostępność poprawnego nieograniczonego kroku; `expected_result(...)` daje parę `world/records` albo jawny błąd dla kroku niedostępnego.
- `golden_steps()` udostępnia 28 pełnych kontekstów i ręcznie określonych następników oraz records, po jednym dla każdego ID. Rozwija jawne delty; nie uruchamia relacji ani produkcyjnego kodu.
- `refusal_cases()` udostępnia 103 ręczne oczekiwania odmów roli/stanu/pending/dowodu. `guard_cases()` dodaje 45 izolowanych odmów guard, w tym siedem składowych zgody osobno dla T05 i T07.

| outcome | Znaczenie | after/records |
|---|---|---|
| accepted | legalny krok | pełny następnik i dokładna sekwencja rekordów |
| refused | procesowa odmowa | pełna kopia pre, puste records |
| invalid | wadliwe wejście | pełna kopia pre, puste records |
| unsupported | model poza zamrożoną semantyką | pełna kopia pre, puste records |
| boundary | legalny następnik poza jawnym bounds | pełny kandydat i records, bez zmiany wejścia |

`bounds=None` oznacza relację procesu bez obcinania. Aby badać ograniczenia instancji, trzeba jawnie przekazać `model['test_instance']['bounds']`. Limity pytań, wersji i wydań są oceniane po legalnym kroku; granica nie jest `guard=false`. Model nie jest źródłem wykonywanego DSL w wyroczni: stały SHA-256 kanonicznego modelu bez `test_instance` potwierdza zgodność v0.7, włącznie z nieaktywnymi regułami, opisami, helperem i obserwatorami. Zmieniony model daje `unsupported`; dla mutanta generatora oczekiwania należy obliczać z modelem bazowym. Obsługa mutacji semantyki przez wyrocznię nie jest deklarowana.

Wyrocznia przyjmuje poprawnie ukształtowany pełny świat E2 z całkowitymi numerami wydań, listami zależności/zakresu i `None` dla pustej migawki/protokołu. Porównanie z TLA wymaga reprezentacyjnej konwersji zbiorów/list i `None`/`__null__`, bez dopisywania reguł. Stan wstrzyknięty nie stanowi dowodu osiągalności. Monitory historyczne muszą dostać historię rzeczywiście zaplanowanych zdarzeń, a przy Init historię pustą.

## Dziedziny i kontrola skutków

Relacja przyjmuje wszystkie ID katalogu; nie zamraża r3 ani produktów spoza zakresu. Każda odmiana roli A/R/U jest rozpatrywana przez ten sam predykat; P00 dopuszcza wszystkie trzy, P05 dwie. Nie wylicza całego iloczynu stanów: pełne oczekiwania są funkcją pojedynczego stanu/komendy, a katalogi stanowią konkretne punkty kontrolne.

| Przejście | Istotne wejścia/dziedzina | Pełny skutek lub izolacja |
|---|---|---|
| T00 | wszystkie produkty; predecessor none/katalog | v1, zapis poprzednika; cały graf i typy; reszta zachowana |
| T01 | produkty, checks false/true, bieżące zależności | tylko verified; suspect zależności nie jest dodatkowym guard |
| T02 | produkty, dowód decision/quote | tylko approved; requires_approval i własne suspect |
| T03 | produkty; rejections 0/1/2 | draft i licznik +1, bez nowej wersji |
| T04 | produkty; dowód reference/quote | tylko baselined; zależności baselined |
| T05 | produkty i istniejące pytanie change | zgoda zużyta, v+1, reset licznika i własnego suspect, propagacja/helper |
| T06 | DES/CODE, pozostałe typy odmowa | v+1, licznik 0, własne suspect zachowane; propagacja/helper |
| T07 | produkty i pytanie change/T07 | superseded bez nowej wersji; zużycie zgody, propagacja/helper |
| T08 | produkty | withdrawn; licznik/wersja/własne suspect zachowane; propagacja/helper |
| T09 | draft/verified | deferred i helper, bez propagacji |
| T10 | deferred | draft i helper; licznik i wersja zachowane |
| T11 | produkty; decision/reference | tylko własne suspect=false, dojrzałe i niepodejrzane zależności |
| T12 | produkty; nowe ID pytania | pełne open/change/T05, bieżąca wersja, kolejny age; produkt bez zmiany |
| T13 | draft | tylko własne suspect=false, bez guard dojrzałości zależności |
| T14 | wszystkie old/new z katalogu; decision/reference | jedna krawędź, typy i acykliczność całego grafu, scope, propagacja z pre |
| P00 | general/change; blocking true/false; nowe ID | pełny rekord, jawne blocking, powiązanie tylko change |
| P01 | wszystkie pytania | tylko asked, pojedyncze asked oraz FIFO blocking-first |
| P02 | general: brak/answered; change: approved/rejected; unambiguous | resolved, wynik, dokładny DEC z powiązaniem |
| P03 | asked | tylko open, bez warunku tekstu i bez DEC |
| P04 | open/asked, nieblocking | tylko deferred |
| P05 | deferred, A/U | tylko open, age bez zmian |
| W01 | pusty/niepusty scope, tests false/true, blockers | ready; globalne warunki również przy pustym zakresie |
| W02 | ready/R | tylko reviewed; historia przeglądu poza światem |
| W03 | lista nowych ID, także pusta/wieloelementowa | in_preparation i pełne pytania general/blocking w kolejności listy |
| W04 | reviewed/U, quote, blockers | accepted, głęboka migawka bez id, acceptance number/quote; brak DEC |
| W05 | reviewed/U, nowe ID pytania | in_preparation i jedno general/blocking |
| W06 | accepted/A, pending | nowy numer n+1, kopia scope, puste snapshot/acceptance; stary rekord identyczny |
| W07 | wszystkie ID; decision/quote | dojrzały następca w scope; poprzednik pozostaje |

Każdy przyjęty krok kończy się dwoma obserwatorami newly_suspect, liczonymi względem całego pre. Przejściowe zmiany nie dotykają zapisanych migawek. Propagacja korzysta z niezależnego domknięcia odwrotnych krawędzi, acykliczność z eliminacji Kahna. T14 używa grafu pre. W legalnym DAG zmiana własnych krawędzi e nie musi zmienić zbioru zależnych e; zgodność takiej próby nie oznacza zabicia mutanta pre/post.

## Odmowy, błędy wejść i zakres wyłączeń

Katalogi ręczne zawierają odmowę `from` każdego z 28 ID, rolę każdego ID (dla P00 nieznanego aktora), pending dla 27 ID oraz brak każdej wymaganej składowej dowodu dla siedmiu bramek. Guardy izolują m.in. budżet odrzuceń, własne suspect, dojrzałość zależności, zgodę na właściwy produkt/wersję/operację, zużycie zgody, przygotowanie wydania i zakres naprawy krawędzi. Wyrocznia rozróżnia pełny następnik i odmowę; próby odmów porównują pełne niezmienione after i puste records.

Walidacja odróżnia nieznane/brakujące ID, obowiązkowe argumenty, nadmiarowe pola, typy flag, brak blocking, niewłaściwe powiązanie general/change i wadliwy wynik odpowiedzi. Dowód opcjonalny, jeśli podano, także podlega kontroli simulation/znanych pól. W03 sprawdza całą listę nowych ID przed publikacją następstwa; duplikat lub błąd drugiego pytania nie zostawia pierwszego.

Świadomie nie deklarujemy pokrycia wszystkich jednoczesnych błędów wejścia i priorytetu diagnostyki między nimi. Nie deklarujemy walidacji dowolnego uszkodzonego świata (np. brak pól produktu, powtórzony age, nieistniejące klucze migawek); konteksty są pełnymi stanami o deklarowanych typach. Kontrole generatora dotyczące nieobsługiwanego DSL, przemianowanej reguły P00 i jej zmienionych guard/aktorów są osobnymi próbami kompilatora: wyrocznia modelu bazowego nie interpretuje takiej mutacji. Wszystkie 28 przejść modelu bazowego mają relację, nie ma pominiętej operacji T/P/W.

## Macierz mutacji i oczekiwane różnice

| Mutacja | Konkretna kontrola | Błędny wynik odróżniony od oczekiwania |
|---|---|---|
| T06 kasuje własne suspect | golden T06 | d1.suspect=false zamiast true |
| T05 nie zużywa zgody / gubi składową guard | golden T05 / T05 guard/* | consumed=false albo przyjęcie odmowy |
| T07 akceptuje zgodę T05 | T07 guard/requested_transition | superseded i zużycie niewłaściwej zgody |
| T03 ignoruje limit | T03 guard/budget | trzeci reject zamiast odmowy |
| T10 resetuje licznik | relacja T10 na rejections=2 | 0 zamiast zachowanego 2 |
| T11 pomija zależności | T11 dependency_withdrawn/dependency_suspect | skasowany suspect zamiast odmowy |
| T14 gubi propagację/zmienia predecessor | golden T14 | c1.suspect=false / zmieniona historia produktu |
| T14 pomija zakres | T14 guard/scope | naprawiona krawędź przed W07 zamiast odmowy |
| P03 tworzy DEC/zmienia age | golden P03 | niepuste records / inny pełny rekord pytania |
| P02 general domyślnie approved | golden P02 | resolution=approved w świecie i DEC zamiast answered |
| W01 pomija tests dla pustego scope | relacja z scope=[] i tests_ok=false | ready zamiast odmowy |
| W03 tworzy pytania w złej kolejności | golden W03 | q1.age=2 lub q2.age=1 zamiast 1/2 |
| W04 dopisuje DEC | golden W04 | records niepuste zamiast [] |
| W06 nadpisuje accepted | golden W06 | zmieniony releases[1] zamiast identycznej historii |
| W07 usuwa poprzednika | golden W07 | brak r1 w scope zamiast sumy zbiorów |
| helper/obserwator znika | relacja ze zmianą w/poza scope | brak pending albo zachowane ready/reviewed |
| granica wyłącza W06 | expected_step(..., bounds=...) | refused zamiast boundary z pełnym kandydatem |

To przypisanie oczekiwań, nie raport wykonanych zabitych mutantów. Literalne konteksty nie zastępują osiągalnych prefiksów potrzebnych do twierdzeń historycznych S2/S3/S8/S15.

## Weryfikacja samej wyroczni

Przed przekazaniem autorowi generatora sprawdzono zgodność 28 ręcznie rozwiniętych kroków z relacją, 103 ręcznych odmów i 45 izolowanych guardów. Odtworzono wyłącznie wyrocznią zdarzenia zapisanych WIT1–WIT5 od literalnego Init: odpowiednio 29, 33, 54, 13, 40 przyjętych kroków. Nie korzystano z wyników wykonawcy jako oczekiwań. To kontrola spójności artefaktu i zgodności scenariuszy, nie porównanie TLC/E2 ani odbiór E3. Osobny R powinien ocenić również ręczne delty; zgodność dwóch części wyroczni sama nie dowodzi prawdziwości modelu.

## Korekta po niezależnym przeglądzie R

Po zapisaniu pierwotnych oczekiwań R wykrył dwie wady adaptera wyroczni: brak wymaganych `checks_ok`, `unambiguous_answer` albo `tests_ok` był traktowany jak jawne `false`, a sprawdzanie aktora w napisie `ARU` dopuszczało pusty napis i fragmenty napisu. Poprawiono rozróżnienie braku wejścia od logicznego `false` oraz członkostwo w jawnej krotce pełnych identyfikatorów aktorów. Brak potrzebnego faktu daje teraz `invalid`; jawne `false` nadal daje odmowę guard. Odczyt potrzebnego faktu następuje przy ocenie jego składnika guard, bez zastępowania go wartością domyślną.

Dodano `invalid_input_cases()` z 42 ręcznymi oczekiwaniami: brak mapy checks i wpisu konkretnego produktu, brak unambiguous/tests, puste mapy inputs, niepełni aktorzy, brakujące/nieznane identyfikatory i argumenty, nadmiarowe pola, błędne atrybuty pytań i wyniki odpowiedzi, wadliwy drugi finding, zduplikowane findings, niepoprawne typy logiczne, niepoprawne mapy wejść i wadliwe dowody. Katalog obejmuje też odmowy roli/dowodu: o klasyfikacji decyduje jawne pole `outcome`, nie nazwa katalogu. Każdy przypadek zachowuje pełny świat wejściowy i puste records; oczekiwania nie pochodzą z uruchomienia E2 ani translatora.

Te 42 oczekiwania i poprawki powstały **po przeglądzie R**, a nie przed kodem generatora. Pierwotne 28 poprawnych `golden_steps()` pozostawiono bez zmian znaczenia. Ponownie sprawdzono zgodność 28 kroków, 103 odmów, 45 guardów i 42 nowych przypadków adaptera z poprawioną wyrocznią oraz przebiegi WIT1–WIT5. Weryfikacja E2/normalizera/TLC pozostaje osobnym obowiązkiem uprzęży A/R.

Dalsza uwaga R dotyczyła identyfikatora pytania `"none"`: jest on niepustym napisem, dopuszczonym przez kontrakt P00. Usunięto dodatkowy zakaz wyroczni; model nie rezerwuje tego napisu jako identyfikatora pytania. Dodano `valid_input_cases()` z jednym ręcznym pełnym oczekiwaniem dla `P00(A, question="none", attributes={blocking: false})` od literalnego Init: nowe pytanie general/open o age=1, puste records, reszta świata bez zmian. Ta pozytywna kontrola także powstała po przeglądzie R. Po zmianie ponownie sprawdzono wszystkie 219 jawnych oczekiwań.

## Pełne następstwa konkretnych mutantów — uzupełnienie po R

Po wskazaniu przez R, że samo naruszenie `Availability` nie sprawdza błędnego następstwa udostępnionego kroku, zapisano `mutant_expectations()` z 23 ręcznymi oczekiwaniami. Powstały przed **nową próbą porównania pełnych następników**, po wcześniejszej implementacji i wykryciu tej luki przez R. Autor odczytał definicje mutantów i identyfikatory przypadków z listy `specs` testu; nie czytał generatora.

Każdy wpis zawiera pełny rekord wejściowy `case`, identyfikator mutanta/przejścia i pojedynczą zmianę modelu (`field/value`), a także `expected_outcome`, pełne błędne `after`, dokładne `records` i nazwę oczekiwanego naruszenia względem oryginalnej wyroczni. Dziewięć zmian dostępności przypisano do `Availability`, czternaście zmian skutków do `Successor`. Nowa próba powinna dodatkowo potwierdzić dokładne następstwo mutanta, zamiast zakończyć się wyłącznie stwierdzeniem pierwszego naruszenia dostępności.

Oczekiwania powstały przez jawne delty pełnych ręcznych `golden_steps()` i zachowanie zmienionych pól kontekstu odmów. Nie wykonują modelu zmutowanego ani relacji `expected_step`. T03 bez limitu daje licznik 3; T07 z pominiętym guard zużywa pytanie nadal wskazujące T05; T11 z osłabionym guard kasuje suspect mimo zachowanego withdrawn zależności; T14 z pominiętym guard naprawia krawędź, pozostawiając następcę poza scope. P01 z guard=false ma odmowę guard, pełny niezmieniony świat i puste records. P02 ze zmienioną resolution zapisuje approved zarówno w pytaniu, jak i DEC. T10 ma w pre licznik 2, w oczekiwaniu bazowym zachowane 2, a po mutacji 0. Mutant W04 używa `snapshot({})` i oczekuje pustej mapy `{}`, nie braku migawki `None`. Ta lista jest specyfikacją oczekiwań do nowego badania, a nie deklaracją wykonanych wyników TLC/E2.
