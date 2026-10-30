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
| E4, następnie E5 | Odtworzenie rzeczywistej historii, następnie minimalny program sprawdzający i instrukcja użycia w szablonie. | Bramki w tabeli etapów poniżej; końcowy odbiór U. CLI jest dopuszczonym kierunkiem, nie gotowym produktem. |

**Kryteria mają dwa poziomy:** techniczny DoD całego projektu poniżej pozostaje przyjęty. DoD praktycznej próby jest zapisany w jej dokumencie; wyrocznie P1/P2 dopasowano do wpisów obserwowania zamiast zadań; P3 skonkretyzowano i wykonano; P4 wykonano według kontraktu przed kodem, z TDD i niezależnym R. Progi kosztu procesu w §8 są propozycją do ustalenia z U przed pomiarem. Nie oznaczamy ich jako już zatwierdzonych ani spełnionych.

**Rejestr wykonania próby:** [PROBA-ARCHIWIZACJI.md w worktree produktu](artifacts/worktrees/vcs-lite-archive-trial/packages/vcs_lite/docs/PROBA-ARCHIWIZACJI.md), wpisy ARC-Z i punkt wznowienia. Dokument jest śledzony przez Git produktu, mimo że jego worktree leży w ignorowanym katalogu artifacts repo procesu. Rejestr rozpoczęcia i zmian niniejszej mapy: §12 dokumentu założeń. Nie kopiujemy tu szczegółowych wyników ani kolejnej listy testów.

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

**Wynik kampanii / dalszy plan:** [OBS E3-LIMIT-01](docs/E3-05-RAPORT.md#kampania-e3-limit-01) rozlicza AC01–09. Powstał ręczny argument L1 (do 17 kroków, obejmuje wycofanie produktów), ale nie wymagany wynik CTL. Dolna granica 1 769 472 osiągalnych światów oznacza co najmniej 607,5 MiB samych nazw wybranych pól w pełnym tekstowym dumpie; usunięcie technicznych wierzchołków nie wystarcza przy limicie 100 MiB. Brakuje też metody niepustego L/F i obserwacji tests_ok. K2 nie uruchomiono; E3 pozostaje nieodebrane, kampania kończy się raportem bez automatycznego przedłużenia. **Następny krok U:** rozstrzygnąć dalszy los projektu na podstawie OBS; nowa kampania wymaga zakresu, dodatkowego limitu i nowej zgody. E4/E5 pozostają za istniejącą bramką; nie rozpoczynamy nowego badania ani wdrożenia na podstawie samego „Dalej”.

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
