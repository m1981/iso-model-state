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


## Kontrola S10 po analizie ramy — 2026-10-30

Kontynuacja po `7215b9c`, polecenie U „Dalej”. Problem operatora: kolejne poprawki nie mogą zmienić treści już podpisanego odbioru. Zrealizowano skończoną kontrolę [P1–P6, domena i budżet §10.5](E3-05-MAPOWANIE.md#105-pierwsza-wykonywalna-kontrola-s10--dziedzina-i-budżet), korzystając z istniejącej pełnej relacji krokowej. Model v0.7 i reguły S/L/F nie zostały zmienione przez ten przyrost. Równoległa korekta rozliczenia G5/DEC-PRO-018 jest odrębna.

| Kontrola | Wynik autorski |
|---|---|
| Rodzina kontekstów | 31 seedów × 32 warianty = 992 konteksty, 1984 stany TLC (pre/post), bez filtrowania przez sprawdzany niezmiennik |
| Legalność i zgodność | 376 legalnych kroków i 616 odmów; wszystkie pełne wyniki porównane z niezależną wyrocznią, legalne także z Pythonem |
| Niepustość S10 | 232 legalne kroki z accepted w pre; każde z 28 ID ma taki przypadek. Całe stare rekordy pozostają równe |
| Zakres i granice | Zmiana T08 poza scope podważa a2 w scope i wymusza następne wydanie; dwa W06 tworzą pełny kandydat wydania 3 poza bounds, bez udawania odmowy procesu |
| Predykaty | Kanoniczny Init i wszystkie pre/post sprawdzone przez WellFormed/ReleaseIndex; osobno 10 jawnych przypadków poprawnych i wadliwych danych |
| Czułość modelu | Cztery rzeczywiste kontrprzykłady: stary state i scope → AcceptedImmutable, numer nowego wydania → WorldReleaseIndex, wadliwa migawka → WorldWellFormed. Sprawdzono wykonane następniki, nie tylko nazwę błędu |
| Reprezentacja Pythona | Mutant dwóch pominiętych kopii daje początkowo poprawną migawkę, a potem zmienia ją przez współdzieloną listę. Kontrola bazowa i izolacja scope W06 przechodzą. To próba pamięci po prefiksie WIT5, poza legalną relacją Step |
| Wykonanie | 4 testy passed; 6 TLC: 2 passed i 4 oczekiwane invariant_violation; 13,60 s, szczyt obserwowany 5 562 929 bajtów danych roboczych |

Rzeczywisty RED przed implementacją zgłosił brak `render_s10`. Błędy składni/typowania z rozwoju nie są dowodami czułości; zwłaszcza snapshot=0 dał błąd TLC. Ostateczny mutant `{number: 1}` daje oczekiwane naruszenie WellFormed i odtworzony błędny następnik. Nie używamy ogólnego porównania z wyrocznią do zaliczenia czterech osobnych monitorów mutantów.

Odtworzenie: `.venv/bin/python scripts/run_e3_process.py --package s10 --output artifacts/e3-s10/reproduction` (nowy katalog). Budżet 300 s / 50 MiB, maksymalnie 8 TLC w tym pakiecie; każde TLC ma 60 s / 256 MiB sterty. Runner mierzy czas/dysk co 0,25 s i na końcu, więc jest to kontrola z interwałem, nie twarda kwota systemu plików. Liczba uruchomień jest sprawdzana po wykonaniu; aktualny pakiet ma stałe sześć. Przekroczenie daje `incomplete_resources`, zmiana źródeł w czasie badania `source_changed`, a nie PASS. Domyślnie pozostają kompaktowe logi, wyniki i hashe, bez dumpów i wygenerowanych modułów.

**Granica wyniku:** rodzina wstrzykniętych kontekstów nie jest pełnym zbiorem stanów ani dowodem ich osiągalności. WellFormed sprawdza normalizowaną dziedzinę, a kodowanie znaczników jako model values dotyczy tej rodziny. Wynik nie zamyka pełnego P1/P2/P6, AC03, dowodu indukcyjnego ani całego E3. S10 nie dowodzi też poprawności utworzenia nowego wydania. Korzyść: odtwarzalny, czuły sprawdzian ochrony odbiorów bez przechowywania wszystkich historii.

**Decyzja agenta E3-DA28, 2026-10-30:** użyć produktu jawnych kontekstów i kontroli pre/post jako ograniczonego sprawdzianu argumentu S10; zachować pełne rekordy i osobno wykrywać mutanty, ponieważ usuwa to konieczność wyliczania historii w tej próbie bez przypisywania jej nieudowodnionej kompletności. Następny krok A: zamknąć specyfikację dziedziny komend i granic pełnego grafu dla istniejącej relacji; R: ocenić kompletność i ewentualne redukcje przed eksploracją. Nie zwiększamy tej rodziny bez nowej konkretnej luki.


Niezależny R `e3_liveness_review` odtworzył końcową wersję: 4 passed, 6 TLC, te same liczby pokrycia i granic; 18,50 s, 5 561 630 B szczytu obserwowanego. Wszystkie 34 hashe źródeł przed/po zgodne oraz zgodne z autorem. Poprzednie uwagi o zmianie spoza zakresu, opisie aliasów, typowaniu i zakresie porównań zamknięte; brak blokerów tej ograniczonej dostawy. Recenzent nie deklaruje pełnego dowodu indukcyjnego. Dowód autora, raport/log R, RED i regresja są w jednej paczce [s10-evidence.json.gz](../tla/e3-05/s10-evidence.json.gz); format: słownik ścieżka → tekst, z manifestem i SHA-256 zawartości. Historyczny manifest E3.5 pozostaje bez zmiany.

Regresja dotychczasowej relacji: **15 passed**, 4 nowe testy pominięte celowo (sprawdzone osobnym pakietem), 89,28 s i 72 TLC (44 passed / 28 oczekiwanych invariant_violation). Nie ponawiano całych historycznych 529 testów repozytorium. Paczka S10 zajmuje **10821 B**; SHA-256 `2bdf3bb80878aee842b0155b0819ea23709a2fc9fad0009d15ff329c5264b3e1`. Skrypt spójności modelu: 413 kontroli OK.

## Generator wyborów i próba grafu — 2026-10-30

Wykonanie na polecenie U „wykonaj”, według zrecenzowanego §11 z `f93f8ae`. Cel przyrostu: badanie nie ma pomijać odmowy, innego pytania, kilku uwag lub legalnej kontynuacji przekraczającej granicę. Generator nie używa listy zadanych kroków: wybory zależą od bieżącego świata, a skutki nadal oblicza wspólna relacja Raw.

Dostarczono `tla_choices.py`, testy i niezależną wyrocznię komend, rozszerzenie istniejącego runnera `--package choices` oraz parsera dumpu. Rzeczywisty RED: brak modułu `tla_choices` przed implementacją. Końcowy pakiet testowy: **14 passed**, w tym cztery zakończone małe TLC, w 13,14 s. Przed końcowym pakietem wykonano cztery rozwojowe TLC — razem osiem małych uruchomień, bez podnoszenia ich limitu 60 s/256 MiB. Osobno jedna próba pełnej instancji, opisana poniżej. Model YAML, właściwości, kryteria i F bez zmiany.

| Kontrola | Wynik i granica |
|---|---|
| Zbiory wejść | Niezależna enumeracja zgadza się z Pythonem w Init, 28 kontekstach golden, zapełnionym rejestrze i małej instancji. Dwa pełne zbiory TLC porównane z wyrocznią: Init 3750 komend, kontekst 7 produktów/3 pytań 4023 |
| Legalność i adapter | Wszystkie komendy Init oraz świata z trzema resolved/general przechodzą kontrolę reprezentacji adaptera; po 14 legalnych: w pierwszym 14 wewnętrznych, w drugim 8 wewnętrznych i 6 nowych P00 z q4 poza bounds. Brak recyklingu ID |
| Pełne następniki TLC | 60 przypadków: 28 operacji, ich 28 przemianowań pytań, dodatkowe ID none i trzy kandydaty poza bounds (W03 cztery uwagi, T06 wersja 4, W06 wydanie 3); pełny world/records zgodny z niezależną wyrocznią |
| Czułość wyborów | Wykryte pominięcia rejected, T07 w pytaniu, drugiego pytania, P00(R), wieloelementowego W03 i W06. Osobno mutacja katalogu IR usuwająca W06. To testy generatora, nie nowe mutanty właściwości S/L |
| Eksport i CTL | Mały jawnie ograniczony profil: 3 wierzchołki, 2 krawędzie, 3 Win. Kanoniczny Init/Choose: 14 etykiet; sześć P00 A/R/U prowadzi do dwóch różnych światów, wszystkie etykiety zachowane. CTL odróżnia Win/unknown/naruszenie i odrzuca niekompletność; boundary=done jest wykrytym błędnym wynikiem |
| Zmiana nazw i braki | W TLC: ID none/p1 i cytat none pozostają danymi. Dla __null__ wykonano test literalnego kodowania; słownik przemianowań zawiera ten wariant, ale konteksty golden go nie używają. None migawki/protokołu jest odrębnym model value. Parser zachowuje klucze historii (ID,version) |
| Regresja | Nowy parser odczytał 63 istniejące dumpy E3.5, 925 stanów. Pięć istniejących testów odmowy niepotwierdzonego wyniku i narzędzia przeszło; nie uruchamiano ponownie historycznej pełnej regresji repozytorium |

Niezależny R przed próbą: 10 testów Python passed, cztery TLC celowo nieuruchamiane ponownie; osiem własnych przypadków CTL porównanych z osobnym algorytmem osiągalności. R zweryfikował cztery istniejące logi TLC wraz z hashami, dwa zbiory komend i 32 wcześniejsze oczekiwania następników; nowe 28 przemianowań uruchomił dopiero końcowy pakiet autora. R odtworzył także mocniejszy eksporter na małym dumpie. Brak blokerów startu próby; nie przypisujemy R osobnego uruchomienia Javy. Argumenty reprezentacji i warunki ich ważności: §11.7 mapowania.

Odtworzenie: `.venv/bin/python scripts/run_e3_process.py --package choices --output artifacts/e3-choices/reproduction` (nowy katalog). Pakiet uruchamia testy, potem jeden graf od kanonicznego Init; brak automatycznych ponowień. Monitory grafu obejmują S1/S2/S3/S8/S10/S15 oraz numerację/pending i monotoniczność granic, nie całe S. Fazy Choose/Commit służą eksportowi i nie są badaniem LTL. Przekroczenie zasobów ma kod 3/status incomplete_resources i pozostawia dane diagnostyczne; nie daje PASS S/CTL/L.

**Wynik jedynej eksploracji:** `incomplete_resources`, przyczyna `raw_bytes`; nie zgłoszono naruszenia przed zatrzymaniem. Graf działał 126,22 s, cały pakiet 139,87 s. Szczyt obserwowany grafu 105 045 139 B, całego katalogu pakietu 105 047 278 B, wobec limitu 104 857 600 B (100 MiB). Niewielkie przekroczenie wynika z kontroli co 0,25 s i zatrzymania procesu; nie jest to twarda kwota systemu plików. Nie podniesiono limitu ani nie ponowiono eksploracji.

Ostatni pomiar TLC, **nie końcowy**: 38 004 stany wygenerowane, 24 835 różne stany, 6024 w kolejce. Stan TLC obejmuje także techniczne krawędzie Choose. Po zatrzymaniu strumieniowo odczytano 25 340 pełnych rekordów dumpu: **4845 wierzchołków procesu i 20 495 etykietowanych krawędzi**, w tym 48 wyjść max_questions. Ostatni rekord jest ucięty. Są to liczby zapisanego fragmentu, nie końcowa wielkość grafu lub liczba całkowicie rozwiniętych wierzchołków. Fragment obejmuje 15 z 28 ID operacji i zero krawędzi z accepted w pre; **nie zalicza ponownie S10 ani pełnego pokrycia S**. `counts_final=false`, `export_complete=false`, `ctl=not_performed`.

Zachowano rzeczywistą krawędź graniczną State 18558: P00(A,q4,general,blocking=false), liczba pytań 3→4. Prefiks trzech P00 zrekonstruowany z rekordów pytań od Init został odtworzony w Pythonie i niezależnej wyroczni; czwarte wywołanie daje ExplorationBoundary przy oryginalnych bounds. Izolowane wykonanie z max_questions=4 daje dokładnie zapisany pełny następnik TLC. To świadek legalnego wyjścia poza badanie, **nie naruszenie procesu**. R niezależnie sprawdził tę samą krawędź i prefiks. W Git pozostaje ten mały świadek, nie cały roboczy dump.

Końcowy R zweryfikował 37 zgodnych hashów źródeł przed/po, hashe logów/modułów/konfiguracji i wszystkie 60 oczekiwań następników. Nie uruchamiał nowego TLC; niezależne odtworzenie wykonawcze dotyczy Pythona/CTL, a TLC sprawdził na zapisanych wynikach. Skorygowano zawyżający zakres opis __null__: wykonano jego test literalny, nie przemianowanie w TLC. Kopia mapowania z chwili badania pozostaje wewnątrz dowodów, ponieważ korekta opisu zmienia później jego hash. Po badaniu poprawiono też retencję runnera: po sukcesie usuwa własny katalog graph razem z probes; przy niepowodzeniu lub --keep-raw zachowuje oba. Osobny test czterech kombinacji przeszedł (1 passed, 14 deselected), bez ponawiania TLC. Ta ścieżka usuwania nie działała w zakończonej kodem 3 próbie. R sprawdził poprawkę retencji i test bez uwag, read-only i bez nowego TLC. Zachowano źródła runnera i testów z chwili badania; generator, parser i model pozostały identyczne. Wynik jest gotową ograniczoną dostawą techniczną, nie odbiorem E3.

**Decyzja agenta E3-DA30:** zatrzymać próbę przy zaplanowanym limicie i zachować status nieukończony; nie przechodzić do CTL na fragmencie ani do większego budżetu. Pomiary pokazują istotny koszt reprezentacji krawędzi oraz dominację zgłoszeń pytań (12 416 z 20 495 zapisanych krawędzi to P00). To dane do doboru redukcji, nie dowód, że można usunąć pytania lub role. **Następny krok A:** skonkretyzować lematy i certyfikat strategii L1 z §11.5 (pending, świeżość wydania, typy/DAG, malejąca ranga), a z R ocenić, jak wykorzystać go do uzasadnienia kontynuacji bez ponawiania ogromnego grafu. Sam certyfikat nie zastępuje przyjętego AC04. Przed kolejną eksploracją potrzebny jest jawny argument redukcji; pozostałe S/L/F i OBS pozostają otwarte, E4/E5 zachowują kolejność.

Dowody tego przyrostu: [choices-evidence.json.gz](../tla/e3-05/choices-evidence.json.gz), słownik ścieżka → tekst z manifestem. Zawiera logi końcowego pakietu i wcześniejszych czterech TLC, raport z hashami, RED, niezależny zakres R, regresję parsera, opis fragmentu i pełnego świadka granicy. Dane robocze zatrzymanej próby pozostawiono w ignorowanym artifacts do diagnostyki; nie trafiają do Git.

Paczka dowodów: **54400 B**, SHA-256 `020a9ca29ff2ddbfca1aeb52f529f1173c3b659844ac571bd79aaa55b5867ad7`. Wewnętrzny manifest sprawdzony; trzy źródła zmienione po badaniu mają zachowane oryginały i opis zmian. Generator, parser i model są zgodne z wykonaniem.


## Kampania E3-LIMIT-01

2026-10-30. Przyjęta przez DEC-PRO-019, U: „D1 tak wykonaj”. Baza kodu `f90efc9`; dokumentacja propozycji była zmianą roboczą, przyjęcie i rejestr zapisano przed badaniami. Model v0.7, G/S/L/F, bounds i AC bez zmiany. Wynik kampanii nie jest odbiorem E3.

### Rejestr nakładu i zasobów

| Pakiet / wykonawca | Podlimit | Początek UTC | Koniec / zużycie | Wynik |
|---|---:|---|---|---|
| K1 / A | 60 min | 2026-10-30 21:52:05 | 21:54:55 / 170 s | metoda oceniona; K2 niedopuszczone |
| K1 / R e3_limit_review | 30 min | 2026-10-30 21:52:23 | 21:54:09 / 106 s | niezależna ocena metody, read-only; rekomendacja K1→K3 |
| K2 / A i R | 180 min | — | 0 s | pominięte zgodnie z regułą stop K1 |
| K3 / A | 60 min | 2026-10-30 21:54:55 | 21:57:17 / 142 s + 60 s rezerwy finalizacji = 202 s | raport, kontrole i punkt wznowienia; rezerwa rozliczona konserwatywnie |
| K3 / R e3_limit_review | 30 min | 21:56:05 i 21:56:57 | 21:56:35 i 21:56:59 / 32 s | uwaga poprawiona i potwierdzona; brak blokerów raportu |

Limity K1 90 min, K2 180 min, K3 90 min; nakład równoległych wykonawców sumuje się. K1 zakończone po 276 s łącznego nakładu; K2 niedopuszczone; K3 zamknięte po 234 s rozliczonego nakładu. **Razem 510 s (8 min 30 s), w tym 60 s konserwatywnej rezerwy na zapis końcowy i odpowiedź.** Niewykorzystany budżet nie uruchamia nowych prac. Nowe TLC: małe 0/32, duże 0/2 (drugie tylko odtworzenie ukończonej próby); nowe dane robocze 0/100 MiB. Historyczna eksploracja nie jest ponawiana. Aktualizacja przed przekazaniem sesji i nie rzadziej niż co 15 min aktywnej pracy. Rejestr obejmuje również prace bez kodu/TLC.


### OBS — wynik i rozliczenie AC01–09

**Wynik kampanii: nierozstrzygnięte wobec pełnego DoD E3; K2 pominięte na podstawie oceny K1.** Nie wykazano nowego naruszenia modelu. Nie ma nowego PASS TLC/CTL ani kontrprzykładu własności. Wynik pozytywny oceny wykonalności polega na uzasadnionym odrzuceniu konkretnego kosztownego badania, nie na dowiedzeniu całego procesu. K3 kończy kampanię, nie odbiera E3.

| AC / związek z DoD | Istniejący materiał i wynik | Brak / zależność / status końcowy |
|---|---|---|
| AC01 / DoD1,8 | Wspólna relacja 28 przejść, 213 kroków WIT/E2 od Init, wszystkie ID i istotne odmowy; raport E3.5 i author-evidence | **Wykazane w zakresie opisanych prób:** pokrycie relacji krokowej. Nie utożsamiać z pełnym grafem; ten należy do AC03–05. |
| AC02 / DoD9, implementacja | Niezależna wyrocznia, RED/GREEN, pełne następniki, 148 odmów, zmiany danych; generator wyborów z osobną wyrocznią, recenzje i hashe | **Wykazane w zakresie opisanych prób:** zgodność w skończonych próbach. Brak nowej redukcji/translatora wymagającego walidacji; nie jest to uniwersalny dowód implementacji. |
| AC03 / DoD3 | E3.1–4, monitory śladów E3.5, rodzina S10 i niekompletna eksploracja; szczegóły powyżej | **Nieukończone:** brak pełnej kontroli wszystkich 16 S na wymaganej relacji. Samo dodanie monitorów do nieukończonego grafu nie zamknie AC03. |
| AC04 / DoD4 | Zweryfikowany algorytm CTL na małych grafach; ręczny argument L1 z lematami i rangą w §12.1 mapowania | **Nieukończone:** brak kompletnego grafu wymaganej instancji i wyniku AG EF done. Argument konstruktywny nie zastępuje przyjętej metody odbioru. |
| AC05 / DoD4 | Przyjęte warunkowe L/F (DEC-PRO-017), wcześniejsze badania wstępne i analiza §11.5/12.3 | **Nieukończone:** brak niepustej abstrakcji nieskończonych zachowań/F i obserwacji tests_ok; bounds nie mogą zastąpić przesłanek. L4 ma wcześniejsze sprawdziany budżetu, nie zamykające całego AC05. |
| AC06 / DoD6 | Historyczne mutanty E2/E3.1–4, 23 krokowe i pięć monitorów E3.5; rodzina S10 i mutanty generatora | **Nieukończone:** nie ma pełnego rozliczenia wszystkich wymaganych właściwości, w szczególności temporalnych w brakującej metodzie AC05. Liczba mutantów nie zastępuje macierzy pokrycia. |
| AC07 / DoD7 | WIT1–5 wykonane w E2 i TLC E3.5; model/zmiany intencji przyjęte DEC-PRO-005/008/009/010, dostawa E2 odebrana DEC-PRO-012 | Część wykonawcza wykazana. **Nie zamknięto pełnego rozliczenia przeglądu U dla świadków aktualnej dostawy E3.** Istniejące zgody zachowane; brak nowego przypisania U podpisu ani żądania ponownego zatwierdzenia zaakceptowanej treści. |
| AC08 / DoD5 | Historyczne raporty, hashe, logi i granice; niniejsze OBS rozlicza wszystkie AC i rejestr kosztu | **Rozliczone dla wykonanych prób:** odtwarzalność i jawność wyniku; brak pełnych liczb stanów/czasu ukończonego grafu, bo takiego wykonania nie było. Nie zastępuje DoD5 dodatnim wynikiem. |
| AC09 / DoD10 | Historyczne niezależne przeglądy dostaw; K1 obecnej kampanii ocenione przez R, wynik poniżej | Przegląd raportu K3 podany niżej; **całe E3 niegotowe do pozytywnego odbioru** z powodu AC03–06. Zamknięcie kampanii nie jest podpisem U pod E3. |

DoD2 (struktura/G5) pozostaje rozliczany osobno zgodnie z DEC-PRO-018; ta kampania nie odbiera ponownie E2 i nie nadaje wyniku G5 przez brak nowych błędów. DoD9 dotyczący realnej historii oraz zastosowanie E5/końcowy DoD10 pozostają poza wykonaną kampanią. Próba P0–P4 nie zastąpiła E4 ani pomiaru pełnych korzyści z karty celu.

### Dlaczego K1 nie dopuściło K2

1. **Istnienie drogi można uzasadnić prościej niż wyliczaniem wszystkich historii:** niezmienniki typów/DAG, indeksu i pending oraz strategia W06/T00/T08 dają co najwyżej 17 kroków do done dla 8 produktów. Jest to droga obejmująca decyzję U o wycofaniu pracy; nie gwarancja sukcesu produktu. Argument, rama operacji i granice są w [§12.1 mapowania](E3-05-MAPOWANIE.md#121-konstruktywny-argument-l1-i-jego-granica). Bez zmiany AC04 nie zaliczamy nim wymaganego CTL.
2. **Wybrana redukcja zapisu nie wystarczy:** konstrukcja co najmniej 1 769 472 osiągalnych światów, mieszczących się w bounds, daje co najmniej 607,5 MiB samych nazw pięciu pól ośmiu produktów w pełnym tekście dumpu, już bez wierzchołków Choose/Commit. Szczegółowy argument 4^8·3^3 i warunki poprawności kontrakcji w §12.2. To dolna granica dla tego formatu, nie pomiar całego grafu ani twierdzenie o wszystkich algorytmach. Limit kampanii 100 MiB uniemożliwia ukończenie tego kandydata. Nie wykonywano próby tylko po to, by uzyskać spodziewany timeout/limit.
3. **Postęp wymaga innej reprezentacji zachowań:** przy obecnym F1 rejestr nie może przestać przyjmować świeżych pytań; każde nieskończone uczciwe zachowanie opuszcza skończone bounds. Brakuje też obserwacji tests_ok poza W01. Wynik dotyczy adekwatności metody, nie wykazanej fałszywości L/F. Większy limit pytań nie usuwa tego problemu.
4. **S oceniono osobno:** nie ma nowej konkretnej luki uzasadniającej rozszerzenie skończonej rodziny S10, a pozostałe S wymagają pełnego grafu lub przygotowanej indukcji/redukcji. Nie przygotowano zamykającego AC03 zobowiązania w obecnym kandydacie. Brak L sam w sobie nie był powodem odmowy badania S.

### Niezależny przegląd i identyfikacja materiału

R `e3_limit_review`, K1 21:52:23–21:54:09 UTC (106 s), osobny przebieg bez historii tworzenia: przeczytał YAML, właściwości, mapowanie, kod i istniejący format dumpu. Potwierdził konstrukcję 4^8·3^3, dolną granicę 607,5 MiB, lematy/rangę L1 i braki AC04/05; rekomendował K1→K3. Bez TLC, testów, edycji lub nowych plików. Nie przypisujemy mu wykonawczego potwierdzenia dowodu; jest to recenzja argumentów i wykonalności.

K3: R sprawdził końcowy argument i macierz AC; zgłosił jedną korektę reguły dalszej kampanii (zakres **i** dodatkowy limit **i** nowa zgoda, zamiast alternatywy). Korektę wdrożono; AC01/02/08 otrzymały jawne etykiety ograniczone do wykonanych prób. R potwierdził poprawne zachowanie wcześniejszych zgód przy AC07. Wynik końcowego sprawdzenia korekt i czas są w rejestrze powyżej; ocena dotyczy raportu kampanii, nie odbioru E3.

Kontrole dokumentacji: 413 sprawdzeń strukturalnych modelu OK (skrypt sprawdza zapis DEC-PRO-003–010, nie dowód G/S/L ani nową DEC-PRO-019); katalog 631/631 plików, bez błędów; git diff --check bez błędów. Nowy wpis DEC-PRO-019 sprawdzono przez odczyt zgody, limitów, pól Zmienia/Przejrzane i odnośników. Bez ponowienia niezmienionych testów wykonawczych.

Kod/model/testy/narzędzia pozostają zgodne z `f90efc9` (sprawdzone git diff dla model/process.yaml, WLASCIWOSCI, src, tests, mutants, tools, uv.lock). Historyczne pięć pozycji manifestu E3.5 i wewnętrzny manifest choices-evidence sprawdzone przez SHA-256, bez uruchamiania ponownie testów. Dokumentacja niniejszej kampanii jest nowa; nie przepisuje hashów ani zakresu dawnych wykonań. Nie powstały nowe wygenerowane grafy, dumpy ani paczka powielająca dowody.

Odtworzenie analizy: §12 mapowania podaje konstrukcje, operacje, lematy i rachunek; źródła oraz istniejące archiwa są w repo. Sprawdzenie rachunku: `4**8 * 3**3 = 1769472`, `1769472 * 8 * 45 = 637009920`, podzielone przez `2**20 = 607.5`. Nowych stanów wyenumerowanych przez TLC: nie dotyczy; uruchomień 0, czasu TLC 0, surowego zapisu badania 0. Danych z historycznego grafu nie kasowano ani nie zaliczano do nowej kampanii.

### Zamknięcie i rekomendacja

**Wykonanie reguły stop / rekomendacja A:** kampania zakończona z wynikiem nierozstrzygniętym dla pełnego E3; nie uruchamiać następnej automatycznie. Zachować model, działający wykonawca, sprawdzone przypadki i nowe argumenty jako materiał o jawnych granicach; nie deklarować spełnienia całego DoD ani nie odbierać E3. Ta rekomendacja wykonuje regułę stop już przyjętą w DEC-PRO-019, nie wymaga ponownej zgody na samo zakończenie kampanii.

**Jedno dalsze zagadnienie do U:** rozstrzygnięcie losu projektu po zapoznaniu się z raportem. E4/E5 pozostają niewykonane i nie startują automatycznie. Jeżeli U wybierze dalszy rozwój, nowa kampania wymaga łącznie konkretnego zakresu, dodatkowego limitu i nowej zgody U, a nie kolejnego „Dalej” odnawiającego ten budżet. Zmiana AC, F lub instancji dodatkowo wymaga jawnego rozstrzygnięcia konkretnej propozycji. Nie przedstawiamy teraz nieprzygotowanej metody jako gotowej decyzji do podpisu. Otwarte właściwości są przypisane w macierzy; techniczna obsługa przyszłej decyzji należy do A, wybór dalszej inwestycji do U.
