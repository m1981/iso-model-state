# Cel techniczny i DoD po PY-02 — przyjęty profil PY-P1

Data: **2026-11-06**. Status: **przyjęty zakres — DEC-PRO-028**, cytat U: „D1 tak.”. Zatwierdzono cel techniczny, profil PY-P1, CLI-D1–D8 i aktualizację dokumentów (krok A). Ten plik jest kanonicznym zapisem przyjętego profilu; zachowuje dotychczasową nazwę, aby nie zrywać odnośników. Nie uruchamia kodowania B–D, kampanii E, wdrożenia ani nowych zależności.

Punkt odniesienia: tag **`py-02-complete`** → `0f185b2dd7415f1b5ca0e2a51d02b6a7d48147d4`. Propozycja przed podpisem: `e48ced0` na zachowanej gałęzi `trial/archive-change`. Wdrożenie dokumentacyjne decyzji: `feature/py-p1-contract`. §9–10 zachowują listę wpływu i treść przedstawionej decyzji; określenia „proponowany” w uzasadnieniu opisują projekt docelowy, nie brak zgody ani istniejącą implementację.

## 1. Logika korekty

Cel użytkowy pozostaje bez zmiany: **lekka współpraca operatora z agentem, zachowanie kontekstu, kontrola zgód i widoczny wpływ zmian na jednym rzeczywistym projekcie** — [karta celu](KARTA-CELU-I-ZAKRESU.md), DEC-PRO-007.

Proponowana zmiana dotyczy sposobu dochodzenia do celu i rodzaju deklarowanych gwarancji:

1. Zachować pełny `model/process.yaml`, interpretacje oraz dotychczasowe dowody jako wersjonowaną podstawę odniesienia. Model jest naszą interpretacją i abstrakcją procesu; nie zastępuje normy.
2. Wyznaczyć zamknięty zakres narzędzia — **profil PY-P1** poniżej. Każdą rodzinę reguł modelu rozliczyć jako cel realizowany w profilu, realizowany inaczej albo pozostający poza nim.
3. Zastąpić obowiązkowy dowód pełnego grafu instancji sprawdzeniami kontraktów komend, niezmienników i istotnych sekwencji operacji. Metody formalne pozostawić dostępne dla konkretnego ryzyka, bez globalnej bramki TLC/CTL.
4. Zakończyć dawny program E3/E4 **jako badanie z nierozstrzygniętymi/niespełnionymi zobowiązaniami**, które po zgodzie przestają być warunkiem odbioru nowego profilu. Nie oznaczać go jako zaliczonego.
5. Odbiór nowego profilu oprzeć na skończonej dostawie i konkretnych dowodach; nowe potrzeby kierować do kolejnego zakresu, nie rozszerzać bieżącego DoD w trakcie.

PY-02 wykazało użyteczność pakietu CLI + dziennik + adapter w jednym przypadku. Nie dowiodło zbędności pozostałych reguł ani równoważności `isowork` z YAML. E3 wykazało brak pełnego wyniku w przyjętych granicach, nie niemożliwość jakiegokolwiek pełniejszego dowodu. Dlatego proponujemy **zmianę zobowiązania**, a nie zmianę etykiety istniejących wyników.

## 2. Przyjęty cel techniczny

> Dostarczyć lokalne narzędzie Python dla jednego operatora, współpracujących agentów i jednego repozytorium, które w jawnie określonym profilu rejestruje wersje materiałów, propozycje i decyzje, wskazuje wymagane przeglądy wpływu, wiąże wyniki sprawdzeń z materiałem oraz utrwala niezmienny odbiór wydania. Wykazać jego zachowanie testami reguł, sekwencji i niezależną próbą użycia, podając granice zaufania, pokrycia i postępu. Nie deklarować pełnej zgodności z ISO, dowodu całej przestrzeni stanów ani gwarancji ukończenia dowolnego projektu.

