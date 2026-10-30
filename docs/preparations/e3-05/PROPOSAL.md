# Propozycja korekty gwarancji E3 do decyzji U

2026-10-29. **PROPOSAL — nie jest przyjętą zmianą.** Model v0.7, interpretacje i obowiązujące L/F pozostają bez zmian. Ta wersja doprecyzowuje wstępną rekomendację z REPORT.md, zwłaszcza wpływ priorytetowego W06. Podstawą są odtworzone skończone ślady E2 i osobno opisane argumenty ich nieskończonych przedłużeń, nie pełny dowód TLC.

## Jedna decyzja

**D1. Przyjąć poniższe warunkowe gwarancje L2, L3 i L5, zachowując bezwarunkowe bezpieczeństwo, możliwość zakończenia L1, budżet L4 i prawo użytkownika oraz recenzenta do odmowy.**

Dlaczego: sprawiedliwe odpowiadanie i wykonywanie dostępnych czynności nie wyklucza nieskończonych odmów, blokujących zależności lub napływu pilniejszych pytań. Co, jeśli nie: E3 zachowuje ujawnione niespełnione wymagania i wymaga innej jawnej korekty. Zmienia: treść L2/L3/L5 w WLASCIWOSCI i odpowiednie odwołania PLAN/DoD4, oraz jawne doprecyzowanie F przed translacją. Reguły T/P/W, interpretacje i bramki pozostają bez zmian. Alternatywa: ingerencja w kolejkę albo zobowiązania postępu. Nie dodajemy formularzy ani okresowych decyzji.

## Notacja i zakres

Wszystkie formuły dotyczą pełnej relacji procesu; granice eksploracji nie są warunkami procesu. G= zawsze, F= kiedyś, FG= od pewnego momentu stale, GF= nieskończenie często. `pending ≡ next_release_required`. W każdym skończonym momencie rejestr pytań jest skończony; pojemność nie ogranicza procesu. Właściwości identyfikowanego q/e są rozpatrywane od jego powstania.

`settled(e) ≡ not e.suspect or inactive(e)`.

`reviewable_deps(e) ≡ forall d in deps(e): d.state in {approved, baselined} and not d.suspect`.

`no_blockers ≡ not exists q: q.blocking and q.state in {open, asked}`.

`admit_ahead(q)` jest zdarzeniem utworzenia albo wznowienia przez P05 pytania różnego od q, które wyprzedza q w dokładnej kolejności P01: blocking przed nonblocking, następnie mniejszy age. Obejmuje tworzenie przez P00/T12/W03/W05. P03 nie jest nowym przyjęciem do kolejki i nie zmienia age.

## L2 — warunkowy brak zagłodzenia pytań

**Nowe brzmienie:** Jeżeli ustają przyjęcia i wznowienia pytań wyprzedzających q oraz przymusowe przerwy na otwarcie następnego wydania, każde otwarcie q prowadzi kiedyś do resolved albo deferred, przy F1 i F2.

`(FG not admit_ahead(q) and FG not pending) => G(q.state = open => F(q.state in {resolved, deferred}))`.

Skończenie wiele pytań wyprzedzających pozostaje do obsługi. P01 obsługuje kolejno najstarsze dostępne; F2 wyklucza nieskończone niejednoznaczne odpowiedzi na jedno pytanie. Bez powtarzanych P05 konkurencja w końcu ustaje, a P01(q) jest stale dostępne, dopóki q nie zostanie zadane lub odłożone. FG not pending wyklucza nieskończone przerywanie tej dostępności przez W06.

**Granica gwarancji:** nowe pilne pytania lub wznowienia starszych pytań mogą nadal wyprzedzać q; nie narzucamy limitu ani terminu odpowiedzi. Warunki opisują scenariusz, nie obowiązek U zaprzestania zgłaszania spraw. Samo ustanie nowych blockerów byłoby za słabe — pomija starsze odłożone pytania i globalny priorytet W06.

## L3 — warunkowe usuwanie podejrzeń

**Nowe brzmienie:** Jeżeli zależności e od pewnego momentu stale pozwalają na przegląd i ustają przymusowe przerwy na otwarcie następnego wydania, każde suspect(e) zostaje kiedyś usunięte albo e staje się inactive, przy F1.

`(FG reviewable_deps(e) and FG not pending) => G(e.suspect => F(settled(e)))`.

Istotna jest faktyczna dostępność konkretnego T11(e): jego from obejmuje **wszystkie** aktywne stany draft/verified/approved/baselined. Jeśli suspect utrzymuje się i produkt nie staje się inactive, powyższe przesłanki czynią T11 stale dopuszczalnym; przechodzenie między aktywnymi stanami nie wyłącza tego przejścia. F1 wymusza jego wykonanie, które usuwa flagę. T13 może zakończyć to zobowiązanie wcześniej. Jeżeli propagacja ustawiła suspect jeszcze na rezerwowym ID o stanie none, F1 najpierw dotyczy jego T00 z domyślnym predecessor=none, potem tego samego przeglądu. W tej abstrakcji legalny rekord evidence jest egzystencjalnie wybieralnym wejściem operacji, reprezentowanym poprawnym rekordem demonstracyjnym. Formuła nie wykrywa braku realnego materiału ani nie dowodzi merytorycznej trafności przeglądu; nie wprowadzamy dodatkowej przesłanki o takim materiale.

