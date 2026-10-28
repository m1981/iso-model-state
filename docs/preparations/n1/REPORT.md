# N1 — orientacja w dokumentach i katalog artefaktów

Data: 2026-10-28. Status: **N1 wykonane i zweryfikowane; CA-MI-01–03 zamknięte**. Nie jest to odbiór całego pakietu N1–N3. Zakres: CA-MI-01–03. Podstawa: DEC-PRO-014/015, tag `n1-n3-start` (51a3863). N2 i N3 nie rozpoczęto; odbiór całego pakietu następuje po N3.

## Wynik dla operatora

[README](../../../README.md) prowadzi do [katalogu](../../KATALOG.md), aktualnego punktu wznowienia i planu. [Rejestr artefaktów](../../registers/artifacts.yaml) zawiera dokładne listy plików w 48 grupach. Rozróżnia moc, status, przedmiot/wersję, opiekuna katalogowania i ewentualnego następcę. To lokalny indeks opisowy, nie dodatkowy automat ani wdrożenie CLI.

- **CA-MI-01:** U przyjął rozstrzygnięcie „D1: tak” (DEC-PRO-015). PROMPT jest instrukcją pochodną; README, informative/README i WSPOLPRACA odsyłają do jednej klasyfikacji w katalogu. Przyjęte rozstrzygnięcie zachowano w [authority-proposal.md](authority-proposal.md).
- **CA-MI-02:** README oddziela wynik testów od odebranego E2; STAN ma bieżące wejście, nawigację do decyzji/spraw otwartych i oznaczenie historii. Nie przepisano raportów dawnych badań, w tym historycznej treści E2 oczekującej na odbiór pod istniejącą adnotacją DEC-PRO-012.
- **CA-MI-03:** zakres katalogu obejmuje śledzone i nieignorowane nieśledzone pliki. Datowane dowody są grupowane, a nie uznawane za bieżące uruchomienia. Nowe pliki N1 są jawnie pracą roboczą; stan Git wylicza kontrola. Brak klasyfikacji nowego pliku nie jest ukrywany wzorcem obejmującym cały katalog.

Bieżące statusy działań i ich dowody zamknięcia: [rejestr pakietu](../../registers/n1-n3-changes.yaml). Nie zamykamy CA-MI-04–06 dotyczących N2/N3.

## Weryfikacja autora

1. `.venv/bin/python docs/preparations/n1/check_catalog.py` — inwentarz i metadane; wynik w [catalog-check.json](catalog-check.json). Przy przygotowaniu końcowego przeglądu: 581 śledzonych + 7 nieśledzonych = 588 plików, 48 grup, zero błędów i brak nierozstrzygniętej klasyfikacji mocy. Liczby opisują moment kontroli; po commitowaniu zmieni się licznik tracked/untracked, nie liczba sklasyfikowanych plików.
2. Osiem kontroli samego audytora: poprawny zestaw, nowy plik, brak pliku, podwójne przypisanie, podwójne ID grupy, błędna klasyfikacja, brak następcy, wpis poza inwentarzem.
3. Próba integracyjna: utworzono własny tymczasowy plik `docs/preparations/n1/UNREGISTERED-N1-CONTROL.txt`; kontrola dała kod 1 i wskazała dokładnie ten brak. Plik usunięto po próbie, następna kontrola przechodzi. Nie zmieniano danych użytkownika.
4. Sprawdzono istnienie celów 115 lokalnych odnośników w zmienianych punktach wejścia, katalogu, rozstrzygnięciu i planie przyrostu. Nie jest to walidacja wszystkich kotwic i zewnętrznych źródeł repozytorium.
5. `.venv/bin/python scripts/check_model.py` — 413 kontroli spójności OK. Nie jest dowodem G/S/L ani aktualnym wykonaniem 514 testów.
6. `git diff --check` — bez błędów. Porównanie do `n1-n3-start`: model, src, tests, mutants, scripts, tla, tools, examples, historyczne przygotowanie E3.4, źródło SWE-054 i widoki architektury bez zmiany bajtów. Odpowiednia regresja dla tej zmiany obejmuje katalog i dokumentację; nie ponawiano niezmienionych badań TLC.

Pierwsza pomocnicza próba aktualizacji rejestru systemowym `python3` zakończyła się brakiem PyYAML; rejestr zaktualizowano przez istniejące `.venv/bin/python` i sprawdzono. Nie instalowano zależności.

## Granice wyniku

Kontrola bada strukturę i kompletność inwentarza, nie prawdziwość opisu ani semantykę relacji produktów. Kod 0 nie jest zgodą operatora. Ignorowane środowiska, cache i lokalne wyniki `artifacts/` oraz wnętrza archiwów są poza enumeracją; granica jest jawna. Dla archiwów wskazano manifesty. Źródła w sąsiednich repozytoriach są lokalnymi zależnościami analizy, nie plikami zarządzanymi tym katalogiem.

Katalog nie weryfikuje aktualności wszystkich historycznych dowodów wobec HEAD. Każdy raport zachowuje swój przedmiot i hash; nowe sprawdzenie wymaga osobnego uruchomienia. Dane źródłowe i historie pozostają nienaruszone.

## Niezależna ocena i następny krok

[Raport R](../../reviews/N1-PRZEGLAD-2026-10-28.md) jest osobnym przebiegiem bez historii tworzenia. R potwierdził kompletność katalogu, zgodność widoku, poprawność sprawdzonych linków i zachowanie wcześniejszych dowodów. Ustalenia dotyczące końcowych statusów oraz historycznego znaczenia tagu zostały rozliczone; doprecyzowano też w PROMPT rozdział punktu wznowienia i statusów działań. CA-MI-01–03 zamknięto w rejestrze na podstawie dowodów. Następny krok to N2: macierz 13 WP, model informacji i diagram logiczny. Po N3 wracamy bezpośrednio do E3.
