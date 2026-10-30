# Niezależny przegląd założeń żywotności przed dalszym E3

2026-10-29. Autor: osobny przebieg R, zadanie `/root/e3_liveness_review`. Bez zmian w repozytorium, regułach v0.7 i interpretacjach. Wynik jest przeglądem semantycznym z odtwarzalnymi próbami E2, nie pełnym dowodem TLC ani odbiorem E3. **Końcowa, konkretna propozycja do U jest w [PROPOSAL.md](PROPOSAL.md); zastępuje wstępne rekomendacje poniżej i uwzględnia także przerwy powodowane pending/W06.**

## Wniosek

Nie można rzetelnie zaplanować dowodu wszystkich L1–L5 wyłącznie przy obecnych F1–F3. L2, L3 oraz końcowy człon L5 mają legalne schematy nieskończonego zachowania niesprzeczne z tekstem F. Rozbudowa generatora sama tego nie naprawi. Konieczna jest jawna decyzja U o zakresie gwarancji lub dodatkowych założeniach środowiska przed zadeklarowaniem sukcesu E3. Nie stwierdzono kontrprzykładu L1 ani L4.

Najprostszy komunikat dla operatora: recenzent może stale odsyłać gotowe wydanie; użytkownik może odpowiadać na każde pytanie, ale odrzucać naprawę podejrzanego produktu; nowe pilne pytania mogą bez końca spychać starsze niepilne. Obecne F nie wykluczają tych zachowań.

## Materiał i metoda

Przeczytano PLAN, WLASCIWOSCI, model/process.yaml, INTERPRETACJE, E3-04-RAPORT i WSPOLPRACA, zwłaszcza §2 i §8. Reguły oceniono przed rozszerzeniem translatora. Wykonano własny skrypt `review.py`, który czyta niezmieniony YAML i używa istniejącego `initial_state` / `execute_step`. Każdy stan próby pochodzi z Init; bez wstrzykiwania stanów. Prefix korzysta z pierwszych 26 kroków przyjętego scenariusza WIT1 (siedem produktów baselined), następnie T00/T01/T02/T04(r3) daje osiem istniejących produktów baselined. To usuwa obowiązki F1 wynikające z pozostawienia r3=none. R3 pozostaje poza zakresem wydania.

Każde zdarzenie ma wymagany dowód demonstracyjny; `checks_ok` dla wszystkich produktów i `tests_ok` są true. Nie korzystamy z wiecznie nieudanych testów jako kontrprzykładu. Pliki JSON zawierają wszystkie zdarzenia, pełne stany i wygenerowane records. `manifest.json` przypina SHA-256 źródeł. Odtworzenie:

```
cd /Users/michal/PycharmProjects/iso-model-state
.venv/bin/python docs/preparations/e3-05/review.py --output /tmp/e3-lf-reproduction
```

Wersja utrwalona w repo ma jedynie parametry `--repo` i `--output` zamiast ścieżek tymczasowych; asercje i przebiegi pozostają takie same. Katalog wyjściowy musi być nowy.

Wynik: PASS. Bez instalacji, bez TLC, bez push. Jedyna zmiana danych w dodatkowych uruchomieniach to kopia `max_questions=20`; bazowe uruchomienia zachowują limit 3. Nie zmieniono żadnego guard, effect, stanu, interpretacji lub F.

| Próba | Wykonane kroki | Wynik |
|---|---:|---|
| l5_exact_cycle | 36 | Po prefiksie 30 kroków trzy razy W01/W03([]); pełny stan po każdej parze jest identyczny |
| l5_fair_stream | 60 | Sześć rund z obsługiwanymi nowymi pytaniami; brak odbioru, produkty niezmienne |
| l3_fair_stream | 73 | Sześć rund T12/odmowa oraz P00/odpowiedź; r1 stale baselined i suspect |
| l2_priority_stream | 50 | Sześć obsłużonych blockerów; starsze `old` stale open, P01(old) odrzucone w każdym stanie sufiksu |
| l1_exit_from_l2 | 58 | Osiem legalnych T08 kończy pracę według przyjętej definicji done |
| l5_original_bound | 45 + granica kroku 46 | Czwarty P00 przekracza max_questions |
| l3_original_bound | 46 + granica kroku 47 | Czwarty rekord pytania przekracza max_questions |
| l2_original_bound | 36 + granica kroku 37 | Czwarty rekord pytania przekracza max_questions |

## R-L5: brak zmian zakresu nie wymusza odbioru