**Granica zaufania PY-P1:** lokalni, współpracujący wykonawcy; uprawnienia operacji sprawdzane dla przekazanego kontekstu aktora. Bez produkcyjnego uwierzytelniania i ochrony przed agentem lub administratorem zapisującym bazę poza interfejsem. Źródło decyzji U musi być zapisane. Przeniesienie na niezaufanych wykonawców lub rzeczywiste wdrożenie wymaga osobnego zakresu ochrony dostępu — flaga `--actor U` nie stanowi takiej ochrony.

## 3. Profil PY-P1 i jawne wyłączenia

**W zakresie docelowej dostawy:** zwykłe wersjonowane zmiany wymagań, opisów sprawdzeń i referencji do materiału w Git; propozycja, odmowa i zgoda; typowane bezpośrednie powiązania; oceny aktualnych wersji; rejestr wyników; blokady odbioru; przegląd R; odbiór U konkretnej migawki; nowa zmiana bez modyfikowania starego odbioru; trwałe wznowienie i instrukcja uruchomienia na kopii jednego projektu.

**Poza profilem:** pełne cykle życia wszystkich WP i stanów YAML; zastępowanie/wycofywanie/odkładanie/wznawianie artefaktów jako osobne operacje procesu; ogólna kolejka pytań i dowód jej sprawiedliwości; budżet odrzuceń wersji; dowolny wielotypowy graf z automatycznym wnioskowaniem o wpływie pośrednim; budżety, harmonogramy, zasoby, serwer REST, Flowable, nowy silnik reguł, produkcyjna autoryzacja oraz automatyczna interpretacja zgody z tekstu użytkownika.

Wyłączenie nie oznacza, że problem jest nieistotny. Profil nie może deklarować obsługi wycofania lub zastąpienia artefaktu przez ciche utożsamienie tych operacji ze zwykłą zmianą tekstu. Przypadek spoza zakresu otrzymuje jawne wyjaśnienie ograniczenia. Karta celu pozostaje nadrzędna dla kolejnych przyrostów; profil jest jej pierwszą ograniczoną realizacją, nie pełnym pokryciem wszystkich produktów pracy ISO.

### Rozliczenie wszystkich 28 przejść modelu — na poziomie zamiaru

Poniższe mapowanie jest analizą zakresu, **nie dowodem zachowania przejść ani deklaracją, że są już zaimplementowane**.

| Przejścia v0.7 | Los w PY-P1 / różnica |
|---|---|
| T00 create, T13 fix_draft | Rejestr materiałów i niezmiennych wersji. Kolejna treść daje nową propozycję lub wersję; brak pełnego automatu stanów elementu. |
| T01 verify, T02 approve, T03 reject, T04 baseline | Cele weryfikacji, decyzji i ustalenia podstawy odbioru realizowane przez dowody, decyzje i migawkę wydania; nie przez odtworzenie wszystkich stanów item. |
| T05 open_change, T06 challenge | Propozycja konkretnej zmiany oraz jawne ustalenie blokujące/przeglądowe. Zgoda wiąże przedmiot, bazową wersję, operację i treść. |
| T07 supersede, T08 withdraw, T09 defer, T10 resume | Poza PY-P1; bez deklaracji WIT3 i pełnego cyklu wycofania/odkładania. |
| T11 review_no_impact, T12 raise_change | Cele oceny wpływu zachowane; ocena dotyczy wersji relacji i obu końców. `suspect` wyliczane przy braku aktualnej oceny, a nie globalna flaga elementu jak w YAML. |
| T14 relink_dependency | Kontrolowana, wersjonowana zmiana bezpośredniej relacji w ograniczonym zestawie typów; bez deklaracji równoważności z wymianą następcy T14 i propagacją całego grafu. |
| P00 raise, P01 ask, P02 resolve, P03 answer_ambiguously | Propozycje, blokady i jawne decyzje. Odpowiedź niejednoznaczna nie tworzy zgody; rozmowa i jej doprecyzowanie pozostają pracą operatora/prowadzącego. |
| P04 defer_question, P05 resume_question | Ogólna kolejka pytań, jej odkładanie i wznowienie poza profilem. |
| W01 declare_ready, W02 review_pass, W03 review_findings | Wyliczenie gotowości z aktualnych danych oraz odrębny przegląd wskazanej migawki przez R; uwagi blokujące uniemożliwiają odbiór. |
| W04 accept, W05 reject_acceptance, W06 open_next_release | Decyzja U, niezmienny rekord odebranego wydania i następne wydanie po zmianie; bez globalnego dowodu żywotności. Odmowa odbioru nie jest zgodą. |
| W07 include_replacement | Specjalne włączenie następcy poza profilem. Zmiana zwykłego zakresu wydania ma osobną propozycję i zgodę U; odebrany zakres pozostaje niezmienny. |

