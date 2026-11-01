# E4 — odtworzenie historii vcs-lite

2026-11-01. E4-PLAN-01 przyjęte przez DEC-PRO-020, U: „da tak wykonaj”. Baza procesu `a609d5f` plus zaakceptowany plan E4; E2 odebrane, E3 nieodebrane. Zgoda pozwala na lokalny odczyt wskazanych źródeł i ograniczoną kampanię, nie odbiera E4/E5.

## Rejestr wykonania i nakładu

| Pakiet / wykonawca | Limit | Początek UTC | Koniec / nakład | Stan |
|---|---:|---|---|---|
| Źródła / A | 40 min | 2026-11-01 15:54:12 | 15:59:55 / 343 s | odczyt źródeł i korpus; rekomendacja stop |
| Źródła / R e4_source_review | 20 min | 15:54:39 | 15:58:22 / 223 s; 16:00:13–16:00:35 / 22 s; razem 245 s | niezależna ocena i zalecenie stop |
| Adapter/testy / A+R | 120 min | — | 0 s | nie rozpoczęte zgodnie z regułą stop |
| Raport / A | 40 min | 15:59:55 | 16:07:47 / 472 s + 60 s rezerwy finalizacji = 532 s | raport i utrwalenie materiału |
| Raport / R | 20 min | 16:06:27 | 16:07:20 / 53 s | bez otwartych uwag blokujących |

Rozliczony nakład A+R: **1173 s = 19 min 33 s**, w tym konserwatywna rezerwa A 60 s na zapis i komunikat końcowy; nie jest to pomiar czasu użytkownika. Źródła 588 s / 60 min, adapter 0 / 120 min, raport 585 s / 60 min. Stop wynikał z niegotowych wejść, nie wyczerpania czasu.

Budżety A+R: źródła 60 min, adapter/testy 120 min, raport 60 min; łącznie 4 h. Źródła produktu i rozmów tylko do odczytu. Brak nowych TLC i wywiadów; adapter nie rozpoczęty. Pomiary sumują pracę równoległą, limity nie odnawiają się po przekazaniu sesji.

## Wynik dla operatora

**Kampania zatrzymana przed adapterem według E4-PLAN-01; E4 i DoD 9 nie są spełnione.** Odczyt oryginałów i niezależny przegląd ujawniły problem z materiałem wejściowym: dwa wskazane „znane naruszenia” nie stanowią gotowych, potwierdzonych kontrprzykładów przejść modelu. Istnieją konkretne fakty historyczne, ale nie ustalono wystarczającego początkowego stanu/wersji/dowodów dla wiernego wykonania procesu v0.7.

To wynik badania źródeł i stosowalności, nie zielony wynik programu ani dowód braku wszystkich błędów vcs-lite. Nie zbudowano adaptera, nie wykonano TDD/pytest/TLC ani aplikacji produktu; nie zastąpiono brakującej historii sztucznym prefiksem od Init. Oczekiwania C05/C06 są zapisane, lecz niewykonane. E3 pozostaje nieodebrane, E5 nie rozpoczęte.

## Materiał i pochodzenie

[Korpus i manifest źródeł](../replay/e4/corpus.json) zawiera sześć przypadków, 16 wybranych wiadomości, wyciągi z siedmiu historycznych wersji plików, hashe, UUID, numery linii i kontrolę relacji parentUuid. Każdy przypadek ma `execution=not_run`, `model_result=null`; oceny historyczne i oczekiwania są osobnymi polami. Zachowano wyłącznie treści widoczne user/assistant oraz niezbędne fragmenty dokumentów, bez thinking, całych sesji i dumpów.