Stan po prefiksie: osiem produktów baselined bez suspect, wydanie 1 in_preparation, brak pytań. W01(A) daje ready; W03(R, findings=[]) daje in_preparation bez dodania pytania. To literalna semantyka `for each finding`, potwierdzona również istniejącym testem `test_review_empty_findings_is_literal_empty_iteration`. Oba kroki tworzą ścisły cykl pełnego stanu. Nie zachodzi scope_change. W02 jest możliwe tylko w ready, więc powtarzanie W01/W03 nie łamie słabej sprawiedliwości W02: W02 nie jest stale możliwe. Reviewed nie występuje, zatem F3 nie wymusza żadnej decyzji odbioru. Ready zawsze wraca do in_preparation, więc pierwszy człon L5 jest spełniony. Brak pending czyni człon W06 nieaktywnym. Ostatni człon L5 jest fałszywy.

**Zastrzeżenie F1/P00:** sam powyższy cykl nie jest pełnym kontrprzykładem pod interpretacją, która wymaga także sprawiedliwego spontanicznego P00. P00 pozostaje wtedy stale dostępne. Nie wolno pomijać tej kwestii. Pełny schemat obejmuje w każdej rundzie świeże q_i:

`P00(q_i, blocking=true); P01(q_i); P02(q_i, answered); W01; W03([])`.

Wszystkie stale dostępne operacje A są wykonywane (P00, P01 i W01); operacje R W02/W03 nie są stale dostępne, W03 dodatkowo wykonujemy. P00 wykonujemy naprzemiennie jako A i R, aby obie role wykonywały stale możliwe zgłoszenia. T00 zakończyło się dla każdego ID; T01/T11/T12/T13/T14/P05/W06 są wyłączone. Każde zadane pytanie dostaje jednoznaczną odpowiedź, więc F2 zachodzi. Nie ma verified ani reviewed, więc F3 zachodzi. Produkty i zakres nie zmieniają się nigdy w sufiksie. Każdą rundę można przedłużyć następną, bo świeży identyfikator i wiek są nieograniczone regułami procesu. Rejestr rośnie, więc **nie jest to cykl pełnego stanu**, lecz schemat nieskończonego przebiegu. Usunięcie samej dopuszczalności pustych findings nie wystarczy: analogiczny przebieg W03 z nowym blockerem i jego obsługą nadal nie wymusza pozytywnego przeglądu.

## R-L3: odpowiedź na pytanie nie jest obowiązkiem usunięcia suspect

Po prefiksie wykonujemy T08(U) na wszystkich produktach poza r1. W szczególności p1 jest withdrawn, r1 pozostaje baselined/suspect. Wydanie nadal in_preparation. T11(r1) jest niedozwolone, bo jego zależność p1 nie jest approved/baselined; próba potwierdza odmowę guard. Pozostałe produkty są withdrawn. W każdej rundzie:

`T12(r1, q_i); P01(q_i); P02(q_i, rejected); P00(g_i, blocking=true); P01(g_i); P02(g_i, answered)`.

T12 jest stale możliwe i regularnie zachodzi, ale tworzy tylko wniosek o zmianę. P02(rejected) nie daje authorized_change. T11 nie staje się możliwe. U może wykonać T08(r1), lecz F3 obejmuje wyłącznie verified i reviewed, nie baselined/suspect. Żadna operacja nie wymusza T08. P00 i P01 działają regularnie; P00(g_i) wykonują naprzemiennie A/R. F2 jest spełnione dla wszystkich pytań, pozostałe operacje A/R są wyłączone. R1 pozostaje aktywny i suspect bez końca. Każda runda używa świeżych pytań i można ją przedłużać, nie zmieniając produktów. To także obala końcowy człon L5 po ustaniu zmian zakresu. Brak wykonania dobrowolnej czynności U jest tutaj **dozwolony przez obecne F**, mimo że U regularnie odpowiada.

## R-L2: blocking_first nie zapewnia globalnego braku zagłodzenia

Po prefiksie P00(old, blocking=false), P00(b0, blocking=true). Dla każdego i:

`P01(b_i); P00(b_(i+1), blocking=true); P02(b_i, answered)`.

Gdy nie ma asked, zawsze istnieje otwarty blocker; gdy blocker jest asked, P01(old) blokuje count(asked). Dlatego P01(old) nie jest dostępne w żadnym stanie sufiksu. F1, nawet per pytanie, nie pomaga. Każdy b_i w końcu jest zapytany i rozstrzygnięty; F2 zachodzi. P00/P01 wykonują się regularnie; P00(b_(i+1)) wykonują naprzemiennie A/R. W01 jest zawsze blokowane przynajmniej jednym open/asked blockerem. Wszystkie produkty pozostają baselined, więc F3 nie wymaga działań. U nie ma obowiązku odłożenia old przez P04. Old nigdy nie osiąga resolved ani deferred.

To kontrprzykład dla **nieblokującego** pytania przy nieograniczonym napływie nowych blockerów, nie dowód zagłodzenia pytania blokującego. FIFO działa tylko wewnątrz priorytetu. Ograniczenie do trzech rekordów nie pozwala wykonać tego nieskończonego schematu; osiągnięcie limitu nie uzdrawia reguły kolejki w pełnym procesie.

