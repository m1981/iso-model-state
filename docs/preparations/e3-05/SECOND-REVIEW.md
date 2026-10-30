# Drugie niezależne sprawdzenie L/F przed decyzją U

2026-10-29. Recenzent: `/root/e3_remaining_mapping`; autor badanego raportu: `/root/e3_liveness_review`. Zakres: raport, skrypt prefiksów i konkretna propozycja warunków L2/L3/L5. Bez zmiany v0.7, przyjętych właściwości, generatora lub wcześniejszych dowodów. To przegląd semantyczny i wykonanie E2, nie TLC ani odbiór E3.

## Wynik wykonania i niezależność

Poprawiony `review.py` skopiowano do własnego katalogu i wykonano od nowa. Wynik PASS obejmuje ścisły cykl W01/W03([]), sześć rund każdej rodziny L2/L3/L5, jawne wyjścia poza oryginalne bounds i legalne zakończenie L1. Nie użyto JSON autora jako wyniku drugiego wykonania. Kod E2 czyta niezmieniony model; zwiększenie samego limitu pytań w kopiach jest jawne. Reprodukcja (ścieżki dostosowane przy utrwaleniu do repo; asercje bez zmian):

```text
.venv/bin/python docs/preparations/e3-05/review.py --output /tmp/e3-lf-second-reproduction
.venv/bin/python docs/preparations/e3-05/independent_checks.py --traces /tmp/e3-lf-second-reproduction
.venv/bin/python docs/preparations/e3-05/pending_check.py --output /tmp/e3-lf-second-reproduction/pending_results.json
```

Drugi, samodzielnie napisany `independent_checks.py` sprawdził wszystkie stany sufiksów i dostępność reprezentowanych operacji A/R, niezmienność wejścia oraz pełną ramę produktów i zakresu tam, gdzie jest deklarowana. W tych stanach nie ma draft ani none, więc pozostały wybór argumentów T00/T14 nie ukrywa możliwej operacji. Wyniki zapisano w `independent_results.json` z hashami źródeł.

| Rodzina | Stanów sufiksu | Zbiór operacji A/R dostępnych w co najmniej jednym stanie |
|---|---:|---|
| L2 | 19 | P00, P01 |
| L3 | 37 | P00, P01, T12 |
| L5 | 31 | P00, P01, W01, W02, W03 |

P00 rzeczywiście wykonują w każdej rodzinie obie role A i R. Niezależnie potwierdzono: starsze nieblocking pozostaje open i zawsze istnieje blocking open/asked; r1 pozostaje baselined/suspect przy withdrawn p1 i bez pozytywnej zgody; w L5 scope/produkty są stałe, pending nie występuje, wydanie nie osiąga reviewed/accepted. W02 nie jest stale dostępne. Pierwsze wywołanie niezależnego skryptu ujawniło techniczną konwersję kluczy `releases` do tekstu w JSON; po jawnej konwersji tych kluczy z powrotem do int wykonanie przeszło. Tego błędu odczytu nie zaliczano jako wyniku semantycznego.

## Ocena argumentu L2/L3/L5

Schematy autora poprawnie pokazują brak uzasadnienia obecnych, bezwarunkowych gwarancji z samych F1–F3 przy typowym odczycie WF dla operacji/przedmiotu/roli A/R i SF odpowiedzi konkretnego pytania. Rola U może odmawiać i nie wybierać czynności dotyczących baselined; F3 obejmuje verified i reviewed. Nie pominięto gotowego, stale dostępnego T11 w rodzinie L3: jego guard jest fałszywy z powodu withdrawn zależności. W rodzinie L5 WF(W02) nie zmusza R do pozytywnego przeglądu, bo W03 za każdym razem przerywa dostępność W02.

Ścisły cykl W01/W03([]) sam nie spełnia WF(P00), jeśli P00 jest stale dostępne. Autor jawnie to zastrzegł i podał osobną rodzinę z obsługą nowych pytań. Ta rodzina ma rosnący rejestr i nie jest cyklem pełnego stanu. Sześć wykonanych rund nie jest dowodem nieskończoności; schemat przedłużenia jest oddzielnym argumentem semantycznym. Rodziny nie mieszczą się w trzech rekordach pytań; wykonanie ze starymi bounds wykazuje dokładnie granicę, bez pozornego zakleszczenia. Wniosek nie jest pełnym kontrprzykładem TLC w instancji test_instance i nie wolno go tak opisać przy U.

Granularność tworzenia musi pozostać jawna: nowy ID w P00/T12 jest wyborem egzystencjalnym akcji, a nie niezależnym WF dla każdego możliwego przyszłego napisu identyfikatora. WF per istniejące pytanie ma sens dla P01/P05, SF per pytanie dla P02; nie wymaga się osobno obu wyników approved/rejected. Raport trafnie wskazuje tę otwartą wcześniej kwestię formalizacji prozy F. Nie znaleziono nowego kontrprzykładu L1/L4; ich pełny dowód pozostaje obowiązkiem E3.

## Korekta propozycji wykryta przy drugim spojrzeniu

Pierwszy szkic nowej L3 zakładał wyłącznie `FG reviewable_deps(e)`. To za mało z powodu globalnego priorytetu W06: `next_release_required` wyłącza także T11/T13. Niezależnie od tego recenzenta tę samą możliwość wskazał właściciel A. Uzgodniona korekta do propozycji: dodać `FG not next_release_required`; tę samą przesłankę dodać do warunkowej L2, bo pending wyłącza P01/P02. Nie zmieniać WF w SF bez decyzji U.