| Źródło | Identyfikacja i ograniczenie |
|---|---|
| Rozmowa S1 | `e5a1e620-442a-4613-9606-6bffe6dfbe04`, bieżący SHA256 `4d7b5f378209e839c3841eb5fbf40aa6bfcd7894e1bccfa7547af7f9d9308666`, 12 234 965 B. Pierwsze 12 233 640 B mają historyczny hash `06d6b5c04aa96bcc2cc0b0c449dae8565136e1d6ce851d262006939f8fe3facf`; dopisany fragment zawiera typy cost-state/permission-mode. Dawny zapis zachowany jako prefiks, nie podmieniono starych dowodów. |
| Rozmowa S2 | `8f641aae-350b-4ad2-9431-6665906acd89`, SHA256 `6c8f5981969e576ab8069eefcef9b48b8d15ee212b93ce9a4f36bbe54275a818`. Odczyt oryginału, bez wznowienia rozmowy lub wywiadu. |
| Repozytorium produktu | `/Users/michal/PycharmProjects/byte-brewery`; dokumenty `packages/vcs_lite/docs/`. Przed: `dfa0b21d94751f3542c4d728a9019d91b3d067df`; po: `3dba540cc55be541ec7400aef4de603eb91f26ed` (2026-10-23 21:53:45+02:00), pierwsza utrwalona zmiana SPEC zawierająca DEC096/102 w odczytanej historii. |
| Model | v0.7, SHA256 pliku `2d329822e239555c1642d0a5a20aae0eb28fee17a6f2ff13968e48d7f428fc07`; model, wykonawca, testy i zależności bez zmiany. |

Granica czasu ma znaczenie: commit po zmianie nie odtwarza każdego przejściowego stanu drzewa roboczego. Dawny przegląd z 23 X nie wskazuje własnego hasha kompletu ocenianych plików; jego A2 nie może być automatycznie przypisane do migawki 3dba540. Zmiana wymagań może być w toku między decyzją a aktualizacją; sama ta kolejność nie dowodzi naruszenia.

## Ustalenia sześciu przypadków

| Przypadek | Ustalenie ze źródeł | Granica / wynik wykonawcy |
|---|---|---|
| C01 — DEC096 | U: „D1 tak D2 tak D3 tak , Juz po okresie probnym” (S2 l101); D1–D3 dotyczą wyszukiwania (l98). A jawnie zapisuje zaliczenie **jednego punktu DoD**, jako własną interpretację do podważenia (l187, SPEC po l144). | Utożsamienie tego z W04/odbiorem całego wydania nie ma podstaw. Nieustalone: faktyczny tydzień prób, odstępstwo od terminu i wszystkie ręczne potwierdzenia. Model niewykonany. |
| C02 — BC | U nakazuje usunięcie BC (S2 l1062), potem przyjmuje opcjonalną wtyczkę (l1123/1126). Migawka 3dba540 zmienia wskazane REQ023/031, UC03, DES036–039, ryzyka, AT004/025–028/039 i PROMPT. AT029 opisuje ogólne porównanie. | Szeroki zarzut utrzymywania się starych aktywnych treści nie potwierdza się w tej migawce. Została lokalna niespójność komentarza nad AT007. Nie ustalono modelowych stanów/wersji i kroków przeglądu do T05/T11; model niewykonany. |
| C03 — REQ017 | Propozycja D2 wprost zapowiada zmianę REQ017 o zapis `.gitignore` (S1 l898); U akceptuje D1 i D2 (l900), A deklaruje zapis decyzji i zmianę REQ017 (l903). | Zgoda potwierdzona kontekstowo, zarzut jej braku byłby fałszywy. Możliwy wierny opis wycinka D2, ale pełnego stanu/wersji wejściowej nie ustalono. To ręczna klasyfikacja, nie pozytywny test T05. |
| C04 — DEC070 | Propozycja dezaktywowania Commit & Push/Pull bez origin (S1 l468) otrzymuje odpowiedź „D1 nie zostanie jak jest. co dalej?” (l470). | Potwierdzona odmowa tej zmiany, nie zgoda i nie odrzucenie innego przedmiotu. Model niewykonany. |
| C05 — brak kontekstu | Syntetycznie pozostawiona odpowiedź C03 bez propozycji i powiązania. | Oczekiwanie: brak danych, bez upoważnienia. Kontrola niewykonana. |
| C06 — stara zgoda | Jawnie syntetyczne r1/T05: zgoda na wersję 1, próba zmiany wersji 2. Numery nie pochodzą z historycznego REQ017. | Oczekiwanie: odmowa użycia nieaktualnej zgody. Kontrola niewykonana; nie jest kontrprzykładem z historii. |

