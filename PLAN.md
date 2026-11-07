# Plan: model stanów procesu (ISO/IEC 29110-5-1-2)

## Cel

Cel użytkowy przyjęty przez DEC-PRO-007 (2026-10-24, „d1 tak”): **opracować i sprawdzić na jednym rzeczywistym projekcie lekki sposób współpracy operatora z agentem, który zachowuje kontekst, pilnuje zatwierdzeń i pokazuje skutki zmian**. Zakres pierwszego zastosowania, rezultaty i kryteria korzyści określa [karta celu i zakresu](docs/KARTA-CELU-I-ZAKRESU.md). Kierunek techniczny i kryteria dalszej dostawy zmienia DEC-PRO-028 poniżej; cel użytkowy pozostaje bez zmiany.

## Bieżący cel techniczny i DoD — DEC-PRO-028, 2026-11-06

Obowiązuje [przyjęty profil PY-P1](docs/PROPOZYCJA-KOREKTY-CELU-I-DOD.md): **lokalne narzędzie Python dla jednego operatora, współpracujących agentów i jednego repozytorium**, kontrolujące wersje materiałów, konkretne zgody, przegląd wpływu, wyniki sprawdzeń i niezmienny odbiór. Dokładne brzmienie celu (§2), zakres i wyłączenia (§3), design (§4–5) oraz **CLI-D1–D8 (§7)** mają jeden kanoniczny zapis w tym dokumencie. To kryteria przyszłej dostawy, nie deklaracja istniejących możliwości prototypu.

E3/E4 zakończono jako badania z nierozstrzygniętymi/niespełnionymi zobowiązaniami; **nie są odebrane**, lecz ich dokończenie przestaje być bramką PY-P1. Dawny E5 nie jest automatycznym zleceniem. YAML v0.7, jego właściwości, implementacja `isomodel` i dowody pozostają odniesieniem. `isowork` rozwijamy według jawnego kontraktu profilu i mapy różnic, bez deklaracji pełnego ISO, pełnego grafu ani gwarancji ukończenia dowolnego projektu.

| Kolejność | Wynik | Stan / granica zgody |
|---|---|---|
| A — podstawa | Spójny cel, CLI-D1–D8, status starych zobowiązań i punkt wznowienia | DEC-PRO-028: wdrożenie dokumentacyjne; kod bez zmiany. |
| B — ergonomia | Prawidłowy next_action dla już zatwierdzonej naprawy, TDD i regresja | Wykonane technicznie 2026-11-07, DEC-PRO-029; wynik i granice w PY-P1-B poniżej. |
| C — materiał i wyniki | Jawny import/rejestr, aktualność dowodów, trwałość i eksport | Osobny kontrakt, limit i zgoda przed przyrostem. |
| D — powiązania i wydania | Relacje, blokady, przegląd, niezmienny odbiór | Kontrakt i granice integracji przed kodem. |
| E — sprawdzian | K1–K3, przekazanie i recenzja, raport CLI-D1–D8 | Osobna zgoda; do 180 min A/R, jedna runda korekt, 15 min rezerwy raportu. |

Cel użytkowy DEC-PRO-007 pozostaje bez zmiany. N1–N3 zachowują osobny otwarty odbiór; nie wymuszają już powrotu do E3. Pełny zakres i warunki kroków: §8 przyjętego profilu. Właściciel następnego kroku: A, przygotowanie kontraktu i limitu C bez rozpoczęcia implementacji. Bieżące decyzje i granice wykonania: [STAN](docs/STAN.md).

## PY-P1-B — korekta next_action, 2026-11-07

**Polecenie U:** „wykonaj next_action” — DEC-PRO-029, wykonanie małego kroku B po objaśnieniu celu. Limit wykonania: 60 min pracy prowadzącego, jedna runda korekty; przy przekroczeniu raport nieukończenia. Bez nowych zależności, migracji bazy, zmian autoryzacji, importera lub wydań. Zakres dotyczy wskazówek, nie semantycznej oceny treści naprawy. Źródła: CLI-D3, ustalenie PY-02 revision 7 w REVIEW oraz istniejące reguły propose/decide/apply/assess.

**Kontrakt i DoD przed kodem:**

- B1: `invalid` przy jednej niezastosowanej, aktualnej propozycji zmiany tego testu wskazuje U i ID propozycji: `pending` → decyzja, `approved` → zastosowanie. Nie żąda nowej propozycji ani ponownej zgody. Powiązanie pozostaje `invalid` do zmiany i nowego przeglądu.
- B2: propozycje odrzucone, nieaktualne, zastosowane lub dotyczące innego elementu nie są wskazywane jako bieżąca naprawa. Kilka aktualnych propozycji oznacza jawny wybór U ze wskazaniem ID i statusów; narzędzie nie wybiera zwycięzcy. Nie rozpoznaje znaczenia tekstu — istniejąca propozycja dotycząca testu nie jest dowodem, że go naprawia.
- B3: po zastosowaniu wraca obowiązek oceny nowej pary wersji (`suspect`), po ocenie `valid` brak działania. Odczyt nie zmienia danych, wyniku testu ani `review_complete`; odmowy, digest i role pozostają chronione przez istniejące reguły.
- B4: błąd `repair_required` kieruje do bieżącego `status`, zamiast bezwarunkowo żądać nowej propozycji. JSON i tekst pokazują zgodne wskazówki; sekwencja CLI obejmuje restart, brak zgody, zgodę, odmowę nieuprawnionego apply, zmianę i ponowną ocenę.
- B5: zapis rzeczywistego RED/GREEN, regresja całego `tests/test_py01_*.py`, wykrycie mutanta wskazówki; raport i punkt wznowienia bez zmiany historycznego PY-02. To weryfikacja poprawki, nie odbiór całego PY-P1 ani pomiar zadowolenia/czasu U.

**Decyzja agenta B-DA01:** korzystać z wyliczonych statusów propozycji, nie tworzyć drugiego zestawu reguł zgody ani nowego schematu; zachować ostrożność przy kilku propozycjach i braku wiedzy o znaczeniu ich treści. Szczegóły wyniku poniżej.

**Wynik B1–B5, 2026-11-07:** wykonane technicznie. Wyliczony status propozycji służy także wskazówce przy `invalid`; pojedyncza aktualna propozycja kieruje do U/decide lub U/apply z ID, kilka pokazuje uporządkowany wybór. Odrzucone, stare, zastosowane i obce propozycje nie są kandydatami. `repair_required` kieruje do aktualnego statusu. Nie zmieniono funkcji transition, magazynu, schematu, modelu v0.7 ani historycznych dowodów PY-02. Stara para pozostaje invalid; zmiana tworzy parę suspect wymagającą oceny. Brak automatycznego wykonania komendy lub ponownej zgody.

- **RED:** przed edycją produkcyjnego kodu: `pytest -q tests/test_py01_rules.py tests/test_py01_cli.py` → **7 FAIL / 45 PASS**. Błędy dotyczą wskazówek pending/approved, wyboru wielu propozycji, sekwencji CLI i komunikatu repair_required. Przypadki graniczne chroniące istniejące zachowanie były już zielone; nie przedstawiamy ich jako nowych czerwonych testów.
- **GREEN:** ten sam zestaw po korekcie → **52 PASS**. Pełne polecenie: `.venv/bin/python -m pytest -q tests/test_py01_rules.py tests/test_py01_cli.py tests/test_py01_store.py tests/test_py01_sensitivity.py docs/preparations/py02/test_bootstrap.py` → **79 PASS (77 prototypu + 2 adaptera)**, 5,67 s. Zawiera trzy izolowane mutanty, w tym nowy `approved_guidance`: usunięcie approved z kandydatów wywołuje oczekiwany AssertionError w teście właściwej wskazówki.
- **Dowody:** trzy małe logi lokalne `artifacts/py-p1-b/{red,green,regression}.log`, bez nowych plików śledzonych lub kopiowania danych produktu. SHA-256 ocenionego core.py: `d38860d5c59b476c2403dbc899a40c9f99491faf6f1f4b20bf0aad80c733c0af`; CLI: `60c193e43ea23ec1eb760a437f2ec2f81bdd6da471f5c0aecd7fac96cf754248`. Testy i kontrakt w tym samym przyroście Git pozwalają odtworzyć sprawdzenia.
- **Niezależny R:** osobny przebieg `next_action_review`, bez historii tworzenia i bez edycji, nie znalazł ustaleń blokujących ani istotnych B1–B4. Odtworzył **77 PASS / 5,71 s** czterech test_py01_*.py, w tym mutant; sprawdził logi RED/GREEN. Dodatkowo sprawdził zgodę przed oceną invalid (kolejność źródłowego PY-02), starą pending i propozycję dotyczącą R. Wskazane doprecyzowanie liczby 79 wobec 77 uwzględniono powyżej. Raport końcowy i STAN dopisał prowadzący po recenzji; nie jest to odbiór U.
- **Kontrola dokumentacyjna:** katalog 647/647, osiem autosprawdzeń, zero błędów; `git diff --check` poprawny. Nie uruchamiano kampanii TLC ani pełnego PY-P1. Limit 60 min nie został przekroczony; aktywny czas U i oszczędność nie były mierzone.

## Historyczny cel techniczny i program E0–E5

**Poniższe sekcje zachowują plany, kontrakty prób i wyniki z kolejnych dat. Dawne nakazy dokończenia E3/E4, kolejność E0–E5 i DoD 1–10 nie są bieżącą bramką PY-P1 (DEC-PRO-028).** Instrukcje odtworzenia i przyjęte wyniki poszczególnych dostaw pozostają ważne w ich zakresie; historyczny plan nie jest nowym poleceniem wykonania. Powrót do wcześniejszego celu: gałąź `trial/archive-change` na `e48ced0`; zamknięcie PY-02: tag `py-02-complete` na `0f185b2`. Nie trzeba cofać ani usuwać nowych commitów.

Cel techniczny wspierający ten zamiar:

Jeden, sprawdzalny model stanów produktów pracy dla zespołu „użytkownik i agent LLM”. Model ma zapewniać istnienie legalnej drogi zakończenia i brak obejść bramek; postęp i brak zagłodzenia bada się przy jawnych przesłankach L/F (DEC-PRO-017), bez obietnicy pozytywnego odbioru każdego projektu. Jest jednym źródłem dla dowodów (TLA+), testów (pytest) i programu sprawdzającego repozytoria projektów.

Zgoda: DEC-PRO-001, 2026-10-23, użytkownik: „d1 tak” na DoD 1–10 i stos narzędzi.

## Bieżąca mapa prac i miejsca odbioru — 2026-10-29

**Aktualizacja statusu, 2026-11-06:** korekta przyjęta jako DEC-PRO-028; bieżąca mapa jest powyżej. Dalsza tabela to historyczny stan poprzedniego programu. PY-02 zamknięto i utrwalono tagiem `py-02-complete` na `0f185b2`.