Własny `pending_check.py` potwierdza osiągalny przypadek: 51 kroków od Init daje r3 baselined/suspect poza scope, z p1 baselined bez suspect, a a2 deferred w odebranym wydaniu. Trzy dalsze rundy T10(a2)/W06/T09(a2), obsługi pytania i W01/W02/W04 zachowują zależności r3 stale dojrzałe, ale trzykrotnie wyłączają T11 wyłącznie przez pending. Dane mają jawne kopie max_releases=5/max_questions=10; inne reguły bez zmian. Pełne stany i dostępność w `pending_results.json`. To skończona demonstracja mechanizmu potrzebnej przesłanki, nie temporalny dowód w bazowych granicach.

## Końcowy przegląd konkretnych formuł

Przeczytano `/tmp/e3-liveness-review/PROPOSAL.md` z jawnym `FG not pending` w L2/L3. Formuły są uzasadnione na poziomie opisanej abstrakcyjnej relacji; nie znalazłem kolejnego kontrprzykładu pod zapisanymi przesłankami. To ocena argumentów, nie zastępujący TLC dowód całości.

- **L2:** po ostatnim utworzeniu/wznowieniu wyprzedzającego pytania i ostatnim pending istnieje skończony zbiór wcześniejszych pytań. F1/P01 i F2/P02 zapewniają ich obsłużenie albo odłożenie; P05 nie odtwarza konkurencji w nieskończoność, bo jest objęte przesłanką. P03 zachowuje age, a powtarzanie asked/open podlega SF odpowiedzi tego samego pytania. W końcu konkretne P01(q) ma nieprzerwaną dostępność albo q już osiągnęło dozwolony cel. Przesłanka nie nakazuje użytkownikowi zaprzestania pytań: bez niej gwarancja nie obowiązuje.
- **L3:** przy utrzymującym się suspect i braku inactive, T11 jest dostępne we wszystkich aktywnych stanach własnych e. Po ustabilizowaniu zależności i pending nie da się wyłączać tej operacji samymi przejściami między draft/verified/approved/baselined. WF wymusza wykonanie. Dla technicznego none poprzedza je stale dostępne T00; dotyczy to legalnych osiągalnych grafów, w których typy i acykliczność są zachowane. T13 może usunąć flagę wcześniej. Żadne approved od U nie zostało wprowadzone jako obowiązek. Wniosek zakłada opisane niżej abstrakcyjne wejścia dowodowe.
- **L5:** zachowane dwa człony dotyczą rzeczywistego opuszczenia ready i obsługi trwałego pending. W nowym trzecim członie po ustaniu scope_change pozostały pending musi zostać obsłużony, a nowy nie powstaje. Gdy wydanie pozostaje in_preparation przy complete/tests_ok/no_blockers, W01 jest stale możliwe; gdy wchodzi ready/reviewed/accepted, osiąga wymagany cel. Powtarzane W03([]) mogą nadal następować i spełniają GF gotowości. W04 nie jest wymuszane. Odejście od eventual acceptance jest rzeczywistym osłabieniem przyjętej gwarancji i zostało nazwane wprost; wymaga decyzji U, a nie samego zatwierdzenia techniki tłumaczenia.

Rozdzielenie wyboru świeżego ID i wariantu danych od osobnego obowiązku fairness jest trafne. SF(P02(q)) obejmuje samo rozstrzygnięcie, a nie pozytywny wynik. F3 dopuszcza dowolne legalne wyjście U z verified/reviewed. Tak określone F nie narzucają pozytywnego przeglądu ani odbioru.

## Uwaga o dowodach i gotowość D1

**R2-E3LF-01 — pending: zamknięta w PROPOSAL.** L2 i L3 mają dodatkową przesłankę FG not pending. Własny przypadek powyżej potwierdza, dlaczego była potrzebna.

**R2-E3LF-02 — opis dostępności evidence: zamknięta po korekcie i odczycie.** Pierwsza przeczytana wersja L3 sugerowała wyłączenie przypadku braku realnego materiału, chociaż formuła nie ma takiego predykatu. Autor poprawił tekst §L3 i końcowe mapowanie enabled: legalny demonstracyjny rekord evidence jest egzystencjalnie wybieralnym wejściem; automat bada jego formę, nie istnienie ani trafność merytorycznego przeglądu. Usunięto brak realnego materiału z wyliczenia niespełnionych przesłanek. Formuła i v0.7 bez zmiany, nie dodano szerszej przesłanki środowiskowej. Zweryfikowana wersja PROPOSAL ma SHA-256 `a20cacfca2bb2da4914f1367bf5a296d6feadaf61566bc470eb4ae93d1b8aed1`.

**Zakres D1 jest konkretny i gotowy do przedstawienia U; brak otwartych blokerów tego przeglądu.** Nie wymusza pozytywnego wyboru U/R, nie zmienia T/P/W, i jasno osłabia gwarancje postępu. Nie ma podstaw do uznania przyjętych starych L2/L3/końcowego L5 za dowiedzione. Pełne TLC, mutanty, niepustość przesłanek, metoda CTL L1 i odbiór całego E3 pozostają do wykonania. Żaden z wyników recenzji nie uprawnia do samodzielnej zmiany obowiązujących L/F przed decyzją U.