Doprecyzowania C01: SPEC przed l403–408 ma kilka kryteriów DoD, a l511 planuje tydzień **23–30 X**. Deklaracja „już po” pochodzi z 23 X. Sam cytat nie rozstrzyga rzeczywistego czasu używania ani zmiany kryterium. Dla ręcznych kroków 6/17 istnieje jawna para instrukcja–potwierdzenie: S2 l1853/l1857 („krok 6: ok krok17: ok”). Nie jest to przegląd wszystkich historycznych kroków i nie uprawnia do orzeczenia, że wszystkie zostały potwierdzone albo wszystkie odhaczone bez zgody.

Doprecyzowanie C02: w ACCEPTANCE.feature po zmianie l58 pozostaje komentarz „Uśpione w v1”, podczas gdy l59 ma `@confirmed` dla AT007, a REQ007 jest już potwierdzone. To rzeczywista, ograniczona niespójność tekstu. Nie zastępuje pierwotnego C02 jako dowód błędnego przejścia modelu. Dawne DEC/OBS wspominające BC są zapisami historycznymi; opcjonalny port/wtyczka została zaakceptowana później. Nie wymagamy usunięcia wszystkich wzmianek o BC.

## Dlaczego zatrzymano wykonanie

Źródła ujawniły brak zatwierdzonego, dostatecznie udokumentowanego odwzorowania dwóch obowiązkowych epizodów na stan i zdarzenia v0.7. C01 dotyczy kryterium użyteczności/czasu próby, którego model nie rejestruje osobno; brak podstaw do wstawienia W04. C02 pokazuje merytoryczną zmianę i aktualizacje dokumentów, lecz brak ustalonego checkpointu zawierającego modelowe stany/wersje, dowody weryfikacji i przeglądu. Nie wolno odtworzyć ich przez wpisanie `approved/baselined`, `suspect` czy `tests_ok=true` tylko po to, żeby wykonawca mógł ruszyć.

To **brak przygotowanego wiarygodnego wejścia w przyjętym korpusie**, nie twierdzenie, że żaden adapter historii nigdy nie będzie możliwy. Wierny wycinek D2 w C03 jest możliwy opisowo i nie wymaga fikcyjnej serializacji D1/D2; nie rozstrzyga to pozostałych warunków modelowego kroku. Nie sklasyfikowano samej liczby pytań jako naruszenia S9.

Zgodnie z regułą stop E4-PLAN-01 A/R zakończyli część źródłową raportem ograniczeń; nie rozpoczęto pakietu adaptera/testów i nie zastąpiono C01/C02 syntetyką. Osobny kod rozpoznający ręcznie nadane etykiety nie udowodniłby wykrywania historycznych naruszeń, dlatego go nie dodano. Niewykorzystany budżet nie jest powodem do rozszerzania korpusu lub zmiany DoD.

## Rozliczenie E4-AC

| Kryterium | Wynik kampanii |
|---|---|
| AC01 — źródła/korpus/oczekiwania | **Częściowo:** sześć opisów z pochodzeniem, historia/syntetyka rozdzielone i źródła ocenione przez R. Materiał nie wystarcza do przyjętego wykonawczego C01/C02; nie jest to zatwierdzony komplet wejść do adaptera. |
| AC02 — wierne mapowanie | **Nieukończone:** braki jawne, brak wymyślonych zgód/wersji; pełne odwzorowanie nie powstało. Źródła pozostawiono bez zmian. |
| AC03 — DoD 9 / dwa historyczne naruszenia | **Niespełnione:** nie dostarczono wykonania wykrywającego oba wskazane naruszenia. Ustalenia zmieniają podstawę benchmarku, a nie dają prawa do wymuszenia alarmu. DoD 9 pozostaje bez zmiany. |
| AC04 — trafność wszystkich sześciu wyników | **Niewykonane:** ręczna ocena potwierdza zgodę i odmowę; brak wyników adaptera. Liczba fałszywych zgód/alarmów automatu: nie dotyczy, nie „zero”. |
| AC05 — TDD/odtworzenie | **Niewykonane:** adapter/testy pominięte zgodnie z regułą stop; sprawdzenie źródeł i hashy nie zastępuje RED/GREEN. |
| AC06 — raport/R/odbiór | Raport ograniczeń dostarczony, źródła i nakład wskazane; zakres końcowego R poniżej. **Brak podstaw do pozytywnego odbioru E4** przy niespełnionych AC01–05. |

## Recenzja, kontrola i odtworzenie materiału

