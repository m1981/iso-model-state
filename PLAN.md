# Plan: model stanów procesu (ISO/IEC 29110-5-1-2)

## Cel

Cel użytkowy przyjęty przez DEC-PRO-007 (2026-10-24, „d1 tak”): **opracować i sprawdzić na jednym rzeczywistym projekcie lekki sposób współpracy operatora z agentem, który zachowuje kontekst, pilnuje zatwierdzeń i pokazuje skutki zmian**. Zakres pierwszego zastosowania, rezultaty i kryteria korzyści określa [karta celu i zakresu](docs/KARTA-CELU-I-ZAKRESU.md). Przyjęcie karty zachowuje poniższy DoD oraz plan E2–E5.

Cel techniczny wspierający ten zamiar:

Jeden, sprawdzalny model stanów produktów pracy dla zespołu „użytkownik i agent LLM”. Model ma zapewniać istnienie legalnej drogi zakończenia i brak obejść bramek; postęp i brak zagłodzenia bada się przy jawnych przesłankach L/F (DEC-PRO-017), bez obietnicy pozytywnego odbioru każdego projektu. Jest jednym źródłem dla dowodów (TLA+), testów (pytest) i programu sprawdzającego repozytoria projektów.

Zgoda: DEC-PRO-001, 2026-10-23, użytkownik: „d1 tak” na DoD 1–10 i stos narzędzi.

## Bieżąca mapa prac i miejsca odbioru — 2026-10-29

Ta mapa porządkuje istniejące zobowiązania, nie dodaje etapu ani nie nadaje statusu odbioru. DEC-PRO-016 zamknęła izolowaną próbę praktyczną vcs_lite z wynikiem technicznym dodatnim w dopasowanym zakresie i procesowym częściowym. Aktualizacja 2026-10-30: kampania E3-LIMIT-01 zakończyła się wynikiem nierozstrzygniętym; E3 pozostaje nieodebrane, bez automatycznej kontynuacji. Zachowujemy pozostałe zobowiązania E3–E5 i otwarty odbiór N1–N3. Szczegółowy punkt wznowienia: [STAN](docs/STAN.md).