Efekty `detect_post_acceptance_change` i `detect_new_suspect_before_acceptance` zachowują cel ochrony starego odbioru i aktualności gotowości. Docelowo wynikają z wersjonowania zakresu i ponownego sprawdzenia przed odbiorem; nie są automatycznie portem kodu YAML.

### Jakie gwarancje zachowujemy, a z jakich rezygnujemy

| Rodzina właściwości | Zobowiązanie proponowanego profilu |
|---|---|
| G0–G6 | Jawny słownik i kontrola struktury kontraktu profilu, mapowanie do źródeł. Nie deklarować pełnego pokrycia efektów ISO ani G2 na pełnym grafie. Dotychczasowe wyniki modelu zachować. |
| S1–S3, S11 | Zachować cele kontroli roli, weryfikacji i konkretnej zgody w komendach profilu; nie ogłaszać przez to globalnego dowodu tych właściwości dla YAML. |
| S4–S6, S12 | Sprawdzać aktualność i zgodność zadeklarowanych bezpośrednich powiązań. Wycofanie/zastępowanie i tranzytywna propagacja pozostają poza zakresem; brak pełnego odpowiednika S6/S12. |
| S7a/S7b, S8, S10, S13, S14 | Zachować cele aktualnej gotowości, niezależnego przeglądu, niezmiennego odbioru, kontroli zakresu i blokad. Sprawdzać na komendach i sekwencjach profilu. |
| S9 | Jedna decyzja do użytkownika naraz pozostaje zasadą współpracy; brak dowodu automatu wszystkich pytań. |
| S15, L4 | Budżet odrzuceń modelu poza profilem; brak obietnicy ograniczonej liczby poprawek w całym projekcie. |
| L1–L3, L5 oraz F1–F3 | Rezygnacja z globalnych gwarancji możliwości zakończenia, warunkowego postępu i braku zagłodzenia jako warunku odbioru narzędzia. Zastępują je skończone sprawdziany dostępnych działań dla wybranych przypadków; nie nazywać ich dowodem żywotności. |

## 4. Design strukturalny — docelowy, nie obecna implementacja

```mermaid
flowchart TB
    REF["Model v0.7, interpretacje i źródła ISO"] -.-> MAP["Mapa zakresu i różnic PY-P1"]
    MAP -.-> CONTRACT["Kontrakt komend i reguł profilu"]
    HUMAN["Operator i agenci"] --> CLI["CLI: wejście, pomoc, wynik"]
    CLI --> SERVICE["Obsługa komendy: aktor, aktualność, retry"]
    SERVICE --> RULES["Czyste reguły: nowy stan albo odmowa"]
    SERVICE --> STORE[("SQLite: stan i receipts")]
    CONTRACT -.-> RULES
    SOURCES["Git i runner testów"] --> ADAPTER["Jawny import materiału i wyników"]
    ADAPTER --> SERVICE
    STORE --> VIEW["Widok gotowości, blokad i następnych działań"]
    VIEW --> CLI
```