## L1 i L4

Nie znaleziono luki L1. W przyjętej definicji `done` wystarczy, aby wszystkie produkty były superseded/withdrawn i pending było false, niezależnie od pytań. Z dowolnego poprawnego osiągalnego stanu w skończonej instancji można: wykonać wymagane W06, jeżeli pending; utworzyć brakujące ID przez T00 z predecessor=none; wycofać wszystkie nieterminalne produkty przez bezwarunkowe T08; każdorazowe pending po odbiorze obsłużyć W06. Potem done. To argument konstrukcyjny po regułach, nie policzony dowód całego grafu CTL. `max_releases` nie wolno użyć do odrzucenia tej ścieżki jako zakleszczenia. Przykładową drogę wyjścia z prefiksu L2 rzeczywiście wykonano. Nieskończone zachowanie bez postępu nie przeczy AG EF done: nadal istnieje inny, legalny wybór prowadzący do zakończenia.

L4 wynika lokalnie z licznika T03 i rozdzielenia wersji: T03 ma guard `< MAX_REJECTIONS` i zwiększa licznik; T10 go zachowuje; T05/T06 zerują go dopiero przy zwiększeniu wersji. Brak nieskończonego T01/T03 w jednej wersji jest czymś innym niż globalny brak dowolnej pętli. Nie deklaruję nowego pełnego dowodu historycznego S15 ani odtworzenia wcześniejszych mutantów.

## Granice wniosku

Sześć wykonanych rund to **skończone prefiksy**, które same nie dowodzą naruszenia temporalnego. Nieskończone przedłużenie wynika z jawnego schematu i nieograniczonej semantyki nowych pytań; jego argument sprawiedliwości opisano osobno. Ścisłą równość pełnego stanu sprawdzono wyłącznie dla W01/W03([]), z zastrzeżeniem P00. Nie przedstawiam wyniku TLC, znalezionego SCC pod pełnymi F ani dowodu, że te przebiegi mieszczą się w trzech rekordach pytań. Próby bazowe celowo zachowują granicę zamiast zamieniać ją w blokadę procesu. Nie korzystamy z przekroczenia wersji ani wydania.

F są obecnie prozą, bez zatwierdzonej granularności operatorów WF/SF. Argumenty uwzględniają co najmniej typową sprawiedliwość per przejście i per istniejący przedmiot; nie opierają się na samym zagregowanym „aktor czasem działa”. Ostateczne mapowanie musi jawnie rozstrzygnąć świeże zdarzenia P00 i konkretne dane wejściowe. Milczące dołożenie SF(W02), SF(W04), obowiązku pozytywnej odpowiedzi albo wygaszania nowych pytań zmieniłoby przyjęte założenia.

## Jedna rekomendacja dla U

Konkretny zakres zmiany i jedna decyzja D1 są w [PROPOSAL.md](PROPOSAL.md). Rekomendacja: rozdzielić bezwarunkowe bezpieczeństwo i możliwość zakończenia L1 od warunkowego postępu pytań, usuwania suspect i gotowości wydania do decyzji. Zachować prawo U/R do odmowy, bez nowych formularzy, obowiązkowych pozytywnych odpowiedzi i automatycznego odbioru. L2 uwzględnia ustanie wyprzedzającej konkurencji i przerw pending; L3 stabilną gotowość zależności oraz brak przerw pending; końcowe L5 zapewnia ponowne przedstawienie gotowej pracy przy braku przeszkód, zamiast nieuzasadnionej obietnicy odbioru.

R nie przyjmuje propozycji za U. Zmiana dotyczy przyjętej treści gwarancji i wymaga decyzji zgodnie z WSPOLPRACA §2.1/§2.3. Niezależne prace mapowania pozostałych przejść mogą trwać, ale nie należy uruchamiać kosztownego dowodu fałszywej tezy ani zamykać E3 jako spełnionego.

## Drugie niezależne odtworzenie

Drugi przebieg R (`e3_remaining_mapping`) odtworzył `review.py` we własnym katalogu `/tmp/e3-liveness-second-review` i dodatkowo sprawdził dostępność A/R w każdym stanie sufiksów. Wykazał także potrzebę przesłanki o ustaniu pending w propozycji L3: własny `pending_check.py` (PASS) odtwarza prefiks 51 kroków i trzy rundy kolejnych wydań z r3 poza zakresem stale baselined/suspect i p1 dojrzałym; T11(r3) wyłącza się przez priorytet W06. Pełne stany są w `pending_results.json`; badanie podnosi wyłącznie bounds kopii do max_releases=5 i max_questions=10. Są to skończone próby E2, nie wynik TLC. Końcowy PROPOSAL uwzględnia tę poprawkę także dla nieblokujących pytań L2.