**Granica gwarancji:** przesłanki nie są spełnione, gdy zależność pozostaje withdrawn/superseded albo dostępność naprawy ciągle przerywa pending. U nadal może odrzucić zmianę. Odpowiedź rejected na pytanie z T12 nie jest naprawą produktu. W szczególności nie stosujemy skrótu `FG ENABLED T11`: skuteczny przegląd usuwa suspect i sam wyłącza T11, co mogłoby uczynić taką przesłankę pustą. Cały wniosek dotyczy opisanej abstrakcji danych i dowodów, a nie oceny rzeczywistej dokumentacji.

Dla szczegółowego mapowania można kontrolować dodatkowo bezpośrednią konsekwencję F1, osobno dla `A=T11(e)` i `A=T13(e)`: `G((e.suspect and (ENABLED A W settled(e))) => F settled(e))`, gdzie W jest weak-until. Jest to gwarancja od chwili nieprzerwanej dostępności do rozwiązania; **nie zastępuje** sprawdzenia, czy taka dostępność rzeczywiście występuje w rozważanym przypadku.

## L5 — obsługa wydań i gotowość do decyzji, bez nakazu odbioru

**Zachowane człony, bez zmiany:**

1. Dla ustalonego n: `G(releases[n].state = ready => F(releases[n].state in {accepted, in_preparation}))` przy F1/F3.
2. Dla ustalonego n: `G(pending and current_release = n => F(current_release = n + 1))` przy F1.

**Nowy końcowy człon:** Jeżeli zmiany zakresu ustają, zakres pozostaje kompletny, testy przechodzą i przestają występować pytania blokujące, proces ponownie osiąga lub zachowuje stan gotowości do przeglądu, stan po przeglądzie albo odbiór, przy F1.

`(FG not scope_change and FG complete(current.scope) and FG tests_ok and FG no_blockers) => GF(current.state in {ready, reviewed, accepted} and not pending)`.

GF jest zamierzone. Recenzent może wielokrotnie wybrać W03, użytkownik może wybrać W05. W01 pozostaje dostępne po usunięciu przeszkód i w końcu ponawia przedstawienie pracy. Po ustaniu scope_change nie pojawia się nowe pending; jeśli pending pozostało, F1 i W06 je obsługują. Nie dodajemy SF(W02) ani SF(W04), nie żądamy pozytywnych odpowiedzi.

**Trwałość faktycznie dokonanego odbioru:** po rzeczywistym W04 rekord pozostaje niezmienny na mocy S10. Jeżeli nie następuje kolejna scope_change, nie pojawia się nowe pending i najnowsze wydanie pozostaje accepted. Jest to warunkowa trwałość istniejącego odbioru, a nie obietnica, że U go dokona.

**Jawna zmiana gwarancji:** usuwamy nieuzasadniony wniosek „samo ustanie zmian zakresu zapewnia w końcu odbiór”. Zastępujemy go ponownym przedstawieniem gotowej pracy przy braku przeszkód. Nie deklarujemy tym samym oszczędności czasu, satysfakcji ani sukcesu merytorycznego projektu.

## L1, L4 i bezpieczeństwo

L1 pozostaje `AG EF done`: z każdego osiągalnego stanu istnieje legalna ścieżka zakończenia, również przez wycofanie produktów. Nie oznacza, że każda faktycznie wybierana ścieżka kończy się odbiorem. Nie uzależniamy L1 od dobrowolnego wyboru pozytywnej decyzji.

L4 i S15 nadal ograniczają odrzucenia jednej wersji. Bezpieczeństwo S nie zależy od F ani nowych przesłanek postępu. Historyczne wydania, wymagane zgody i granice uprawnień pozostają chronione także przy odmowach.

## Dokładność F i następne sprawdzenia

F1 mapować jako WF per istniejący przedmiot/przejście/rola A/R. Dla tworzenia nowego pytania świeży ID jest egzystencjalnie wybieranym argumentem akcji, a nie osobnym obowiązkiem dla każdego przyszłego napisu. Legalne wartości danych (np. blocking/general) są wyborami, nie nakazem wygenerowania każdego wariantu. F1 ma obejmować P00 dla obu ról A i R; przykłady kontrprzebiegów wykonują je naprzemiennie.

F2 mapować jako SF(P02(q)) per pytanie, bez osobnego SF dla approved i rejected. F3 zachowuje wybór dowolnej legalnej akcji U opuszczającej verified/reviewed; nie oznacza SF pozytywnej decyzji. `enabled` obejmuje guard, from, priorytet W06 i istnienie legalnych wartości wejściowych w modelowanej dziedzinie, w tym reprezentanta evidence. Nie bada istnienia lub trafności rzeczywistego materiału dowodowego.

Po akceptacji trzeba poddać dokładne mapowanie pełnemu E3: pokazać przypadki spełniające przesłanki, przypadki ich niespełnienia i mutanty właściwego postępu; osobno sprawdzić niepustość założeń. Żadnej granicy pytań/wersji/wydań nie wolno przedstawiać jako spełnienia przesłanki „napływ ustał”. Ta propozycja jest gotowym zakresem zmiany do decyzji, nie deklaracją, że została już zatwierdzona lub formalnie dowiedziona.