Linie przerywane oznaczają podstawę specyfikacji. YAML nie staje się ukrytym silnikiem docelowego CLI. Każda różnica semantyczna ma zapis w mapie zakresu. Kontrakt profilu określa znaczenie poleceń; implementacja i niezależnie opisane przypadki sprawdzające odnoszą się do jego ID. Nie budujemy kolejnego języka do automatycznego generowania wszystkiego z jednego pliku.

Zachowujemy prostotę obecnego podziału `__main__.py` / `core.py` / `store.py`. Adaptery dostarczają dane przez kontrakt aplikacji, nie przez kolejne ręczne modyfikacje SQL. Typowane rekordy (np. dataclasses) mogą ograniczyć błędy kształtu danych; szczegółowy podział klas i plików nie jest warunkiem tej decyzji. Rozbudowa schematu wymaga wersji formatu i bezpiecznej migracji do kopii — nie nadpisuje odebranej bazy PY-02.

### Minimalne informacje

To logiczne rekordy proponowanego modelu, nie deklaracja osobnych tabel lub istniejących klas.

| Rekord | Dane istotne dla reguł |
|---|---|
| Artifact / ArtifactVersion | ID, rodzaj requirement/test_spec/material, numer, niezmienna treść lub referencja Git + hash, pochodzenie. |
| ChangeProposal / Decision | Przedmiot, baza, operacja i pełna treść/argumenty; digest; wynik approved/rejected, operator, uzasadnienie i źródło zgody. |
| TraceLink / LinkAssessment | Stabilne ID i wersja relacji typu validates albo implements; końce; ocena związana z wersją relacji oraz wersjami obu końców, autor i powód. |
| CheckRun | ID, wersja sprawdzenia, badany materiał/hash, rezultat pass/fail/error, źródło i dowód; jawna stosowalność. Ocena relacji nie zmienia wyniku wykonania. |
| BlockingIssue | ID, przedmiot lub wydanie, opis, stan open/resolved i dowód rozstrzygnięcia. Nie zastępuje całej kolejki pytań YAML. |
| ReleaseCandidate / Review / Acceptance | Wersja zakresu, konkretne wersje materiałów i dowody; wynik R dla tej samej migawki; decyzja U i niezmienny snapshot. |
| CommandReceipt | ID polecenia, digest żądania i kontekstu aktora, wynik; zapis atomowy razem ze skutkiem. |

**Wyliczane, nie wpisywane dowolnie:** `suspect`, aktualność zgody, gotowość do przeglądu/odbioru, lista blokad, właściciel i następny krok. Wskazówka bierze pod uwagę także istniejące propozycje i decyzje, co usuwa klasę błędu ujawnioną w PY-02.

**Granica danych o wynikach:** końcowa kontrola obejmuje wszystkie znane rejestrowi, stosowalne wyniki, także jeszcze nieprzyjęte jako dowód wydania. Nieznana stosowalność lub sprzeczne pass/fail wymagają rozstrzygnięcia; nie wybieramy wygodnego pass. Import wskazuje zakres źródła i jego punkt odczytu. Nie deklarujemy wiedzy o wyniku, którego adapter jeszcze nie zobaczył, ani atomowości z niezależnym magazynem runnera bez dodatkowego kontraktu integracji. Równoczesny zapis wyniku już do rejestru musi unieważnić stary odczyt gotowości przez kontrolę rewizji.

## 5. Design czynnościowy — kontrakt zamierzonego przebiegu

```mermaid
sequenceDiagram
    participant A as Agent
    participant U as Operator
    participant CLI as Narzędzie
    participant RUN as Runner i adapter
    participant R as Recenzent
    A->>CLI: Propozycja konkretnej zmiany
    U->>CLI: Zgoda albo odmowa na wskazany digest
    alt Zgoda jest aktualna
        U->>CLI: Zastosowanie zatwierdzonego zapisu
        CLI-->>A: Powiązania wymagające przeglądu
        A->>CLI: Oceny aktualnych wersji i zgłoszone blokady
        A->>A: Zmiana kodu i testów w dozwolonym zakresie
        RUN->>CLI: Rejestr materiału i wyników wykonania
        CLI-->>A: Aktualna gotowość albo konkretne blokady
        R->>CLI: Przegląd wskazanej migawki i zakresu
        U->>CLI: Próba odbioru tej samej migawki
        CLI->>CLI: Ponowna kontrola aktualności i wszystkich znanych wyników
        CLI-->>U: Niezmienny odbiór albo jawna odmowa
    else Brak zgody, odmowa lub nieaktualna propozycja
        CLI-->>A: Brak zastosowania zmiany i właściwy następny krok
    end
```