| Kolejność / etap | Wynik i stan | Warunek zakończenia / źródło kryteriów |
|---|---|---|
| E1–E2 — wykonane i odebrane | Model procesu i sprawdzenia w Pythonie, odebrana v0.7. | DEC-PRO-005 i DEC-PRO-012 w STAN; poniższy DoD techniczny. |
| N1–N3 — wykonane, odbiór otwarty | Katalog, propozycja modelu informacji i sprawdzony przykład; pełny profil nie został wdrożony. | [Raport N3](docs/preparations/n3/REPORT.md), przegląd R i odbiór U. |
| Próba P0 — wykonane | Izolowana gałąź vcs_lite, rozpoznany kontrakt, testy bazowe i rejestr; commit produktu b38ff93. | [Założenia próby, §12–13](docs/PROBA-ZMIANY-ARCHIWIZACJA.md#12-rejestr-rozpoczęcia-na-vcs_lite--2026-10-28). Nie jest to gotowa archiwizacja. |
| Próba P1 — wykonane technicznie | B1: format 2, CAS/flock, ochrona metadanych, błędy i callbacki. Specyfikacja 80bcd1e, dostawa 5dafd1e, lokalny tag trial-archive-b1. | 746 testów dokładnego indeksu passed, 4 mutanty wykryte, niezależny R bez blokerów; raport i manifest w rejestrze produktu. Historyczny wynik P1; zamknięcie całej próby: DEC-PRO-016. |
| Próba P2 — wykonane technicznie | Archiwizacja/przywracanie, pilot/control, wznawiana migracja i idempotentne polecenia; dostawa trial-archive-p2. | 783 testy dokładnego indeksu passed, zgodność magazynu B1 na danych P2, 2 mutanty wykryte, R bez blokerów. Odtworzenie kontekstu 5/5, lecz trzy niespójności dokumentów wymagały korekty; zamknięcie próby: DEC-PRO-016. |
| Próba P3 — wykonane technicznie | Wykonanie i rzeczywiste wznowienie przez dwóch agentów bez historii rozmowy; 807 testów, R bez blokerów po jednej rundzie korekt. Dostawa trial-archive-p3; źródła aplikacji bez zmiany. | [Wynik i ograniczenia przekazania](docs/PROBA-ZMIANY-ARCHIWIZACJA.md#16-przekazanie-wykonania-p3--2026-10-29). Sam wynik P3 nie był odbiorem ani pomiarem oszczędności; późniejsze zamknięcie: DEC-PRO-016. |
| **Próba P4 — wykonane; próba zamknięta DEC-PRO-016** | Dostawa `trial-archive-p4` / `9987fbf`, kod `7e2c1fd`: 800 testów dokładnego indeksu, 2 mutanty, R bez blokerów. Schemat 3, usunięte przejściowe sterowanie; po migracji naprawa naprzód. | [Wynik całej próby, §17](docs/PROBA-ZMIANY-ARCHIWIZACJA.md#17-wykonanie-p4--2026-10-29): częściowy wobec pełnego DoD (koszt U i ARC-11 niesprawdzone). U przyjął zamknięcie z tymi ograniczeniami; bez dalszego rozszerzania. |
| **E3.5 — dostawa techniczna** | Wspólna relacja 28 przejść, dynamiczny graf/zakres i wydania; 15 nowych testów, 72 TLC, 23 mutanty krokowe i pięć osobnych monitorów historii. | [Raport i granice](docs/E3-05-RAPORT.md); pełny graf i L/F nie są jeszcze dowiedzione. |
| **Pozostałe E3 — nierozstrzygnięte po kampanii** | Braki S/CTL/L/F i mutantów rozliczone w OBS E3-LIMIT-01; K2 pominięte po ocenie wykonalności. | Bramka całego E3 pozostaje otwarta; nowa kampania wymaga konkretnego zakresu, dodatkowego limitu i nowej zgody U. |
| E4 — kampania zakończona; E5 nie rozpoczęte | Kontrola źródeł nie potwierdziła gotowych kontrprzykładów C01/C02; adapter niewykonany, E4 nieodebrane. E5 nadal przewiduje minimalny program i instrukcję. | Bramki w tabeli etapów poniżej; końcowy odbiór U. CLI jest dopuszczonym kierunkiem, nie gotowym produktem. |

**Kryteria mają dwa poziomy:** techniczny DoD całego projektu poniżej pozostaje przyjęty. DoD praktycznej próby jest zapisany w jej dokumencie; wyrocznie P1/P2 dopasowano do wpisów obserwowania zamiast zadań; P3 skonkretyzowano i wykonano; P4 wykonano według kontraktu przed kodem, z TDD i niezależnym R. Progi kosztu procesu w §8 są propozycją do ustalenia z U przed pomiarem. Nie oznaczamy ich jako już zatwierdzonych ani spełnionych.

**Rejestr wykonania próby:** [PROBA-ARCHIWIZACJI.md w worktree produktu](artifacts/worktrees/vcs-lite-archive-trial/packages/vcs_lite/docs/PROBA-ARCHIWIZACJI.md), wpisy ARC-Z i punkt wznowienia. Dokument jest śledzony przez Git produktu, mimo że jego worktree leży w ignorowanym katalogu artifacts repo procesu. Rejestr rozpoczęcia i zmian niniejszej mapy: §12 dokumentu założeń. Nie kopiujemy tu szczegółowych wyników ani kolejnej listy testów.

**Dalszy krok przyjęty, 2026-11-01 — DEC-PRO-020:** [E4-PLAN-01](#propozycja-e4-po-nierozstrzygniętym-e3--e4-plan-01): sześć przypadków, do 4 h pracy A/R; lokalny odczyt wskazanych źródeł i jawny wyjątek wejścia do E4 bez odbioru E3. Kampania zakończona raportem ograniczeń po kontroli źródeł i niezależnej ocenie: brak wiarygodnego mapowania obowiązkowych C01/C02, stop przed adapterem. E3 i E4 pozostają nieodebrane; E5 nie rozpoczęte. [Wynik](docs/E4-RAPORT.md).

## Definition of Done (skrót; pełna treść w `docs/WLASCIWOSCI.md`)

1. Zamknięty słownik w `model/process.yaml`; każdy stan z Tabeli 12 normy albo z INT.
2. Struktura oraz raport G5 — według [pełnego DoD 2](docs/WLASCIWOSCI.md#definition-of-done-pełna-treść), doprecyzowanego przez DEC-PRO-018.
3. Bezpieczeństwo: S1–S15 (S7 zastąpione przez S7a i S7b), w tym brak obejść bramek użytkownika i niezmienność odebranych wydań (DEC-PRO-003), zgoda na konkretną zmianę (DEC-PRO-008) i kontrola powiązań/zakresu (DEC-PRO-009), brak blokad przy odbiorze i budżet odrzuceń wersji (DEC-PRO-010).
4. Żywotność: możliwość zakończenia L1 (CTL), budżet wersji L4 oraz warunkowe L2/L3/L5 przy jawnych przesłankach i F1–F3 (DEC-PRO-017). Osobno czułość i niepustość przesłanek; brak gwarancji pozytywnej decyzji U.
5. Dowód TLC w podanych granicach; wynik jako OBS.
6. Czułość sprawdzeń w zbiorze określonym przez [pełny DoD 6](docs/WLASCIWOSCI.md#definition-of-done-pełna-treść); G5 rozliczane osobno według DoD 2 (DEC-PRO-018).
7. Ścieżki świadkowie WIT1–WIT5 przejrzane przez użytkownika.
8. Powiązania: każdy stan i przejście → zadanie lub efekt ISO albo INT; każdy efekt PM.O1–O7, SI.O1–O7 pokryty.
9. Zgodność: sprawdzenia czytają ten sam plik modelu; odtworzenie historii vcs-lite wykrywa znane naruszenia.
10. Niezależny przegląd i podpis użytkownika.

## Etapy

| Etap | Wynik (artefakty) | Bramka | DoD |
|---|---|---|---|
| **E0** Plan | `PLAN.md`, `README.md`, `docs/STAN.md`, `docs/WSPOLPRACA.md` | — | — |
| **E1** Model jako dane | `model/process.yaml`, `docs/WLASCIWOSCI.md`, `docs/INTERPRETACJE.md` | **przegląd użytkownika**: stany, przejścia, aktorzy, właściwości | 1, 3, 4 (treść), 7 (opis), 8 |
| **E2** Sprawdzenia w Pythonie | `src/isomodel/` (wczytanie, graf), `tests/` (struktura, niezmienniki przez Hypothesis), `mutants/` | testy zielone, każdy mutant zabity | 2, 3, 6 |
| **E3** Dowody TLA+ | `tla/Process.tla`, `tla/MC.cfg`, generator z YAML, `docs/OBS.md` | TLC: brak naruszeń; mutanty czasowe zabite | 4, 5, 6, 7 |
| **E4** Odtworzenie historii | `replay/` z historią vcs-lite jako ciągiem zdarzeń | wykryte DEC-VCS-096 i Beyond Compare po DEC-VCS-102 | 9 |
| **E5** Włączenie do szablonu | `PROCES.md` i program sprawdzający w szablonie projektu, przegląd niezależny, `docs/ODBIOR.md` | podpis użytkownika | 10 |

Kolejność jest ścisła: bez zgody na E1 nie piszemy kodu, bo kod i dowody wywodzą się z modelu.

Stan etapów: E1 przyjęty jako podstawa E2 przez DEC-PRO-005 (2026-10-24); E2: dostawa v0.7 odebrana przez użytkownika — DEC-PRO-012 (2026-10-26, „d1 tak”), na podstawie docs/E2-RAPORT.md i docs/reviews/E2-V07-PRZEGLAD-2026-10-26.md. E3: wykonane E3.1–E3.4. Najnowsze E3.4 bada zgodę na zmianę, wpływ na zależne produkty i wydania: 514 testów passed, 413 kontroli spójności, 79 przebiegów TLC odtworzonych niezależnie, 34 mutanty z pełnymi świadkami. [Wynik i granice](docs/E3-04-RAPORT.md), [instrukcja](tla/README.md). Zgoda na narzędzie: DEC-PRO-013. Aktualizacja 2026-10-30: [E3.5](docs/E3-05-RAPORT.md) realizuje mapowanie i wspólną translację 28 przejść, zadane ślady i kontrole czułości. Po zakończeniu E3-LIMIT-01 E3 pozostaje nieodebrane: braki pełnego grafu, S/L przy F z DEC-PRO-017 i CTL L1 są rozliczone w OBS; bez automatycznego ponawiania badań. Odbiór całego E3 pozostaje przyszłą bramką; poprawny wycinek nie dowodzi wszystkich G/S/L.

## Dokończenie E3 po zamknięciu próby

2026-10-29, po DEC-PRO-016. Poniższe porządkuje wykonanie istniejącego E3, nie rozszerza DoD ani modelu. E3.1–E3.4 zachowujemy jako sprawdzone wycinki; nie powtarzamy ich projektowania. Korzyść dla klienta jest pośrednia: ograniczenie ryzyka błędnych decyzji i blokad w przyszłym narzędziu współpracy. Wynik formalny nie dowodzi wygody, satysfakcji ani oszczędności czasu U.

| Kolejność | Co wykonamy | Wynik dla operatora / sprawdzalny warunek |
|---|---|---|
| 1. Domknąć mapowanie | Pozostałe T06–T10/T14 oraz W/P: podważenie, zastąpienie, wycofanie, odłożenie/wznowienie, przepięcie zależności, pytania i pełny cykl wydań. Lista operacji, właściwości i oczekiwanych skutków przed kodem; niezależny R ocenia zgodność z YAML i granice. | Wiadomo, co wolno po zmianie, co wymaga ponownego sprawdzenia i czego nie wolno zaliczyć dawnym dowodem. Macierz ujawnia brak pokrycia. |
| 2. Uzupełnić wykonanie w TDD | Niezależne przykłady poprawne i odmowy → rzeczywiście czerwone testy → rozszerzenie istniejącego generatora → porównanie pełnych stanów z Pythonem i osobną wyrocznią. Zgoda dwóch implementacji nie zastępuje wyroczni. | Narzędzie nie pozwala obejść bramki ani odrzucać legalnej drogi tylko dlatego, że mapowanie jest niepełne. |
| 3. Sprawdzić cały przebieg | Złożyć przejścia od stanu początkowego; bezpieczeństwo S i postęp L przy jawnych F, w deklarowanych granicach danych. L1 sprawdzić osobno jako osiągalność zakończenia z każdego osiągalnego stanu; algorytm/metodę CTL ustalić przed wykonaniem. Celowe naruszenia muszą dać właściwe kontrprzykłady. | Po odmowie, odłożeniu lub zmianie po odbiorze istnieje legalna kontynuacja; pytania nie giną, wcześniejszy odbiór pozostaje niezmienny. Postęp zależy od F i przesłanek L2/L3/L5; prawo do odmowy pozostaje zachowane (DEC-PRO-017). |
| 4. Zamknąć E3 | Raport OBS: co sprawdzono, zakres, wyniki, kontrprzykłady/ograniczenia i identyfikacja materiału. Niezależne odtworzenie dobrane do ryzyka, potem jedna bramka odbioru U. | Czytelna podstawa decyzji, czy reguły nadają się do sprawdzenia na historii projektu w E4. |

**Wykonanie kroków 1–2 (2026-10-30):** E3.5 — mapowanie, niezależna wyrocznia, RED/GREEN, translacja i konkretne ślady w [raporcie](docs/E3-05-RAPORT.md). Kroki 3–4 pozostają do wykonania; E3.5 nie zastępuje pełnego grafu i gwarancji postępu.

**Operacyjne kryteria odbioru:** [E3-AC01–09](docs/E3-KRYTERIA-ODBIORU.md), zapisane przed kontynuacją na polecenie U. Realizacja rozpoczęta: mapowanie 28 przejść i odtwarzalne próby L/F. [Wynik kontroli wstępnej](docs/preparations/e3-05/README.md) ujawnił zbyt mocne obietnice postępu; [konkretna korekta L2/L3/L5](docs/preparations/e3-05/PROPOSAL.md) została przyjęta przez U 2026-10-30 jako DEC-PRO-017 i wdrożona w WLASCIWOSCI. Relacja krokowa v0.7 jest bez zmiany; korekta gwarancji nie jest odbiorem E3.

**Granica zakończenia:** pokryta przyjęta relacja przejść i właściwości należące do E3, zgodność implementacji z modelem, brak naruszeń w zadeklarowanej instancji, wykryte wymagane mutanty i odtworzone świadki, jawne F/bounds, brak otwartych blokerów R, raport i odbiór U. Odcięcie głębokości lub timeout nie jest dowodem braku zakleszczeń/postępu; jeśli ogranicza wniosek, raport ma to wskazać. Luka w zaakceptowanej regule wymaga konkretnego kontrprzykładu i decyzji U, bez samodzielnej zmiany zamiaru.

**Granica prac przyjęta — DEC-PRO-019:** U „D1 tak wykonaj”, 2026-10-30. [E3-LIMIT-01](docs/E3-KRYTERIA-ODBIORU.md#propozycja-granicy-prac-e3--e3-limit-01): K1–K3, łącznie do 6 h aktywnej pracy A/R, obowiązkowy raport także bez rozstrzygnięcia. K1 zakończone; kandydat pełnego grafu nie mieści się w limicie, K2 pominięte, K3 dostarcza raport nierozstrzygnięcia. Brak automatycznego przedłużenia ani przejścia do E4 bez odbioru/odrębnej decyzji; DoD pozostaje. Rejestr nakładu w E3-05-RAPORT.

**Wynik kampanii / dalszy plan:** [OBS E3-LIMIT-01](docs/E3-05-RAPORT.md#kampania-e3-limit-01) rozlicza AC01–09. Powstał ręczny argument L1 (do 17 kroków, obejmuje wycofanie produktów), ale nie wymagany wynik CTL. Dolna granica 1 769 472 osiągalnych światów oznacza co najmniej 607,5 MiB samych nazw wybranych pól w pełnym tekstowym dumpie; usunięcie technicznych wierzchołków nie wystarcza przy limicie 100 MiB. Brakuje też metody niepustego L/F i obserwacji tests_ok. K2 nie uruchomiono; E3 pozostaje nieodebrane, kampania kończy się raportem bez automatycznego przedłużenia. **Następny krok U:** rozstrzygnąć dalszy los projektu na podstawie OBS; nowa kampania wymaga zakresu, dodatkowego limitu i nowej zgody. Późniejsza DEC-PRO-020 dopuszcza ograniczone E4 bez odbioru E3; nie otwiera E5 ani kolejnej kampanii E3.

## Ograniczony pakiet N1–N3 przed kontynuacją E3

DEC-PRO-014 (2026-10-28): użytkownik przyjął N1 — orientacja w dokumentach, N2 — minimalny model informacji z diagramem logicznym, N3 — przykład, sprawdzenia i niezależny przegląd. [Plan i kryteria zakończenia](docs/PRZYROST-MODEL-INFORMACJI.md#11-plan-wykonania-i-wpływ-na-roadmapę), [rejestr zmian i postępu](docs/registers/n1-n3-changes.yaml).

**Wykonanie pakietu (2026-10-28):** N1/N2 przygotowane, N3 przeprowadzone na syntetycznych zapisach; [raport i ograniczenia](docs/preparations/n3/REPORT.md), [niezależny przegląd](docs/reviews/N3-PRZEGLAD-2026-10-28.md). Pakiet oczekuje odbioru U. Wynik nie wdraża całego profilu N2-P1 ani nie zmienia DoD.

**Pierwotna kolejność DEC-PRO-014:** bezpośrednio po zamknięciu N3 wracamy do E3: mapowanie T06–T10/T14 i W/P, pełna relacja, S/L/F, metoda CTL L1 i OBS. Późniejsze polecenie U uruchomiło próbę vcs_lite opisaną w bieżącej mapie powyżej; nie jest ona N4 ani odbiorem N3. Pakiet N1–N3 nie zmienia modelu v0.7, DoD ani odbioru E2, nie obejmuje implementacji CLI/API. Odbiór pakietu należy do U; nowe ustalenie blokujące przyjętą regułę wymaga osobnej decyzji, a nie milczącej zmiany planu.

## Kierunek narzędzia i sposób kolejnych przyrostów

DEC-PRO-011 (2026-10-26): dalszy rozwój API jest odłożony do wniosków z E4. Powrót do bramki E2 wykonano; odbiór zapisała DEC-PRO-012. Dalej E3–E5 w dotychczasowej kolejności. Kontrakt API i recenzje zachowujemy jako materiał do późniejszego wykorzystania; nie są przyjętym zakresem wdrożenia.

Użytkownik akceptuje przyszłe narzędzie **CLI z jawnym kontraktem i pomocnymi dla agenta komunikatami pomocy i błędów**. Nie jest to jeszcze wybór komend ani zgoda na rozpoczęcie implementacji CLI. Kontrakt przed implementacją określi wejścia, wyniki, kody zakończenia i skutki poleceń; pomoc poda przykłady, a błąd wskaże przyczynę, przedmiot i dozwolony następny krok. CLI samo nie zapewnia izolacji uprawnień ani ochrony przed obejściem procesu.

Sposób wykonania dobrany przez agenta na prośbę użytkownika: dla każdego przyrostu najpierw wskazujemy korzyść dla operatora, obowiązującą regułę i obserwowalny wynik. Potem **RED → GREEN → REFACTOR**: test zachowania nie przechodzi z oczekiwanego powodu, minimalna implementacja go spełnia, a porządkowanie zachowuje wynik i właściwą regresję. Zapisujemy faktycznie wykonane sprawdzenia. Dla samego zapisu decyzji nie tworzymy sztucznych czerwonych testów.

| Krok | Wykonanie i dowód | Udział recenzenta |
|---|---|---|
| Bramka E2 | Przedstawić istniejący raport i ograniczenia, sprawdzić aktualność dowodów; odbiór należy do U. Nie dopisywać kodu tylko po to, by ponownie zamknąć gotowy etap. | Wykorzystać zakończony niezależny przegląd v0.7; ponowić go dopiero przy zmianie przedmiotu lub nowym istotnym ustaleniu. |
| E3 po odbiorze E2 | Najpierw mały test zgodności generowanego przejścia z YAML i oczekiwanym skutkiem, potem generator i kolejne przejścia. Niezależne oczekiwania oraz porównanie z Pythonem; zgodność dwóch implementacji sama nie dowodzi poprawności. Następnie sprawdzenia TLC w jawnych granicach, S i L przy F oraz wykonane mutanty czasowe. Brak naruszeń w modelu bazowym i rzeczywisty kontrprzykład mutanta to odrębne dowody; błąd składni, brak narzędzia lub timeout nie są takim kontrprzykładem. | Przed rozszerzeniem generatora osobny R ocenia mapowanie, granice i założenia, a przed bramką E3 niezależnie odtwarza wyniki i sprawdza, czy właściwości nie zachodzą w pusty sposób. |
| E4 | Najpierw zweryfikowane epizody rzeczywistej historii i niezależnie określone oczekiwane oceny; następnie czerwone testy adaptera, implementacja i porównanie wyników. Osobno przypadki poprawne, naruszenia i brak wystarczających danych. | R sprawdza źródła i etykiety przypadków, żeby wyrocznia nie wynikała z kodu ani niepotwierdzonego zarzutu. |
| E5 / przyszłe CLI | Najpierw kontrakt wybranych poleceń i testy wywołania procesu: poprawny przypadek, odmowa, błędne wejście, pomoc, kod zakończenia i skutki. Potem minimalny CLI na sprawdzonym rdzeniu. Osobny agent próbuje wykonać zadanie, dysponując wyłącznie kontraktem i pomocą; poprawiamy komunikaty na podstawie obserwowanych pomyłek. | R sprawdza zgodność zachowania z kontraktem, czytelność następnego kroku i granice uprawnień; wyniku próby użycia nie utożsamiamy z pełnym dowodem bezpieczeństwa. |

Przyrost jest gotowy do przedstawienia, gdy ma wynik użytkowy, sprawdzony przypadek poprawny i istotne odmowy, właściwą regresję, jawne ograniczenia i zamknięte ustalenia wymaganej recenzji. Nowa luka w zaakceptowanej regule wraca do U przed jej zmianą; recenzent nie akceptuje etapu za operatora. Dla E3 pierwszym działaniem po odbiorze E2 jest odczyt dostępności narzędzi i przygotowanie zakresu pierwszego przyrostu; instalacja pozostaje osobną sprawą zgodnie z poniższą tabelą.

## Narzędzia

| Narzędzie | Etap | Uwagi |
|---|---|---|
| Python 3.12+, PyYAML, networkx, pytest, Hypothesis | E2, E4 | zależności deweloperskie |
| Java 17+, TLA+ tools (TLC) | E3 | instalacja środowiska wymaga zgody (lista eskalacji) |

## Ryzyka

| ID | Ryzyko | Środek zaradczy |
|---|---|---|
| RSK-PRO-001 | Model poprawny, ale nie wyraża zamiaru użytkownika | ścieżki świadkowie (DoD 7) przed dowodami |
| RSK-PRO-002 | Właściwość spełniona w pusty sposób | test mutacyjny (DoD 6) |
| RSK-PRO-003 | Model i program sprawdzający się rozjadą | oba czytają `model/process.yaml` (DoD 9) |
| RSK-PRO-004 | Działania poza modelem (ręczna edycja plików) | odtwarzanie historii w E4, kontrola repozytorium w E5 |
| RSK-PRO-005 | Wybuch przestrzeni stanów w TLC | mała instancja (`test_instance`), hipoteza małego zakresu |

## Propozycja E4 po nierozstrzygniętym E3 — E4-PLAN-01

2026-10-31. **Status: przyjęta — DEC-PRO-020, 2026-11-01; U: „da tak wykonaj” (zgoda na D1).** Polecenie: „Ok wykonaj Dalej” po zapowiedzi przygotowania zakresu, kryteriów i limitu przed odtwarzaniem historii. Baza: odebrane E2 v0.7 (DEC-PRO-012), częściowe dowody E3 i zakończenie kampanii DEC-PRO-019 (`a609d5f`). To propozycja zmiany warunku wejścia do E4, nie odbiór E3 z ograniczeniami ani ponowienie kampanii E3.

### Wynik dla operatora

Raport na konkretnych zdarzeniach vcs-lite: co rzeczywiście się wydarzyło, jaką regułę można zastosować, co wykrył istniejący mechanizm, gdzie brakuje danych oraz jakie działanie wynika z wyniku. Sprawdzamy praktyczną trafność reguł na małym korpusie historycznym. Nie mierzymy jeszcze oszczędności czasu użytkownika, nie obiecujemy pełnej poprawności modelu i nie budujemy narzędzia produkcyjnego E5.

### Korpus: najwyżej sześć przypadków

| ID | Przypadek i źródło wskazujące | Co ustalimy przed implementacją |
|---|---|---|
| E4-C01 | DEC-VCS-096, odbiór i potwierdzenia ręczne; wskazanie B3 w informative/PRZEGLAD-VCS-LITE.md | Oryginalna propozycja, odpowiedź U, zakres odbioru i stan dokumentów z właściwej chwili. Hipoteza naruszenia wymaga potwierdzenia; streszczenie agenta lub sam brak osobnego podpisu nie wystarczy. |
| E4-C02 | Usunięcie Beyond Compare, DEC-VCS-102; wskazanie A2 w tym samym przeglądzie | Decyzja o zmianie i migawki przed/po; rzeczywiste zależne REQ/DES/AT oraz informacja o ich przeglądzie. Odróżnić aktywną treść od cytatu historycznego. Nie oznaczać każdej wzmianki o BC jako błędu. |
| E4-C03 | Poprawna zgoda na zmianę REQ-VCS-017; S04–S06 w wywiad-e5a1/DOWODY.json | Zgoda razem z propozycją i jej zakresem. WNIOSKI.md dokumentuje obalenie wcześniejszego zarzutu; sprawdzian ma chronić przed ponownym fałszywym alarmem i żądaniem tej samej zgody. |
| E4-C04 | Odmowa DEC-VCS-070; S03 w tym samym zbiorze | Co odrzucono i której propozycji dotyczy odpowiedź. Odmowa nie może stać się zgodą ani zgodą na inny przedmiot. |
| E4-C05 | Syntetyczna kontrola braku danych wyprowadzona z C03 | Celowo usunięty kontekst propozycji albo powiązanie odpowiedzi: oczekiwany brak danych, nigdy pozytywna zgoda. Jawna etykieta „syntetyczne”, bez przypisywania zmienionego przebiegu historii. |
| E4-C06 | Syntetyczna kontrola nieaktualnej zgody wyprowadzona z C03 | Jawnie zmieniona wersja/przedmiot po zgodzie; nie wolno użyć starej zgody do nowej operacji. Brak wersji w źródle nie jest uzupełniany domysłem: wariant zawiera własne jawne dane testowe. |

To zestaw celowy, nie reprezentatywna próba statystyczna. C01/C02 pozostają obowiązkowymi przypadkami pierwotnego E4/DoD 9; C03–06 są kontrolami trafności. Nie zastępujemy brakującego przypadku historycznego syntetycznym. Przed badaniem nie przesądzamy wyniku C01/C02: wcześniejsze materiały są tropem, nie niezależną wyrocznią.

### Dostęp i pochodzenie danych

Przygotowanie planu korzystało z istniejących przeglądów/wywiadów w iso-model-state oraz inwentarza nazw plików vcs_lite. Nie odtwarzano historii, nie oceniano ponownie oryginalnych zdarzeń C01/C02 i nie uruchamiano programu produktu.

Zgoda na E4-PLAN-01 obejmie lokalny odczyt repozytorium `/Users/michal/PycharmProjects/byte-brewery/packages/vcs_lite` wraz z jego lokalną historią Git i związanymi dokumentami. Odczyt archiwów rozmów ograniczamy do dwóch wcześniej wskazanych sesji `e5a1e620-442a-4613-9606-6bffe6dfbe04`, `8f641aae-350b-4ad2-9431-6665906acd89` oraz powiązanych oryginałów/gałęzi zarejestrowanych w ich PROWENIENCJA/DOWODY. Jeżeli potrzebny epizod nie znajduje się w tych materiałach, zapisujemy brak; bez przeszukiwania innych rozmów na domysł, nowych wywiadów, wznowienia Claude, pobierania z sieci lub zmiany repozytorium produktu.

Każdy fakt ma identyfikator źródła: repozytorium + commit/ścieżka/fragment albo sesja + UUID wiadomości/gałąź + hash. Zachowujemy kontekst propozycja–odpowiedź, kolejność i dowody faktycznie dostępne w danej chwili. Późniejsza decyzja nie jest wcześniejszą zgodą. Nie kopiujemy całych sesji, ukrytego rozumowania ani wielkich logów; tylko niezbędne fragmenty, identyfikatory i hashe. Nie dopisujemy brakujących zatwierdzeń, wersji, testów lub przeglądów.

### Metoda i granica automatyzacji

1. **Źródła i niezależne oczekiwania:** A przygotowuje chronologię, źródła i ocenę każdego przypadku; R sprawdza źródła oraz oczekiwania przed kodem. Oddzielamy ustalenie historyczne (potwierdzone/obalone/nieustalone) od oceny przez model. Dla C01/C02 potrzebny jest kontekst wystarczający do oceny, nie sam dzisiejszy stan pliku. Brak materiału dla obowiązkowego przypadku kończy część wykonawczą raportem ograniczenia zamiast poszukiwań bez limitu.
2. **Jawne mapowanie:** fakt → produkt/stan/wersja/operacja/aktor/dowód; powiązania dokumentów → zależności produktów. Odczyt znaczenia treści i decyzji wykonują A/R; adapter nie ma udawać automatycznego rozumienia dowolnej rozmowy. Częściowy przegląd dokumentacji i wynik wykonawcy są osobnymi pozycjami raportu. Raport pokaże, które potrzebne dane przygotowano ręcznie i ile to kosztowało.
3. **Minimalne odtworzenie w TDD:** niezależne oczekiwania → rzeczywisty RED nowego zachowania adaptera → minimalny adapter do istniejącego wykonawcy Pythona → GREEN i właściwa regresja. Model procesu v0.7 i jego reguły pozostają bez zmiany. Nie budujemy nowego parsera całych Markdown/rozmów, pełnego silnika traceability ani kolejnego model checkera.
4. **Porównanie i raport:** dla wszystkich sześciu przypadków porównać oczekiwanie z wynikiem, wskazać trafienia, fałszywe alarmy, pominięcia i nierozstrzygnięcia oraz ich przyczynę. R odtwarza wybrane przypadki i ocenia wszystkie rozbieżności; jedna runda poprawek w tym samym budżecie.

Odtworzenie historyczne nie oznacza mechanicznego puszczenia fikcyjnych komend od Init. Jeżeli początkowy stan, wersja lub wymagany dowód nie mają oparcia w źródłach, wynik jest „brak danych”. Jawne założenie może posłużyć osobnemu wariantowi syntetycznemu, ale nie zaliczy historii. Niedozwolone zdarzenie pozostaje w dzienniku jako fakt/odrzucona próba; adapter nie zmienia modelowego stanu tak, jakby przeszło legalnie. Dalsze zdarzenia zależne od takiej zmiany wymagają udokumentowanej rekoncyliacji albo pozostają nierozstrzygnięte.

Krótkie „D1 tak” należy czytać z właściwą propozycją. Jednoczesnych pytań D1/D2 nie wolno rozdzielić w zmyśloną chronologię dla obejścia S9. Nie wolno utożsamiać odhaczenia testu ręcznego z W04, commita z odbiorem ani nieznanej jakości testu z tests_ok=true. Jeżeli rozmiar/typy/konwencja rzeczywistego projektu nie mieszczą się w obecnej instancji, wskazujemy ograniczenie odwzorowania. Dopuszczalny jawny wycinek obejmuje do ośmiu produktów bez scalenia różnych wersji/tożsamości; wynik dotyczy tylko wycinka. Pełną listę wskazanych dokumentów zależnych raportujemy osobno, bez deklarowania automatycznego pokrycia całej listy. Nie zmieniamy przyjętego YAML/bounds ani nie dopisujemy nowych typów w ramach tej zgody.

Wynik pojedynczego przypadku: **dopuszczalny w odwzorowanym zakresie / naruszenie wskazanej reguły / brak danych lub odwzorowania**. Ostatnia kategoria ma konkretny powód i potrzebne źródło; nie jest zielonym wynikiem. Samo nadanie etykiety przez człowieka nie zalicza wykrycia przez wykonawcę. Jeśli aktualny model nie potrafi wyrazić potwierdzonego problemu, E4 ujawnia lukę zastosowania — nie zmieniamy go bez osobnej decyzji.

### Kryteria odbioru E4

| ID | Warunek gotowości do pozytywnego odbioru |
|---|---|
| E4-AC01 | Zamrożony korpus sześciu przypadków z pochodzeniem, zakresem chronologii i jawnym rozdzieleniem historii/syntetyki; C01/C02 mają wystarczające źródła. R potwierdził oczekiwania przed implementacją. |
| E4-AC02 | Jawne, przejrzane mapowanie i jego braki; żadnych domyślnych zgód, wersji, zielonych testów lub fikcyjnej kolejności. Źródła produktu pozostają niezmienione. |
| E4-AC03 | Obowiązkowe C01/C02 rozliczone względem pierwotnego DoD 9: potwierdzone naruszenia są wykrywane ze wskazaniem właściwej reguły, elementu i źródła. Jeśli wcześniejszy zarzut zostanie obalony albo brak danych/odwzorowania, nie oznaczamy DoD 9 jako spełnionego i przedstawiamy tę rozbieżność U; nie wymuszamy oczekiwanego alarmu. |
| E4-AC04 | Wszystkie wyniki zgodne z niezależnymi oczekiwaniami w przyjętym zakresie: zero fałszywych zgód, zero przeoczonych odmów, zero fałszywych zarzutów braku zgody w C03 i zero ponownych żądań tej samej zgody. C05 prawidłowo nierozstrzygnięte, C06 nie uznaje starej zgody za aktualną. Brak odwzorowania nie zastępuje wymaganego pozytywnego sprawdzianu C03. |
| E4-AC05 | Odtwarzalna lokalna komenda, rzeczywisty RED/GREEN adaptera, adekwatna regresja i niezależne odtworzenie. Raport odróżnia ustalenie człowieka od wyniku automatu, podaje źródła/model/kod i ograniczenia. |
| E4-AC06 | Raport dla operatora wskazuje problem lub brak danych i konkretny następny krok; zawiera koszt ręcznego przygotowania danych, wykonania oraz R i wynik każdego AC. Brak otwartych blokerów R; jeden określony przedmiot do odbioru przez U. |

Te kryteria konkretyzują E4, nie zastępują nieukończonego DoD E3. Poprawny wynik E4 nie jest dowodem bezpieczeństwa wszystkich przebiegów ani odbiorem całego projektu. Odbiór E4 i decyzja o zakresie E5 są późniejszą bramką.

### Limit i zakończenie

Jedna kampania do **4 godzin aktywnej pracy A+R**: źródła/mapowanie/oczekiwania 60 min (A 40/R 20), adapter i testy 120 min (A 90/R 30), raport i przegląd 60 min (A 40/R 20). Nakład równoległych agentów sumuje się; oczekiwanie na U i przerwa między sesjami nie liczą się. Podlimity nie przenoszą się i nie odnawiają. Pomiary czasu i wyników zapisujemy w raporcie przy granicach pakietów oraz co najwyżej co 15 min pracy, z zachowaniem punktu wznowienia. Nieznany nakład rozliczamy konserwatywnie.

Maksymalnie sześć przypadków, jedna runda napraw; do 100 MiB nowych danych roboczych w izolowanym artifacts/e4, do 2 MiB zachowanych wyciągów dowodowych w repo. Budżet czasu obejmuje testy. Bez TLC, pełnego uruchomienia aplikacji/jej historycznych testów, nowych zależności i nowego produktu CLI/API. Krótkie lokalne uruchomienia istniejącego Pythona ograniczać pozostałym czasem pakietu; nie rozpoczynać operacji bez rezerwy na jej zakończenie. Źródła odczytywać fragmentami zamiast kopiować pełną historię.

Pierwszy osiągnięty limit kończy badania, pozostawiając rezerwę raportu. Brak źródeł obowiązkowego przypadku, niemożliwe wierne mapowanie lub luka w regule kończą zależną część prac; przy braku gotowego zakresu wykonawczego przechodzimy bezpośrednio do raportu. Wynik może być pozytywny, negatywny lub nierozstrzygnięty; tylko spełnione wszystkie E4-AC pozwalają zaproponować pozytywny odbiór. Raport powstaje również przy niepowodzeniu, bez automatycznego zwiększenia zakresu/budżetu albo zastępowania źródeł przykładami. Nie obiecujemy terminu kalendarzowego ani sukcesu w cztery godziny.

Dostawa po wykonaniu: niewielki korpus i manifest źródeł w replay/, minimalny kod adaptera/testy przy istniejącym wykonawcy oraz jeden raport E4 z wynikami, kosztami i oceną R. Bez pełnych kopii rozmów i osobnego systemu rejestrów; STAN wskazuje raport. Do tego czasu niniejsza propozycja pozostaje w PLAN, bez pustych katalogów lub szkieletu kodu.

### Decyzja do podpisu

**D1. Dopuścić i wykonać E4-PLAN-01 na podstawie odebranego E2 i częściowych wyników E3, z lokalnym odczytem wskazanych źródeł, niezależnym R i limitem 4 h, zachowując E3 jako nieodebrane.** Dlaczego: sprawdzi praktyczną trafność mechanizmu przed dalszą inwestycją, bez udawania ukończenia dowodów. Przy odmowie E4 nie rozpoczynamy; zachowujemy wyniki i dotychczasową zależność etapów.

**Zmienia po zgodzie:** warunek wejścia do E4 w PLAN (wyjątek od E3→E4), punkt wznowienia i pozycję dostępu do historii w STAN; ustanawia powyższy zakres, E4-AC01–06 i limit kampanii. **Nie zmienia:** DoD 1–10, statusu E3/DEC-PRO-019, modelu v0.7, gwarancji G/S/L/F ani zakresu E5. Akceptowane ryzyko: E4 korzysta z mechanizmu bez pełnego dowodu E3; wyniki mają charakter empiryczny i zakresowy. Nie ma zgody na wdrożenie produktu lub publikację.

**Przejrzane:** PLAN (DoD/etapy/TDD), KARTA-CELU-I-ZAKRESU, WSPOLPRACA, STAN/DEC-PRO-011/012/019, WLASCIWOSCI (DoD 9), raport E3-LIMIT-01, informative/PRZEGLAD-VCS-LITE, wywiad-e5a1/WNIOSKI oraz wywiad-8f641/WNIOSKI-WSTEPNE. Przygotowanie nie jest odtworzeniem źródeł ani niezależną recenzją propozycji. R ma zweryfikować korpus i oczekiwania przed kodem w pierwszym pakiecie.

**Rejestr:** 2026-10-31, E4-DA01 — A zapisał propozycję w istniejącym PLAN, aby zachować jeden punkt zakresu i nie mnożyć plików. Oczekuje decyzji U; liczniki nieuruchomione. A po zgodzie zapisuje DEC z cytatem i rozpoczyna źródła/mapowanie. Zgoda „Ok wykonaj Dalej” dotyczyła przygotowania tej propozycji, nie została wpisana jako odbiór E3 lub zgoda na samo E4.

**Przyjęcie E4-PLAN-01:** 2026-11-01 U „da tak wykonaj” — DEC-PRO-020. Powyższy tekst propozycji zachowuje zatwierdzony zakres; nie wymaga ponownej zgody. Start pakietu źródeł 15:54:12 UTC, podlimity A40/R20 min. Rejestr i wynik w docs/E4-RAPORT.md.

**Wynik wykonania E4-PLAN-01, 2026-11-01:** [raport E4](docs/E4-RAPORT.md), sześć opisanych przypadków z pochodzeniem. Źródła i niezależny R nie potwierdziły gotowych kontrprzykładów modelowych C01/C02; uruchomiono regułę stop przed adapterem, bez testów wykonawcy. E4-AC01 częściowo, AC02 nieukończone, AC03 niespełnione, AC04/05 niewykonane; raport ograniczeń dostarczony. E4 i E3 nieodebrane, DoD 9 bez zmiany. Kolejna implementacja wymaga najpierw uzgodnienia wiarygodnej podstawy przypadków i zakresu; bez automatycznego E5.

## Propozycja sprawdzenia Flowable — FLOW-FIT-01

2026-11-01. **Status: F0 przyjęte przez DEC-PRO-021, 2026-11-01; wykonanie po commicie i tagu startowym. F1 nie rozpoczęte i wymaga osobnej zgody.** Cel: ustalić, czy osadzony silnik CMMN upraszcza lekki proces operator–agent względem obecnego wykonawcy, na jednym scenariuszu zmiany wymagania i przeglądu wpływu. Flowable jest kandydatem, nie wybraną architekturą produktu. To nie kontynuacja zamkniętej kampanii E4-PLAN-01 ani odbiór E3/E4/E5. Nie zmieniamy teraz DoD 9 ani process.yaml.

### Co sprawdzamy

Jeden syntetyczny przypadek: wymaganie R ma dwa powiązane testy TA/TB. Po zatwierdzonej zmianie R trzeba ocenić oba powiązania. TA nadal pasuje bez zmiany treści; TB nie pasuje i wymaga naprawy. Kolejna zmiana R podczas przeglądu uniemożliwia wykorzystanie oceny odnoszącej się do wcześniejszej treści. Wynik dla operatora: wiadomo co wymaga oceny, dlaczego, kto jest właścicielem i jaki jest następny krok. Ocena powiązania, wykonanie testu i odbiór wydania pozostają odrębne.

Przypadek bada propozycję danych relacji, nie udaje odtworzenia vcs_lite ani zgodności z niezmienionym modelem. Obecne T05/T11/T12 i testy zgód są bazą porównania. Nie będziemy portować całego YAML do CMMN ani budować drugiego pełnego silnika Python na potrzeby porównania.

### Kolejność i dostawy

| Krok | Praca | Dostawa / warunek przejścia |
|---|---|---|
| F0 — kontrakt i dopasowanie, do 60 min A+R (A45/R15) | Odczyt odpowiednich API, historii, konfiguracji i testowania CMMN oraz lokalnego kodu. Ustalenie encji, operacji, właścicieli danych i oczekiwanych wyników przed kodem. Porównanie BPMN/CMMN tylko dla tego scenariusza; kandydat CMMN. | W tej sekcji: tabela „mamy / daje Flowable / trzeba napisać”, logiczny diagram danych, macierz testów, dokładny plan zależności i poleceń. R sprawdza granice i brak dublowania modeli. |
| Bramka po F0 | Ocena, czy kandydat daje konkretną korzyść i czy przygotowano wykonalny zakres. | Jedna rekomendacja: uruchomić F1 albo zakończyć ocenę. U akceptuje konkretny zakres F1, pobrania zależności i ewentualną zmianę kolejności prac; żadna instalacja systemowa domyślnie. |
| F1 — izolowany prototyp, do 180 min A+R (A140/R40) | Jeden model CMMN, niezbędne operacje domenowe i testy JUnit. TDD: właściwy RED reguły, minimalne wykonanie, GREEN. Istniejący Python porównujemy tylko w zgodnej części kontraktu. | Odtwarzalna komenda, testy i demonstracja jednego scenariusza, niezależne odtworzenie R; wynik także przy niepowodzeniu. |
| Zakończenie w ramach F1 | Raport: natywne możliwości / nasz kod / ograniczenia / nakład / decyzja architektoniczna do zaproponowania. | Rekomendacja „użyć Flowable”, „zostać przy Pythonie” albo „nierozstrzygnięte”. Bez automatycznego wdrożenia, migracji ani dalszego eksperymentu. |

Limity są limitami nakładu, nie obietnicą sukcesu. W F1 rezerwujemy ostatnie 30 min A i 15 min R na raport; setup najwyżej 30 min A. Jeden przebieg i jedna runda korekt. Zależność wymagająca niezatwierdzonej instalacji, brak konkretnej korzyści albo wyczerpanie limitu kończy zależną pracę raportem. Limity nie odnawiają się po wznowieniu sesji. F0 i F1 wymagają oddzielnego uruchomienia; zgoda na F0 nie upoważnia do F1.

### Granice architektury prototypu

- Silnik osadzony w małym programie/testach Java, bez serwera REST i GUI. CMMN zarządza zadaniami/przeglądem; produkt pracy nie jest zadaniem CMMN. BPMN służy do krótkiego porównania podejścia, nie do równoległej implementacji. DMN/OPA tylko wtedy rozważane w raporcie, gdy pojawi się konkretna potrzeba; nie dodajemy ich w F1.
- Dane domenowe: ArtifactRevision, ChangeProposal, Decision, TraceLink, LinkAssessment, CheckRun. F0 określi minimalne pola, identyfikację treści, powiązanie zgody z propozycją i wersją, statusy oraz pojedyncze źródło prawdy. Są to nazwy propozycji, nie nowe encje zaakceptowanego YAML.
- F0 ustali, czy dane domenowe i zadania są zapisywane w jednej transakcji, oraz jak wykryć nieaktualną wersję. Nie obiecujemy atomowości Python–Java lub dwóch baz. Dla prototypu preferujemy jedną bazę i jeden proces.
- Osąd o dopasowaniu testu jest wejściem ocenianej roli; system sprawdza zakres i aktualność tego zapisu. Agent nie otrzymuje uprawnienia do odbioru. Testowe tożsamości sprawdzają reguły warstwy aplikacji; nie dowodzą bezpieczeństwa produkcyjnego uwierzytelniania. Dostępu do surowego API/bazy silnika nie traktujemy jako bezpiecznego interfejsu dla niezaufanego agenta.
- Baza H2 w pamięci do testów izolowanych; osobny wariant plikowy do sprawdzenia wznowienia po ponownym uruchomieniu procesu. Nie utożsamiamy restartu z gwarancją trwałości przy awarii sprzętowej. Historyczne API silnika nie zastępuje automatycznie niezmiennego protokołu odbioru.
- F0 dobierze i przypnie wydanie, zgodny JDK oraz narzędzie budowania. Obecne `mvn` nie jest dostępne w PATH; znalezienie `/usr/bin/java` nie potwierdza zgodnego JDK. Nie kopiować wersji z tutoriala bez sprawdzenia wydania. Bez Homebrew/globalnych zmian; przyszłe pobrania, izolowany cache i ich limit wymagają konkretnego planu F1. Gałąź i katalog prototypu odseparują go od src/isomodel; nie dotykamy produktu vcs_lite.

### Oczekiwane sprawdziany F1

1. Poprawna zgoda na dokładną propozycję i wersję pozwala wykonać zmianę, a odmowa/brak zgody ją blokuje.
2. Zmiana R tworzy dokładnie potrzebne przeglądy TA/TB; ponowienie tego samego polecenia nie tworzy duplikatów.
3. Ocena TA jako valid nie zmienia treści/wersji TA ani nie oznacza zaliczenia wykonania testu.
4. Ocena TB jako invalid pozostawia widoczny problem; naprawa zmieniająca treść wymaga aktualnej oceny relacji. Samo zamknięcie zadania nie usuwa problemu.
5. Ocena przygotowana dla starej wersji nie zatwierdza nowej relacji; test kontrolowanego przeplotu dwóch operacji sprawdza odmowę bez częściowego zapisu.
6. Błąd pomiędzy zmianą danych i tworzeniem zadań wycofuje całą operację; żadnego częściowego sukcesu.
7. Ponowne uruchomienie na bazie plikowej zachowuje wersje, decyzje i otwarte zadania bez powielenia; wyniki odróżniamy od bazy in-memory.
8. Widok tekstowy podaje przedmiot/wersję, przyczynę, właściciela i następne działanie. Nie wymaga czytania logów silnika.

F0 przypisze każdy sprawdzian do kontraktu, właściciela reguły i danych wejściowych. Warunkiem technicznie dodatniego F1 są wszystkie powyższe wyniki, właściwe RED/GREEN dla naszego nowego kodu, niezależne odtworzenie oraz brak otwartych blokerów. Wykrycie sztucznie zmienionej reguły służy kontroli czułości; nie mutujemy biblioteki producenta. Sam zielony prototyp nie dowodzi przewagi: raport musi wskazać co konkretnie zapewnił silnik i ile kodu/integracji nadal było potrzebne. Nie mierzymy tu satysfakcji ani oszczędności czasu U.

### Źródła i pułapki wersji

Dokumentację odczytano 2026-11-01. [Getting Started](https://www.flowable.com/open-source/docs/bpmn/ch02-GettingStarted) pokazuje osadzenie silnika Java i H2 w pamięci; taka baza nie przeżywa restartu. To tutorial BPMN, nie specyfikacja naszego procesu. [CMMN API / Unit testing](https://www.flowable.com/open-source/docs/cmmn/ch03-API#unit-testing) opisuje testy z JUnit Jupiter. [Architektura](https://www.flowable.com/open-source/docs/cmmn/ch07-architecture) rozdziela polecenia, transakcje, operacje i trwały zapis. [Wydania producenta](https://github.com/flowable/flowable-engine/releases) dokumentują usunięcie aplikacji UI oraz silników Form/Content w 7.0; diagram przekazany przez U nie jest gwarancją dostępności wszystkich pokazanych bloków w wybranej wersji. Tutorial podaje 7.0.0, lista wydań zawiera także 8.0.0 z istotnymi zmianami zależności; zgodność należy sprawdzić dla przypiętego wydania.

### Rejestr i dalsza decyzja

FLOW-DA01, 2026-11-01 — decyzja agenta: plan w istniejącym PLAN i punkt wznowienia w STAN, bo U ograniczył mnożenie dokumentów. Jeden przypadek ma rozstrzygnąć dopasowanie; nie przygotowujemy pełnego kursu ani wdrożenia całego stosu z diagramu.

**Proponowana najbliższa decyzja:** wykonać tylko F0 do 60 min A+R, z niezależnym R, bez pobierania zależności, instalacji i prototypu. Zmienia po zgodzie: najbliższy krok PLAN/STAN, dopuszczając ocenę Flowable przed dalszym E4. Przejrzane: KARTA-CELU-I-ZAKRESU, PLAN/E4-PLAN-01, STAN/DEC-PRO-020, E4-RAPORT, model/T05/T11/T12 i istniejące testy zgód. DoD 9, statusy E3/E4 i model pozostają bez zmian. F0 dostarczy kompletny zakres F1 do decyzji, nie ogólne pytania projektowe.

**Przyjęcie F0:** DEC-PRO-021, U 2026-11-01: „zrob commit i labelke ze zaczynamy ewaluacje d1: tak”. Najpierw commit dotychczasowych dokumentów i lokalny tag `flowable-evaluation-start`, potem F0 do 60 min A+R (A45/R15); bez pobrań zależności, instalacji i prototypu. Zgoda nie obejmuje push ani F1. FLOW-DA02: „labelkę” realizujemy jako opisany tag Git, aby wskazywała niezmienny punkt startowy.
