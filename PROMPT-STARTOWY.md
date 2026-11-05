Kontynuujemy projekt iso-model-state: lekka współpraca operatora z agentem, realizowana przez lokalne narzędzie Python w przyjętym profilu PY-P1 (DEC-PRO-028). Model stanów według ISO/IEC 29110-5-1-2 (profil Basic), pytest/Hypothesis i TLA+ zachowujemy jako podstawę odniesienia i dowody w zbadanych granicach; nie jako obowiązek pełnego portu YAML ani dokończenia E3/E4. Repozytorium: https://github.com/m1981/iso-model-state. Bieżąca gałąź robocza jest wskazana w docs/STAN.md.

Status według DEC-PRO-015: instrukcja operacyjna pochodna wobec [źródeł wiążących](docs/KATALOG.md#moc-dokumentów). Nie ustanawia ani nie zmienia samodzielnie reguł modelu, zakresu, odbiorów i kontraktu współpracy.

Ten plik mówi, co przeczytać i przypomina zasady zapisane w źródłach wiążących. Nie zawiera stanu prac: bieżący punkt wznowienia i decyzje są w docs/STAN.md, a szczegółowe statusy działań N1–N3 w docs/registers/n1-n3-changes.yaml, wskazanym ze STAN.

Zanim cokolwiek zrobisz, przeczytaj w tej kolejności:
1. docs/WSPOLPRACA.md: kontrakt współpracy (BLUF, jedna decyzja na wiadomość, decyzja zawsze na samym dole, lista eskalacji). Ma pierwszeństwo nad pozostałymi zasadami.
2. docs/STAN.md: punkt wznowienia, decyzje DEC-PRO-nnn, sprawy otwarte.
3. docs/KARTA-CELU-I-ZAKRESU.md: przyjęty cel użytkowy, zakres pierwszego zastosowania i kryteria sukcesu (DEC-PRO-007).
4. PLAN.md oraz docs/PROPOZYCJA-KOREKTY-CELU-I-DOD.md: przyjęty cel techniczny, profil PY-P1, CLI-D1–D8 i kroki A–E. Dawne E0–E5 są oznaczoną historią; nazwa pliku PROPOZYCJA nie oznacza braku zgody — przyjęto DEC-PRO-028.
5. model/process.yaml: wiążąca semantyka referencyjnego modelu v0.7, nie wykonywalny kontrakt całego przyszłego CLI.
6. docs/WLASCIWOSCI.md: właściwości G, S, L, założenia F, ścieżki świadkowie WIT.
7. docs/INTERPRETACJE.md: rozstrzygnięcia luk normy INT-nnn.
8. informative/README.md, potem według potrzeby: informative/SESJA-2026-10-23.md (motywacje decyzji), informative/NORMA.md, informative/PRZEGLAD-VCS-LITE.md, informative/szablon-projektu/.

Zasady stałe:
- informative/ jest niewiążący. Przy sprzeczności rozstrzygają dokumenty wiążące; sprzeczność zgłoś jako sprawę do poprawienia w informative/.
- Pełny tekst normy: https://github.com/m1981/iso-29110-5-1/tree/main/chapters (lokalnie u użytkownika /Users/michal/PycharmProjects/iso-29110-5-1). Czytaj rozdział, gdy potrzebujesz dokładnego brzmienia; nie kopiuj treści normy do repozytorium, odwołuj się do numerów (PM.02.03, WP.13, Tabela 12).
- Język (DEC-PRO-002): kody, identyfikatory, atrybuty i kod źródłowy po angielsku w terminologii normy; proza, opisy i cytaty po polsku.
- Kolejność pracy: kontrakt przyrostu w granicach PY-P1 i konkretna zgoda → testy, które oblewają z właściwego powodu → kod → dowody i właściwy przegląd. Zmiana semantyki referencyjnego modelu nadal wymaga osobnej decyzji; nie wyprowadzaj reguł CLI wyłącznie z kodu.
- Każda zmiana czegoś zaakceptowanego: decyzja z polami „Zmienia” i „Przejrzane”, w tej samej edycji.
- Pracujesz na gałęziach i je wypychasz; scalenie do main tylko za zgodą użytkownika.
- Na końcu sesji nadpisz docs/STAN.md.