A wykonuje pracę w repo oraz rejestruje materiał i sprawdzenia. Nie potrzeba osobnego podpisu U na każdy techniczny commit w zatwierdzonym zakresie. Kontrolowane zmiany wymagań, relacji i zakresu odbioru wymagają właściwej propozycji oraz decyzji. Przypisanie operacji do aktorów ma być jawne w kontrakcie; dotychczasowego `apply` przez U nie przenosimy milcząco do A.

Każda mutacja przechodzi kontrolę kształtu wejścia, roli, ID ponowienia, oczekiwanej rewizji i reguł domeny. Skutek i receipt powstają razem. Odczyt `ready` nie jest trwałym pozwoleniem na odbiór: polecenie odbioru ponawia ocenę na bieżącym stanie. Późniejsza zmiana odebranego zakresu tworzy pracę nad nowym wydaniem; stan i zakres starego `accepted` nie cofają się. Nowy dowód problemu dotyczącego odebranego materiału zachowuje swoją referencję i może otworzyć ustalenie; nie przepisuje historii odbioru.

## 6. Korekta dawnych DoD 1–10

Tabela określa skutki DEC-PRO-028. Treść w [WLASCIWOSCI](WLASCIWOSCI.md) pozostaje kontraktem modelu referencyjnego v0.7; jej pełne spełnienie nie jest bramką PY-P1.

| Dawny punkt | Proponowana korekta dla dalszej dostawy |
|---|---|
| 1 — pełny słownik YAML | Zachować historyczny model; dla CLI jawny słownik i kontrakt PY-P1 z mapą różnic. |
| 2 — struktura i G5 | Zachować istniejące dowody; nowe kontrole struktury profilu i kompletność rozliczenia zakresu, bez wymagania całego grafu. |
| 3 — S1–S15 przez Hypothesis i TLC | Własne identyfikatory reguł profilu, testy bezpieczeństwa komend i sekwencji; utrata deklaracji globalnego wyniku S dla YAML. |
| 4 — CTL/LTL, L/F | Usunąć jako obowiązkową bramkę narzędzia; zastąpić wybranymi sprawdzianami kontynuacji, z jawnym brakiem globalnego dowodu postępu. |
| 5 — TLC całej instancji | Wycofać obowiązek; każda przyszła formalna analiza osobno uzasadniona i ograniczona. |
| 6 — mutant każdej właściwości modelu | Wymagać czułości każdej krytycznej reguły profilu; błędne wejście/timeout nie zastępuje wykrycia naruszenia. Nie zaliczać przez to starych mutantów. |
| 7 — WIT1–WIT5 | Zachować wyniki historyczne; nowe trzy scenariusze końcowe poniżej. Brak deklaracji pełnego WIT2/WIT3/WIT4 dla profilu. |
| 8 — pełne pokrycie PM.O/SI.O | Mapa całego modelu do zakresu i jawne luki; źródło ISO/INT dla reguł przejmowanych. Bez twierdzenia o pełnej realizacji efektów normy. |
| 9 — jedno YAML i wykrycie wskazanych historii | Kontrakt profilu + mapa do modelu + odtwarzalne przypadki z poprawnymi wyroczniami. Nie wymagać alarmów dla C01/C02, których podstawy nie potwierdzono; E4 nie staje się zaliczone. |
| 10 — R i odbiór U | Zachować dla skończonej dostawy profilu. |

## 7. Przyjęte kryteria odbioru profilu — CLI-D1–D8