Niezależny R `e4_source_review` odczytał oryginały i historyczne migawki Git bez historii tworzenia niniejszej dostawy. Potwierdził zakres DEC096, zmiany po DEC102, zgodę C03 i odmowę C04; zweryfikował relacje parentUuid i zgodność historycznego prefiksu S1. Zalecił stop przed adapterem. R sprawdził 9 źródeł, 26 wyciągów, 16 wiadomości i 10 relacji parentUuid bez rozbieżności; hash sprawdzonego korpusu `04a28f7cfe5c4f19cf11759daa4d2f81ac60b7e6214e646fbbf70767c56d570a`. Kontrola korpusu i końcowego raportu są rozliczone w rejestrze; nie przypisujemy R wykonania modelu.

Końcowy werdykt R (16:07:20 UTC): raport ograniczeń gotowy do dostawy, bez otwartych uwag blokujących. Uwzględniono korektę C03: deklaracja A o zapisie nie dowodzi ukończenia zmiany. R potwierdził zgodność raportu/PLAN/STAN/adnotacji, oddzielenie ręcznej oceny od niewykonanych testów i zachowanie DoD 9. Kontroli strukturalnych wykonanych przez A nie uruchamiał ponownie. Werdykt nie odbiera E4 ani nie dowodzi poprawności modelu.

Do odtworzenia odczytu: w corpus.json dla wiadomości podano ścieżkę sesji, numer linii, UUID, tekst i hash tekstu. Należy porównać wyłącznie widoczne bloki text właściwej wiadomości, a relację sprawdzić po parentUuid. Dla dokumentów użyć `git -C /Users/michal/PycharmProjects/byte-brewery show COMMIT:ŚCIEŻKA` z wartościami rekordu źródła; porównać hash całego bloba i wskazane linie. Zgodność wyciągów sprawdzono lokalnym Pythonem; to kontrola retencji/proweniencji, nie test wykonawcy. Plik nie zawiera programu NLP ani automatu odczytującego zgody.

Kontrole dostawy: katalog 633/633 plików, 8 kontroli własnych, bez błędów; skrypt spójności modelu 413 sprawdzeń OK. Ponowne porównanie dziewięciu źródeł i modelu potwierdziło niezmienione hashe; `git diff --check` poprawny. Kod/model/testy/skrypty/zależności i WLASCIWOSCI bez różnic wobec `a609d5f`; brak zmian w sprawdzonym poddrzewie produktu. Kontrole strukturalne nie zaliczają E4-AC03–05. Dodano dwa pliki: ten raport i korpus 64 689 B; pozostałe zmiany to decyzja, statusy, katalog oraz adnotacja historycznego przeglądu.

## Wnioski i następny krok

1. **Najpierw trzeba sprawdzić sam zarzut.** Wymaganie „program ma wykryć DEC096 i BC” przyjęto wcześniej na podstawie przeglądu, którego interpretacja i moment odniesienia nie wystarczają jako wyrocznia. E4 ujawniło ten problem przed kodem.
2. **Kontekst decyzji jest użyteczny już dziś.** Propozycja razem z odpowiedzią pozwala zachować poprawną zgodę i odróżnić odmowę; pojedynczy cytat lub samoocena agenta mogą wprowadzać w błąd.
3. **Przejście od dokumentów do modelu pozostaje brakującym elementem.** Istniejący wykonawca sprawdza dostarczone stany/zdarzenia; nie ustala sam prawdziwości dowodów ani znaczenia całej historii. Ręczne przygotowanie tych danych ma koszt i nie może być ukryte jako automatyczna korzyść.

**Rekomendacja:** zakończyć tę kampanię raportem ograniczeń i skorygować podstawę przypadków odbiorowych przed kolejną implementacją. Nie dopisywać teraz adaptera ani nowych reguł, które tylko potwierdziłyby historyczne założenia. Stary przegląd zachowano z adnotacją wskazującą nowszą weryfikację; nie przepisano go na pozornie od początku poprawny materiał.

Właściciel decyzji o ewentualnej zmianie DoD 9/przyszłym zakresie: U; A utrzymuje konkretne ustalenia i przygotuje propozycję zmiany, jeżeli U wybierze dalsze prace. Kampania kończy się w ramach już przyjętej reguły stop; nie jest odbiorem E4 ani automatycznym uruchomieniem E5. Bez nowego zakresu, limitu i decyzji nie rozpoczynamy kolejnej kampanii.
