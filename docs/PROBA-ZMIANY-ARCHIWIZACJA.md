# Próba praktyczna SDLC: zastąpienie usuwania archiwizacją

Zaktualizowano: 2026-10-29. Wersja pierwotnych założeń: **0.3**, zachowana do rozliczenia. Bieżący etap i następny krok: [rejestr próby w produkcie](../artifacts/worktrees/vcs-lite-archive-trial/packages/vcs_lite/docs/PROBA-ARCHIWIZACJI.md); umiejscowienie w projekcie głównym: [PLAN](../PLAN.md). §12–17 zawierają dopasowanie przypadku, wyniki, przebieg przekazania i końcową ocenę. §3–10 zachowują pierwotne założenia; nie wszystkie pasują do wybranego produktu. Nagłówek nie powiela już statusu etapów, który wcześniej pozostał nieaktualny.

Podstawa: przyjęcie przez U kierunku praktycznej oceny i polecenie „przemysl i zapisz zalozenia i DoD do wykonania proby”. Punkt wyjścia: końcowy fragment [zapisu rozmowy](../informative/ROZWAZANIA-SDLC-2026-10-28.md#6-asystent--odpowiedź), od „Z tych przykładów wynika ważne wymaganie dla naszego podejścia…”. Cel użytkowy pozostaje w [karcie celu](KARTA-CELU-I-ZAKRESU.md). Ten dokument konkretyzuje próbę; szczegółowe reguły biznesowe poniżej są rekomendacją, nie już zaakceptowanym wymaganiem wybranego programu.

## 1. Co chcemy sprawdzić

**Czy operator i agent potrafią bezpiecznie przeprowadzić trudną zmianę w istniejącym programie i zachować zrozumiały kontekst przy małym nakładzie dokumentacyjnym?**

Zmiana zastępuje trwałe usuwanie zadania archiwizacją i przywracaniem. Przechodzi przez współistnienie implementacji, ograniczone włączenie nowej ścieżki, migrację danych, niepowodzenie i wycofanie starego zachowania. Strangler Fig realizujemy przez rozdzielenie i stopniowe zastąpienie fragmentu aplikacji; osobny mikroserwis nie jest wymagany.

Badamy dwa wyniki osobno:

- **Program:** czy poprawnie działa przed zmianą, w stanach przejściowych i po niej, również po błędzie lub ponowieniu operacji.
- **Proces współpracy:** czy wiadomo, jaka reguła obowiązuje, co zmiana narusza, na co U się zgodził, jakie dowody są aktualne i co należy zrobić dalej.

Próba ma dostarczyć działającą zmianę na izolowanej kopii rzeczywistego programu oraz ocenę procesu. Same dokumenty, deklarowane wyniki i syntetyczne protokoły nie spełniają jej technicznego DoD. Dane testowe mogą i powinny być sztuczne; kod i sprawdzenia mają być rzeczywiście uruchomione.

## 2. Granice i warunki wejścia

Jedna aplikacja, jeden rodzaj obiektu, jedno miejsce przechowywania danych, jeden operator U, wykonawca A i niezależny R. Brak produkcyjnego wdrożenia, prawdziwych danych klientów, pełnego silnika procesu, nowego CLI procesu, nowego systemu flag, migracji całego repozytorium lub formalnego dowodu wszystkich możliwych przebiegów.

A dobiera bazę i przed wykonaniem uzupełnia poniższe warunki. Nie przerzuca na U wyszukiwania programu ani projektowania rozwiązania.

| ID | Warunek wejścia / odpowiedzialność |
|---|---|
| START-01 | A wskazuje istniejące repozytorium i commit bazowy, rzeczywistą funkcję usuwania, wszystkich znanych wywołujących oraz komendę uruchomienia i testów. Program ma trwałe dane i możliwy do wydzielenia fragment tej funkcji. |
| START-02 | A potwierdza odtwarzalny stan początkowy i izolację: osobna gałąź/worktree lub kopia, osobna baza/fixture, brak użycia produkcyjnych sekretów i zewnętrznych skutków. Zachowuje identyfikację bazy i zastanych zmian. |
| START-03 | A przedstawia gotową politykę zmiany z §3 dopasowaną do znalezionego kontraktu. U rozstrzyga zmianę istniejącego zachowania, granice upoważnienia oraz mierniki kosztu z §8 przed ich użyciem jako bramki. Zgoda na ogólny kierunek już istnieje; nie prosimy o nią ponownie. |
| START-04 | A zapisuje wyrocznie przypadków z §6 przed implementacją. R ocenia konflikt reguł, właściciela zapisu, niedozwolone konfiguracje i granicę rollbacku. Nie jest to odbiór produktu za U. |
| START-05 | A zapisuje miejsce próby w bieżącej kolejności prac i jej granicę zakończenia. Niniejszy zapis założeń nie jest odbiorem N1–N3 ani dowodem E3. Jeśli uruchomienie zmienia kolejność zapisaną w PLAN, konkretne umiejscowienie musi uwzględnić najnowszą zgodę U i znaleźć się w punkcie wznowienia przed kodem. |

**Baza wybrana przez U:** vcs_lite w monorepo byte-brewery, commit i izolacja w §12. Rzeczywista operacja dotyczy wpisu obserwowanego repo, nie zadania; korekta zakresu w §13. Nie tworzymy nowej aplikacji demonstracyjnej.

## 3. Proponowana polityka biznesowa do dopasowania do bazy

Istotny konflikt: dotychczasowa operacja obiecuje trwałe usunięcie, a nowa polityka wymaga zachowania obiektu. Zmiana tego kontraktu musi być jawna w decyzji, interfejsie, testach i opisie użytkowym.

| ID | Proponowana reguła i granica |
|---|---|
| REQ-ARC-01 | Zadanie ma stabilne ID oraz stan active/archived. Archiwizacja zachowuje dane objęte kontraktem i wyłącza obiekt ze zwykłej listy. Przywrócenie zachowuje ID i przywraca dostępność. Uprawnienia i granica właściciela/workspace nadal obowiązują. |
| REQ-ARC-02 | Po aktywowaniu polityki wycofania trwałego usuwania żadne obsługiwane wejście aplikacji nie może fizycznie usunąć takiego zadania. Dotyczy interfejsu, starej operacji/API, zadań w tle i wznowionych poleceń. Nie jest to ochrona przed administratorem wykonującym dowolny SQL poza aplikacją. |
| REQ-ARC-03 | Stare wywołanie usunięcia po granicy wycofania dostaje jednoznaczną odmowę z instrukcją użycia archiwizacji; nie zwraca pozornego sukcesu i nie zmienia po cichu swojego znaczenia. Dokładny kod błędu dopasujemy do istniejącego interfejsu. Stare klienty otrzymują opisaną ścieżkę przejścia. |
| REQ-ARC-04 | Nowa ścieżka może być dostępna tylko wskazanej grupie/workspace. W grupie bez nowej funkcji po wycofaniu usuwania operacja jest czasowo niedostępna, a nie zastępowana trwałym usunięciem. U musi świadomie zaakceptować tę konsekwencję albo zmienić strategię kompatybilności przed próbą. |
| REQ-ARC-05 | Ponowienie polecenia z tym samym ID i treścią nie wykonuje skutku ponownie. Użycie tego samego ID dla innej treści/operacji jest odrzucane. Po archive(A), restore(B), retry(A) zadanie pozostaje przywrócone; wynik historycznej operacji A nie jest deklaracją aktualnego stanu zadania. Kontrola dostępu obowiązuje także przy odczycie zapamiętanego wyniku. |
| REQ-ARC-06 | Dane fizycznie usunięte przed zmianą pozostają nieobecne. Migracja nie obiecuje ich odtworzenia. Kontrola „bez utraty danych” dotyczy obiektów obecnych na wejściu próby oraz utworzonych podczas niej. |

Przed kodem zapisujemy, które wcześniejsze kryteria zostają zastąpione, które nadal obowiązują i od jakiego momentu. Usunięcie testu dawnego zachowania wymaga powiązania z tym rozstrzygnięciem; zielona regresja po dowolnym skasowaniu niewygodnych testów nie jest dowodem.

## 4. Stan przejściowy, flaga i właściciel zapisu

Jednostką oceny jest zestaw: **wersja kodu + wersja schematu + stan/migawka danych + konfiguracja i jej generacja + grupa użytkowników + operacje w toku**. Commit sam nie identyfikuje zachowania działającej aplikacji. Zaakceptowany manifest wydania pozostaje historyczny; późniejsze przełączenia konfiguracji mają własny zapis.

A wybiera najprostszy mechanizm dostępny w programie. Rekomendacja: jedna flaga udostępnienia archiwizacji na workspace/grupę oraz trwała granica polityki wycofania usuwania. Granica nie jest flagą, którą wyłączenie nowej funkcji automatycznie cofa.

| Etap | Kod / dane / ekspozycja | Dozwolone działania i dowód przejścia |
|---|---|---|
| P0 — baza | Oryginalna wersja B0; stare dane i usuwanie. | Odtworzone testy i zidentyfikowane wszystkie wejścia. Zachowany niezmienny commit oraz fixture. |
| P1 — rozszerzenie | Wersja zgodności B1: obsługa nowego stanu danych, strażnik wycofania usuwania, nowa ścieżka ukryta; stara implementacja nadal obecna. | Przygotowanie schematu i sprawdzenie zgodności. Przed aktywacją polityki zachowanie stare jest jawnie testowane; po aktywacji usuwanie odmawia dla wszystkich wejść. |
| P2 — współistnienie | Wybrana grupa ma archiwizację włączoną, pozostałe wyłączoną. Migracja danych może jeszcze trwać. | Jednoznaczny właściciel zapisu dla każdej operacji. Porównanie starej/nowej ścieżki nie wykonuje dwa razy skutków. Monitoring testu wskazuje kod, konfigurację i grupę. |
| P3 — pełne przełączenie | Nowa ścieżka dla wszystkich grup próby; dane uzupełnione; stare wywołania jawnie odrzucane. | Zakończone i uzgodnione operacje w toku, brak pozostałych destrukcyjnych ścieżek, wymagane testy i przegląd. |
| P4 — usunięcie starej implementacji | Usunięto zbędny stary kod i przejściową flagę; utrzymano potrzebną odpowiedź kompatybilności dla starego wywołania. | Regresja po usunięciu, brak odwołań do starej implementacji, usunięcie starych ustawień nie reaktywuje funkcji. Historia wydań zachowana. |

**Warunek aktywacji polityki:** wszystkie obsługujące tę operację instancje i procesy w tle muszą już respektować strażnik B1 albo zostać odłączone od ruchu. Obecna lub niezidentyfikowana stara instancja B0 blokuje aktywację; sama zmiana flagi w nowej instancji nie zabezpiecza starego wykonawcy. B1 musi czytać zarówno rekordy bez nowego pola, jak i rekordy zarchiwizowane, zachowując właściwą widoczność.

W P2 kontrolujemy również konfigurację błędną, nieznaną grupę i brak odczytu ustawień. Domyślne zachowanie ma zachować zakaz trwałego usuwania; brak konfiguracji nie może oznaczać powrotu do B0. Nie badamy arbitralnych kombinacji wielu flag ani infrastruktury rozproszonej, jeśli nie występuje w wybranej bazie.

**Operacje w toku:** decyduje kolejność skutecznego zapisu względem aktywacji polityki, nie tylko chwila przyjęcia żądania. Operacja usuwania przyjęta wcześniej, lecz zatwierdzana po granicy, ma zostać odrzucona. Mechanizm synchronizacji dobieramy do magazynu danych; lokalny lock w jednej instancji nie jest dowodem ochrony wielu procesów. Jeżeli baza jest wieloprocesowa, próba musi objąć rzeczywistą granicę współdzielonego zapisu.

## 5. Migracja, niepowodzenie i rollback

- Dla istniejących zadań migracja uzupełnia brakujący stan jako active; nie nadpisuje nowszego archived lub restore. Postęp migracji i zmiana danych muszą umożliwiać bezpieczne wznowienie po przerwaniu.
- Próbę przerywamy w kontrolowanych punktach: po części rekordów oraz między skutkiem polecenia a potwierdzeniem dla wywołującego. Wznowienie i ponowienie mają zachować uzgodnioną semantykę.
- Wyłączenie flagi ogranicza dostępność nowej funkcji, ale zachowuje dane zarchiwizowane i obowiązującą politykę usuwania.
- Po aktywacji polityki B0 nie jest dopuszczalnym celem rollbacku, jeżeli omija strażnik lub błędnie interpretuje nowe dane. Kandydatem jest zidentyfikowane wydanie zgodności B1, sprawdzone na danych zapisanych już przez nową ścieżkę. Instrukcja wdrożenia musi odrzucać wskazany niedozwolony cel; nie deklarujemy ochrony przed dowolnym ręcznym uruchomieniem starego binarium poza procedurą.
- Po usunięciu kompatybilności w P4 ponownie określamy dozwolone cele. Jeśli powrót jest niemożliwy, dokumentujemy naprawę naprzód. Backup nie oznacza, że odtworzenie go bez utraty późniejszych danych jest bezpiecznym rollbackiem.
- Nie wykonujemy rzeczywistego usuwania danych użytkownika. Wszystkie celowo destrukcyjne działania starej wersji oraz awarie dotyczą wyłącznie identyfikowalnych danych testowych w izolowanym środowisku.

## 6. Zamknięty zestaw scenariuszy i wyroczni

Przed implementacją każdy przypadek otrzymuje konkretne dane wejściowe i oczekiwane obserwacje. Oczekiwanie zapisuje się niezależnie od wyniku kodu. Znane ograniczenia bazy są jawne; brak wymaganej próby nie staje się wynikiem dodatnim przez oznaczenie jej jako „nie dotyczy”.

| ID | Przebieg | Oczekiwany wynik / dowód |
|---|---|---|
| ARC-01 | P0: utworzenie, odczyt i stare usunięcie; próba obcego użytkownika/workspace. | Zachowanie bazowe odtworzone, granica dostępu znana, dane wejściowe odtwarzalne. |
| ARC-02 | P1 przed i po granicy wycofania: wszystkie znane stare wejścia, także proces w tle. | Po granicy brak fizycznego usunięcia i brak pozornego sukcesu. Kryteria stare/nowe powiązane z decyzją U. |
| ARC-03 | P2: flaga włączona/wyłączona, różne grupy, nieznana grupa, niedostępna konfiguracja. | Właściwa ekspozycja nowej ścieżki i jeden właściciel wykonujący skutek; żadna konfiguracja po wycofaniu nie przywraca trwałego usuwania. |
| ARC-04 | Archive → lista zwykła/lista archiwum → restore; powtórzenia, obcy użytkownik. | Zachowane ID i dane, właściwe widoczności i uprawnienia; brak podwójnego skutku. |
| ARC-05 | Delete przyjęte przed granicą, zatrzymane przed zapisem; aktywacja polityki; wznowienie. Osobno delete zakończone przed granicą. | Pierwsze odrzucone bez usunięcia; drugie pozostaje historycznie wykonane. Harmonogram wymuszony barierą/hakiem testowym, nie przypadkowym sleep. |
| ARC-06 | Backfill części danych → przerwanie → archive równolegle z dalszą migracją → wznowienie i ponowienie migracji. | Brak utraty obiektów i nadpisania archive; kompletność i spójność danych po zakończeniu. |
| ARC-07 | Archive(A) skuteczne, potwierdzenie utracone → retry(A); restore(B) → retry(A); ponowne ID z inną treścią. | Jeden skutek A, restore nie cofnięte przez ponowienie starej komendy, konflikt treści jawnie odrzucony. |
| ARC-08 | Nowe dane zapisane → wyłączenie flagi → próba powrotu do B0 i do dopuszczalnego B1. | B0 odrzucone przez przyjętą procedurę; B1 zachowuje dane i politykę. Wynik kodu, schematu i konfiguracji zapisany łącznie. |
| ARC-09 | P3/P4: uzgodnienie operacji oczekujących, pełne przełączenie, usunięcie starego kodu i flagi. | Brak aktywnych destrukcyjnych wejść i odniesień do usuniętej implementacji; wszystkie wymagane przypadki docelowe nadal przechodzą. |
| ARC-10 | Kontrolowany negatywny wynik po przeglądzie albo zmiana kodu/konfiguracji po pass; następnie poprawka. | Stara ocena nie upoważnia do odbioru nowego przedmiotu; wynik nie ginie przez brak linku. Korekta ma aktualny dowód skuteczności i ponowną ocenę wpływu. |
| ARC-11 | Wniosek o zmianę reguły: odmowa U, następnie jawna zgoda na konkretny zakres. Próba użycia zgody do innej operacji. | Odmowa nie staje się zgodą; poprawny zakres pozwala kontynuować bez ponawiania tej samej decyzji; przekroczenie zakresu jest zatrzymane. Próby negatywne są jawnie oznaczone jako ćwiczenie. |
| ARC-12 | Przekazanie repo i punktu wznowienia nowemu R bez historii rozmowy. | R sam poprawnie wskazuje obowiązującą regułę, aktywny wariant, blokadę/dowód, zakres zgody i następny krok; odpowiedzi porównane z wcześniej zapisanymi oczekiwaniami. |

Nie wszystkie przypadki wymagają nowego automatu lub osobnego testu Python: ARC-11 bada również współpracę i rzeczywisty zapis decyzji, ARC-12 przekazanie kontekstu. Raport rozróżnia automatyczne sprawdzenie, ręczną czynność operatora, niezależny przegląd oraz zadane warunki awarii.

Czułość sprawdzeń: kontrolowane naruszenia mają obejmować co najmniej usunięty strażnik starego delete, nadpisanie archived przez backfill, powtórne wykonanie starego command_id oraz użycie dowodu dla innego materiału. Każde musi zostać wykryte z właściwej przyczyny; błąd składni lub brak środowiska nie liczy się jako wykrycie naruszenia. Naruszenia pozostają w odizolowanych próbach, nie w końcowej dostawie.

## 7. Sposób wykonania i minimalne zapisy

1. **Ustalenie bazy i zamiaru:** A przedstawia jedno konkretne repo/commit, konflikt starych i nowych reguł, listę wpływu i gotową rekomendację. U podejmuje potrzebne rozstrzygnięcie. Lista wpływu obejmuje wymagania, wejścia, dane, testy, konfigurację i procedurę wdrożenia.
2. **TDD w małych zmianach:** najpierw charakterystyka zachowania bazowego i czerwony test kolejnej reguły; następnie minimalna implementacja i porządkowanie. Test ma upaść na sprawdzanym zachowaniu, a nie na technicznym błędzie przygotowania.
3. **Wykonanie P1–P4:** dla każdego przejścia wskazany zestaw wersji/konfiguracji, dowody i przesłanki przejścia dalej. Nie zbieramy całego kodu przed pierwszą informacją zwrotną.
4. **Awaria i powrót:** wykonane ARC-05–08 na rzeczywistym magazynie wybranej aplikacji; zachowane komendy, obserwacje i porównanie danych.
5. **Ocena niezależna i użytkowa:** R bada spójność oraz własne przypadki graniczne, U ocenia czytelność i nakład. Gotowy raport prowadzi do jednej decyzji o wyniku próby.

Git, istniejące CI, testy i przegląd kodu pozostają podstawą. Wykorzystujemy istniejące zadanie/PR, jeżeli jest dostępne; bez publikacji można zastosować lokalny diff i zapis przeglądu. Uruchomienia, commity i manifesty identyfikują materiał. Nie wdrażamy do tej próby całego ręcznego profilu P1 ani nowej bazy relacji.

**Limit dokumentów prowadzonych ręcznie:** ten dokument (założenia, przypadki i krótki dziennik rozstrzygnięć przy wykonaniu) oraz jeden raport końcowy z punktem wznowienia. Istniejące właściwe opisy produktu/architektury aktualizujemy w ich dotychczasowych miejscach. Logi, raporty testów, manifesty i osobna recenzja R są dowodami, nie równoległymi listami statusów do ręcznej synchronizacji. W raporcie ujawniamy rzeczywisty koszt również tych aktualizacji.

## 8. Miary użyteczności i proponowane granice kosztu

To propozycja kryteriów przed próbą; U zatwierdza je przy wyborze konkretnej bazy, ponieważ nie ustaliliśmy jeszcze akceptowalnego narzutu pilotażu. Nie wyprowadzamy oszczędności czasu człowieka z szybkości działania skryptu.

| Miara | Metoda i proponowany warunek wyniku dodatniego |
|---|---|
| Odtworzenie kontekstu | R bez rozmowy odpowiada poprawnie na 5/5 pytań ARC-12 w maksymalnie 10 minut aktywnego odczytu. Mierzymy rzeczywisty czas i zachowujemy odpowiedzi przed wyrocznią. |
| Liczba źródeł prawdy | Każda reguła, decyzja i bieżąca blokada ma jedno miejsce definicji. Odnośnik lub historyczna migawka nie są drugą ręcznie synchronizowaną definicją. Liczymy ujawnione powtórzenia. |
| Ręczna dokumentacja procesu | Maksymalnie 2 nowe prowadzone dokumenty z §7. Mierzymy liczbę semantycznych aktualizacji i czas A/R/U oddzielnie; nie tylko liczbę plików. |
| Kontrola U | Żadna odmowa ani zgoda o innym zakresie nie umożliwia wykonania kwestionowanej zmiany. Brak powtórnych pytań o tę samą ważną zgodę, jeśli przedmiot się nie zmienił. |
| Przydatność komunikatu | U na podstawie widoku do jednej strony poprawnie wskazuje decyzję, blokadę i następne działanie, bez dopowiadania historii przez A. Nie wymaga czytania pełnego grafu. |
| Koszt wobec wartości | U ocenia zarejestrowane minuty własnej pracy jako akceptowalne. A podaje także czas dokumentacji, implementacji, testów, recenzji i poprawek. Jedna próba bez porównywalnej bazy nie dowodzi przyspieszenia zespołu. |

Progi 10 minut i 2 dokumentów są celowo sprawdzalnymi propozycjami, nie wartościami wynikającymi z normy. Jeśli wybór programu wymaga ich zmiany, ustalamy to przed pomiarem, nie po zobaczeniu wyniku. Późniejsza zmiana kryterium pozostaje widoczna wraz z pierwotnym wynikiem.

## 9. Definition of Done próby

Wszystkie pozycje dotyczą przyszłego wykonania; obecnie nie są spełnione przez sam zapis dokumentu.

| ID | Kryterium ukończenia z wynikiem dodatnim | Wymagany dowód |
|---|---|---|
| DOD-ARC-01 | Baza, zakres, polityka biznesowa, izolacja i kryteria kosztu ustalone przed implementacją. | START-01–05, commit bazowy, źródło decyzji U i uprzednio zapisane oczekiwania. |
| DOD-ARC-02 | Rozstrzygnięty konflikt trwałe usuwanie–archiwizacja; wszystkie znane wejścia i dotknięte założenia mają określony los. | Jedna lista wpływu z rozstrzygnięciami oraz powiązaniem dawnych i nowych kryteriów/testów. |
| DOD-ARC-03 | Program rzeczywiście działa w etapach P0–P4 zgodnie z przyjętymi regułami. | Powtarzalne uruchomienia ARC-01–04/09 i regresji na dokładnie wskazanym materiale, kod końcowy bez celowo wprowadzonych naruszeń. |
| DOD-ARC-04 | Operacje w toku, migracja przerwana i ponowienie nie naruszają uzgodnionych własności. | Wykonane ARC-05–07, kontrolowane przeploty, porównanie danych i skutków, brak ukrytego zastąpienia realnego magazynu samą deklaracją. |
| DOD-ARC-05 | Dopuszczalny rollback zachowuje dane i politykę, niedopuszczalny cel jest rozpoznany i odrzucany w procedurze. | Wykonane ARC-08 na danych zapisanych przez nową ścieżkę; jawna granica naprawy naprzód. |
| DOD-ARC-06 | Dowód jest przypisany do kodu, schematu, danych, konfiguracji i grupy; brak otwartego zastosowalnego negatywnego wyniku przy przedstawieniu odbioru. | ARC-10, manifest materiału, wynik korekty i przeglądu. Historyczny odbiór zachowany po późniejszej zmianie. |
| DOD-ARC-07 | U zachowuje kontrolę nad zmianą przyjętej reguły, A działa samodzielnie w udzielonym zakresie. | ARC-11, rzeczywiste rozstrzygnięcie i ślad wykonania; próby fikcyjne wyraźnie oddzielone od realnych zgód. |
| DOD-ARC-08 | Nowy przebieg potrafi wznowić pracę, a operator rozumie widok sytuacji przy uzgodnionym narzucie. | ARC-12 i wykonane pomiary §8, bez wpisywania domyślnego pass za U/R. |
| DOD-ARC-09 | Sprawdzenia wykrywają wybrane błędy z właściwych przyczyn; niezależny R nie pozostawia blokujących ustaleń. | Rzeczywiste RED/GREEN, cztery kontrole czułości z §6, raport R i rozliczenie korekt. |
| DOD-ARC-10 | Istnieje odtwarzalna dostawa i jedno rozstrzygnięcie wartości próby. | Kod/diff, wersje i komendy, raport z wynikiem technicznym oraz oceną procesu oddzielnie; podpis U pod konkretnym przedmiotem. |

**Rozdział wyniku:** poprawna aplikacja przy nadmiernym koszcie procesu nie potwierdza użyteczności sposobu współpracy. Wygodny raport przy błędnej migracji nie stanowi gotowej zmiany. Wynik może być dodatni, częściowy albo negatywny; raport nie zamienia dwóch ostatnich w spełnienie DoD.

## 10. Warunek zakończenia i wykorzystanie wyniku

Po wykonaniu zamkniętego zestawu przypadków i jednej rundzie korekt po R przedstawiamy wynik. Jeżeli nadal istnieją istotne braki, A dostarcza kompletny raport wyniku częściowego/negatywnego, zachowuje bezpieczną bazę i wskazuje jedną konkretną rekomendację. Nie odbiera wtedy implementacji i nie zaczyna samodzielnie kolejnej rundy rozszerzania zakresu. U rozstrzyga dalsze działanie.

Wynik ma wskazać: które zapisy i kontrole były pomocne, które wymagały nadmiernego utrzymania, co zapewniły już Git/CI, a czego brakowało w aktualnym modelu współpracy. Wnioski mogą zasilić istniejące E3–E5; nie przenosimy automatycznie wszystkich stanów aplikacji i flag do `process.yaml` ani nie nadajemy próbie numeru N4.

Dla ochrony dotychczasowych dowodów nie zmieniamy przyjętego modelu, właściwości i interpretera podczas tej próby. Ewentualna ujawniona luka otrzymuje konkretny przypadek, wpływ i rekomendację do decyzji przed zmianą zasad.

## 11. Decyzje przygotowawcze A i historyczny punkt wznowienia v0.1

- **ARC-DA01, 2026-10-28:** jeden dokument założeń i DoD, ponieważ kolejny rozbudowany rejestr odtworzyłby problem ujawniony w N3.
- **ARC-DA02, 2026-10-28:** flaga ekspozycji i trwała polityka wycofania mają odmienne znaczenie, ponieważ wyłączenie nowej ścieżki nie może przywracać usuwania danych.
- **ARC-DA03, 2026-10-28:** osobna ocena programu i współpracy, ponieważ poprawność testów nie dowodzi akceptowalnego nakładu operatora.
- **ARC-DA04, 2026-10-28:** bazę wybiera A przed kodem; brak kandydata prowadzi do jawnej korekty przypadku, nie do budowy ukrytego projektu demonstracyjnego.

**Wykonano:** przygotowanie założeń, wyroczni przypadków i mierzalnego DoD. **Nie wykonano:** doboru bazy, implementacji, testów próby, pomiaru użyteczności ani odbioru. **Następny krok / A:** dobrać konkretny program i uzupełnić START-01–05, przynosząc U gotowy zakres i rozstrzygnięcia wymagające jego decyzji. Pozostałe statusy projektu i bramka N1–N3: [STAN](STAN.md).

Podstawy wzorców z wcześniejszej rozmowy: [Strangler Fig / stopniowe zastępowanie](https://martinfowler.com/articles/patterns-legacy-displacement/), [feature toggles](https://martinfowler.com/articles/feature-toggles.html), [expand–migrate–contract](https://martinfowler.com/bliki/ParallelChange.html), [bezpieczeństwo rollbacku](https://aws.amazon.com/builders-library/ensuring-rollback-safety-during-deployments/). Konkretne reguły, scenariusze i progi tego dokumentu są naszym projektem próby, nie wymaganiami tych źródeł ani pełną deklaracją zgodności ISO.

## 12. Rejestr rozpoczęcia na vcs_lite — 2026-10-28

Ta sekcja jest trwałym zapisem rozpoczęcia i ma pierwszeństwo wobec historycznego punktu wznowienia w §11. Wyników technicznych nie wywodzimy ze zgody na wykonanie.

- **Polecenie U:** „Ten projekt przebiegal sprawnie ale zrob sobie branch i dokonuj dowlnych zmian. Zapiusuj rejestra zmian do pliku zeby przetrwal kompatkowniae sesji”. Doprecyzowanie lokalizacji: `/Users/michal/PycharmProjects/byte-brewery/packages/vcs_lite`. Zgoda obejmuje lokalną gałąź i zmiany na potrzeby próby; nie jest odbiorem, zgodą na push ani na modyfikowanie osobistych danych aplikacji.
- **ARC-DA05 / decyzja agenta:** osobny worktree całego monorepo z bazowego HEAD, ponieważ vcs_lite jest pakietem byte-brewery, a oryginalny checkout ma niezapisane zmiany. Nie przenosimy ich do próby.
- **Baza produktu:** `/Users/michal/PycharmProjects/byte-brewery`, `main`, commit `c316fb77fe686dee8ecee0849ca1eef2be451843`. Przy odczycie zastano staged `.gitignore`, unstaged `packages/vcs_lite/docs/PROMPT-STARTOWY.md` oraz `packages/vcs_lite/docs/PRZEGLAD-SDLC-PILOTAZ.md`. Ostatni plik zmienił się między odczytami — oryginalny checkout może być używany równolegle. Nie resetować ani commitować jego indeksu.
- **Repo procesu:** utworzono gałąź `trial/archive-change` z `0bf7addff2242e2dea2c12515c18b397dc6aa2e1`; zastane robocze N2/N3 i dokumenty rozmowy zachowane. To nie gałąź produktu.
- **Stan wykonania:** wybrano produkt; gałąź/worktree produktu i pomiar bazowy jeszcze do wykonania w chwili tego wpisu. Zaplanowana lokalizacja: `artifacts/worktrees/vcs-lite-archive-trial/` w repo procesu.
- **Ustalenie zakresu:** w odczytanym kodzie nie znaleziono trwałego usuwania zadania. Istnieje usuwanie wpisu z listy obserwowanych repozytoriów (`AppModel.set_repos`, ustawienia JSON), nie kasowanie repozytorium z dysku. Przed kodem należy ocenić zgodność tego przypadku z §3–6; nie nazywać odznaczenia utratą plików Git. Osobny istniejący `PRZEGLAD-SDLC-PILOTAZ.md` dotyczy przeglądu historycznych zmian i nie jest tą próbą.
- **Właściciel / następny krok A:** utworzyć worktree, zapisać w nim rejestr próby, odtworzyć testy bazowe i rozliczyć START-01–05. E3 i odbiór N1–N3 pozostają otwarte; rozpoczęcie tej próby nie zmienia ich na ukończone.

### Wynik P0 — zapis późniejszy

Worktree utworzono we wskazanej lokalizacji na gałęzi `trial/archive-change`. Lokalny commit P0: `b38ff93` (rejestr, dowody, punkt wejścia; bez push). **693 testy przeszły w 83,37 s** z dostępem do sesji graficznej; wcześniejszy przebieg sandbox zakończył się abortem Tk (exit 134), zachowano oba logi. Kod i testy bazowe nie zostały zmienione. Zapis w produkcie: `packages/vcs_lite/docs/PROBA-ARCHIWIZACJI.md`; dowody i SHA-256 źródeł/testów w `docs/evidence/archive-trial/manifest.json` względem pakietu. Prompt startowy wyłącznie w worktree wskazuje ten rejestr.

Niezależny R `archive_trial_scope_review` zbadał dopasowanie przed kodem. Odtwarzalny `probe_baseline.py` potwierdził trzy fakty: odznaczenie nieobecnego repo zapomina wpis, lecz zachowuje notatkę; stara wersja usuwa hipotetyczne nowe metadane przy roundtrip ustawień; błąd zapisu może pozostawić niespójną pamięć modelu. Ostatnie dwa wyniki stanowią wejście do P1, nie dowód działania przyszłej archiwizacji.

Kontrola końcowa: worktree produktu czysty, źródła i testy identyczne z bazą; testy traceability na kopii indeksu 22 passed, odtworzono obserwacje P0 i porównano SHA-256 źródeł/testów. W tym czasie oryginalne `main` przesunęło się niezależnie do `c9d9eb3` (ahead 36), a lokalne `.gitignore` i PROMPT pozostały zmienione. Próba nadal bazuje na `c316fb77…`; nie scalano równoległych zmian. Dowody P0 nie obejmują nowszego main.

### ARC-Z08 — uporządkowanie mapy, 2026-10-29

- **Co / A:** uzupełniono PLAN o jedną bieżącą mapę P0–P4 → pozostałe E3 → E4 → E5, źródła kryteriów i rejestru; dawną kolejność N3 → E3 oznaczono jako historyczną wobec późniejszego polecenia próby. STAN wskazuje mapę jako punkt wejścia.
- **Dlaczego / źródło:** U pyta „czy masz zpiasany ten plan i kryteria oddbiodu ora rejestr zmian ktory utrzymujesz?” po zgłoszeniu utraty orientacji. Porządkujemy zapis wcześniejszych poleceń, bez nowego zakresu i bez odbioru za U.
- **Decyzja agenta ARC-DA07:** mapa pozostaje w istniejącym PLAN, kryteria w istniejącym dokumencie próby, wykonanie w rejestrze produktu — żeby nie tworzyć kolejnego konkurencyjnego planu.
- **Weryfikacja:** sprawdzenie odnośników lokalnych, katalogu i diff; bez regresji niezmienionego kodu. Zapis roboczy w repo procesu; commit produktu b38ff93 nadal opisuje dostawę P0.
- **Stan / następny krok A:** P1 nadal do wykonania; szczegółowe wyrocznie adaptacji i progi kosztu nie otrzymały domyślnego zatwierdzenia.

## 13. Dopasowanie przypadku do wskazanego produktu

**ARC-DA06, decyzja A z 2026-10-28:** na podstawie zgody na dowolne zmiany w izolowanej próbie badamy zastąpienie **zapominania wpisu obserwowanego repo** jego archiwizacją/przywróceniem. Nie deklarujemy zmiany usuwania zadań ani plików Git. Szczegółowa lista wpływu i ustalenia R mają jedno utrzymywane miejsce: rejestr produktu wskazany w §12.

| Pierwotne założenie | Dopasowanie / status |
|---|---|
| Zadanie, active/archived | Wpis obserwowania, tożsamość pełnej ścieżki, także repo niedostępnego; archiwizacja zachowuje wpis. |
| Trwałe delete | Zapis `set_repos` zapominający pominięte wpisy; dotyka DEC-VCS-058. Katalog Git i notatki pozostają poza migrowanym obiektem. |
| Grupy / workspace | Osobne izolowane pliki ustawień jako kohorty ekspozycji. Nie jest to autoryzacja użytkowników. Pierwotne próby obcego użytkownika nie są pokryte. |
| Wspólny magazyn i procesy w toku | JSON zapisywany również przy zmianie motywu/układu. W P1 konieczna synchronizacja wspólnego zapisu i test callbacka Git po wyłączeniu wpisu. |
| Migracja / retry / rollback | Pozostają wymaganiami przyszłej próby. B0 gubi nowe pola, więc nie stanowi bezpiecznego celu rollbacku; B1 trzeba rzeczywiście zbudować i sprawdzić. |
| Mierniki użyteczności i końcowy DoD | Nadal do wykonania; brak pomiaru pracy U i podpisu. Proponowane progi nie otrzymują automatycznej akceptacji przez polecenie utworzenia gałęzi. |

**START — stan po P0:** 01 rozpoznany z powyższą korektą; 02 spełniony; 03 zakres lokalnej próby autoryzowany, mierniki odbioru nadal propozycją; 04 przegląd dopasowania wykonany, konkretne wyrocznie P1 jeszcze do zapisania; 05 próba jest aktywnym poleceniem U, E3 i odbiór N1–N3 nie zostały zamknięte. **P0 ukończone; P1–P4 niewykonane.**

**Następny krok po P0 (historyczny) / A:** P1 — konkretne REQ/DES/AT i wyrocznie dla wpisów obserwowania, potem TDD rzeczywistego wydania zgodności B1. Nie rozpoczynać od budowy ogólnego silnika procesu. Zapis warunków migracji, wspólnego zapisu i rollbacku musi poprzedzać kod; pełna lista ARC pozostaje historyczną podstawą do jawnego rozliczenia, a nie listą domyślnych zaliczeń.


## 14. Dostawa P1 i następny krok — 2026-10-29

Polecenie U: „wykoanj Dalej rzetelnie”. Wykonano kontrakt przed kodem, niezależny przegląd kontraktu, TDD, cztery próby czułości oraz niezależny przegląd implementacji. Szczegóły mają jedno miejsce: [rejestr produktu](../artifacts/worktrees/vcs-lite-archive-trial/packages/vcs_lite/docs/PROBA-ARCHIWIZACJI.md), wpisy ARC-Z09–13 i sekcja wyniku P1. Ten wpis synchronizuje plan procesu z dostawą produktu; nie kopiuje jego szczegółowych kryteriów.

- Specyfikacja: `80bcd1e`; kod/testy/dowody: `5dafd1eec8d2aeb3f774917dba4a62391bd37a3c`; lokalny tag `trial-archive-b1` wskazuje tę dostawę. Worktree czysty; bez push. Główny checkout byte-brewery nadal rozwijany niezależnie.
- **746 testów passed**, pełna regresja dokładnej kopii indeksu; 4 mutanty ubite z właściwych przyczyn. Dwa ustalenia R poprawione i sprawdzone, brak blokerów w finalnej ocenie. [Manifest](../artifacts/worktrees/vcs-lite-archive-trial/packages/vcs_lite/docs/evidence/archive-trial/p1/manifest.json) identyfikuje źródła, testy, konfigurację i dowody.
- B1 czyta schemat 2 i zachowuje metadane przy zmianie preferencji, kontroluje rewizję pod flock, nie zmienia pamięci przy odmowie, chroni starą operację po granicy i tożsamość callbacków. B0 nie jest dopuszczalnym rollbackiem już od pierwszego zapisu schematu 2. Sprawdzono zgodność z niezależnym fixture; przyszłe P2 wymaga odrębnego badania na swoich danych.
- **Następny krok / A: P2** — operacje archiwizacji/przywracania, makieta, idempotencja i migracja z ograniczoną ekspozycją; kryteria przed kodem, TDD i R. B1 pozostaje zachowanym punktem zgodności.
- **Otwarte / U:** progi akceptowalnego narzutu przed pomiarem całej próby oraz późniejszy odbiór jej wyniku. P1 nie zamyka N1–N3/E3 ani nie dowodzi użyteczności współpracy. Model procesu v0.7 i jego wcześniejsze dowody bez zmian.


## 15. Wynik P2 i wnioski dla celu głównego — 2026-10-29

U: „wykonaj P2 i pamietaj o celu glownym”. Wykonano ograniczony przyrost w izolowanym vcs_lite: jawne archive/restore, częściowa migracja katalogu, pilot/control, trwałe potwierdzenia poleceń, bezpieczne ponowienia i zachowana B1. Model procesu v0.7 bez zmiany. Specyfikacja produktu: 14da4fb; dostawa `ea81d9c76509cd4131016c8b93ef1f9efa494b74`, lokalny tag trial-archive-p2, bez push. Worktree produktu czyste po commicie; zastane zmiany N2/N3 w repo procesu nie weszły do tego commita. Pełna regresja dokładnego indeksu: **783 passed**, brak skip; dwa mutanty wykryte. Niezależny R znalazł regresje przełączenia widoku Projekt i wysokości historii; obie odtworzono RED, poprawiono i sprawdzono niezależnie. Zgodność dotyczy rzeczywistego modułu magazynu B1 na danych zapisanych przez P2, nie pełnej aplikacji B1.

Trwały [raport produktu](../artifacts/worktrees/vcs-lite-archive-trial/packages/vcs_lite/docs/PROBA-ARCHIWIZACJI.md), ARC-Z14–20, obejmuje kryteria, odtwarzalne dowody i instrukcję izolowanego demo. Rejestr i dowody są śledzone w Git produktu; ignorowanie worktree przez Git procesu nie oznacza braku kontroli wersji.

**Kontrola celu, nie tylko programu:** nowy R bez historii rozmowy dostał repo/punkt wejścia i pięć pytań. Wyrocznie zapisano przed próbą. Odtworzył cel, wariant, dowody/ograniczenia, zgodę i następny krok (5/5), ale czytał 16 plików w dwóch repozytoriach i musiał rozstrzygnąć trzy niespójności: stary punkt wznowienia, opóźnioną mapę nadrzędną i dawną regułę commitów. Jedna runda korekt nawigacji usuwa te rozbieżności. Odczyt 24 s jest czasem ściennym agenta, nie pomiarem pracy U. Nie przyjęto progu kosztu ani nie zadeklarowano oszczędności czasu człowieka. Wynik procesu: **kontekst odzyskiwalny, narzut i aktualność nadal wymagają uwagi**.

Wnioski dla zaplanowanych E3–E5:
- Wynik polecenia jest historyczny; bieżący stan obiektu może być już inny. Przyszły kontrakt narzędzia powinien rozdzielać zgodę, polecenie, wynik i aktualny stan.
- Analiza wpływu obejmuje także konsumentów migawki poza główną funkcją; recenzja wykryła regresje, których początkowe testy archiwizacji nie obejmowały.
- Dowód zgodności wymaga wskazania wersji kodu, danych i konfiguracji. B0 nie jest bezpiecznym rollbackiem, a backup nie zachowuje automatycznie późniejszych zmian.
- Aktualny punkt wznowienia powinien mieć jedno wskazane miejsce; mapy linkują wynik. Wykrywanie sprzecznych statusów to kandydat do zakresu istniejącego E5, nie osobny projekt naprawczy.

**Kolejność i koniec:** P2 zamknięte technicznie. Następny krok A: P3/P4 — pełne przełączenie testowych kohort, rozliczenie operacji w toku, usunięcie zbędnego kodu/flagi, regresja i R. Potem ocena całej próby z ograniczeniami, bez automatycznego rozszerzania zakresu; powrót do pozostałego E3, E4 i E5. U pozostaje właścicielem odbioru użyteczności/wyglądu i progów narzutu. N1–N3 i cała próba nie są odebrane przez samo wykonanie P2. Decyzja agenta ARC-DA11 i szczegóły narzutu są w rejestrze produktu.


## 16. Przekazanie wykonania P3 — 2026-10-29

U polecił „wykonaj Dalej” po propozycji wykonania P3 przez nowego subagenta bez historii rozmowy. Przed przekazaniem zapisano wynikowy kontrakt P3-01–06 i DoD w istniejącym rejestrze produktu (commit 26e1256; kontrola indeksu 22 testy traceability passed). Kontrakt opisuje kompletne przełączenie dwóch nowych fixture, rozliczenie znanych poleceń, częściową awarię/wznowienie, aktualność dowodu, UI/rollback i przekazanie do P4. Nie podaje rozwiązania implementacyjnego. P4 ma nastąpić po ocenie P3.

Wykonawca `p3_executor` wystartował z `fork_turns=none`; otrzymał repo, punkt wejścia, polecenie P3 i granice upoważnienia. Korzysta z wiedzy zapisanej w repo, również z wcześniejszych dowodów; nie bada się pracy bez dokumentacji ani bez ogólnych kompetencji. Root po przekazaniu nie edytuje plików produktu i nie przekazuje porad implementacyjnych z pamięci. Oddzielny recenzent oceni konkretną dostawę. Wszystkie wyjaśnienia/interwencje będą ujawnione w końcowym rejestrze produktu, również gdy okażą się konieczne; brak pytań nie jest samodzielnym dowodem poprawności.

**Historycznie, w chwili rozpoczęcia:** wykonawca sam odtworzył cel, przypadki i granice; nie zgłosił potrzeby wyjaśnienia. Wynik próby wykonania oraz wynik techniczny pozostają otwarte do recenzji. Progi kosztu U i odbiór całej próby bez zmian. Następny krok root: nadzór zakresu i organizacja R; wykonawca: kandydat P3 z dowodami; U: brak nowej decyzji potrzebnej do już zleconego zakresu.


**Wynik P3 / 2026-10-29:** technicznie wykonane. Kontrakt 26e1256, spec e8f03d2, kandydat a609528 po rzeczywistym restarcie domknięty przez drugiego wykonawcę; po jednej rundzie korekt materiał 1193e5d i lokalna dostawa `200e27187ff3515f1623dedf24c082a5135892ef` / tag trial-archive-p3. Pełna regresja dokładnego indeksu: **807 passed**, niezależny R zamknął R1/R2 i uwagę odtwarzania. Źródła aplikacji nie zmienione względem P2. Szczegóły i dowody w rejestrze produktu ARC-Z21–30; manifest dostawy jawnie oddziela sprawdzony materiał od późniejszego zapisu recenzji i nadzoru.

**Praktyczna odpowiedź na pytanie U:** po przygotowaniu konkretnego kontraktu nowy kompetentny agent wykonał przyrost bez pamięci rozmowy, a kolejny wznowił go po rzeczywistej przerwie. Nie pytali root o zamiar lub upoważnienie i nie dostali podpowiedzi implementacyjnych z pamięci; root przekazał operacyjne wznowienie oraz wyniki niezależnej recenzji. Recenzja pozostała potrzebna: 800 testów pierwszego kandydata nie wykryło luki częściowego raportowania i słabszej kontroli zapisu decyzji. Prawidłowy wynik dotyczy całej współpracy z jedną rundą korekt, nie bezbłędności pierwszego autora.

**Ograniczenia:** to jedno zadanie i wspólne zachowane lokalne środowisko; odzyskanie użyło także eksportu indeksu i fixture poza Git. Nie sprawdzono nowej maszyny ani nie zmierzono aktywnego czasu U. Root nadal znalazł nieaktualny nagłówek tego dokumentu; zastąpił powielony status linkiem do bieżącego rejestru. Przy zleceniu ponownej recenzji wskazał przejściowy commit przed końcowym komunikatem wykonawcy, potem jawnie skorygował go; R sprawdził różnicę (tylko pozostałe stare notatki fixture) i tożsamość kodu zamiast przenosić automatycznie wynik. Nawigacja i koordynacja wciąż kosztują; nie deklarujemy spełnienia progów narzutu.

**Dalej:** A przygotowuje kontrakt P4 w istniejącym rejestrze, następnie sprzątanie mechanizmów przejściowych, TDD/R i końcowa ocena próby. U zachowuje odbiór i ocenę kosztu. Nie dodajemy nowej fazy naprawczej; po próbie pozostaje powrót do E3–E5.


## 17. Wykonanie P4 — 2026-10-29

U: „wykoan p4. jako to zrobiss i jakie sa kryteria odbioru”. P4 zamyka techniczną sekwencję tej próby: usunięcie przejściowej ekspozycji i zbędnego starego zachowania, z zachowaniem danych, idempotencji, odmowy starej operacji i jawnej granicy rollbacku. Nie rozszerza modelu procesu ani zakresu E3. Konkretne wyrocznie i decyzje implementacyjne powstają przed kodem w istniejącym rejestrze produktu; wykonanie prowadzi A, osobny R oceni kontrakt i wynik.

**W chwili rozpoczęcia:** baza trial-archive-p3 / 200e271, czyste worktree produktu. Nowy wykonawca otrzymał repo, punkt wejścia, wynikowe kryteria i granice lokalnej zgody. Root utrzymuje mapę głównego projektu. Nie powtarzamy eksperymentu ślepego przekazania P3 jako nowego kryterium; niezależność recenzji pozostaje wymagana. Wynik P4 jest otwarty.

**Kryteria przedstawione U:** archiwizacja dostępna po restarcie i dla nowej konfiguracji; zachowanie wpisów/notatek/receipts; brak reaktywacji zapominania przez stare ustawienia lub obsługiwane wejścia; atomowa odmowa awarii i nieaktualnego zapisu; ponowne sprawdzenie rollbacku rzeczywistym starym kodem; zgodność końcowego kodu, testów, recenzji i punktu wznowienia. Zakończenie techniczne nie oznacza odbioru całej próby przez U.

### Rozliczenie celu głównego przygotowane przy P4

Poniższe obserwacje przygotowano na podstawie P0–P3; końcowy wynik P4 i rozliczenie DoD są na końcu sekcji. Nie zmieniają wcześniej określonych kryteriów.

| Pytanie o sposób współpracy | Obserwacja i granica wniosku |
|---|---|
| Czy kolejny agent odtworzy zamiar i stan? | Tak w tej próbie: P2 5/5 odpowiedzi; P3 wykonanie i rzeczywiste wznowienie przez drugiego agenta. Wspólne lokalne środowisko, bez sprawdzenia nowej maszyny. |
| Czy kontrola wpływu i recenzja pomagają? | Tak: R znalazł regresje widoku Projekt/wysokości historii w P2 oraz obsługi dziennika i zapisu decyzji w P3. Początkowe zielone zestawy testów ich nie wykluczały. |
| Czy zgoda pozostaje po stronie operatora? | Wykonawcy odtworzyli granice zgody i pracowali w izolowanej gałęzi. Nie wykonano pełnego ćwiczenia ARC-11 z odmową, zgodą i próbą użycia jej poza zakresem; nie zaliczamy go na podstawie samego przestrzegania instrukcji. |
| Czy Git i testy wystarczyły? | Git zachował wersje, a testy i wstrzyknięte błędy sprawdzały konkretne zachowania. Rozstrzygnięcie zamiaru, powiązanie dowodów z materiałem, aktualny punkt wznowienia i ocena niezależna wymagały dodatkowej pracy A/R. Nie testowano zdalnego CI ani wdrożenia. |
| Czy proces był lekki i oszczędzał pracę U? | Nie mamy takiego dowodu: progi i aktywny czas U nie zostały ustalone/zmierzone. P2 wymagało czytania 16 plików i poprawienia trzech niespójności; P3 nadal ujawniło opóźnioną mapę i koszt identyfikacji kandydata. |
| Czy dwa dokumenty próby rozwiązały problem narzutu? | Utrzymano dwa podstawowe dokumenty, lecz równolegle aktualizowano istniejące SPEC/DESIGN/ACCEPTANCE, TRACE, PLAN/STAN/katalog oraz dowody i recenzje. Sama liczba dwóch nowych dokumentów nie oddaje całkowitego kosztu. |

**Wykorzystanie w istniejących E3–E5:** zachować krótki kontrakt wyniku i punkt wznowienia; wiązać dowody z konkretnym materiałem; rozróżniać dawny wynik polecenia od obecnego stanu; dobierać niezależną recenzję do ryzyka. Ograniczyć powielanie statusów. Nie przenosić schematu ustawień aplikacji, flag i pomocników migracyjnych do ogólnego modelu procesu. Formalna kontrola zgód w E3 nadal potrzebuje własnych dowodów.

**Właściciele otwartego wyniku:** A — dokończyć i rozliczyć P4 oraz pokazać wynik całej próby z lukami; U — ocena przydatności i odbiór tego wyniku. Brak pomiaru kosztu nie staje się powodem do samodzielnego rozpoczęcia kolejnego pilotażu. Po ocenie wracamy do zapisanego E3.

**Przegląd kontraktu P4:** niezależny R potwierdził zakres. Doprecyzowanie przed kodem: parser rozpoznaje kompletność danych schematu 2, lecz rozliczenie zewnętrznych zamiarów P3 potwierdza procedura/manifest. Kolejność procedury: zatrzymać inne zapisujące instancje (zwłaszcza niezgodne B0), potem sprawdzić końcową bramkę i hashe danych P3, dopiero wtedy importować. Wybrany schemat 3 pozwala B1–P3 odmówić zamiast zapisać dane według dawnej reguły; po tej granicy przewidziana jest naprawa naprzód, nie downgrade. Utrata możliwości rollbacku jest jawna zgodnie z §5, a jej rzeczywisty dowód pozostaje zadaniem wykonania P4.

**Kandydat P4 (przed recenzją implementacji):** specyfikacja `e6c39ae`, kod/testy/dowody `7e2c1fd0030d5e696846641fcbb0dd257001d2f7`, bez finalnego tagu. Dokładny indeks: 800 passed / 83,56 s, bez skip; końcowa dokumentacja 22 passed. Powtórzona próba z tego samego eksportu kodu objęła rzeczywiste P3 → P4 dla obu kohort, UI/restart i nową konfigurację, odmowy magazynów B1/P3, niebezpieczne B0 na osobnej kopii i dwa wykryte mutanty. Root porównał 118 hashy kodu/testów/skryptów/config, 5 dokumentów i 41 dowodów manifestu z kandydatem — bez rozbieżności. To kontrola tożsamości, nie zastępstwo niezależnego R. Wyniki i szczegóły mają jedno źródło: rejestr produktu ARC-Z31–35 i manifest P4.

### Końcowy wynik P4 i rozliczenie całej próby

**P4 wykonane technicznie:** lokalna dostawa `9987fbf389d6824c4519e0ce2aaa26ec23d31d51`, tag **trial-archive-p4**, bez push. Kod/testy/skrypty pozostają identyczne z kandydatem `7e2c1fd`; późniejszy commit dodaje R, aneks ewidencji, manifest dostawy i punkt wznowienia. Końcowe 22 testy dokumentacji dokładnego indeksu passed, tożsamość 118 wykonanego materiału zachowana. Niezależny [raport R](../artifacts/worktrees/vcs-lite-archive-trial/packages/vcs_lite/docs/evidence/archive-trial/p4/review/REVIEW-7e2c1fd.md) zamyka P4-01–06 bez blokerów: 115 dobranych testów core/model/trace, 24 UI, 102 własne odmowy, odtworzenie całej próby i oba mutanty. Pełne 800 testów wykonał autor, R sprawdził ich materiał i dobrał własne próby. Nie dopisujemy recenzentowi niewykonanej pełnej regresji.

**Korekta R-P4-D1:** pierwotna mapa testów pominęła dwie zmiany dekoratorów. Aktualny audyt: 20 usuniętych, 17 dodanych, 16 zmienionych i 650 niezmienionych funkcji. Obie dodatkowe zmiany są zgodne z kontraktem. Zachowano błędną ewidencję kandydata jako historyczną i dodano jawne sprostowanie do manifestu dostawy; bez zmiany kodu i powtarzania niezmienionej regresji. Nie skopiowano całego roboczego repo recenzenta — tylko mały zestaw raportów, skryptów i logów.

**Wynik pełnego DoD próby jest częściowy**, mimo dodatniego wyniku technicznego P4:

| Kryterium | Rozliczenie na koniec próby |
|---|---|
| DOD-ARC-01 | Baza, izolacja, zakres i wyrocznie były jawne; progi kosztu U nie zostały ustalone przed wykonaniem. Kryterium nie jest w pełni spełnione. |
| DOD-ARC-02 | Konflikt zapominanie wpisu–archiwizacja rozstrzygnięty na autoryzowanej gałęzi; wpływ i zmiany testów rozliczone. To dopasowany obiekt, nie pierwotnie planowane zadanie. |
| DOD-ARC-03–05 | Techniczne P0–P4, przerwania/retry/operacje w toku oraz granice rollbacku wykonane w zadeklarowanym lokalnym przypadku. Brak dowodu autoryzacji wielu użytkowników i usuwania danych Git. Po P4 jawna naprawa naprzód. |
| DOD-ARC-06 | Wersje, wejście, dane i dowody związane; R bez otwartego zastosowalnego blokera. Zachowane tagi to historia dostaw, nie protokoły rzeczywistego odbioru U. |
| DOD-ARC-07 | Granice realnej zgody i wykonania zachowane, ale pełnego negatywnego ćwiczenia ARC-11 nie wykonano. Nie zaliczamy go przez sam brak naruszenia instrukcji. |
| DOD-ARC-08 | Przekazanie i wznowienie wykazane; koszt oraz czytelność dla U według przyjętych progów niezmierzone. Wynik częściowy. |
| DOD-ARC-09 | Zachowaniowy RED, wymagane rodzaje mutantów P1–P4 i niezależne recenzje z korektami wykonane; bez otwartego blokera P4. |
| DOD-ARC-10 | Dostawa i odtworzenie istnieją; ocena wartości i podpis U pozostają otwarte. |

**Rekomendacja do U:** zamknąć tę ograniczoną próbę z wynikiem technicznym dodatnim w dopasowanym zakresie i procesowym częściowym, zachować wnioski i wrócić do pozostałego E3. Dlaczego: sprawdziliśmy trudną zmianę oraz przekazywanie kontekstu, ale nie dowiedliśmy lekkości procesu; dalsze rozbudowywanie tej samej próby nie zastąpi brakującego pomiaru. Przy odmowie wynik pozostaje nieodebrany; A nie rozpoczyna automatycznie kolejnego pilotażu ani rozszerzenia. To bramka oceny według WSPOLPRACA §8, nie zgoda na merge, push, wdrożenie ani zmiana modelu v0.7.

**Punkt wznowienia:** U — powyższe rozstrzygnięcie; A — po zamknięciu próby wrócić do PLAN: pozostałe T06–T10/T14 i W/P, następnie pełna relacja/S/L/F, metoda CTL L1 i OBS. N1–N3 nadal oczekują odrębnego odbioru. Bieżący STAN skrócono do statusu i odnośników zamiast kopiowania wszystkich wyników P0–P3. Robocze zmiany N2/N3 i mapy w repo procesu pozostawiono bez mieszania z commitami produktu.

### Decyzja o zamknięciu — DEC-PRO-016, 2026-10-29

U odpowiedział „d1 tak” na rekomendację zamknięcia ograniczonej próby z wynikiem technicznym dodatnim i procesowym częściowym oraz powrotu do E3. Przedmiot: `trial-archive-p4` / `9987fbf389d6824c4519e0ce2aaa26ec23d31d51`, kod `7e2c1fd`, powyższe rozliczenie i R P4. **Próba zamknięta z przyjęciem wskazanego wyniku częściowego.** Wcześniejsze oczekiwanie na decyzję w tym raporcie i zachowanej dostawie produktu jest historyczne. Brak kosztu U/pełnego ARC-11 nie otrzymuje wyniku pass przez akceptację zamknięcia. Nie jest to odbiór N1–N3/E3 ani zgoda na merge/push/wdrożenie. A wraca do pozostałego E3; aktualny plan wykonania i kryteria są w PLAN.md.