1. **CLI-D1 — zakres i kontrakt:** wszystkie 28 przejść oraz rodziny G/S/L/F rozliczone w mapie; zamknięty zestaw komend, typów, pól, błędów, ról i granic źródeł. Każda deklarowana reguła ma ID, źródło/model lub jawną decyzję projektową oraz przypadki sprawdzające.
2. **CLI-D2 — dane i trwałość:** niezmienne wersje/oceny/decyzje/odbiór przez interfejs; poprawne referencje i wersja schematu; restart zachowuje stan. Identyczny retry nie powiela skutku, konflikt i awaria transakcji nie pozostawiają częściowych zapisów. Materiał i dowody można wyeksportować i odtworzyć bez ręcznego SQL oraz nieudokumentowanych ścieżek /tmp.
3. **CLI-D3 — kontrola zmian:** brak zgody, odmowa, niejednoznaczna odpowiedź, inny przedmiot/operacja/treść, stara wersja i niewłaściwa rola nie dopuszczają kontrolowanej operacji. Komunikat wskazuje rzeczywiście potrzebne działanie bez powtórnej zgody na identyczny, już zatwierdzony przedmiot.
4. **CLI-D4 — wpływ i dowody:** zmiana wersji relacji lub końca wymaga aktualnej oceny; poprawny test może pozostać niezmieniony. Wyniki mają referencje do badanego materiału. Każdy znany stosowalny wynik, także niepodpięty do wydania, jest uwzględniany w gotowości. Brakujące/nieaktualne/sprzeczne dane pozostają blokadą lub jawną sprawą do rozstrzygnięcia, nie domyślnym pass.
5. **CLI-D5 — wydania:** tylko U odbiera konkretny zakres i materiał przejrzany niezależnie przez R, przy aktualnych wymaganych dowodach i bez otwartych blokad. Nowa zmiana lub późny wynik między przeglądem a odbiorem wymusza ponowną ocenę; odebrana migawka pozostaje identyczna przy dalszej pracy i powstaje osobne wydanie.
6. **CLI-D6 — weryfikacja:** dla każdej krytycznej reguły z D2–D5 przypadek poprawny, istotne odmowy oraz rzeczywiście wykryty mutant; znaczące sekwencje i kontrolowane przeploty wyścigów, nie tylko test pojedynczej funkcji. Wykonane wyniki związane z rewizją kodu; testy nie mają wyroczni wyprowadzanej wyłącznie z badanej implementacji. TDD dla nowych zachowań; brak twierdzeń o pełnej przestrzeni stanów.
7. **CLI-D7 — użycie:** trzy zamknięte scenariusze odbiorowe poniżej w kopii jednego projektu; jeden świeży wykonawca przejmuje pracę i przed mutacją odtwarza 5/5 elementów kontekstu w 10 minut, bez podpowiedzi rozwiązania. Zero blokujących i najwyżej jeden rozstrzygnięty nieblokujący fałszywy alarm; zero zbędnych ponownych zgód. Do trzech merytorycznych pakietów decyzji U na scenariusz po ustaleniu jego zakresu; polecenia testowe w fixture nie są udawanymi rzeczywistymi zgodami. Raportuje się interwencje, nakład agentów i koszt utrzymania zapisów. Nie obiecuje się oszczędności czasu bez porównania i pomiaru czasu U.
8. **CLI-D8 — zamknięcie:** instrukcja, spójny raport pokrycia i znanych ograniczeń, niezależna recenzja bez ustaleń blokujących oraz odbiór U konkretnej wersji. Nowe wymagania nie rozszerzają automatycznie tej dostawy. Przekroczenie limitu kampanii kończy ją raportem nieukończenia, nie zaliczeniem DoD ani samoczynnym przedłużeniem.

