# PY-02 — cel, konstrukcja próby i wnioski

Data opracowania: **2026-11-06**. Próba wykonana i odebrana **2026-11-05**, DEC-PRO-027. Autor syntezy: agent prowadzący. Status dokumentu: **zapis i interpretacja zakończonej próby**; rekomendacje nie są zatwierdzonym planem kolejnego przyrostu. Niezależną ocenę dostawy zawiera [raport recenzenta](preparations/py02/REVIEW.md).

Dokument czyta się od ogółu do szczegółu: cel i teza → przypadek → konstrukcja i przebieg → wyniki → ograniczenia → dalsza praca. Zastępuje potrzebę odtwarzania tej części rozmowy; szczegółowe logi pozostają w istniejącym pakiecie dowodów.

## 1. Główny cel naszej pracy

**Opracować i sprawdzić na rzeczywistym projekcie lekki sposób współpracy operatora z agentem, który zachowuje kontekst, pilnuje zatwierdzeń i pokazuje skutki zmian.** To cel przyjętej [karty celu i zakresu](KARTA-CELU-I-ZAKRESU.md), DEC-PRO-007.

Dla użytkownika ma to oznaczać mniej ręcznego odtwarzania ustaleń i pilnowania spójności: po przerwie wiadomo, co obowiązuje; zgoda dotyczy konkretnej zmiany; zależne testy i dokumenty wymagające przeglądu są widoczne. Użytkownik zachowuje kontrolę nad zamiarem i ważnymi decyzjami, a wykonawca sam dobiera szczegóły realizacji.

W tej części sesji sprawdzaliśmy użyteczność tego podejścia na ograniczonej zmianie vcs_lite. Mały prototyp Python był środkiem do tego celu. ISO/IEC 29110 pozostaje podstawą doboru reguł według karty projektu; PY-02 nie jest audytem zgodności z normą ani dowodem poprawności całego procesu.

**Przyjęty wynik PY-02:** pakiet **CLI + dziennik + adapter** okazał się użyteczny w sprawdzonym zakresie. Osiągnięcie całego celu projektu, opłacalność procesu i możliwość jego łatwego przenoszenia między projektami pozostają niewykazane.

## 2. Teza i sposób jej sprawdzania

**Teza robocza:** jawne wersje artefaktów, zgody związane z treścią, oceny konkretnych powiązań oraz zapisany punkt wznowienia pozwolą współpracującym agentom przeprowadzić zmianę istniejącego programu i przekazać pracę następcy bez odtwarzania historii przez użytkownika.