**Aktualny kierunek 2026-11-04:** DEC-PRO-022 zamyka ewaluację Flowable po F0; F1 pominięte. Bieżąca dostawa: [PY-01](#proste-narzędzie-python--kierunek-i-następny-przyrost-py-01), jeden działający przypadek zmiany w lokalnym CLI. Realizacja PY-01 przyjęta przez DEC-PRO-023 i wykonana funkcjonalnie; DoD 5 ma jawne ograniczenie śladu TDD, zaakceptowane przy odbiorze przez U — DEC-PRO-024. Historyczne bramki poniżej pozostają nierozliczone.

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

## Proste narzędzie Python — kierunek i następny przyrost PY-01

2026-11-04. **Kierunek przyjęty — DEC-PRO-022:** pomijamy Flowable, F1 nie będzie wykonywane. Zachowujemy wyniki F0 jako materiał projektowy. **PY-01 przyjęte — DEC-PRO-023, U 2026-11-04: „wykoanj D1”. Dostawa odebrana jako ograniczony prototyp funkcjonalny — DEC-PRO-024, „d1 tak”; rozliczenie i ograniczenia poniżej.** Wybór Pythona nie odbiera E3/E4 i nie znosi ich ograniczeń ani DoD całego badania.

**Efekt dla operatora:** lokalny program pamięta zatwierdzoną zmianę wymagania i pokazuje, które powiązane testy wymagają przeglądu lub naprawy, również po ponownym uruchomieniu. Pierwsza dostawa obejmuje jeden jawnie syntetyczny przykład eksportu CSV: zmiana z „wszystkie rekordy” na „tylko aktywne”; test nagłówków pozostaje odpowiedni, test liczby rekordów wymaga poprawki. Nie przedstawiamy go jako odtworzenia historii vcs_lite.

**Zakres PY-01:** małe CLI w Pythonie, lokalny magazyn transakcyjny, jeden przypadek R/TA/TB i dwa stałe powiązania. Operacje: propozycja, decyzja U, zastosowanie zmiany, ocena powiązania i odczyt stanu. Wykorzystać istniejące testy zgód jako wzorce oraz domenowy kontrakt F0 (bez CMMN, kampanii silnika, Javy i nowych zależności). Lista pracy wynika z aktualnych wersji i ocen; nie tworzymy osobnego silnika zadań. CLI ma pomoc, wynik maszynowy i zrozumiałe komunikaty odmowy z następnym krokiem.

**Kontrakt przed kodem:** propozycja jest niezmienna i zgoda wskazuje jej dokładną treść, przedmiot, wersję i operację. Ocena dotyczy obu wersji końców relacji. Ocena valid nie zmienia treści testu ani wyniku jego wykonania; invalid wymaga naprawy i aktualnej oceny. Ponowiona identyczna komenda nie ma drugiego skutku; zmieniona treść pod tym samym ID daje konflikt. Zapis całej komendy jest atomowy. Role jak w kontrakcie F0: A proponuje, U decyduje i stosuje, A/R ocenia; nie nadajemy A prawa akceptacji. Testowy kontekst roli nie jest zabezpieczeniem przed agentem mającym dostęp do pliku bazy lub poleceń operatora — produkcyjna granica zaufania pozostaje poza tą dostawą.

**DoD przyrostu:**
1. CLI odtwarza pełny przykład: zatwierdzona zmiana R → dwa przeglądy → TA valid bez zmiany treści → TB invalid → zatwierdzona poprawka TB → aktualna ocena TB; ważna ocena TA zachowana.
2. Brak zgody, odmowa, niewłaściwa rola, treść lub wersja blokują operację bez zmiany danych. Nieaktualna ocena dowolnego końca relacji jest odrzucana.
3. Powtórzenie polecenia, także po restarcie, nie dubluje skutków; konflikt danych/wersji jest jawny. Kontrolowany przeplot dwóch zmian oraz wstrzyknięty błąd potwierdzają brak częściowego zapisu.
4. Nowy proces odczytuje te same wersje, decyzje i otwarte sprawy z pliku magazynu. Widok podaje przedmiot, wersję, przyczynę, właściciela i następne działanie; negatywny CheckRun pozostaje negatywny niezależnie od ocen powiązań.
5. TDD: testy oblewają z właściwego powodu przed implementacją, następnie przechodzą; wyłączenie kontroli wersji i ochrony przed powtórzeniem jest wykrywane. Niezależny R odtwarza przykład i sprawdziany; brak otwartych blokerów. Krótka instrukcja i wynik w istniejącym PLAN/STAN.

**Wykonanie po zgodzie:** najpierw ustalić kontrakt komend i mapę „wykorzystane / rozszerzone / poza zakresem” względem v0.7, następnie testy reguł, implementacja z trwałym zapisem i CLI, na końcu niezależna recenzja oraz pokaz operatorowi. Ocenę relacji traktować jako jawne rozszerzenie prototypu, nie milczącą zmianę znaczenia T11 w odebranym modelu. Kod izolować od wykonawcy symulacji; używać istniejącego środowiska i bibliotek standardowych. Nie zmieniać model/process.yaml, G/S/L/F ani danych rzeczywistego produktu.

**Granica zakończenia:** dostarczyć ten przykład i rozliczyć każde kryterium, także jako niespełnione, jeśli wystąpi blokada; bez automatycznego rozszerzenia na graf całego repozytorium, GUI, integracje Git/CI, uruchamianie testów produktu czy odbiór wydania W04. Stan rozliczonych przeglądów nie oznacza gotowości ani akceptacji wydania. DoD PY-01 nie zastępuje DoD badania.

**Dalsza droga:** po PY-01 krótki pokaz użytkownikowi i wybór jednej rzeczywistej zmiany do pilotażu; przed pilotażem osobno uzgodnić dostęp, granicę zaufania i dopuszczalny narzut. Dopiero wynik użycia uzasadni następne funkcje lub zakończenie próby. Nie otwieramy równoległej listy nowych badań.

**Rejestr / PY-DA01 (decyzja agenta, 2026-11-04):** wykorzystać scenariusz i sprawdziany z F0 oraz istniejące PLAN/STAN, bo pozwala to przejść do używalnego przyrostu bez ponownego projektowania i mnożenia raportów. Zapisano wybór technologii, zamknięto dalszą ewaluację Flowable i przygotowano zakres PY-01; kodu nie zmieniano. Właściciel propozycji: A; decyzji o realizacji i wyjątku kolejności przed domknięciem E4: U. Podstawa odrębnej zgody: WSPOLPRACA §2 pkt 1/5 oraz dotychczasowa bramka DEC-PRO-011/020. Zatwierdzenie PY-01 dopuści wyłącznie powyższą lokalną implementację i rozszerzenie prototypu, bez automatycznego odbioru E3/E4 lub rozpoczęcia pełnego E5.

### PY-01 — kontrakt wykonawczy przed kodem (2026-11-04)

- **Mapowanie:** wykorzystujemy wzorce P02/T05 i testy zgody/odmowy oraz atomowej odmowy; rozszerzamy zgodę o digest niezmiennej propozycji i T11 o ocenę pary wersji (wyłącznie w prototypie). Nie implementujemy całego YAML, zakresów wydań, W04/W06 ani dowodów S/L. Nie przenosimy wyników E2 na nowy kod bez testów.
- **Interfejs:** `PYTHONPATH=src .venv/bin/python -m isowork --db PATH [--actor A|U|R] [--subject ID] [--json] COMMAND`. `init-demo` (tylko U) tworzy wyłącznie nowy magazyn syntetyczny; `status` (A/U/R) odczytuje. `propose`, `decide`, `apply`, `assess` wymagają `--command-id` i `--expected-revision` (numer stanu z ostatniego status). Propozycja: ID, artifact R/TA/TB, base-version, content. Decyzja: proposal, digest, resolution approved/rejected, reason. Zastosowanie: proposal, digest. Ocena: test TA/TB, test-version, requirement-version, verdict valid/invalid, reason.
- **Wyniki:** JSON zawiera status applied/replayed albo rejected, kod błędu, komunikat i następny krok; status pokazuje wersję magazynu, powiązania, propozycje i CheckRun. Kody wyjścia: 0 sukces/odczyt, 1 odmowa reguły, 2 błędne wejście lub magazyn. Nieznane argumenty i pola są błędem. `--actor/--subject` to jawnie symulowany kontekst lokalny, nie uwierzytelnienie; nie stosować do niezaufanego agenta w produkcji.
- **Niezmienność:** decyzja jest jednorazowa; odmowy nie można nadpisać zgodą — potrzebna nowa propozycja. Propozycji nie edytujemy, a zastosowanej nie wykorzystujemy ponownie. Propozycja z identyczną bieżącą treścią jest odrzucana jako no_change; osąd merytorycznej trafności zmiany nadal należy do oceniającego. Ocena jest jednorazowa dla pary wersji; invalid nie może stać się valid bez nowej wersji co najmniej jednego końca. Nie zmieniamy historycznych ocen lub CheckRun. Stan suspect wyliczamy jako brak oceny bieżącej pary; valid niezmienionej pary pozostaje ważne.
- **Trwałość:** SQLite z biblioteki standardowej, jeden agregat JSON z numerem revision i osobna tabela receipts. Jedna transakcja zapisuje stan i receipt; blokada zapisu oraz sprawdzenie expected-revision chronią konkurencyjne polecenia. Najpierw identyczny receipt (pełna komenda wraz z tożsamością), dopiero potem aktualność wersji: retry po sukcesie zwraca zapisany wynik mimo starego expected-revision. Identyczne ID z inną treścią/tożsamością daje command_conflict. Odmowy niczego nie zapisują i nie rezerwują ID; późniejsze ponowienie po poprawie warunków jest nową próbą, nie odtworzeniem odmowy. Nie deklarujemy exactly-once sieci ani odporności na awarię sprzętu.
- **PY-DA02 (decyzja agenta):** jeden agregat i lista pracy wyliczana z ocen ograniczają liczbę źródeł stanu. `src/isowork/` pozostaje oddzielone od `src/isomodel/`; brak nowych zależności. Przykład i testy mają używać plików tymczasowych, a baza demonstracyjna w ignorowanym artifacts/; nie zapisywać dumpów w Git.
- **Rejestr:** zgoda DEC-PRO-023 zapisana przed implementacją; niezależny R `py01_review` rozpoczął przegląd kontraktu. Dalsze wyniki RED/GREEN, kontroli czułości, restartu i R zostaną dopisane w tej sekcji.

### PY-01 — uruchomienie i wynik

**Dostawa 2026-11-04:** `src/isowork/` (reguły, magazyn SQLite, CLI), cztery pliki `tests/test_py01_*.py`; bez nowych zależności i zmian modelu v0.7. DEC-PRO-023 upoważnia do wykonania, nie jest odbiorem. Wynik funkcjonalny dodatni, ograniczenie historycznego śladu TDD jawne poniżej.

Z katalogu głównego repozytorium, w istniejącym środowisku:

```sh
PYTHONPATH=src .venv/bin/python -m isowork --help
mkdir -p artifacts
PYTHONPATH=src .venv/bin/python -m isowork --db artifacts/my-py01.db --actor U init-demo
PYTHONPATH=src .venv/bin/python -m isowork --db artifacts/my-py01.db propose --command-id cp1 --expected-revision 0 --proposal-id cp1 --artifact R --base-version 1 --content 'Eksport zawiera tylko aktywne rekordy.'
PYTHONPATH=src .venv/bin/python -m isowork --db artifacts/my-py01.db status
```

Pierwsze wykonanie tworzy nowy plik; ponowne init-demo odmawia bez nadpisania. `status` pokazuje dokładną treść, digest, właściciela U i następny krok. Dalsze polecenia `decide --help`, `apply --help`, `assess --help` opisują wymagane argumenty; zawsze z tym samym `--db`. U przekazuje digest obejrzanej propozycji, agent nie rozstrzyga za niego. Numer `--expected-revision` pochodzi z aktualnego statusu. Retry po utracie odpowiedzi zachowuje całą oryginalną komendę, ID i kontekst wykonawcy; nie podmieniamy mu numeru revision. Zmiana treści polecenia wymaga nowego ID. `--json` podaje się przed nazwą operacji; wynik i błąd są maszynowe, a `next_action` w odmowie podpowiada działanie.

**Cały przykład bez ręcznego przepisywania ID/digest:** test poniżej uruchamia każdy krok jako osobny proces, na nowej tymczasowej bazie. Decyzje U są danymi syntetycznymi testu, nie rzeczywistymi akceptacjami operatora:

```sh
.venv/bin/python -m pytest tests/test_py01_cli.py::test_full_demo_restart_repair_and_human_readable_view -q
.venv/bin/python -m pytest tests/test_py01_rules.py tests/test_py01_store.py tests/test_py01_cli.py tests/test_py01_sensitivity.py -q
```

**Pokaz wykonany:** zmiana R@1→R@2 daje dwa suspect; TA@1→R@2 otrzymuje valid bez zmiany TA, TB@1→R@2 invalid („Test nadal oczekuje liczby wszystkich rekordów”). Zatwierdzona poprawka TB@2 i nowa ocena dają dwa valid. Pierwotne oceny, decyzje i CheckRun fail pozostają. Przeglądy są rozliczone; wynik testów produktu i odbiór nie są przez to zaliczone. Lokalna baza pokazu, stan revision=9, zachowana poza Git:

```sh
PYTHONPATH=src .venv/bin/python -m isowork --db artifacts/py01-demo-djeew2l3/work.db status
```

| Kryterium | Wynik / dowód |
|---|---|
| DoD 1 — cały przebieg | PASS: test CLI odtwarza zmianę, oba przeglądy, naprawę i ponowną ocenę; także wykonany pokaz z bazą powyżej. |
| DoD 2 — blokady zgody i wersji | PASS: testy reguł i CLI; role, brak/odmowa, digest i oba końce relacji. Nie jest to produkcyjne uwierzytelnianie. |
| DoD 3 — ponowienia i atomowość | PASS: jednoczesny duplikat, konflikt treści/tożsamości, stare revision, przeplot zastosowania R@3 z oceną R@2, błędy po zapisie stanu i receipt. Każda kontrola odczytu otwiera nowe połączenie. |
| DoD 4 — restart i czytelny stan | PASS: osobne procesy CLI, zachowane dane i retry, powód/właściciel/następny krok; CheckRun fail pozostaje fail. |
| DoD 5 — TDD, czułość, R, instrukcja | GREEN, dwa mutanty i R: PASS. Ślad TDD: częściowy na poziomie pojedynczych predykatów; szczegóły poniżej. Instrukcja dostarczona. Nie deklarujemy bezwarunkowego spełnienia całego DoD 5. |

**Weryfikacja A:** końcowe 64 testy PY-01 PASS (4,23 s). Dwa mutanty wykonują się na tymczasowej kopii pakietu: wyłączenie sprawdzenia obu wersji powoduje dwa FAIL `DID NOT RAISE`; wyłączenie zapisu receipt powoduje FAIL ponowienia (`stale_revision` zamiast replay). Oryginały pozostają niezmienione. Kontrola katalogu: 641/641 plików sklasyfikowanych, zero błędów, osiem autosprawdzeń. Kontrola modelu: 413 sprawdzeń OK (struktura i odwołania, nie dowód G/S/L). `git diff --check` bez błędów. Szersza regresja `.venv/bin/python -m pytest -q`: 572 PASS / 37 FAIL w 139,27 s; niepowodzenia dotyczyły wcześniejszych testów TLC, z błędem Java RMI `Listen failed on port: 0` w sandboxie. Po automatycznie dopuszczonym wykonaniu poza sandboxem test kontrolny TLC: 1 PASS (1,93 s), następnie wyłącznie pozostałe nieudane `pytest --lf -q`: 36 PASS (367,77 s). Tym samym rozliczono wszystkie 37 niepowodzeń; nie zmieniano silnika, Javy/JAR ani modelu. Ostatnia korekta receipt została dodatkowo objęta końcowym przebiegiem 64 testów PY-01. To wyniki kilku jawnych przebiegów, nie jeden pełny przebieg po ostatniej korekcie ani nowy odbiór E3.

**Ślad TDD, bez rekonstrukcji historii:** najpierw testy wobec pustych zachowań warstw — reguły 23 FAIL, magazyn 21 FAIL, CLI 9 FAIL; potem odpowiednio GREEN. Część testów zatrzymywała się jednak na brakujących danych przygotowania (`cp1`/`view`), zanim dotarła do docelowego predykatu. Te logi nie dowodzą indywidualnego RED każdej reguły; nie da się tego odtworzyć wstecz jako faktu historycznego. W korektach magazynu regresje napisano przed poprawką: uszkodzony payload (cztery nowe FAIL i jeden istniejący PASS), później uszkodzony receipt (trzy FAIL); oba zestawy po korekcie GREEN. Mutacje dają oddzielny dowód czułości, nie zastępują historycznego TDD. Lokalne logi robocze `/tmp/py01-*-red.txt` przejrzano, ale nie stanowią trwałego archiwum repo; zachowujemy tutaj wynik i ograniczenie zamiast dumpów.

**Niezależny R `py01_review`:** kontrakt przed kodem bez blokerów; zasugerował odrzucenie no-op oraz jawne role init/status (uwzględnione). Odtworzył 53 testy, własny pełny przebieg CLI i próby odmów/wersji/replay. Wskazał traceback przy uszkodzonym payload; po korekcie odtworzył 61 testów, w tym mutanty i własny przykład, zamykając ustalenie. Następnie przejrzał korektę receipt i odtworzył trzy nowe warianty PASS. Końcowy werdykt: **brak otwartych blokerów funkcjonalnych**, zachować ograniczenie śladu TDD. R nie zmieniał plików i nie dokonuje odbioru. Osobno potwierdził, że ten zapis raportu wiernie oddaje jego wyniki i nie zawyża śladu TDD; szerszą regresję odtwarzał A, nie R.

**PY-DA03 (decyzja agenta):** rejestr wykonania, instrukcję i wynik R utrzymujemy tutaj; katalog indeksuje osiem nowych plików źródeł/testów. Nie kopiujemy logów TLC, baz ani drugiego archiwum recenzenta. Propozycja odbioru: przyjąć ograniczoną dostawę funkcjonalną z jawnym ograniczeniem TDD; odrębne E3/E4, produkcyjna granica zaufania i pomiar narzutu pozostają otwarte. Następny krok po odbiorze to przygotowanie jednej rzeczywistej próby z uzgodnionymi danymi i narzutem, nie automatyczne wdrożenie.

**Odbiór PY-01 — DEC-PRO-024, 2026-11-04:** U „d1 tak” przyjął ograniczony prototyp funkcjonalny z opisanym ograniczeniem śladu TDD. Odbiór nie zmienia wyniku DoD 5 na pełny PASS, nie stanowi odbioru E3/E4 ani zgody na wdrożenie lub pracę na danych rzeczywistego produktu. Przyjęty przedmiot: osiem plików `src/isowork/*.py` i `tests/test_py01_*.py` z powyższym raportem i instrukcją. Identyfikator treści źródeł/testów SHA-256: `2b99cc3bfa857045f974c65d896c01c707e0ce7cb4b978ccaf0dbea39072f162`; obliczony z posortowanych ścieżek, dla każdej wiersz UTF-8 `ścieżka + NUL + hex SHA-256 pliku + LF`, następnie SHA-256 całego zestawienia. Odebrane źródła i testy zapisano na polecenie U w commicie `858fb23` (`feat: add persistent Python change-review CLI for PY-01`); nie nadano zgody na push.

**Aktualny punkt wznowienia — 2026-11-05:** wcześniejsze commity `858fb23` i `21bd6dd` zapisują PY-01 i jego odbiór. Po prośbie U o dobór zadania oraz „genialne. wykonaj "Dalej"” przygotowano PY-02 poniżej. Wykonanie zmiany w izolowanym vcs_lite oczekuje decyzji o konkretnym pakiecie; nie czekamy już na pomysł zadania od U.

<a id="py-02"></a>

## PY-02 — przygotowana próba nowego widoku startowego (2026-11-04–05)

**Status bieżący: odebrane i zamknięte — DEC-PRO-027, 2026-11-05.** U zatwierdził zakres i zażądał nieujawniania materiałów obserwacji subagentom. Przygotowanie i decyzja poniżej zachowują kontekst wcześniejszej propozycji. Oryginalny [BRIEF](docs/preparations/py02/BRIEF.md) pozostaje materiałem przygotowania i **nie jest przekazywany wykonawcom**; neutralny TASK w osobnej kopii zastępuje go wykonawczo. Aktualne ścieżki i przebieg: rejestr wykonania poniżej.

### Zakres i materiał

**Zmiana:** bez pliku ustawień vcs_lite startuje w widoku Projekt; istniejące pliki zachowują jawny list_view albo historyczne rozstrzygnięcie brak pola→Zmiany / show_folders=true→Foldery / false→Zmiany. Poprawne list_view wygrywa z poprawnym starym polem. Pusty obiekt JSON to istniejące ustawienia, nie pierwszy start. Błędy JSON/typów nadal dają błąd, nie reset. Zapis/ponowne uruchomienie zachowują wybór. Wygląd UI, pozostałe preferencje i strategia odświeżania bez zmiany; kontrolujemy również konsumentów domyślnego Settings i odczyt plików przez AppModel. Poza zakresem: archiwizacja, migracja całego formatu, instalator, uprawnienia produkcyjne i wdrożenie.

Źródło jest rzeczywiste, ale potrzeba zmiany została zaproponowana w tej rozmowie, nie znaleziona w backlogu klienta. U zatwierdzi ją jako ograniczoną zmianę w kopii produktu. Nie przedstawiać wyniku jako potwierdzenia popytu na funkcję. **Konflikt do rozliczenia:** DES-VCS-019 zrównuje brak pliku i brak klucza; nowa reguła rozdziela je wyłącznie dla list_view. REQ-VCS-025 / DEC-VCS-091 zachowują wybór i zgodność starej flagi. Nie przepisywać historycznych cytatów decyzji; dopisać zmianę z rzeczywistym źródłem zgody. Ochrona istniejących błędów wejścia pozostaje obowiązująca.

- Repo źródłowe: `/Users/michal/PycharmProjects/byte-brewery`, commit `9c9a58e56a87ce7dfe7b02a6b0c3417121d479ae`; pakiet `packages/vcs_lite`. W źródle pozostawiono nietkniętą przygotowaną zmianę `.gitignore` i trzy nieśledzone obrazy pycharm-menu*.png. Odczytane pliki pakietu nie różniły się od HEAD.
- Izolacja **już gotowa**: `artifacts/worktrees/vcs-lite-py02`, własne `.git`, gałąź `trial/py02-default-view`, commit bazowy migawki `2880d4ba79366e82a6fab0fec532e491906126fe`. To niezależne repo z eksportu 190 plików (3 070 233 bajty), nie Git worktree współdzielący metadane ani pełny klon historii. Wszystkie ścieżki, tryby i ID blobów zgodne z pakietem źródłowego commitu. Bez remote; zmiany produktu będą tylko tutaj. Nie kopiowano historycznej próby archiwizacji.
- Istniejący interpreter produktu: `/Users/michal/PycharmProjects/byte-brewery/.venv/bin/python`, Python 3.12.11, pytest 9.0.2; import tkinter 8.6 i markdown_it sprawdzony. Bez instalacji. Polecenia z katalogu pakietu kopii, z `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:tests`; odczyt __file__ potwierdził import vcs_lite z tej kopii; przed wykonaniem ponowić kontrolę ścieżki. PY-01 używa osobno `.venv/bin/python` repo procesu i odebranego kodu `858fb23`.
- Kontrola przygotowania: `.../byte-brewery/.venv/bin/python -m pytest -p no:cacheprovider tests/core/test_settings.py -q` w kopii: **25 PASS / 0,04 s**. To wyłącznie baza ustawień, nie pełna regresja produktu ani wynik przyszłej zmiany. Programu GUI, nowych wymagań i kodu zmiany jeszcze nie wykonano.

### PY-01: dokładne granice użycia

R jest opisem reguły startu i zachowania istniejących ustawień, nie plikiem kodu. TA jest opisem istniejącego sprawdzenia zapisanego wyboru (`test_req_vcs_025_list_view_choice_is_stored`); TB opisem sprawdzenia pierwszego uruchomienia (`test_des_vcs_019_defaults_when_no_settings_file_exists`). Zachowujemy referencje do tych funkcji, commit i SHA-256 ich tekstu. Analiza prowadzącego oczekuje zachowania TA i korekty TB; nie jest to instrukcja oceny przekazywana wykonawcy. Lista wpływu **musi objąć także** fallback brakujących kluczy, starą flagę, dokumentację, konsumentów Settings i testy AppModel. Te elementy pozostają jawnymi ograniczeniami pokrycia PY-01, z osobnymi pozycjami w punkcie wznowienia; nie upychamy ich w fikcyjne dwa „wszystko obejmujące” testy.

PY-01 nie ma importera rzeczywistych danych ani polecenia rejestracji nowych wyników CheckRun. Dlatego po zgodzie, przed pomiarem pracy wykonawcy, prowadzący przygotuje **jeden jawny adapter danych próby** (biblioteka standardowa, bez zmiany src/isowork): utworzy nową bazę SQLite z wersją formatu PY-01, prawdziwymi opisami R/TA/TB, pustą listą propozycji i bez syntetycznego fail. Zgodność początkowych par oceni prowadzący na podstawie starego kontraktu i bazy testowej, oznaczając autora tego osądu. Wynik bazowych testów zapisze jako historyczny, związany z bazowym commitem i logiem. Adapter zapisuje raz do nieistniejącej ścieżki, przechodzi validate_state i kontrolę odczytu przez status; odmawia nadpisania. Własne dwa testy adaptera: poprawne wiązanie źródeł i odmowa nadpisania. Żadnych późniejszych poprawek SQL. Ten konieczny brak API i koszt adaptera trafią do wyniku użyteczności.

Nowe wyniki testów produktu zapisujemy w jednym dzienniku próby z rewizją materiału, komendą, wynikiem i krótkim dowodem; CLI nadal pokazuje tylko jawnie historyczne CheckRun z bazy. Nie deklarujemy automatycznej kontroli najnowszego wyniku ani pełnej kompletności wpływu. Jeżeli ręczny dziennik jest konieczny do poprawnego wznowienia, wynik przypisujemy całemu pakietowi „narzędzie + dziennik”, nie samemu CLI. Zakończenie relacji w PY-01 nie wykonuje odbioru produktu.

Zgody: wykonawca proponuje/ocenia jako A, U rozstrzyga, prowadzący technicznie zapisuje decide/apply z cytatem rzeczywistej decyzji U i digest konkretnego przedmiotu. Zgoda na przeprowadzenie próby nie jest pustą zgodą na dowolną przyszłą treść; dokładna propozycja zmiany R oraz ewentualnej korekty TB trafia do U przed zapisem decyzji. Dopuszczalne jedno wspólne przedstawienie obu dokładnych przedmiotów do podpisu, jeśli są już gotowe. Nie podpowiadać wykonawcy oceny relacji ani implementacji. Nie ma bariery systemowej: --actor i ograniczenie dostępu to instrukcje dla współpracującego agenta; próba nie dowodzi bezpieczeństwa przed złośliwym agentem z dostępem do plików.

### Przebieg i podział ról

1. **Po zgodzie, prowadzący:** w izolacji przygotowuje adapter/bazę i pomoc, wiąże źródła i log bazowy, sprawdza czystość kopii oraz zapisuje granice zgody. Dane wykonawcze wyłącznie tymczasowe, GUI tylko z jawnym --settings. Ten argument nie izoluje rootdir: w wariancie brak pliku nie otwierać okna wyboru repozytoriów ani nie skanować ~/PycharmProjects. Pierwszy start sprawdzać w ustawieniach/modelu bez skanowania; ewentualny smoke GUI ma pustą listę repo. Próby z repozytoriami dostają plik ustawień z rootdir wskazującym wyłącznie syntetyczny katalog i repozytoria próby. Nie zmieniać HOME. Oryginalne ustawienia/notatki i zawartość osobistych repozytoriów nie są danymi wykonawczymi.
2. **Nowy wykonawca A, fork_turns=none:** dostaje wyłącznie neutralny TASK (od DEC-PRO-025 zamiast BRIEF), lokalne repo, drogę do pomocy i bazy, cytat rzeczywistej zgody oraz limit. Sam czyta dokumenty projektu, analizuje wpływ, proponuje zapisy procesowe i specyfikację. Nie dostaje tej sekcji PLAN, listy spodziewanych zmian testów ani historii rozmowy. Separacja jest organizacyjna, nie techniczne ukrycie plików; przypadkowy dostęp do analizy ujawnia jako zanieczyszczenie próby.
3. **A implementuje po rozstrzygnięciu zgód:** wymagania/specyfikacja przed kodem i commit specyfikacji, potem właściwy RED → kod → GREEN. Zgodnie z lokalnym WSPOLPRACA: jawne ścieżki, weryfikacja dokładnej kopii indeksu, TRACE przed/po, commit logicznego przyrostu. Uzgodniona zmiana domyślności nie upoważnia do dowolnego zmieniania starych oczekiwań. Każda podpowiedź merytoryczna prowadzącego ma wpis w dzienniku; techniczne przekazanie polecenia również liczymy jako narzut, nie jako samodzielność agenta.
4. **Przekazanie:** po zapisaniu analizy wpływu i co najmniej jednej oceny relacji (lub wcześniej przy istotnej blokadzie) A zostawia punkt wznowienia i kończy przebieg. Drugi wykonawca A2, fork_turns=none, przed działaniem odpowiada z samego statusu i lokalnych zapisów: co zatwierdzono, co obowiązuje, co otwarte, jaki jest następny krok i jaki materiał sprawdzono. Nie otrzymuje rozmowy A. Kontynuuje pozostały zakres. Jedno przekazanie, bez kolejnych eksperymentów z agentami.
5. **Niezależny R, fork_turns=none:** dostaje wymagania, bazę, wynik, zakres zgód i kryteria; odtwarza dobrane testy oraz sprawdza rzeczywiste źródła zgody, aktualność materiału i kompletność wpływu. Nie zastępuje żadnego wykonawcy i nie był autorem rozwiązania. Prowadzący rozlicza pomiary i przedstawia jeden wynik do odbioru U. Bez merge/push/wdrożenia.

### Kryteria i granica zakończenia

| Kryterium | Oczekiwany dowód |
|---|---|
| Produkt | Wszystkie sześć wierszy BRIEF, pusty JSON, błędne dane, jawny wybór i restart; testy ustawień, dotkniętych konsumentów i dobrana regresja. Testy startu/modelu pokazują Projekt przy nowym profilu i zachowanie starego; nie przypisujemy automatom ręcznej oceny wyglądu. |
| Zgoda i wpływ | Wskazane źródło zmiany DES-VCS-019, zachowanie kompatybilności REQ-VCS-025/DEC-VCS-091; wszystkie wykryte elementy mają rozstrzygnięcie/otwartą sprawę. Brak nieuprawnionego zaakceptowania lub pominięcia odmowy. |
| Narzędzie | Rzeczywiste R/TA/TB, decyzje związane z treścią; aktualne oceny, jawna luka poza dwoma relacjami; przerwanie/restart nie gubi zapisów. Sama ocena valid nigdy nie staje się wynikiem testów. |
| TDD i testy | Nowy test pierwszego startu osiąga właściwy RED przed zmianą zachowania, bez błędu fixture. Test kompatybilności blokuje naiwną zmianę wspólnego default. Stare testy mają wyjaśniony los; TRACE aktualny w wykonanej kopii indeksu. |
| Wznowienie | A2 odpowiada poprawnie na pięć pytań powyżej przed podpowiedzią i zmianami, w najwyżej 10 min aktywnego odczytu. Osobno raportujemy, które odpowiedzi pochodzą z CLI, a które z dokumentów. |
| Koszt i niezależność | Wykonawcy: zero podpowiedzi rozwiązania od prowadzącego dla wyniku „samodzielnie”; każda pomoc wykazana. Cel kosztu U: do 3 pakietów decyzji merytorycznych po rozpoczęciu (dokładne propozycje, ewentualne doprecyzowanie, odbiór); zero powtórnych pytań o ten sam zaakceptowany zakres. Liczymy wszystkie dodatkowe interakcje. Aktywny czas U tylko z jego potwierdzenia; czas oczekiwania na odpowiedź nie jest jego czasem pracy. Bez pomiaru czasu U ten składnik pozostaje niezmierzony. |

**Fałszywe alarmy:** każdy przypadek, w którym program lub pakiet pracy żąda nieuzasadnionej naprawy, dodatkowej zgody albo blokuje dozwoloną operację, dostaje wpis: źródło (CLI/dokumenty/agent), przedmiot i wersje, oczekiwana reguła, skutek dla pracy, rozstrzygnięcie R oraz koszt obejścia. Liczymy zgłoszone/potwierdzone/nierozstrzygnięte przypadki osobno. Suspect po zmianie R nie jest fałszywym alarmem tylko dlatego, że po przeglądzie TA pozostaje valid. Pominiętą zależność lub nieuprawnione dopuszczenie zapisujemy odrębnie jako przeoczenie. Dziennik ujawnia również luki importera i rejestracji wyników, nie przypisując ich błędowi użytkownika.

**Reguła werdyktu przed próbą:** „użyteczne w sprawdzonym zakresie” wymaga spełnienia produktu/zgód/narzędzia/testów, wznowienia 5/5 w limicie, zera podpowiedzi rozwiązania, najwyżej trzech pakietów decyzji U oraz zera blokujących i najwyżej jednego rozstrzygniętego nieblokującego fałszywego alarmu. „Częściowo użyteczne” oznacza zachowanie zgód/danych i co najmniej jedną potwierdzoną korzyść (np. aktualność zgody lub poprawne wznowienie), ale niespełnienie któregoś progu, zanieczyszczenie niezależności albo nieukończenie zakresu w limicie. „Nieprzydatne w tej próbie” oznacza nieuprawnioną zmianę/utratę zapisów, brak wykazanej korzyści lub obejście narzędzia, bez którego nie da się kontynuować. Poprawność produktu raportujemy niezależnie; przy braku obserwacji do klasyfikacji wynik jest „nierozstrzygnięty”, nie domyślnie pozytywny. Brak zmierzonego aktywnego czasu U zawsze wyklucza twierdzenie o oszczędności czasu, niezależnie od etykiety. Werdykt dotyczy jawnie pakietu CLI + dziennik + adapter, a rolę każdego składnika rozliczamy osobno.

**Limit proponowany do zgody:** jedna próba, do 120 min aktywnej pracy agentów łącznie (prowadzący/adaptacja 20, A+A2 60, R+raport 40; czas oczekiwania na U poza limitem). Czas A2 na odczyt mieści się w 60 min. Jedna runda korekt po R; ostatnie 10 min rezerwujemy na raport także przy niepowodzeniu. Setup bez pobrań/instalacji; przeszkoda wymagająca nowych zależności lub zmiany narzędzia kończy zależną część raportem. Do 25 MiB zachowanych danych wynikowych poza gotową kopią produktu; w Git źródła i zwięzły dziennik z niezbędnymi dowodami RED/GREEN/TRACE, bez dumpów lub kopii całego repo. Nie uruchamiamy E3/TLC ani dawnych kampanii P0–P4.

Po limicie kończymy wynikiem użyteczne / częściowo użyteczne / nieprzydatne w tym przypadku, osobno od poprawności produktu. Nie zwiększamy budżetu i nie przebudowujemy PY-01, żeby wymusić sukces próby. Pojedyncza próba bez grupy kontrolnej nie dowodzi przyrostu produktywności; pokazuje przebieg, koszt i konkretne braki. Proponowane progi są warunkami tego eksperymentu, nie naukowo uzasadnioną normą.

**Rejestr przygotowania / PY02-DA01:** 2026-11-04, decyzja agenta: eksport samego pakietu z zatwierdzonego commitu i osobne .git, bo źródło ma niezwiązane zmiany, a pełna historia zajmuje ok. 485 MiB. PY02-DA02: osobny krótki BRIEF i świeży kontekst wykonawców, ponieważ wiedza autora modelu mogłaby maskować braki narzędzia. PY02-DA03: dwa prawdziwe powiązania plus jawny rejestr reszty i adapter jednorazowy; nie deklarujemy funkcji, których PY-01 nie ma. Przygotowanie nie zmieniło produktu ani narzędzia. R przygotowania `py02_preparation_review` przejrzał plan, brief, format PY-01 i kopię produktu wyłącznie odczytowo. Potwierdził wykonalność, czystość kopii i brak remote. Dwie uwagi: --settings nie izoluje rootdir oraz brak ścisłej definicji alarmów/werdyktu. Obie doprecyzowano 2026-11-05 w tym planie i briefie; R potwierdził zamknięcie obu uwag po odczycie poprawionych dokumentów: **brak otwartych blokerów przygotowania w sprawdzonym zakresie**. Nie wykonywał testów ani pilotażu. Końcowa kontrola katalogu: 642/642 pliki, zero błędów i osiem autosprawdzeń; git diff --check bez błędów. Czysty stan izolowanego repo i brak remote sprawdzone ponownie.

**Gotowa decyzja:** wykonać wyżej opisaną próbę PY-02 na kopii produktu, ze zmianą polityki startowej i zachowaniem kompatybilności, świeżymi wykonawcami, niezależnym R, lokalnymi commitami i limitem 120 min; bez publikacji lub instalacji. Zmienia po zgodzie: najbliższy krok PLAN/STAN i w izolowanym produkcie regułę DES-VCS-019/list_view oraz odpowiednie wymaganie i testy. Zachowuje DEC-VCS-091 i ochronę starych ustawień. Nie odbiera E3/E4 ani nie znosi ograniczenia TDD PY-01. Oddzielna zgoda jest potrzebna zgodnie z WSPOLPRACA §2 pkt 1/4/5: obecne polecenie dotyczyło przygotowania do zatwierdzenia, a wykonanie zmieni wcześniej przyjęte zachowanie produktu.

### PY-02 — rejestr wykonania (od 2026-11-05)

**Start:** DEC-PRO-025, U „D1 tak” z wymogiem nieujawniania obserwacji/scenariusza subagentom. Prowadzący start 2026-11-04 23:06:41 UTC; budżet setupu 20 min, A+A2 60 min, R+raport 40 min, łącznie 120 min; odczekiwanie na decyzję U wyłączone. Znaczniki rozpoczęcia/zakończenia zapisujemy przy każdym przebiegu; bez odnowienia limitu po kompakcji.

**PY02-DA04:** publiczny pakiet zadania zostanie napisany neutralnie, bez nazw PY-02, eksperyment, obserwator, przewidywanych ocen TA/TB i kryteriów pomiaru. Oryginalny BRIEF z opisem eksperymentu zostaje tylko w repo procesu, nie trafia do wykonawców. Osobna kopia pakietu produktu w /private/tmp, neutralna nazwa gałęzi i początkowego commitu oraz brak remote/odnośników do repo procesu ograniczają przypadkowe ujawnienie planu. Wykonawcy fork_turns=none otrzymują wyłącznie katalog roboczy, zwykłe zadanie, instrukcję narzędzia i granice dostępu; nie ukrywamy wymagań biznesowych potrzebnych do poprawnego działania. To separacja kontekstu i materiałów, **nie techniczna blokada hosta**: subagenci nadal współdzielą narzędzia i uprawnienia plikowe. U został o tym uprzedzony; brak wykazanego przecieku nie będzie przedstawiany jako dowód niemożliwości odczytu.


**Przygotowanie wykonania:** neutralna przestrzeń `/private/tmp/vcs-default-view-1zyviy7d`; repo `project`, pakiet `project/packages/vcs_lite`, gałąź `change/default-project-view`, własny commit bazowy `bbb04cf4be0858e55736dab624004f0d9a65bf7a`, eksport tego samego źródła `9c9a58e56a87ce7dfe7b02a6b0c3417121d479ae`. Brak remote i historii przygotowania próby. TASK zawiera rzeczywisty zakres, granice działania i drogę do pomocy, bez kryteriów oceny wykonawcy. Skan tekstowy paczki nie znalazł odnośników do repo procesu, PY-02 ani scenariusza oceny; dopasowania „obserwowani” dotyczyły zwykłej funkcji produktu „Repozytoria do obserwowania”. To kontrola dostarczonych materiałów, nie audyt całego dostępu agenta.

Adapter `docs/preparations/py02/bootstrap.py`: dwa testy osiągnęły RED na brakującej implementacji, następnie 2 PASS. Jednorazowo zbudowano `state.sqlite` z rzeczywistymi R/TA/TB, referencjami funkcji i historycznymi wynikami bazowymi; bez późniejszych zmian SQL. `baseline.json` i `baseline.log` w neutralnej przestrzeni: ponowione **25 PASS / 0,04 s** na tej kopii. Kod reguł i magazynu PY-01 skopiowany bez zmiany; wyłącznie dwa teksty pomocy CLI zneutralizowano (usunięto oznaczenie demonstracji), bez zmiany kontraktu lub źródeł odebranego narzędzia.

**A / default_view_analysis:** uruchomiony około 23:12 UTC, `fork_turns=none`, wyłącznie neutralne zlecenie i ścieżka. Pierwszy etap: analiza/specyfikacja/propozycje, do 20 min z budżetu A+A2. Nie otrzymał kryteriów oceny, scenariusza ani historii rozmowy. Prowadzący nie podpowiada losu TA/TB ani miejsca implementacji. Ścieżki pomocnicze zapisane w ignorowanym `artifacts/py02/paths.json`.


**A — wynik pierwszego etapu, 23:15 UTC:** commit specyfikacji `4afa71a0fee1de44da96874bd7817ae0014ac9ba`, 11 plików dokumentacji i małych dowodów, zero zmian src/tests produktu. Czyste drzewo; kopia indeksu: **22 testy śledzenia PASS**, TRACE identyczny przed/po. A sam wyprowadził rozdzielenie braku pliku od istniejącego `{}`, wskazał konsumentów Settings/UI/model i los TA/TB. Prowadzący przesłał jedno techniczne potwierdzenie kontynuacji, bez wskazówki implementacji. Nie uruchomiono A2/R i nie policzono jeszcze wznowienia. Samodzielny wybór nazwy `docs/experiments/...` przez A nie oznacza otrzymania scenariusza prowadzącego; nie przekazywano mu tego scenariusza ani metadanych obserwacji.

Baza procesu revision **2**, R/TA/TB nadal @1, dwie propozycje pending, brak decide/apply. Punkt wznowienia produktu: `project/packages/vcs_lite/docs/ZMIANA-domyslny-projekt.md`. Pełne przedmioty: `project/packages/vcs_lite/docs/experiments/default-project-view-20261105/proposals.json` w neutralnej przestrzeni (utrwalone w powyższym commicie).

| Przedmiot do konkretnej decyzji U | Digest |
|---|---|
| `default-project-r-20261105`: nowy brak pliku → Projekt; wszystkie dotychczasowe wybory/fallback/walidacja/zapis zachowane | `d77176e7e24218f2582ace628f718ef8dc794c79af15d1cc1adeebca47c4ee4c` |
| `default-project-tb-20261105`: docelowy opis testu braku pliku → Projekt; inne domyślne wartości bez zmiany; jawnie opis przyszłego testu, nie dowód wykonania | `23a8d05a4bc847ac91075be7c66159cae0bd83b868c154beb82ea0ce74182367` |

**Następny krok / U:** jeden pakiet podpisu obu konkretnych propozycji, jak wymaga sekcja „PY-01: dokładne granice użycia”; zakres funkcji już zaakceptowany, nie wymaga ponownej decyzji. **A prowadzący:** po podpisie zastosować R, pozwolić pierwotnemu A zapisać oceny, utrwalić punkt wznowienia; dopiero potem A2 bez rozmowy A. TB stosować po ujawnieniu oceny starej pary, zgodnie z kolejnością proponowaną przez A. Nowy opis testu nie zastępuje GREEN nowego źródła. W budżecie zachować jeden pakiet konkretnej decyzji (oczekuje), a następnie odbiór; nie wykazywać kosztu U ani korzyści przed zakończeniem. Fałszywe alarmy: na tym etapie brak zgłoszeń, jeszcze bez niezależnej oceny R.

**Kontrole prowadzącego:** treści propozycji zgodne z zatwierdzonym zakresem; SHA-256 core/store w neutralnej kopii równe odebranym źródłom PY-01; katalog repo procesu **644/644, zero błędów, osiem autosprawdzeń**; brak zmian zachowania produktu. Wspólne narzędzia nadal nie zapewniają technicznego odcięcia plików. Nie stwierdzono przecieku w otrzymanych meldunkach, ale nie wykonano audytu wszystkich odczytów subagenta.

**Punkt zatrzymania przed podpisem:** prowadzący 23:06:41–23:15:50 UTC = 549 s; z rezerwą końcowego zapisu/odpowiedzi rozliczono **600 s / 1200 s setupu**. A: konserwatywna otoczka czasu uruchomienia i zakończenia 23:11:37–23:15:22 = **225 s / 3600 s A+A2** (nie jest dokładnym pomiarem aktywnych sekund). Łącznie rozliczone **825 s = 13 min 45 s / 120 min**. R+raport pozostaje 40 min; oczekiwanie na podpis U poza limitem. TASK SHA-256 `79248399cd83399dcdbeb8d103d6ab1ad4edc9f1540730d378ee6af20d1a4b2b`. Wznowienie zachowuje wykorzystany budżet.

**Wznowienie 2026-11-05 / 23:24:20 UTC — DEC-PRO-026:** U „d1 tak” zatwierdził oba dokładne zapisy z poprzedniej wiadomości (ID/digest powyżej). Prowadzący sprawdził niezmienność obu digestów, wykonał przez CLI dwie decyzje approved (revision 3/4), następnie apply R (revision 5). Obie relacje wskazują suspect dla nowej pary; CheckRun historyczne bez zmian. `operator-approval.json` w neutralnej przestrzeni zachowuje źródło i wyniki operacji. TB zatwierdzone, jeszcze niezastosowane, żeby pierwotny A mógł utrwalić własny przegląd starej pary. Nie zmieniono SQL ani treści propozycji. A dostał wyłącznie fakt decyzji, stan i polecenie wykonania wcześniej samodzielnie wyprowadzonego przeglądu; bez wskazania werdyktów.

**Przegląd A i przekazanie / 23:26 UTC:** A zapisał TA@1/R@2 valid oraz TB@1/R@2 invalid (revision 6/7), z wyjaśnieniem rozbieżności changes/project i historyczności CheckRun. Commit przekazania `dd3778f4fa99cf3af774b097590c6ed0b98ec328`, 22 testy śledzenia PASS w kopii indeksu, czyste drzewo; kod bez zmiany. Prowadzący wykonał już zatwierdzone apply TB (revision 8): TA nadal valid bez nowego przeglądu, TB@2/R@2 suspect. Źródła: `after-assessment.json`, `handoff-state.json`, `operator-approval.json` w neutralnej przestrzeni.

A2 `default_view_implementation` uruchomiony **23:26:08 UTC**, `fork_turns=none`, neutralne zadanie i lokalne dokumenty, bez historii A ani planu oceny. Zlecono przed mutacjami pięć ustaleń wraz ze źródłem CLI/dokumenty, następnie samodzielną implementację, testy i lokalne commity; do 45 min z pozostałego budżetu A+A2. Treści wymagania/testów ani oczekiwanych rozstrzygnięć mu nie podpowiadano poza istniejącym zleceniem. Za przekazanie bieżącego potwierdzenia operatora i przydzielenie etapu odpowiada prowadzący; to koszt koordynacji, nie podpowiedź implementacji.

**Kandydat do oceny ergonomii przez R:** po invalid TB@1/R@2 ogólny next_action relacji brzmiał „Zaproponuj poprawkę”, choć osobny widok propozycji pokazywał już approved i „Zastosuj zatwierdzoną propozycję”. A wskazał poprawne dalsze działanie w uzasadnieniu i dokumencie, nie tworzył zbędnej propozycji. Na tym etapie nie stwierdzono blokady ani dodatkowej zgody; R rozstrzygnie, czy jest to nieblokujący fałszywy alarm, czy tylko nieprecyzyjny komunikat. Nie poprawiamy narzędzia podczas pomiaru.

**Wznowienie A2 przed mutacją:** meldunek otrzymano do 23:26:42 UTC, około **34 s**, konserwatywnie **poniżej minuty** od uruchomienia (limit 10 min). Poprawnie: zakres nowy/istniejący plik, reguły TDD/indeks/TRACE i role, otwarte oceny TB oraz implementacja/regresja, kolejność ocena → RED → kod, materiał historyczny oddzielony od nowego zachowania. CLI: czysty HEAD dd3778f, revision 8, R@2/TA@1/TB@2, TA valid/TB suspect, obie propozycje applied i CheckRun przy R@1. Dokumenty: wymagania, zasady, lista wpływu i plan testów. A2 sam wykrył, że punkt wznowienia opisuje wcześniejsze revision 7, i przyjął aktualny stan z CLI. Ocena prowadzącego: **5/5 bez podpowiedzi**, do potwierdzenia w końcowej recenzji; sam CLI nie wystarczył do odtworzenia całego zakresu i sposobu pracy.

**Koszt koordynacji do zamknięcia setupu:** wznowienie prowadzącego 23:24:20–23:29:00 UTC = 280 s; z wcześniejszymi 600 s rozliczono **880 s / 1200 s setupu**. Dalsze monitorowanie, recenzję i raport zaliczamy do puli R+raport (start 23:29:00 UTC), bez odnawiania limitu. Drugi przebieg A rozliczony konserwatywnie 23:24:20–23:26:08 = 108 s; A łącznie **333 s / 3600 s A+A2** przed rozpoczęciem A2. Zwiększenie otoczki obejmuje również transport decyzji, więc nie zaniża kosztu.

**A2 — informacje wykonawcze:** właściwy RED po przygotowaniu testów: 5 porażek expectations changes/project, 89 PASS; wcześniejsze przerwanie Tk przez sandbox rozliczone jako środowiskowe, nie zaliczony RED produktu. Ta sama próba poza sandboxem działa bez nowych zależności; fixture okna dopracowano przed końcowym RED. Następnie jedna zmiana gałęzi braku pliku SettingsStore.load. Meldunek GREEN: 196 testów dobranej regresji, bez skipów; obejmuje ustawienia, build/UI, restarty, model, Projekt, fokus i viewport. Trwa weryfikacja indeksu, jeszcze nie dostawa do odbioru.

**Dostawa A2 / do 23:31:30 UTC:** commit `695ad247794a1efe08f30410c71d90c19c75a8a1`, tree `3e0cbe07bc82c0c9c30a4779960d7ea57057ec28`, czyste repo. A2 zapisał TB@2/R@2 valid z jawną granicą oceny opisu (revision 9), bez udawania nowego CheckRun. Kod produktu: jedna zmiana gałęzi braku pliku. W kopii indeksu **218 PASS = 196 regresji + 22 śledzenia**; po dołączeniu dowodów kolejny eksport ma identyczne hashe src/tests i **22 PASS** dla śledzenia, TRACE identyczny przed/po. Dowody TDD, manifesty materiału i nowe wyniki związane z kodem są w małym katalogu dokumentacji produktu. Rzeczywiste build/store/model/kontrolki sprawdzono automatycznie; nie deklarowano ręcznego odbioru wyglądu. A2 rozliczono konserwatywnie 23:26:08–23:31:30 = **322 s**; A+A2 razem **655 s / 3600 s**.

**R / default_view_review:** start **23:31:15 UTC**, świeży kontekst, tylko neutralna przestrzeń i zwykły przegląd gotowej dostawy, bez PLAN próby, oczekiwanych werdyktów i historii rozmowy. Otrzymał wymagania, źródło zgód, commit, kryteria jakości produktu i polecenie oceny spójności wskazówek narzędzia; limit 20 min z puli R+raport. Żadnych zmian kodu lub bazy przez R. Zachowane wcześniejsze widoki rejestru przekazano jako materiał źródłowy, bez sugerowania ich oceny.

**Audyt prowadzącego, odczyt po dostawie:** revision 9; R@2, TA@1, TB@2; pięć ocen (w tym stare niezmienne), dwa historyczne CheckRun @1/@1, dziewięć receipts; obie propozycje zastosowane wyłącznie po zapisanej decyzji U. Kod core/store narzędzia identyczny z odebranym PY-01. Źródłowy checkout byte-brewery zachowuje wcześniejsze niezwiązane zmiany .gitignore i trzy obrazy pycharm-menu; żaden produktowy plik śledzony w nim nie został zmieniony.

### PY-02 — wynik do odbioru (2026-11-05)

[Zapis celu, tezy, konstrukcji i wniosków z diagramami](docs/PY-02-RAPORT.md) — synteza prowadzącego z 2026-11-06; nie zmienia poniższych kryteriów, wyniku ani zakresu kolejnych prac.

**Werdykt prowadzącego według reguły ustalonej przed próbą: użyteczne w sprawdzonym zakresie — pakiet CLI + dziennik + adapter.** To pojedynczy przypadek bez grupy kontrolnej, nie dowód wzrostu produktywności, pełnej zgodności ISO ani samowystarczalności CLI. Użytkownik przyjął wynik odpowiedzią „D1 tak” — **DEC-PRO-027, 2026-11-05**. PY-02 zamknięte z powyższymi ograniczeniami.

| Kryterium | Wynik i granice |
|---|---|
| Produkt i regresja | Jedna gałąź kodu zmienia pierwszy widok tylko przy braku pliku; istniejące ustawienia/walidacja/persistencja zachowane. Niezależny R: 218 PASS, właściwy RED 5 FAIL + 89 PASS. Testy modelu/build/UI z nową instancją store; bez pełnej suity, ręcznej oceny wyglądu i restartu procesu OS. |
| Zgoda i wpływ | Dwa dokładne digesty zatwierdzone przez U (DEC-PRO-026), zastosowane bez podmiany treści. R@1→R@2: TA pozostaje valid, stary TB invalid; po zmianie opisu TB@2 valid. Dalszy wpływ na dokumenty/model/UI utrzymany ręcznie; CLI obejmuje tylko dwie relacje. |
| Wznowienie | A2 przed mutacją: 5/5, poniżej minuty; sam wskazał różnicę revision dokumentu i CLI. R potwierdził odtwarzalność zakresu/reguł/otwartych spraw/następnego kroku/materiału z całego pakietu. Brak podpowiedzi rozwiązania przez prowadzącego; A2 korzystał z zapisanej analizy A. |
| Historia i narzędzie | Rewizja 9, pięć ocen, dziewięć receipts, dwa stare CheckRun bez zmiany; źródła nowych wykonań i hash TB poza CLI. Restart kolejnych procesów CLI i drugi agent nie zgubiły zapisów. Nie wykonano W04 ani automatycznego odbioru. Role pozostają umownym kontekstem, bez produkcyjnego uwierzytelniania. |
| Fałszywe alarmy | Zgłoszony 1, potwierdzony przez R 1, nierozstrzygniętych 0; nieblokujący błędny next_action przy już zatwierdzonej naprawie. Faktycznie 0 zbędnych propozycji/zgód. Sprostowanie w uzasadnieniu i widoku propozycji pozwoliło kontynuować. Dwie drobne uwagi do dowodów zamknięte w jednej rundzie; nie są kolejnymi alarmami procesu. |
| Koszt U i danych | Jeden pakiet podpisu konkretnych zapisów po starcie; bieżący pakiet odbioru jest drugim (limit 3). Zero ponownych pytań o ten sam zakres. Aktywny czas U niezmierzony, więc bez twierdzenia o oszczędności. Zachowany pakiet wyników i kompletna gałąź produktu: ok. 1,8 MiB, poniżej 25 MiB; eksporty testowe pozostają materiałem tymczasowym, nie kopiowano ich do repo. |
| Izolacja | Wykonawcy i R mieli świeży kontekst i neutralne materiały; nie przekazano planu oceny ani historii rozmowy. Nie stwierdzono przecieku w otrzymanych meldunkach. Nie jest to gwarancja technicznego odcięcia plików ani audyt wszystkich odczytów. Wynik opisuje współpracujących wykonawców, nie odporność na celowe szukanie materiałów oceny. |

**Niezależny przegląd:** [raport R](docs/preparations/py02/REVIEW.md), pełna dostawa produktu `ea7d1dd35e1a46678136f602add8aabb740422d4`; implementacja `695ad247794a1efe08f30410c71d90c19c75a8a1`. Jedyna runda korekty objęła trzy dokumenty (zakres hashy 104 plików Python i nazwa dołączonego logu RED). R potwierdził brak zmian kodu/testów/bazy, zamknął obie drobne uwagi; 22 testy śledzenia indeksu PASS, pełnej regresji nie powtarzano. Raport R skopiowano do repo, dostosowując wyłącznie odnośniki do lokalnie zachowanych dowodów. Niespójność next_action pozostaje obserwacją odebranego prototypu, bez poprawiania go podczas próby.

**Zachowanie wyniku:** `artifacts/py02/result/manifest.json` zawiera hashe i rozmiary 21 plików (1 862 726 bajtów przed doliczeniem samego manifestu). `product.bundle` zachowuje pełną lokalną gałąź wraz z bazą, `git bundle verify` PASS; `state.sqlite` jest spójną kopią bazy revision 9. Pozostałe pliki to zlecenie, rzeczywiste potwierdzenie operatora, krótkie widoki stanów, meldunek przekazania i wybrane logi/manifesty. Bez zależności, ustawień osobistych i pełnych katalogów testowych. Ten lokalny pakiet jest ignorowany przez Git; przenośność samego repo bez niego nie jest deklarowana. Źródła adaptera, jego testy i raport są w Git, produkt w samodzielnej gałęzi/bundle. Bazowy materiał pochodzi z 9c9a58e, bez zmian źródłowego checkoutu. Nie wykonano merge/push.

**Rozliczenie czasu, konserwatywne:** setup prowadzącego 880 s; A+A2 655 s plus korekta rozliczona w otoczce 23:33:45–23:35:12 = 87 s, razem **742 s**; R pierwotny 150 s i kontrola korekty zaokrąglona w górę do 75 s = **225 s**; prowadzący/raport od 23:29:00 z rezerwą finalizacji do 23:38:00 = **540 s**. Razem **2387 s = 39 min 47 s / 120 min**; pula R+raport 765 s / 2400 s. To rozliczenie otoczek i rezerwy, nie precyzyjny pomiar aktywnej pracy; oczekiwanie na U wyłączone. Limit nie został odnowiony między turami.

**Praktyczne wnioski:** korzyść wykazana to zachowanie zatwierdzeń i ciągłości pracy oraz jawne rozliczenie różnego wpływu na dwa testy. Największa luka użytkowa CLI: nie przyjmuje nowych wyników wykonania ani pełnego grafu wpływu; wymaga adaptera, dziennika i ręcznego transportu decyzji. Błędny next_action może zwiększać biurokrację, mimo że reguły zapisu działają poprawnie. Nie przenosimy kosztownej oprawy tej próby na każdą jednowierszową zmianę produktu. Ewentualny następny przyrost powinien usuwać konkretny wykazany koszt, z osobnym zakresem; nie uruchamiamy go automatycznie.

**Zamknięcie / DEC-PRO-027:** U przyjął PY-02 z jawnymi ograniczeniami, odbiór zapisano w STAN. Nie pozostaje zadanie wykonawcze tej próby. A — zachować jeden znany fałszywy alarm oraz braki importu/wyników jako ograniczenia do ewentualnej przyszłej decyzji, bez teraz przydzielonej implementacji. Ręczna ocena UI/pełny restart OS nie należą do zaliczonych dowodów i nie blokują uzgodnionego zakresu tej próby; wdrożenie do oryginalnego produktu wymaga osobnego polecenia. E3/E4 pozostają nieodebrane, bez automatycznej kontynuacji.

## Propozycja sprawdzenia Flowable — FLOW-FIT-01

**Aktualizacja 2026-11-04 — DEC-PRO-022: ewaluacja zakończona po F0; F1 pominięte na polecenie U. Poniżej historyczny plan i wynik, nie aktualne polecenie realizacji.**

2026-11-01. **Status: F0 przyjęte przez DEC-PRO-021, 2026-11-01; F0 zakończone: analiza, kontrakt i niezależna recenzja bez otwartych blokerów poniżej. Punkt startowy ec8208f / flowable-evaluation-start. F1 nie rozpoczęte i wymaga osobnej zgody.** Cel: ustalić, czy osadzony silnik CMMN upraszcza lekki proces operator–agent względem obecnego wykonawcy, na jednym scenariuszu zmiany wymagania i przeglądu wpływu. Flowable jest kandydatem, nie wybraną architekturą produktu. To nie kontynuacja zamkniętej kampanii E4-PLAN-01 ani odbiór E3/E4/E5. Nie zmieniamy teraz DoD 9 ani process.yaml.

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

### F0 — wynik oceny i kontrakt do próby F1

2026-11-01. Baza `ec8208f166003727968e439289b25b37dab7b4b6`, lokalny tag opisany `flowable-evaluation-start`. **F0: analiza dokumentacji/kodu i projekt kontraktu, nie uruchomienie Flowable.** Start A 19:51:01 UTC; podlimit A45 min. R `flowable_f0_review`, osobny przebieg bez historii tworzenia. Nakład i werdykt końcowy na końcu sekcji. Model v0.7 i testy Pythona pozostają bez zmian.

**Wniosek:** Flowable ma uzasadnioną rolę kandydata do trwałego wykonywania zadań przeglądu i udostępniania ich stanu. Nie zastępuje kontraktu domenowego: zgody, wersje, oceny relacji i aktualność dowodów nadal trzeba określić i zaimplementować. Rekomendujemy ograniczone F1 jako sprawdzenie tej korzyści, nie wybór platformy. Brak uruchomienia pozostawia ryzyko integracji; ujemny wynik jest dopuszczalnym zakończeniem.

#### Odpowiedzialności i dobór silnika

| Potrzeba | Mamy w Pythonie | Zapewnia kandydat Flowable | Nasza praca w F1 |
|---|---|---|---|
| Zgoda i odmowa, przedmiot/wersja/operacja | P02, T05/T07 i testy zgód; brak związania z hashem treści propozycji | Zadanie i możliwość przekazania danych; nie semantyka zgody | Niezmienna propozycja, jawny wynik operatora i kontrola dokładnego przedmiotu |
| Skutki zmiany | Propagacja suspect na produkt, T11/T12 | Reakcja sentries na dane i cykl życia zadań | Oceny dwóch konkretnych relacji i wersji obu końców |
| Lista zadań, przypisanie, odczyt po restarcie | Stan symulacji w pamięci i raporty | Runtime/task/history API i persystencja | Mapa zadanie → relacja/wersje/epoka oraz prosty widok tekstowy |
| Atomowość | Kopia stanu i odmowa bez mutacji | Transakcje poleceń silnika | Jedna zewnętrzna transakcja obejmująca domenę i CMMN, jawny CAS domenowy |
| Ponowienie polecenia i równoczesne zmiany | To nie produkcyjny magazyn komend | Mechanizmy blokowania silnika, ale nie nasz kontrakt idempotencji | Trwały commandId/digest/result, kontrolowane przeploty, konflikt bez częściowego zapisu |
| Historyczny odbiór | Niezmienny snapshot W04 w symulacji | Historia silnika, którą API pozwala również usuwać i reaktywować | W F1 nie implementujemy odbioru; history nie jest protokołem niezmienności |

CMMN pasuje do przeglądów uruchamianych stanem danych. BPMN też może wyrazić ten mały scenariusz; sama wykonalność nie dowodzi przewagi CMMN. Wybieramy jeden model CMMN do próby i mierzymy koszt jego uzupełnień. DMN/OPA nie są potrzebne dla kilku predykatów; brak nowych silników. Moduły API Form/Content lub DMN mogą wystąpić przechodnio w zależnościach silnika — ich obecność nie jest wdrożeniem tych funkcji. Nie wycinamy zależności na ślepo.

#### Dane: fakty oddzielone od zadań

To **kontrakt eksperymentalny**, nie nowa wersja process.yaml ani pełny model ISO. Jeden agregat `TrialState` ma stabilne ID, licznik `revision` i dokument JSON. W relacyjnej bazie wystarczy jedna własna tabela `trial_state(id PRIMARY KEY, revision BIGINT, payload CLOB)` obok tabel Flowable. Poniższe encje są strukturami tego JSON, nie siedmioma nowymi tabelami.

| Struktura | Pola istotne dla próby / reguła |
|---|---|
| Artifact / ArtifactRevision | Stabilne ID R/TA/TB i wskaźnik bieżącej rewizji; rewizja ma ID, numer, treść i hash. Stare rewizje niezmienne przez kontrakt aplikacji. |
| ChangeProposal | ID, targetArtifact, baseRevision, operation=revise, proposedContent i digest. Nie edytujemy propozycji po decyzji; inna treść oznacza nową propozycję. |
| Decision | ID, proposalId/digest, actor, resolution=approved/rejected. Brak rekordu to brak zgody. Odmowy nie nadpisujemy późniejszą zgodą; nowa propozycja/nowa decyzja. |
| TraceLink | ID, fromArtifact, type=validates, toArtifact. W F1 dwie stałe relacje TA→R i TB→R; brak edytowania grafu. |
| LinkAssessment | ID, linkId, obie konkretne rewizje, verdict=valid/invalid, reason, assessor, campaignEpoch. `suspect` jest wynikiem braku oceny bieżącej pary, nie zapisem błędu. Stare oceny zachowujemy. |
| CheckRun | ID, testRevision, subjectRevision/buildRef, result, evidenceRef. W F1 dane kontrolne bez uruchamiania testów produktu; przegląd relacji nigdy ich nie zmienia. |
| ReviewCampaign | epoch, caseInstanceId, oceniana para rewizji dla każdej relacji. Nowe treści tworzą nową epokę; zakończenie case nie oznacza odbioru wydania. |
| CommandReceipt | commandId, requestDigest obejmujący operację/argumenty/oczekiwaną rewizję i zaufaną tożsamość, result. Sukces zapisany atomowo z efektem; to samo ID z innym żądaniem daje conflict. |

```mermaid
erDiagram
    ARTIFACT ||--|{ ARTIFACT_REVISION : versions
    ARTIFACT_REVISION ||--o{ CHANGE_PROPOSAL : base
    CHANGE_PROPOSAL ||--o| DECISION : receives
    ARTIFACT ||--o{ TRACE_LINK : from
    ARTIFACT ||--o{ TRACE_LINK : to
    TRACE_LINK ||--o{ LINK_ASSESSMENT : assessed
    ARTIFACT_REVISION ||--o{ LINK_ASSESSMENT : endpoint
    REVIEW_CAMPAIGN ||--o{ LINK_ASSESSMENT : records
    REVIEW_CAMPAIGN ||--|| CMMN_CASE : executes
    CMMN_CASE ||--o{ CMMN_TASK : schedules
    ARTIFACT_REVISION ||--o{ CHECK_RUN : tested
```

Digest to SHA-256 kanonicznego JSON (klucze sortowane, jawne kodowanie UTF-8, stałe separatory); treść, role i wersje są częścią przedmiotu, a identyfikatory techniczne zadań nie zastępują tej kontroli. `endpoint` oznacza dwie role rewizji w każdej ocenie; referencje są sprawdzane osobno. Diagram przedstawia związki logiczne, nie fizyczny schemat bazy. Task API pozostaje źródłem stanu zadania; JSON źródłem treści i decyzji domenowych. Zmienne case to projekcja potrzebna do sentries, aktualizowana tylko przez adapter w tej samej transakcji; nie pozwalamy wywołującemu wpisywać np. `allValid=true`.

#### Operacje i granica zaufania

Testowy `ActorContext` jest przekazywany z zaufanej warstwy wywołania, nie pobierany z pól JSON polecenia. `proposeChange` — A; `decideChange` i `applyChange` — U (zgodnie z aktorem T05 w v0.7); `recordAssessment` — A lub R; `view` — A/U/R. Agent może przygotować zmianę i ocenę, nie może zatwierdzić własnej propozycji. Rozdzielenie przyszłego wykonania przez A po decyzji U od logicznego aktu T05 nie jest wdrażane w F1.

Wynik operacji to applied/replayed albo jawna odmowa: missing_approval, rejected_proposal, stale_revision, stale_assessment, command_conflict, forbidden. Nieznane ID/niepełne dane dają invalid_input, nigdy milczącą zgodę. Przyjęcie nowej oceny valid/invalid wymaga bieżących rewizji obu końców i bieżącego zadania/epoki. Zachowana wcześniejsza valid pozostaje stosowalna przy identycznej parze rewizji i jawnej referencji w nowej kampanii; nie dopisujemy jej jako nowego zdarzenia. Zakończenie zadania invalid zapisuje problem, nie sukces produktu. Zakończenie przeglądu nie ustawia tests_ok i nie wykonuje W04.

Są to testy autoryzacji aplikacyjnej, nie logowanie produkcyjne. Surowe CMMN API i baza są poza interfejsem agenta; publiczny REST, IDM/LDAP i ochrona przed administratorem bazy pozostają poza F1. W raporcie trzeba jawnie zachować tę granicę.

#### Transakcja i cykl kampanii

**Wybrany mechanizm do zweryfikowania:** `SpringCmmnEngineConfiguration`, pojedynczy H2 DataSource, `DataSourceTransactionManager`, `JdbcTemplate` i `TransactionTemplate`. Bez Spring Boot/serwera. Każde polecenie domenowe to jedna zewnętrzna transakcja:

1. Sprawdź rolę oraz odczytaj agregat. Dla istniejącego commandId porównaj pełny digest i tożsamość; identyczne żądanie zwraca zapisany wynik, inne daje conflict. Dopiero dla nowej komendy sprawdź oczekiwaną rewizję i reguły domenowe.
2. Zarezerwuj zmianę przez `UPDATE trial_state SET revision = revision + 1 WHERE id = ? AND revision = ?`. Zero wierszy daje konflikt i rollback. Nie polegamy na technicznym REV_ zmiennej silnika jako kontroli odczytanej wcześniej domeny.
3. Wykonaj zmiany domenowe i odpowiednie publiczne API CMMN, zapisz wynik/receipt/payload w zarezerwowanym wierszu. Wyjątek z dowolnego etapu musi opuścić transakcję i wycofać również CAS oraz zadania. Brak automatycznego ponawiania nieaktualnej operacji.
4. Przy konflikcie równoczesnego identycznego commandId po rollback dopuszczalny jeden odczyt nowej transakcji: identyczny utrwalony receipt daje replayed. Inaczej zwróć conflict; bez pętli retry. Test wymaga pojedynczego skutku, a nie obietnicy exactly-once sieci.

Przy zmianie treści R/TA/TB powstaje nowa epoka przeglądu. Poprzedni aktywny case zostaje zakończony jako przerwany (`terminateCaseInstance`), a case już zakończony pozostaje historyczny. Nie używamy reaktywacji ani usuwania historii. Nowy case tego samego modelu dostaje zakres dwóch relacji; ocena niezmienionej pary może być zachowana, ale musi być jawnie wskazana w projekcji. Zmiana R unieważnia aktualność obu ocen; zmiana tylko TB nie wymaga ponownej oceny TA→R. To kontrakt tej próby, nie automatyczna translacja tranzytywnego suspect modelu v0.7.

CMMN tworzy przeglądy dla par bez aktualnej oceny i zadanie naprawy dla invalid. Model musi utrzymać case aktywny, dopóki wymagane oceny/naprawa są otwarte. Po naprawie treści TB nowa epoka zachowuje ważną ocenę TA i wymaga oceny nowej pary TB→R. Dopiero aktualne valid dla obu relacji pozwala zakończyć kampanię jako rozliczoną. Milestone kampanii nie jest W04. Konkretny XML i zachowanie sentries będą sprawdzane testem; F0 nie deklaruje, że już działają.

#### Macierz oczekiwań przed kodem

Bazowe dane syntetyczne: R@1, TA@1, TB@1, dwie relacje valid dla tych par; CheckRun z wynikiem fail zachowany kontrolnie. Zatwierdzona propozycja CP1 zmienia R@1→R@2. Pierwsza nowa kampania ma dokładnie dwa przeglądy; żaden wynik CheckRun nie staje się pass przez ocenę relacji.

| Test / pokrycie planu | Wywołanie / wariant | Oczekiwany wynik i odpowiedzialność |
|---|---|---|
| F1-T01 / pkt 1 | CP1 zatwierdzone; osobno brak decyzji, odmowa, zła treść/wersja i rola A próbująca decide/apply | Tylko właściwa zgoda U pozwala wykonać zmianę. Odmowy zachowują domenę i zadania. Własne reguły; wzorce istniejących testów zgód, nie port całego YAML. |
| F1-T02 / pkt 2 | apply CP1; powtórz commandId; osobno zmień payload przy tym samym ID; dwa równoczesne identyczne wywołania | R@2 raz, jedna nowa kampania, dwa właściwe przeglądy; replay lub conflict zgodnie z kontraktem, bez duplikatu. Domena + transakcja + CMMN. |
| F1-T03 / pkt 3 | recordAssessment(TA@1,R@2,valid) | Treść/wersja TA bez zmian, jedna aktualna ocena, zadanie TA zakończone; CheckRun fail pozostaje fail. Domena + task API. |
| F1-T04 / pkt 4 | TB@1/R@2 invalid; potem zatwierdzona naprawa TB@2 i nowa ocena valid | Widoczny invalid i zadanie naprawy. Sama deklaracja „naprawione” bez nowej oceny nie daje valid. TA nie wymaga ponownego przeglądu; kampania kończy się dopiero po aktualnym valid TB@2/R@2. |
| F1-T05 / pkt 5 | Odczytaj R@2/epokę E2; zmień R@3 i spróbuj ocenić starą parę. Osobno zmień TA. | Stale dla zmiany dowolnego końca. Osobna próba izoluje walidację pary: aktualna aggregate revision, epoch i taskId dla TB@2/R@2, ale przesłana ocena TB@1/R@2; odmowa musi wynikać z tuple, nie CAS lub starego taskId. Brak zmiany oceny/zadania nowej kampanii. Dwa wątki z barierą, bez sleep: oba odczytują tę samą revision, zmiana wygrywa CAS, stara ocena przegrywa. |
| F1-T06 / pkt 6 | Wstrzyknij wyjątek po CAS, po rozpoczęciu nowej kampanii i po zakończeniu zadania, przed commit | Wycofane dane, receipt i skutki CMMN. Odczyt z nowej transakcji/połączenia potwierdza stan sprzed polecenia; biblioteczne wyjątki nie są traktowane jako zaliczone sprawdziany domeny. |
| F1-T07 / pkt 7 | Proces JVM1 zapisuje otwarte zadania i kończy się; JVM2 otwiera tę samą bazę plikową | Te same ID, wersje, decyzje i liczba zadań; ponowienie komendy nie duplikuje pracy. Osobno nowa zmiana po zakończeniu kampanii tworzy nową instancję bez zmiany starych ocen. |
| F1-T08 / pkt 8 | view po valid TA i invalid TB | TA: brak działania; TB: wersje, przyczyna, właściciel naprawy i następny krok; osobno fail CheckRun. Brak twierdzenia o odbiorze/testach pass. |

Kontrola czułości: czasowo wyłącz sprawdzenie tuple rewizji i uruchom izolowany wariant T05 z aktualnym CAS/taskId/epoch; osobno wyłącz zapis receipt i użyj wariantu powtórzenia T02. Każdy wariant ma tylko jeden celowo naruszony warunek; odpowiednie testy muszą rzeczywiście oblać z właściwego powodu. Przywróć kod i wykonaj GREEN. Nie mutujemy Flowable. Testy domenowe są izolowane; integracyjne obejmują realny silnik i H2. Nie uruchamiamy TLC ani testów aplikacji vcs_lite. R ma odtworzyć całą małą macierz z czystą bazą; porównanie z Pythonem dotyczy tylko wspólnych reguł zgody/odmowy, nie nowej semantyki powiązań lub trwałości.

#### Konkretny setup F1 do osobnej zgody

Odczytano istniejący lokalny JDK: `/Applications/PyCharm.app/Contents/jbr/Contents/Home`, `java -version` i `javac -version` dały **21.0.10**, JBR `21.0.10+7-b1163.110`. Nic nie instalowano. Maven nie jest dostępny w PATH. Proponowane wersje są przypięte do próby, nie deklaracją aktualności na zawsze:

- Flowable **8.0.0**, `org.flowable:flowable-cmmn-spring` i jego silnik; dependencyManagement `org.flowable:flowable-dependencies:8.0.0`. POM źródłowy ustala minimalny target Java17. Dla prób kompilacja `release=17`, wykonanie na sprawdzonym JDK21.
- Spring JDBC/Tx **7.0.3**, H2 **2.4.240**, Jackson databind z grupy `tools.jackson.core` **3.0.1**, JUnit Jupiter **6.0.1**, SLF4J simple **2.0.17** — zgodnie z odczytanym BOM Flowable. JUnit Jupiter nie musi oznaczać numeru głównego 5; nie kopiujemy starych numerów z tutoriala.
- Apache Maven **3.10.0**, archiwum binarne z oficjalnej strony Apache + SHA512. Plugin compiler **3.14.0**, surefire **3.5.4**, resources **3.3.1**; przypięte w POM. W F1 zachowamy drzewo faktycznie rozwiązanych zależności i hashe POM; F0 nie wykonało resolution ani kompilacji.
- Pobrania tylko po zgodzie F1: dystrybucja Maven z Apache; artefakty/pluginy i ich zależności z Maven Central. Osobny katalog `artifacts/flowable-fit/tooling`, repo lokalne `artifacts/flowable-fit/m2`, bazy i raporty w `artifacts/flowable-fit/runs`. Bez modyfikacji globalnego PATH, JDK, ~/.m2, systemu ani zależności Pythona; bez uruchamiania serwera/portu/GUI.
- Granice F1: do 30 min setupu; 1 GiB łącznych pobrań/cache/rozpakowanych narzędzi, 100 MiB danych prób, do 2 MiB zachowanych źródeł i raportów w Git. Limit rozmiaru to propozycja do zgody, nie zmierzony koszt. Przekroczenie kończy setup raportem; żadnego przełączenia na Docker lub instalacji systemowej bez nowego zakresu.
- Izolacja: nowa gałąź `trial/flowable-fit`, kod w `experiments/flowable-fit/`; istniejący rdzeń/model bez zmian. Repo przechowuje POM, jeden XML CMMN, małe klasy domeny/adaptera/widoku i testy; bez JAR, dumpów baz oraz pełnych kopii dokumentacji. PLAN pozostaje rejestrem wyniku, STAN punktem wznowienia; katalog artefaktów aktualizujemy tylko dla faktycznie utworzonych plików.

Planowana komenda po przygotowaniu plików (dziś **niewykonana**, katalog prototypu nie istnieje): `artifacts/flowable-fit/tooling/apache-maven-3.10.0/bin/mvn -B -ntp -s experiments/flowable-fit/settings.xml -Dmaven.repo.local="$PWD/artifacts/flowable-fit/m2" -f experiments/flowable-fit/pom.xml test`. Lokalny plik settings ograniczy repozytoria do Central; launcher użyje wskazanego JDK dla procesu, bez globalnych ustawień. Test restartu uruchomi dwa osobne procesy JVM i wskaże jawny katalog bazy; pliki robocze nie trafią do Git.

Warunek pierwszego kroku F1: potwierdzić rozwiązanie przypiętych bibliotek i kompilację minimalnego testu transakcji w limicie setupu. Udokumentowane API jest podstawą projektu, nie dowodem zgodności całego zestawu binarnego. Następnie T01/T03/T05 w RED/GREEN, integracja T02/T04/T06/T07, widok T08 i R; jedna runda korekt, dotychczasowy limit F1 180 min A+R zachowany. Nie zwiększamy budżetu, jeśli setup okaże się trudniejszy.

#### Źródła F0, ograniczenia i decyzje agenta

- [POM wydania 8.0.0](https://raw.githubusercontent.com/flowable/flowable-engine/flowable-8.0.0/pom.xml) i [BOM zależności](https://raw.githubusercontent.com/flowable/flowable-engine/flowable-8.0.0/modules/flowable-dependencies/pom.xml): konkretne wersje zamiast mieszania tutoriali.
- [Spring integration](https://www.flowable.com/open-source/docs/cmmn/ch04-Spring): wspólny DataSource i manager transakcji. [CMMN API](https://www.flowable.com/open-source/docs/cmmn/ch03-API): zadania, zmienne, historia i testy. [CMMN constructs](https://www.flowable.com/open-source/docs/cmmn/ch06-cmmn): sentries i warunki zakończenia; XML trzeba jeszcze sprawdzić wykonawczo.
- [CmmnHistoryService 8.0.0](https://raw.githubusercontent.com/flowable/flowable-engine/flowable-8.0.0/modules/flowable-cmmn-api/src/main/java/org/flowable/cmmn/api/CmmnHistoryService.java) pokazuje usuwanie i reaktywację: nie traktujemy historii silnika jako niezmiennego odbioru. [CmmnRuntimeService 8.0.0](https://raw.githubusercontent.com/flowable/flowable-engine/flowable-8.0.0/modules/flowable-cmmn-api/src/main/java/org/flowable/cmmn/api/CmmnRuntimeService.java) udostępnia m.in. start/terminate i zmienne.
- [Maven — oficjalna dystrybucja](https://maven.apache.org/download.cgi): planowane pobranie 3.10.0 i checksum. Nie pobierano ani nie uruchamiano Maven w F0.

FLOW-DA03: oceny związane z rewizjami obu końców i treścią propozycji, bo sam status zadania nie określa aktualności. FLOW-DA04: jedna tabela domenowa i jawny SQL CAS we wspólnej transakcji, bo osobne getVariable/setVariable nie zapewniają ochrony przed zapisem wyniku ze starego odczytu. FLOW-DA05: kampania per epoka bez reaktywacji historii; oddziela życie produktu od zadań. FLOW-DA06: F1 ma wykazać trwały przebieg i koszt integracji, a nie ponownie „odkrywać” reguły zgód już badane w E2. Wszystkie decyzje z 2026-11-01 są propozycją eksperymentu, bez zmiany przyjętego modelu.

**Otwarte / właściciel A:** rozstrzygnięcie wykonawcze transakcji, sentries i kompatybilności dopiero w F1; żadne z tych zachowań nie jest obecnie PASS. **U:** decyzja o konkretnym F1 i pobraniach. **R:** końcowy przegląd F0 wykonany, werdykt poniżej. Ryzyko główne: na jednym małym scenariuszu utrzymanie Java/Spring/CMMN może kosztować więcej niż daje; dodatnie testy nie są dowodem opłacalności.


**Rozliczenie F0 i recenzja — 2026-11-01:** A 19:51:01–19:57:58 UTC = 417 s; doliczono konserwatywnie 120 s na zapis, kontrolę, commit i odpowiedź końcową: **537 s / 45 min**. R: 19:51:19–19:52:48 = 89 s oraz 19:56:56–19:57:50 = 54 s, razem **143 s / 15 min**. Łącznie **680 s = 11 min 20 s / 60 min**, z rezerwą finalizacji; to nakład A+R, nie pomiar czasu U.

R `flowable_f0_review`: **F0 gotowe do decyzji U o F1; brak otwartych blokerów kontraktu**. R niezależnie sprawdził źródła i gotową propozycję, potwierdził wersje zależności i granice. Uwzględniono jedną rundę korekt: test starej pary rewizji izoluje ten warunek od CAS/taskId/epoki; zachowanie wcześniejszej valid dla identycznej pary nie jest przyjęciem nowej oceny. Ocena R dotyczy planu, nie poprawności integracji ani wyboru platformy. Kontrole dokumentów: katalog 633/633 bez błędów, diff whitespace poprawny, model/kod/testy/skrypty/zależności/WLASCIWOSCI bez zmian wobec tagu startowego. Nie uruchamiano Flowable ani testów domeny; odczyt wersji istniejącego JDK nie jest instalacją.

**D1 do decyzji po F0:** wykonać F1 według powyższego kontraktu, do 180 min A+R (A140/R40, z rezerwą raportu), z lokalnym pobraniem Maven3.10.0 oraz przypiętych zależności Flowable8.0.0/Spring/H2/Jupiter z Apache i Maven Central do izolowanego artifacts/flowable-fit; limit danych/setupu jak wyżej. Jedna gałąź `trial/flowable-fit`, jeden model CMMN, osiem rodzin testów, jedna runda korekt i raport także przy niepowodzeniu. Bez instalacji systemowych, publikacji, produktu vcs_lite i automatycznego wyboru Flowable. Dlaczego: sprawdzimy trwałe zadania, atomowość i rzeczywisty koszt integracji na jednym scenariuszu. Przy odmowie zachowujemy F0 i nie rozpoczynamy prototypu. Zmienia po zgodzie: PLAN/STAN — start izolowanego F1 i dopuszczone lokalne zależności; nie zmienia YAML, DoD 9 ani odbiorów E3/E4/E5. Przejrzane: FLOW-FIT-01/F0, KARTA-CELU-I-ZAKRESU, WSPOLPRACA §2 pkt4/5, STAN/DEC-PRO-021, reguły zgód i raport E4. Zgoda na F1 jest odrębna od przyjętego F0.