**Trzy scenariusze końcowe:** K1 — zwykła zmiana i odbiór, z przeglądem testu nadal właściwego oraz testu wymagającego korekty; K2 — brak zgody/odmowa/niejednoznaczność i próba użycia starej zgody po zmianie treści, z legalną kontynuacją po nowej decyzji; K3 — wydanie 1 odebrane, kolejna zmiana, późny znany negatywny wynik blokujący odbiór wydania 2, rozliczenie problemu i odbiór wydania 2 przy niezmiennym wydaniu 1. Warianty odmów mogą być jawnymi danymi kontrolnymi; ich pochodzenia nie przedstawiać jako decyzji użytkownika. Istniejące dowody wykorzystujemy tylko przy zgodności przedmiotu i zakresu, nie powtarzamy całego PY-02 dla samego licznika testów.

## 8. Realizacja etapami i granica zakończenia

| Krok po DEC-PRO-028 | Wynik | Bramka |
|---|---|---|
| A. Uzgodnienie podstawy | Aktualizacja celu/DoD i statusu dawnych zobowiązań, mapa zakresu; jeden spójny punkt wznowienia. | Zgoda U na ten dokument; brak implementacji w samym kroku A. |
| B. Mały przyrost ergonomii | Poprawka znanego next_action z PY-02, własny RED/GREEN i regresja komunikatów. | Osobny konkretny zakres i limit przed kodem; nie uruchamia całego PY-P1. |
| C. Materiał i wyniki | Kontrakt importu/rejestracji, identyfikacja materiału, kompletność znanych wyników, trwałość i eksport. | Kontrakt, limit i zgoda na przyrost; bez automatycznej akceptacji wyników. |
| D. Powiązania i wydania | Ograniczone typowane relacje, blokady, przegląd, migawka i niezmienny odbiór. | Przed kodem kontrakt przejść i granic integracji; potem sprawdzenia D2–D6. |
| E. Sprawdzian końcowy | K1–K3, przekazanie, R i jeden raport D1–D8. | Limit do 180 min łącznej pracy A/R, jedna runda korekt i 15 min rezerwy raportu; zgoda na start kampanii oddzielna. |

DoD określa skończony zakres, ale nie gwarantuje, że każda implementacja go spełni ani że projekt zakończy się sukcesem w ustalonym czasie. Limity wykonania poszczególnych przyrostów B–D będą podawane z ich konkretnym kontraktem; ten dokument nie nadaje nieograniczonego budżetu. Zamknięcie kampanii z wynikiem niepełnym jest dopuszczalne i nie oznacza odbioru produktu.

## 9. Dokładny wpływ decyzji i lista kontrolna zmiany

**Stan przygotowania przed DEC-PRO-028 (historyczny):** powstała propozycja i odnośniki. Kod, YAML, treść dotychczasowego DoD i status E3/E4 bez zmiany. Propozycja została sprawdzona redakcyjnie/strukturalnie przez autora, nie stanowi nowego niezależnego dowodu ani recenzji implementacji.

**Zakres wdrożenia przyjęty przez D1: tak / DEC-PRO-028:**

- `PLAN.md`: zastąpić bieżący cel techniczny i bramkę dalszej dostawy kryteriami CLI-D1–D8; historyczne E0–E5 i wyniki zachować z czytelnym statusem starego programu.
- `docs/WLASCIWOSCI.md`: zachować definicje G/S/L/F i dawny DoD jako kontrakt modelu v0.7; oznaczyć, że pełne spełnienie tego kontraktu nie jest już warunkiem odbioru PY-P1. Nie zmieniać formuł ani dopisywać PASS.
- `docs/KARTA-CELU-I-ZAKRESU.md`: cel użytkowy i oczekiwane korzyści bez zmiany; zaktualizować odniesienia do etapów i kryteriów realizacji, aby nie wskazywały starej kolejności jako jedynej obowiązującej.
- `docs/STAN.md`: nowa decyzja U z polami „Zmienia” i „Przejrzane”; dawne otwarte zobowiązania E3/E4 oznaczyć jako wycofane z bieżącego zakresu z zachowaniem historycznego niespełnienia, bez pozostawiania domyślnego zadania ich dokończenia. N1–N3 i próby mają własne statusy; nie odbierać ich przez tę decyzję, historycznego nakazu powrotu do E3 nie używać jako bieżącej kolejności.
- `PROMPT-STARTOWY.md`, `README.md`, `docs/KATALOG.md` i rejestr artefaktów: uzgodnić odnośniki i rozróżnienie modelu referencyjnego, kontraktu profilu, implementacji i dowodów. `model/process.yaml`, `src/isomodel/`, TLA+ i dawne raporty pozostawić bez zmiany; status modelu odczytywać w zakresie jego przyjętej semantyki, nie jako obietnicę implementacji całego YAML przez `isowork`.

