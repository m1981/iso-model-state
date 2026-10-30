# E3 — wykonanie kontroli wstępnej i punkt decyzji

2026-10-29. Wykonanie polecenia U zapisania kryteriów i kontynuacji E3. **Etap pozostaje nieukończony.** Zapisano [E3-AC01–09](../../E3-KRYTERIA-ODBIORU.md), przygotowano [mapowanie pełnych 28 przejść](../../E3-05-MAPOWANIE.md), uruchomiono istniejące narzędzia i zbadano semantykę zobowiązań postępu. Model v0.7, przyjęte L/F i generator nie zostały zmienione.

## Wykonane sprawdzenia

| Sprawdzenie | Rzeczywisty wynik | Granica wniosku |
|---|---|---|
| `scripts/check_model.py` | 413 sprawdzeń OK; 28 przejść, 8 produktów, 2 wydania | Spójność strukturalna, nie dowód S/L |
| `tests/test_tlc.py` | 8 passed, 2.72 s | Sprawność istniejącego runnera i rozróżnianie wyników, nie nowe badanie całego procesu |
| Istniejący korpus osiągalności | Wszystkie 28 przejść wykonane; 7 scenariuszy completed; brak boundary | Skończone świadki w Pythonie, `exhaustive=false` |
| WIT1–WIT5 | Odpowiednio 29, 33, 54, 13 i 40 kroków | Ponowne wykonanie istniejących scenariuszy; bez ponownego podpisu U |
| Próby L2/L3/L5 | Wszystkie asercje odtworzone przez autora, drugiego R i A | Asercje potwierdzają niepożądane zachowania; PASS skryptu nie oznacza spełnienia L |
| Oryginalne bounds | Każda rosnąca rodzina jawnie trafia na limit 3 pytań | Granica eksploracji nie naprawia reguły procesu |
| Niezależna kontrola `pending` | 51 kroków prefiksu i 3 rundy wydań; T11 wyłączone przez W06 trzy razy | Uzasadnia przesłankę propozycji; nie dowodzi nieskończonego przebiegu |

W L2 nowe pilniejsze pytania mogą stale wyprzedzać starsze. W L3 odmowa zmiany nie usuwa podejrzenia produktu z wycofaną zależnością. W L5 recenzent może ciągle odsyłać gotowe wydanie. Szczegóły i odrębne argumenty przedłużania skończonych prób: [raport R](REPORT.md). Rejestry pytań w tych rodzinach rosną; nie przedstawiamy ich jako cykli pełnego stanu ani kontrprzykładów TLC. Ścisły cykl W01/W03 sam nie spełnia obowiązku P00; raport uwzględnia tę różnicę.

[Drugi przegląd L/F](SECOND-REVIEW.md) potwierdził gotowość D1. [Niezależny przegląd mapowania](MAPPING-REVIEW.md) nie znalazł blokerów mapowania i dodatkowo odtworzył nowy przykład: 39 kroków i 7 oczekiwanych odmów. Osobna wyrocznia pełnego translatora pozostaje do przygotowania.

## Decyzja i następny krok

Jedyną propozycją do podpisu jest [PROPOSAL.md](PROPOSAL.md): warunkowe L2/L3/L5 i dokładne przypisanie F, z zachowaniem odmów, bezpieczeństwa, L1 i L4. To zmiana przyjętych gwarancji, więc wymaga U zgodnie z WSPOLPRACA §2 pkt 1/3. Nie jest odbiorem E3. Odmowa pozostawia negatywny wynik i wymaga innego rozstrzygnięcia; nie daje prawa do przemilczenia problemu.

Po decyzji: A zapisuje rozstrzygnięcie i zmienia tylko zatwierdzony zakres; następnie niezależne oczekiwania, TDD pełnej relacji według mapowania, eksploracja S/L, mutanty, OBS i końcowy R. Nie tworzymy nowego etapu poza E3. Bieżący stan i właściciele spraw pozostają w [STAN](../../STAN.md).

## Odtworzenie

Z katalogu repozytorium, z istniejącym środowiskiem `.venv`; pierwszy katalog wyjściowy musi być nowy:

```sh
.venv/bin/python scripts/check_model.py
.venv/bin/python -m pytest tests/test_tlc.py -q
.venv/bin/python docs/preparations/e3-05/review.py --output /tmp/e3-lf-reproduction
.venv/bin/python docs/preparations/e3-05/independent_checks.py --traces /tmp/e3-lf-reproduction
.venv/bin/python docs/preparations/e3-05/pending_check.py --output /tmp/e3-lf-reproduction/pending_results.json
.venv/bin/python docs/preparations/e3-05/mapping_review.py --output /tmp/e3-lf-reproduction/mapping_result.json
```

TLC korzysta z wcześniej zatwierdzonego JAR 1.7.4 i Javy wskazanej w `tests/test_tlc.py`; w sandboxie wymaga dopuszczenia lokalnego RMI. Nie instalowano narzędzi. Korpus świadków można odtworzyć przez `isomodel.exploration.reachability_report(load_model('model/process.yaml'))`.

[manifest.json](manifest.json) przypina źródła i archiwum. `evidence.json.gz` to skompresowany JSON: pełne ślady i records autora, wyniki samodzielnych kontroli drugiego R, pełny wynik osiągalności i dwa logi. Zachowane wyniki pochodzą z ponowienia przez A wersji skryptów przeniesionych do repo; zmieniono wyłącznie lokalizację wejść/wyjść na parametry. Materiał zawiera fikcyjne dowody `simulation=true`; nie są zgodami operatora.

Kontrola bajtów i źródeł: rozpakować przez `gzip.decompress`, odczytać JSON i porównać SHA-256 według manifestu. Rozbieżność po przyszłej zmianie modelu oznacza starszą migawkę dowodową, a nie automatycznie nowy wynik.