To syntetyczne sformułowanie założeń przyjętych przed próbą w [PLAN — PY-02](../PLAN.md#py-02), a nie nowa teza wpisana do historycznego planu. Poniższe kryteria wynikają z tamtego planu; nie zostały dobrane dopiero po zobaczeniu rezultatu.

| Co sprawdzaliśmy | Warunek wyniku dodatniego |
|---|---|
| Poprawność zmiany | Nowe zachowanie działa, stare ustawienia zachowują znaczenie, dowody TDD i dobranej regresji są związane z materiałem. |
| Kontrola decyzji | Zastosowane propozycje mają rzeczywistą zgodę operatora na konkretną treść; historia nie jest nadpisywana. |
| Wpływ zmiany | Dwa zarejestrowane powiązania zostają ocenione; pozostały wpływ ma jawny zapis poza CLI. |
| Przekazanie pracy | A2 przed zmianami poprawnie odtwarza zakres, reguły, otwarte sprawy, następny krok i sprawdzony materiał: 5/5 w najwyżej 10 minut. |
| Samodzielność i obsługa | Bez podpowiedzi rozwiązania od prowadzącego; najwyżej 3 pakiety decyzji po starcie i bez powtórnego pytania o ten sam zakres. |
| Fałszywe alarmy | Zero blokujących, najwyżej jeden rozstrzygnięty nieblokujący alarm. |
| Zakończenie | Jedna próba do 120 minut łącznej pracy agentów, jedno przekazanie i jedna runda korekt; raport także przy niepowodzeniu. |

Hipoteza **oszczędności czasu** wymagałaby osobnego pomiaru i porównania. Nie uznajemy jej za potwierdzoną przez spełnienie powyższych kryteriów.

## 3. Przypadek: mała zmiana kodu, istotne rozróżnienie procesu

Zmiana w vcs_lite miała dotyczyć wyłącznie pierwszego wyboru widoku:

| Wejście | Oczekiwany rezultat |
|---|---|
| Plik ustawień nie istnieje | Projekt. |
| Istnieje poprawny plik bez obu pól widoku, także `{}` | Dotychczasowe Zmiany. |
| Istnieje poprawny `list_view` | Zachowanie wskazanego widoku. |
| Stary `show_folders` bez `list_view` | `true` → Foldery, `false` → Zmiany. |
| Oba pola poprawne | Pierwszeństwo `list_view`. |
| Błędne dane albo zapis i ponowny odczyt | Zachowana walidacja błędów oraz trwałość wyboru. |

Stara specyfikacja zrównywała brak pliku i brak klucza. Nowa reguła wymagała rozdzielenia tych sytuacji dla widoku. Należało zaktualizować specyfikację, ocenić stare testy i konsumentów ustawień, zachować kompatybilność i przedstawić nowe dowody. Mały zakres kodu ułatwiał dostrzeżenie kosztu obsługi procesu.

Zmiany wykonywano w osobnej kopii pakietu i lokalnej gałęzi `change/default-project-view`, bez merge/push, instalacji i modyfikacji oryginalnego vcs_lite. Zadanie zaproponowano na potrzeby próby; nie jest to dowód zapotrzebowania klienta na tę funkcję.

## 4. Konstrukcja: wykonawcy, program i pamięć pracy

```mermaid
flowchart TB
    U["Operator: cel, zgody, odbiór"] --> P["Prowadzący: przygotowanie i koordynacja"]
    H["Plan oceny próby"] -.-> P
    P --> A["A1 i A2: analiza, oceny, implementacja"]
    P --> REC["Niezależny recenzent"]
    A --> REPO["Kopia repo: kod, testy, dokumenty, nowe wyniki"]
    A -->|"propozycje i oceny"| CLI["CLI isowork"]
    P -->|"techniczny zapis zgód operatora"| CLI
    CLI --> DB[("SQLite: wersje, decyzje, oceny i potwierdzenia")]
    P -.->|"jednorazowy adapter"| DB
    REC -.->|"przegląd i testy"| REPO
    REC -.->|"odczyt"| CLI
```

Prowadzący organizował pracę i przenosił rzeczywiste decyzje użytkownika do CLI. A1 analizował zmianę i przygotowywał zapisy; A2 przejmował implementację bez rozmowy A1. Recenzent nie był autorem rozwiązania. Agentów uruchamiały narzędzia sesji, nie program `isowork`.

Wykonawcy i recenzent otrzymali świeże konteksty oraz neutralne materiały bez planu oceny i historii rozmowy prowadzącego. Diagram pokazuje zakres przekazanych materiałów, **nie techniczną kontrolę dostępu**. Wspólny dostęp do dysku nie pozwala zagwarantować niemożliwości odnalezienia materiałów obserwacji. Nie stwierdzono przecieku w otrzymanych meldunkach; nie wykonano audytu wszystkich odczytów.

### Implementacja użyta w próbie

| Plik | Rola |
|---|---|
| [src/isowork/__main__.py](../src/isowork/__main__.py) | Polecenia CLI, klasa `Parser`, funkcje `main()` i `render()`, komunikaty pomocy i błędów. |
| [src/isowork/core.py](../src/isowork/core.py) | Klasy `Actor` i `Rejected`; `transition()` wylicza zmianę stanu, `build_view()` wylicza jego widok. |
| [src/isowork/store.py](../src/isowork/store.py) | Walidacja i odczyt danych, transakcja SQLite, kontrola rewizji i ponowień poleceń. |
| [bootstrap.py](preparations/py02/bootstrap.py) | Jednorazowe utworzenie rzeczywistych danych początkowych, z referencjami do źródeł i potwierdzonych wyników bazowych. |

Model domenowy jest słownikiem zawierającym `artifacts`, `proposals`, `assessments` i `check_runs`. SQLite ma dwie tabele: `state` z całym stanem jako JSON oraz `receipts` z potwierdzeniami poleceń. Stan i potwierdzenie są zapisywane w jednej transakcji. Ponowienie identycznego polecenia zwraca poprzedni wynik.

Prototyp obsługuje tylko artefakty `R`, `TA`, `TB` i dwa zakodowane powiązania. Nie jest ogólnym grafem wymagań ani wykonawcą całego `model/process.yaml`. W próbie użyto kopii jego kodu z dwoma neutralnymi tekstami pomocy; reguły i magazyn pozostawiono bez zmian. Role CLI są umownym kontekstem, nie produkcyjnym uwierzytelnianiem.

## 5. Przebieg i mechanizm zmiany

```mermaid
sequenceDiagram
    participant U as Operator
    participant P as Prowadzący
    participant A1 as Agent A1
    participant CLI as CLI
    participant A2 as Agent A2
    participant REC as Recenzent
    U->>P: Zgoda na zakres próby
    P->>A1: Neutralne zlecenie i kopia projektu
    A1->>CLI: Propozycje wymagania i opisu testu
    U->>P: Zgoda na obie konkretne treści
    P->>CLI: Zapis zgód i zastosowanie wymagania
    A1->>CLI: Ocena powiązań z nowym wymaganiem
    A1->>P: Punkt wznowienia w repo
    P->>CLI: Zastosowanie zatwierdzonego opisu testu
    P->>A2: Przekazanie bez rozmowy A1
    A2->>CLI: Odczyt stanu i ocena nowej pary
    A2->>A2: Odtworzenie kontekstu, RED, kod, GREEN
    P->>REC: Dostawa do niezależnego przeglądu
    REC->>P: Odtworzone testy i ustalenia
    P->>A2: Jedna korekta dokumentacji dowodów
    REC->>P: Potwierdzenie zamknięcia drobnych uwag
    P->>U: Wynik z ograniczeniami
    U->>P: Odbiór PY-02
```

Zgoda dotyczyła treści propozycji związanej z identyfikatorem artefaktu, bazową wersją i digestem. Sam digest identyfikuje treść; nie uwierzytelnia osoby wydającej zgodę.

`R` oznacza wymaganie. `TA` opisuje sprawdzenie zapisu i odczytu wyboru, `TB` — sprawdzenie startu bez pliku. Są to opisy sprawdzeń z referencjami do kodu, nie kod wykonywany przez CLI.

```mermaid
flowchart TB
    CHANGE["Wymaganie R1 zmienione na R2"] --> TA["TA1 wobec R2: suspect"]
    CHANGE --> TB["TB1 wobec R2: suspect"]
    TA -->|"ocena agenta"| VA["valid: zapis wyboru nadal pasuje"]
    TB -->|"ocena agenta"| IB["invalid: stary opis oczekuje Zmiany"]
    IB -->|"zastosowanie zatwierdzonej treści"| TB2["TB2 wobec R2: suspect"]
    TB2 -->|"ocena agenta"| VB["valid: nowy opis oczekuje Projekt"]
```

`suspect` jest wynikiem braku oceny aktualnej pary wersji. Stare oceny nie są usuwane. Program identyfikuje potrzebę przeglądu; agent ocenia znaczenie powiązania. Zmiana wymagania nie oznacza automatycznie konieczności zmiany każdego testu.

Trzy informacje pozostają oddzielne: **zgoda pozwala zastosować propozycję; `valid` oznacza zgodność opisu sprawdzenia z wymaganiem; `pass` oznacza wynik konkretnego wykonania na konkretnym materiale**. W PY-02 nowe wyniki wykonania zapisano poza CLI, ponieważ nie ma ono odpowiedniej operacji.

## 6. Wyniki i granice ich znaczenia

| Obserwacja | Potwierdzony rezultat | Granica wniosku |
|---|---|---|
| Przekazanie A1 → A2 | 5/5 elementów kontekstu, poniżej minuty, przed zmianami; A2 sam wykrył nowszy stan CLI względem dokumentu. | A2 korzystał z pracy A1 i dokumentów. Nie wykazano, że wystarcza sam CLI. |
| Zgody i historia | Dwie konkretne propozycje zatwierdzone przez U i zastosowane; stare wersje, oceny i wyniki zachowane. | W tym przebiegu nie testowano złośliwego wykonawcy ani nowych prób obejścia zgody. |
| Wpływ zmiany | TA zachowany; stary TB niezgodny, nowy opis TB zgodny. Pozostały wpływ rozliczono w dokumentach. | Dwa powiązania nie dowodzą kompletności analizy dowolnego projektu. |
| Produkt i TDD | Jedna zmiana gałęzi odczytu ustawień; 218 testów PASS (196 regresji + 22 śledzenia), niezależnie odtworzonych. RED: 5 oczekiwanych FAIL i 89 PASS. | Regresja dobrana, nie pełna suita. Odtworzenie RED potwierdza czułość testów; chronologia opiera się na zapisach autora i meldunkach. |
| Recenzja | Brak blokera produktu; dwie drobne niedokładności dowodów zamknięte w jednej korekcie. | Ręczna ocena wyglądu i restart procesu OS niewykonane; użyto testów store/model/build/kontrolek. |
| Wskazówki procesu | Jeden potwierdzony nieblokujący fałszywy alarm; zero dodatkowych propozycji i zgód w rzeczywistym przebiegu. | Błędnego komunikatu nie naprawiono podczas próby. |
| Koszt | Rozliczono konserwatywnie 39 min 47 s / 120 min; dwa pakiety decyzji po starcie wraz z odbiorem. | To suma otoczek i rezerwy pracy agentów, nie czas wykonania samej funkcji. Aktywny czas U niezmierzony, brak grupy kontrolnej. |

W revision 7 komunikat powiązania polecał „Zaproponuj poprawkę”, choć propozycja TB była już zatwierdzona i wymagała `apply` przez operatora. Ocena `invalid` była poprawna; błędna była instrukcja następnego działania. Uzasadnienie autora i widok propozycji pozwoliły wykonać właściwy krok. Potwierdza to, że **poprawne reguły zapisu nie gwarantują poprawnych wskazówek dla wykonawcy**.

Końcowy stan bazy: `revision=9`, `R@2`, `TA@1`, `TB@2`, dwie propozycje, pięć ocen, dwa historyczne CheckRun i dziewięć receipts. Ocena relacji nie nadpisała wyników testów ani nie wykonała odbioru wydania W04.

## 7. Wnioski do dalszej pracy

| Wniosek prowadzącego | Podstawa w obserwacjach | Konsekwencja |
|---|---|---|
| W1. Kontekst powinien istnieć poza rozmową jednego agenta. | A2 wznowił pracę z repo i CLI, wykrywając różnicę ich aktualności. | Zachować krótki punkt wznowienia i jawne źródło aktualnego stanu. |
| W2. Osąd znaczenia relacji i wykonanie testu wymagają osobnych zapisów. | TA nie wymagał zmiany; TB wymagał korekty; nowe wyniki były osobnymi dowodami. | Zachować wiązanie wersji i rozdział zgoda / ocena / wykonanie / odbiór. |
| W3. Trzeba oceniać jakość zalecanych działań, nie tylko legalność zmian stanu. | Potwierdzony fałszywy alarm next_action mimo prawidłowej zgody i oceny. | Wskazówka powinna uwzględniać także istniejące propozycje i decyzje. |
| W4. Obecne CLI wymaga ręcznej obsługi otaczającej je pracy. | Adapter inicjalizacji, dziennik nowych wyników, transport decyzji i wpływ poza dwoma relacjami. | Nie przedstawiać prototypu jako samowystarczalnego narzędzia do prowadzenia projektu. |
| W5. Użyteczność w jednym przypadku nie przesądza o opłacalności. | Brak pomiaru czasu U i wariantu porównawczego; zmiana wykonawcza to jedna gałąź. | Dalsza próba powinna mierzyć obsługę procesu i konieczną pomoc, a nie tylko liczyć zielone testy. |

### Proponowana kolejność, bez uruchamiania implementacji

Poniższe działania są rekomendacją wynikającą z próby. Nie zmieniają przyjętego planu ani nie otwierają nowego etapu.

| Priorytet / właściciel przygotowania | Konkretny kandydat | Kryterium zakończenia proponowanego kroku |
|---|---|---|
| 1 / agent | Usunąć sprzeczność wskazówek przy istniejącej zatwierdzonej poprawce. | Test odtwarza przypadek revision 7 i błędną sugestię; po korekcie wskazówka pokazuje właściwego właściciela i apply istniejącej propozycji. Przypadki bez propozycji, oczekujące na decyzję, odrzucone i zastosowane zachowują właściwe działania; dane historyczne bez zmian. |
| 2 / agent | Przygotować minimalny kontrakt zapisu nowego wyniku wykonania w CLI. | Propozycja określa identyfikację testu i badanego materiału, wynik, dowód, autora oraz retry; zapis wyniku nie oznacza zgody ani odbioru. Decyzja o implementacji dopiero po przeglądzie kontraktu. |
| 3 / agent + użytkownik | Zaplanować ograniczoną próbę kosztu codziennej obsługi. | Przed startem ustalone: porównywalne zadania lub jawna baza odniesienia, zakres, czas aktywnej obsługi U, liczba interwencji/duplikatów zapisów i reguła zakończenia. Pomiar ma rozstrzygać koszt oraz korzyść, nie tylko wykonalność. |

Użytkownik rozstrzyga zakres kolejnego przyrostu. Do tego czasu agent przechowuje ustalenia. Uogólnienie na dowolny graf artefaktów, nowy silnik procesu, wznowienie dużej kampanii formalnej albo wdrożenie do oryginalnego vcs_lite nie wynikają automatycznie z tego raportu.

## 8. Źródła, identyfikacja materiału i status

- [Karta celu](KARTA-CELU-I-ZAKRESU.md) — cel użytkowy i kryteria sukcesu całego projektu.
- [PLAN — PY-02](../PLAN.md#py-02) — plan przed próbą, progi, rejestr wykonania, rozliczenie i granice wyniku.
- [STAN — decyzje](STAN.md#decyzje) — DEC-PRO-025: start; DEC-PRO-026: konkretne treści R/TB; DEC-PRO-027: odbiór próby.
- [Niezależny raport](preparations/py02/REVIEW.md) — odtworzone testy, ustalenia i kontrola korekty.
- [Manifest lokalnego pakietu](../artifacts/py02/result/manifest.json) — hashe zachowanych dowodów, [baza](../artifacts/py02/result/state.sqlite) i [gałąź produktu](../artifacts/py02/result/product.bundle). Pakiet ok. 1,8 MiB jest ignorowany przez Git i nie przeniesie się automatycznie z klonem repo. Raport nie kopiuje logów.
- Źródło vcs_lite: `9c9a58e56a87ce7dfe7b02a6b0c3417121d479ae`; baza izolowanej kopii: `bbb04cf4be0858e55736dab624004f0d9a65bf7a`; implementacja: `695ad247794a1efe08f30410c71d90c19c75a8a1`; końcowa dostawa po korekcie dokumentów: `ea7d1dd35e1a46678136f602add8aabb740422d4`.

**PY-02 jest odebrane i zamknięte.** Odbiór dotyczy wyniku ograniczonej próby z jawnymi ograniczeniami. E3/E4 pozostają nieodebrane; nie nastąpiło automatyczne wdrożenie produktu ani zatwierdzenie nowego przyrostu.

Rejestr dokumentacyjny PY02-DA05, 2026-11-06 — decyzja agenta: jedna synteza w tym pliku z odnośnikami do dotychczasowych zapisów, ponieważ cel i wnioski powinny być dostępne bez odtwarzania rozmowy i powielania surowych dowodów. Teza i interpretacje są syntezą prowadzącego; ocenę niezależnego recenzenta zachowano w osobnym źródle.