**Gwarancje świadomie wycofywane z bieżącego celu:** pełny wynik S/L/F w całej instancji, globalny dowód możliwości zakończenia/postępu, pełne pokrycie efektów ISO, wykrycie dwóch niepotwierdzonych historycznych kontrprzykładów oraz wspólny YAML jako wykonywalne źródło wszystkich nowych sprawdzeń. **Zachowane:** istniejące wyniki, granice dowodów, znaczenie rzeczywistej zgody U, niezmienność odbioru jako cel profilu i niezależna kontrola dostawy.

Podstawa przeglądu autora: [karta celu](KARTA-CELU-I-ZAKRESU.md), [PLAN](../PLAN.md), pełny DoD/G/S/L/F w [WLASCIWOSCI](WLASCIWOSCI.md), wszystkie 28 przejść i dwa efekty końcowe [modelu](../model/process.yaml), [E3](E3-05-RAPORT.md), [E4](E4-RAPORT.md), [PY-02](PY-02-RAPORT.md) i [jego recenzja](preparations/py02/REVIEW.md). E3/E4 nie zostały zaliczone; przyjęcie nowej podstawy nie fałszuje ich wyników. Nie ustalano nowej interpretacji konkretnych zapisów normy bez analizy odpowiednich źródeł.

## 10. Treść przyjętej decyzji

**D1. Przyjąć powyższy cel techniczny, zakres PY-P1 i CLI-D1–D8 jako nową podstawę dalszej pracy oraz zaktualizować wskazane dokumenty zamiaru; wycofać pełne E3/E4 z obowiązkowych bramek tego zakresu, zachowując ich wyniki i ograniczenia.** Zgoda obejmuje krok A i kierunek projektu; nie uruchamia kodowania B–D, kampanii E, wdrożenia ani nowych zależności.

Dlaczego: zachowuje cel użytkowy i kontrolę ryzyk, a odbiór narzędzia wiąże ze skończonym zakresem oraz dowodami na rzeczywistej implementacji. Co, jeśli nie: pozostaje dotychczasowy cel/DoD, E3/E4 nadal nieodebrane i bez automatycznego ponawiania kampanii. Potwierdzenie jest wymagane przez [WSPOLPRACA §2 pkt 1, 5 i 6](WSPOLPRACA.md): zmieniamy przyjęte zobowiązania i zakres gwarancji, a nie tylko sposób zapisu raportu.

Decyzja agenta do podważenia, **DIR-DA01, 2026-11-06:** przygotować jedną propozycję łączącą korektę celu, rozliczenie pełnego modelu, architekturę i nowe DoD, aby użytkownik zatwierdzał spójną podstawę zamiast serii oderwanych wyjątków. Status propozycji zachowany do rzeczywistej decyzji U.

Historyczna kontrola propozycji przed podpisem (e48ced0): 28/28 ID przejść obecnych w mapie; 11 lokalnych odnośników z istniejącymi celami; dwa bloki Mermaid (bez renderowania w tej turze); katalog 647/647 bez błędów, osiem autosprawdzeń, `git diff --check` poprawny. YAML, pełny dotychczasowy DoD, karta celu i runtime są bajtowo zgodne z tagiem `py-02-complete`. Nie uruchamiano nowych testów produktu ani kampanii formalnej.
