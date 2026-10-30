# E3.5 — mapowanie pełnej relacji krokowej

2026-10-29. **Przygotowanie przed kodem; [niezależny przegląd](preparations/e3-05/MAPPING-REVIEW.md) bez otwartych blokerów mapowania.** Kontynuacja E3 po zamknięciu próby DEC-PRO-016 i poleceniu U zapisania kryteriów oraz przejścia do realizacji. Ten dokument nie zmienia v0.7, właściwości, DoD ani statusu odbioru E3. Nie deklaruje wykonania nowego generatora, testów, TLC ani świadków. Właściciel wykonania i punktu wznowienia: A; ocena mapowania przed generatorem i odtworzenie wyniku: osobny R; zmiana zaakceptowanego zamiaru i odbiór E3: U.

## 1. Wynik dla operatora i granica przyrostu

Operator ma otrzymać sprawdzalną odpowiedź, co dzieje się po podważeniu, zastąpieniu, wycofaniu albo odłożeniu produktu, jak naprawić jego powiązania i ponownie odebrać wydanie. Historia pierwszego odbioru ma pozostać identyczna. Pytania, odmowy i wznowienia muszą należeć do tego samego procesu, a nie do ręcznie odtwarzanych danych wejściowych.

**Najbliższy przyrost E3.5 domyka relację krokową 28 przejść**: pełny stan, wszystkie rodzaje operacji i ich wejść, niezależne oczekiwania poprawnych kroków i odmów, sekwencje od rzeczywistego Init oraz kontrolę skutków i ramy. Jest to podstawa późniejszej eksploracji pełnego procesu oraz S/L przy F, nie zamiennik tej eksploracji. Wykonanie można prowadzić małymi porcjami TDD w kolejności z §8. Sukces prób jednego kroku i pięciu świadków nie zamyka E3 ani nie dowodzi `AG EF done`.

Źródła zamiaru: [PLAN](../PLAN.md), [kryteria odbioru E3](E3-KRYTERIA-ODBIORU.md), [karta celu](KARTA-CELU-I-ZAKRESU.md), [współpraca](WSPOLPRACA.md), [właściwości](WLASCIWOSCI.md), [interpretacje](INTERPRETACJE.md), DEC-PRO-003/004/008/009/010/012/016 w [STAN](STAN.md). Semantyka wykonawcza pochodzi z [modelu v0.7](../model/process.yaml). [Mapowanie E3.4](E3-04-MAPOWANIE.md) i [raport E3.4](E3-04-RAPORT.md) określają granicę dotychczasowego dowodu. [Przyjęty WIT3](../model/proposals/wit3-replacement.md#4-konkretny-przebieg-wit3-po-przyjęciu) jest dodatkowym źródłem oczekiwań, a jego historyczny status propozycji nie zastępuje późniejszej DEC-PRO-009.

## 2. Co istnieje, a czego brakuje

`tla_projection.py` wykonuje lokalne rzuty produktów; `tla_loop.py` łączy T01–T03; `tla_catalog.py` bada T00–T04 na p1/r1 przy stałym grafie i wyłącznie domyślnym `predecessor=none`. `tla_impact.py` ma pełny globalny rekord świata, lecz sztywne dziewięć pozycji: T01/T02/T04/T05/T11/T12/T13/P01/P02. `tla_impact_graph.py` ogranicza aktywne produkty do r1/d1/a1/c1, głębokość do 16 i historię początkową do jawnego prefiksu E3.4. To działające wycinki, nie wspólna relacja.

**Jedenaście różnych ID ma dotąd częściowy rzut TLC; siedemnaście nie ma rzutu.** Liczymy ID, nie stopień dowodu: T00 jest niepełne, a pozostałe mają ograniczone konteksty. E2 wykonuje wszystkie 28, lecz wcześniejsze wykonanie w Pythonie nie oznacza pokrycia TLC. P00 użyte w prefiksie E3.4 oraz W01/W02/W04 użyte do przygotowania kontekstów wydań także nie są rzutem TLC.

Legenda: **K** — rzut katalogu E3.3; **I** — pełny rekord świata, ale wycinek E3.4; **brak** — brak translacji tego przejścia w E3.1–4. Wszystkie poniższe wiersze wymagają w E3.5 wspólnej ramy, priorytetu W06, obserwatorów i porównania `world` oraz `records`.

| ID / operacja | Obecnie | Minimalne uzupełnienie i oczekiwanie | Główna kontrola |
|---|---|---|---|
| T00 `create` | K; p1/r1, `predecessor=none` | Wszystkie ID; argument opcjonalny albo wskazany poprzednik. Zapis v1 i predecessor; typy i cały graf sprawdzane na aktualnym stanie. Nie tworzy nowego ID poza katalogiem. | S12; poprawny następca r3, odmowa złego poprzednika |
| T01 `verify` | K, I; wcześniej E3.2 | Odczyt aktualnych zależności także po T14, wszystkie typy i ID. `checks`, własne suspect i dojrzałość zależności z guard. | S3/S4; brak domyślnego sprawdzania suspect zależności |
| T02 `approve` | K, I; wcześniej E3.2 | Wspólna historia `(id, version)`; dowód i requires_approval bez zmiany reguły. | S1/S2/S3 |
| T03 `reject` | K; wcześniej E3.1–2 | Dodać do pełnego świata, licznik historii dla każdej wersji, także po T09/T10. | S15/L4; trzecie odrzucenie odmówione |
| T04 `baseline` | K, I | Aktualny graf po T14; historia zatwierdzenia/weryfikacji właściwej wersji i pełny dowód. | S1/S2/S3/S4 |
| T05 `open_change` | I | Zachować zgodę i atomowość; propagacja z bieżącego grafu, wszystkie ID i konteksty wydań. | S5/S7a/S10/S11/S15 |
| T06 `challenge` | brak | Istniejące konstrukcje guard/skutków, bez formalnego pytania. DES/CODE, v+1, reset odrzuceń, propagacja i helper; **własne suspect zachowane**. | S1/S5/S15; T13 może być potrzebne po T06 |
| T07 `supersede` | brak | Zgoda jak T05, lecz operacja musi być T07; stan superseded, zużycie zgody, propagacja i helper. Nie tworzy ani nie bazuje następcy, nie zmienia wersji. | S1/S5/S11; osobno T00/W07/T14 |
| T08 `withdraw` | brak | Bramka U, brak pytania; withdrawn, propagacja i helper. Wersja/licznik/własne suspect zachowane. | S1/S5/S6/S7a/S10 |
| T09 `defer` | brak | Z draft/verified do deferred oraz helper. Bez nowej wersji, resetu licznika i bez propagacji. | S1/S7a/S10/S15 |
| T10 `resume` | brak | Z deferred do draft oraz helper. Zachowuje wersję, rejections, suspect i graf. | S1/S7a/S10/S15 |
| T11 `review_no_impact` | I | Czyta aktualne zależności; usuwa wyłącznie własne suspect z dowodem, po dojrzałych zależnościach bez suspect. | S4/S6; brak skrótu po wycofaniu zależności |
| T12 `raise_change` | I | Pytanie tworzone tą samą regułą rekordu co P00, z T05 i bieżącą wersją; wszystkie ID. | S11; pełny rekord pytania, rama produktu |
| T13 `fix_draft` | I | Wspólna relacja, wszystkie ID; czyści tylko suspect szkicu. Bez warunku dojrzałości zależności z T11. | poprawny skutek i ograniczenie from |
| T14 `relink_dependency` | brak | Jawne old/new, dynamiczny graf; jedna zamiana krawędzi; propagacja z grafu **pre**; evidence; bez resetu suspect/wersji. | S5/S12; typy, cykl, poprzednik, zakres |
| P00 `raise` | brak | Utworzenie pełnego nowego rekordu general/change z attributes, `age=max+1`, wersją pobraną z produktu; A/R/U. | S9/S11; odróżnienie błędu wejścia od guard=false |
| P01 `ask` | I; pytania change | Wszystkie general/change, blocking i nieblocking; FIFO z priorytetem blocking; zachowanie całego powiązania. | S9/S11; dostępność i kolejność |
| P02 `resolve` | I; pytania change | General → answered; change → jawne approved/rejected. Dowód DEC wraz z powiązaniem i wynikiem, tylko odpowiedź jednoznaczna. | S1/S11; dokładny records |
| P03 `answer_ambiguously` | brak | Asked → open; zachowanie age/blocking/powiązania/consumed, brak DEC. Guard pozostaje true; nie dopisywać testu tekstu odpowiedzi. | S1/S11; WIT4 |
| P04 `defer_question` | brak | Open/asked → deferred tylko nieblocking przez U; bez zmiany powiązania/age. | S1/S11; odmowa blocking |
| P05 `resume_question` | brak | Deferred → open przez U lub A; zachowanie całej ramy pytania. | S11; wznowione pytanie zachowuje kolejność |
| W01 `declare_ready` | brak | Bieżące in_preparation → ready; kompletność zakresu, tests_ok oraz brak blockerów; dwa ostatnie warunki również dla pustego scope. | S7a; pełne globalne kwantyfikatory |
| W02 `review_pass` | brak | Bieżące ready → reviewed przez R; zapis historii przeglądu numeru wydania w monitorze. | S8 |
| W03 `review_findings` | brak | Ready → in_preparation; każdy finding wywołuje wskazaną w YAML regułę P00 przez R atomowo, zachowując kolejność listy i age. Pusta lista daje zero pytań. | atomowość, blokada W01, rama |
| W04 `accept` | brak | Reviewed → accepted przez U, brak blockerów w pre, dokładna kopia zakresu do snapshot i acceptance z numerem/cytatem. | S7b/S8/S10/S14 |
| W05 `reject_acceptance` | brak | Reviewed → in_preparation przez U oraz jedno nowe blocking/general przez wskazane P00. | S1; atomowość i rama |
| W06 `open_next_release` | brak | Specjalny target=new_release; nowy numer n+1, kopia scope, pusta migawka/protokół, current=n+1, pending=false. Stare accepted identyczne. | S10; priorytet; później L1/L5 |
| W07 `include_replacement` | brak | Argument item; U dodaje wyłącznie dojrzałego, przejrzanego następcę do scope in_preparation; poprzednik zostaje. | S1/S12/S13 |

## 3. Kontrakt wspólnego translatora

Minimalnym kierunkiem jest uzupełnienie istniejącego wzorca `Compiler.expression/effect/action → RawEnabled/RawResult` z `tla_impact.py`, a nie nowy wykonawca oparty na ręcznej tabeli znaczenia ID. Wybrane ID wyszukują definicję; from/to/actor/arguments/guard/effects/evidence/target pochodzą z YAML. Usunąć założenie „pierwsze siedem to produkt, następne dwa to pytanie”, sztywne `range(9)` i sztywny schemat ośmiu pól wejścia. Różne warstwy badania mogą wybierać podzbiór akcji, lecz sam wspólny kompilator ma rozpoznać pełne 28.

### Stan, graf i inicjalizacja

`world = {items, questions, releases, current_release, next_release_required}` pozostaje pełny. Wszystkie osiem ID katalogu istnieje technicznie od Init, także produkty w stanie none; żadne nie jest bez powodu zamrożone w pełnej relacji. Typ i ID są stałe. `depends_on`, predecessor i scope są elementami stanu, z ograniczeniem zapisów wynikającym z modelu. Sekwencja w reprezentacji E2 pola depends_on/scope odpowiada zbiorowi TLA; kolejność `findings`, records i komend odpowiada sekwencji. `"none"` w pytaniu/produkcie pozostaje napisem modelu, a `None` migawki/protokołu osobnym literałem `"__null__"` zgodnie z istniejącym rzutem.

Init należy wygenerować z deklaracji modelu bez wywołania `execution.initial_state`; niezależna literalna wyrocznia sprawdzi wszystkie pola. Historie weryfikacji/zatwierdzenia/przeglądu/odrzuceń są wtedy puste. Wstrzyknięte testy jednego kroku mają jawnie zapisane historie albo nie deklarują badania historycznych S2/S3/S8/S15. Nie wolno inicjować historii przez wnioskowanie „baselined oznacza, że kiedyś zweryfikowano”.

Stałe `Closure` i `GraphAcyclic` trzeba zastąpić funkcjami aktualnego grafu. Dopuszczalny niezależny algorytm TLA: iterowane domknięcie relacji krawędzi po najwyżej liczbie ID, z kontrolą samosiągalności dla cyklu. E2 używa własnego przeszukiwania; translator nie importuje jego `_dependents` ani predykatów zależności. `acyclic_dependencies(e, ids)` sprawdza **cały** graf po hipotetycznej podmianie krawędzi e, również poza zakresem wydania. `dependency_types_ok` porównuje zbiór typów zależności z deklaracją typu, bez wymyślania wymagania „dokładnie jedna zależność każdego typu”.

`dependents(e)` czyta odpowiedni stan w sekwencji skutków; `pre_dependents(e)` czyta niezmienne pre całego kroku. T14 aktualizuje wychodzące zależności e, a oznacza produkty zależne od e, nie produkty zależne od usuniętej krawędzi. Po T14 dalsze T05–T08 i T11 czytają nowy graf. W obecnym legalnym DAG zbiór zależnych od e może być taki sam przed i po zmianie jego własnych krawędzi; brak różnicy na takiej próbie nie dowodzi poprawnego wyboru pre. Tę semantykę sprawdzamy oddzielnie na zrecenzowanej kontrolnej mutacji skutku, jeśli da się ją wyrazić bez nielegalnego cyklu; w przeciwnym razie jawnie raportujemy równoważność w instancji, bez pozornego zabicia mutanta.

### Wejścia i wynik kroku

Przed generatorami przypadków ustalić wspólną normalizację zdarzeń, nie nowe produktowe API. Zachować zgodność z zamkniętym kontraktem E2: actor, ID operacji i przedmiotu, arguments T00/T14/W07, attributes nowego pytania, findings W03, inputs checks/tests/unambiguous/resolution i evidence. Odpowiedź general nie może być normalizowana do approved: akceptuje brak resolution albo answered; change wymaga approved/rejected. Odpowiedź jest wejściem **tego kroku**, bez dziedziczenia poprzedniej resolution.

Rozróżnić cztery wyniki: poprawny pełny następnik z records; odmowa roli/stanu/guard/dowodu/pending bez skutków; błąd wejścia/nieobsługiwana semantyka bez skutków; dozwolony następnik przekraczający bounds jako granica badania. Wariant `evidence=true` może pozostać reprezentantem jawnego rekordu `SIM_DEC/SIM_REF/SIM_QUOTE`, lecz W04 ma własny protokół `{number, quote}`, a P02 dodatkowo wyjściowy DEC `{kind: decision, id, question, quote, simulation, resolution, about, about_version, requested_transition}`. T02/T04/T11/T14/W07 nie tworzą dodatkowego records w E2. W04 zapisuje acceptance w świecie, nie jako DEC w records.

Brak/nieznane ID, brak argumentu, nadmiarowe pola, niepoprawne typy bool i wadliwe dowody należy badać oddzielnie od dostępności poprawnie uformowanych komend. Generator nie może zamieniać tych błędów w procesowe zakleszczenia. Wstępna kontrola całej semantyki obejmuje również nieaktywne guard/skutki, helper, opisy semantyki, obserwatory i deklaracje arguments/target. Zmienione opisy lub DSL poza obsługą dają jawną odmowę generowania.

### Atomowość i wydania

Guard czyta pre. Zwykły krok najpierw stosuje to, potem skutki w kolejności YAML. W06 **nie** stosuje to do starego accepted: n jest lokalnym numerem z pre, nowy rekord jest tworzony z zadeklarowanych skutków, a wskaźnik zmieniany dopiero potem. Priorytet pending wyłącza wszystkie operacje z wyjątkiem operacji o target=new_release; nie zależy od dosłownego ID W06. Samo znalezienie historycznego accepted nie uruchamia kolejnego wydania.

W03/W05 korzystają z reguły zgłoszenia wskazanej w efekcie, włącznie z jej from/actor/guard/effects. Nie wystarczy wkleić rekord pytania z pominięciem zmienionej reguły P00. Dla W03 `[q1,q2]` daje age kolejno max+1/max+2; `[]` jest dozwoloną pustą iteracją; duplikaty, stare ID lub błąd drugiego zgłoszenia nie pozostawiają pierwszego ani cofniętego wydania w stanie wejściowym. Cały krok wydania i utworzenie pytań stanowią jedno następstwo relacji.

Po skutkach wyznaczyć zbiór newly_suspect względem pre i zastosować oba obserwatory z YAML. Kontrole W04 sprawdzają brak blokad i kompletność **przed** podpisem; snapshot kopiuje pola typu i wszystkie item_variables elementów scope, bez technicznego id. S10 porównuje każdy dawniej accepted rekord w całości, także po zmianie grafu, dodaniu scope i nowym odbiorze. Zmiany po odbiorze muszą być widoczne wyłącznie w produktach roboczych i nowszym wydaniu.

## 4. Dziedziny prób i niezależna wyrocznia

Autor wyroczni nie implementuje generatora. Otrzymuje przyjęty model, właściwości, ten dokument i źródła opisów WIT; zapisuje oczekiwania przed RED. Wyrocznia nie importuje E2, translatora ani ich predykatów. E2 jest trzecim uczestnikiem porównania, a nie producentem oczekiwanych następników.

| Dziedzina | Wymagane reprezentanty |
|---|---|
| Role i produkty | A/R/U; każde z 8 ID dla operacji produktu; wszystkie typy i legalne from; co najmniej jedna izolowana odmowa from każdej operacji |
| T00/T14/W07 | Predecessor none i wszystkie ID; dla T14 pary old/new z katalogu; dla W07 każdy item. Poprawność ID i sens guard to oddzielne kontrole. |
| Dane logiczne | Oba checks, tests_ok, unambiguous, obecność dowodu; każda z istotnych składowych dowodu nieobecna/osobno wadliwa |
| Pytania | General blocking i nieblocking; change dla T05 i T07, o każdej istotnej wersji; approved/rejected/answered stosownie do kind; wszystkie P00–P05; stare i nowe ID |
| Uwagi wydania | W03 pusta lista, jedno i wiele nowych ID, kolejność i błędy atomowości; W05 jedno nowe ID; zmieniona nazwa/guard/aktor przywołanej reguły P00 |
| Wydania | Wszystkie 4 stany bieżącego, pending true/false, dwa numery; zmiana w/poza scope, bezpośredni i pośredni wpływ; pusty scope jako osobna instancja |

Nie każdy iloczyn wejść trzeba rozwijać wielokrotnie, jeśli dany argument nie występuje w kontrakcie operacji. W publikowanej macierzy podać domenę każdej operacji i dokładnie wskazać pominięte kombinacje. Odmowy legalnych ID nie mogą zniknąć tylko dlatego, że autor oczekuje jednej szczęśliwej ścieżki. Komendy `Next` nie są filtrowane wyrocznią.

Minimalny pakiet wyroczni: pełny literalny Init; pełne stany/records dla świadków i prób jednego kroku; niezależne `ExpectedEnabled` oraz `ExpectedResult` dla reprezentowanej relacji; katalog odmów z przyczynami; macierz mutant → konkretna naruszona kontrola → oczekiwany błędny następnik. Dwie implementacje zgodne między sobą, lecz sprzeczne z ręcznym oczekiwaniem, zatrzymują pracę do wyjaśnienia.

## 5. Konkretne świadki i przypadki, które mają zadziałać

### Odbiór 1 → wycofanie zależności → ponowna ocena → odbiór 2

Nowy przykład uzupełniający, bez zmiany WIT1–WIT5: od Init wykonać WIT1 (29 kroków). Następnie poniższe dziesięć kroków. Wszystkie niewymienione pola zachowane; q1 jest nowym pytaniem general/blocking. Założenie treści pozostaje demonstracyjne: po wycofaniu r2 operator wyłącza z drugiego wydania również zależny a2. Nie da się udawać naprawy tej krawędzi T14, bo r2 jest withdrawn, a nie superseded.

| Krok po odbiorze | Operacja | Oczekiwany skutek |
|---:|---|---|
| 1 | U: T08(r2) | r2 withdrawn v1; dokładnie a2 suspect=true; pending=true; rekord wydania 1 identyczny |
| 2 | A: W06 | Nowe wydanie 2 in_preparation, scope skopiowane (7 ID), snapshot/acceptance puste; current=2, pending=false |
| 3 | U: T08(a2) | a2 withdrawn v1; jego suspect pozostaje true, co jest dopuszczalne dla inactive; reszta katalogu identyczna |
| 4 | A: W01, tests_ok=true | Wydanie 2 ready: zakres zawiera withdrawn r2/a2, pozostałe produkty baselined bez suspect |
| 5 | R: W03(findings=[q1]) | Wydanie 2 in_preparation; q1 open/general/blocking, age=1, brak DEC |
| 6 | A: P01(q1) | q1 asked; żadne inne pole pytania nie zmienia się |
| 7 | U: P02(q1), jednoznacznie, dowód | q1 resolved/answered; DEC bez powiązania produktu (pola none) |
| 8 | A: W01, tests_ok=true | Wydanie 2 ready |
| 9 | R: W02 | Wydanie 2 reviewed |
| 10 | U: W04, cytat | Wydanie 2 accepted; nowa migawka ma r2/a2 withdrawn; wydanie 1 nadal ma oba baselined i identyczny protokół |

To **39 kroków łącznie**. Przed krokiem 2 T01/P00/W01 mają odmowę pending (z osobnym przypadkiem izolującym pozostałe warunki). Przed krokiem 3 T11(a2) odmawia z powodu withdrawn r2; W01 odmawia z powodu suspect baselined a2. Po kroku 5 W01 odmawia z powodu blocker, a bezpośredni W04 nie może ominąć ponownego W02. Są to oczekiwania specyfikacji; ich wykonanie E2/TLC jest dopiero pracą po przeglądzie.

### Przyjęte świadki i dodatkowe izolacje

1. **WIT1:** 26 operacji produktów + W01/W02/W04. Siedem baselined v1, r3 none/v0; zakres 7; snapshot i protokół dokładne. W każdej roli i bramce jawne dowody; W04 nie zalicza samej gotowości jako przeglądu.
2. **WIT2:** dwa T03 dla r1 v1; po ponownym T01 trzecie T03 odmówione. Dodać osobno T09/T10/T01 pomiędzy drugą odmową a trzecią próbą: rejections nadal 2. Przy T05/T06 nowa wersja ma nowy budżet, a historyczny licznik starej wersji nie znika.
3. **WIT3:** przyjęte 54 kroki: reviewed → zgoda/T07(r1) → T00(r3,predecessor=r1)/T01/T02/T04 → W07 → zmiana a1/T14/T01/T02/T04 → T06(d1)/T14/T13/T01/T04 → T11(c1) → W01/W02/W04. Dwa pytania, 8 ID w scope, r1 superseded; a1/d1 v2 wskazują r3 v1; c1 v1, p1/r2/a2 pełna rama. Przed W07 legalny T14 w-scope odmawia. Nie usuwać r1 z zakresu ani historii.
4. **WIT4:** niejednoznaczna odpowiedź P03 zachowuje age i nie wytwarza DEC; przy ponownym P01 starsze pytanie wyprzedza nowsze tego samego priorytetu. Osobno blocking wyprzedza nieblocking; P04 odmawia blocking, a P05 zachowuje stary age. To świadek kolejki, jeszcze nie dowód L2.
5. **WIT5:** przyjęte 40 kroków od Init: odbiór 1 → P00/P01/P02 zgody a2 v1/T05 → T05 → obowiązkowe W06 → T01/T02/T04(a2 v2) → W01/W02/W04. Dwie osobne migawki a2 v1/v2; wszystkie wcześniejsze accepted identyczne. Osobno wariant T10: odebrane deferred a2 wraca do draft bez nowej wersji i wymusza W06.

Macierz odmów musi izolować każdy składnik T14 i W07 (dojrzałość, suspect, poprzednik, stan wydania, rola, obecność starej krawędzi, brak duplikatu/self/cyklu, typy, zakres), oraz każdy składnik authorized_change dla **T07**, nie tylko dla T05. Strukturalnie niemożliwe w legalnej instancji stany do kontroli typu/cyklu wyraźnie oznaczyć jako wstrzyknięte; nie deklarować ich osiągalności ani temporalnego kontrprzykładu.

W04 bada osobno blocker open i asked zgłoszony **po W02**, przypadek resolved/deferred nieblocking, brak cytatu, brak przeglądu numeru n i poprawny przegląd innego numeru. W01 na pustym scope musi odmawiać przy tests_ok=false oraz osobno przy blocker. Dla W06 wymagane: brak pending → odmowa; pending → jedyny dozwolony rodzaj operacji; stary rekord w całości identyczny; nowy numer/zakres/puste pola zgodne.

## 6. Właściwości i czułość E3.5

Poniższa macierz określa potrzebne kontrole nowej relacji i witnessów. Nie nadaje im statusu pełnego dowodu S/L. Historie monitorów muszą być aktualizowane przez faktyczną operację z poprawną parą ID/wersja albo numerem wydania; nie przez samą nazwę wynikowego stanu.

| Obszar | Niezależna kontrola | Minimalne uszkodzenie ujawniające błąd |
|---|---|---|
| S1 i ramy P | Aktor każdej bramki U; pełna rama P01–P05 | T07/W07 przez A; P03 zmienia about_version lub consumed |
| S2/S3/S15 | Historia wersji w całej ścieżce; rejections i historyczna liczba T03 | T04 na niezatwierdzonym REQ; T02 z draft; T10 resetuje licznik |
| S4/S6 | Dojrzałość zależności z aktualnego grafu, suspect wyjątkiem zapisanym w formule | T11 kasuje flagę przy superseded/withdrawn zależności; T01 pomija dojrzałość |
| S5/S12 | Dokładne zależne, rama grafu i poprzednika, jedna krawędź T14 | Brak propagacji T07/T14; tylko bezpośredni zależni; utrata innej krawędzi; T14 zmienia predecessor |
| S7a/S7b | Kompletność ready/reviewed oraz pełna migawka W04 z pre | T10 bez helpera; brak obserwatora przy zmianie spoza scope; W04 dopuszcza in_preparation |
| S8 | Faktyczny W02 dla tego numeru przed accepted | W04 z ready; monitor zalicza przegląd wydania 1 dla 2 |
| S9/S11 | Jedno asked, konkretna zużyta zgoda oraz dokładny DEC | P01 bez ograniczenia asked; T07 bez consume lub akceptuje zgodę na T05; P02 zmienia wynik/powiązanie |
| S10 | Każdy accepted rekord istniejący w pre identyczny w post | W06 nadpisuje rekord 1; snapshot/zakres zmienia się po T14/W07 |
| S13 | W07 tylko dodaje wskazane ID do in_preparation po pełnym guard | Usunięty poprzednik ze scope, W07 na accepted, brak dojrzałości następcy |
| S14 | W chwili W04 brak open/asked blocker | Guard W04=true, blocker zgłoszony po przeglądzie |
| Zgłoszenia i granice | Pełny rekord P00/T12/W03/W05; atomowość całego kroku; pełny następnik przekroczenia | Stały age; W03 pomija regułę P00; częściowy zapis przy drugim błędzie; ograniczenie maskuje skutek |

Każdy mutant musi mieć pozytywną kontrolę bazową, właściwy kontrprzykład semantyczny i wyjaśnienie, która kontrola go wykryła. Ogólne `Successor` nie może maskować niewrażliwego monitora S10/S15/historii: monitory badamy również odrębnie. Nie liczyć odrzucenia nieobsługiwanego DSL, błędu wejścia, błędu SANY, timeoutu ani ograniczenia jako zabicia mutanta. Redundantny guard lub równoważny mutant w tej instancji wymaga jawnego raportu i alternatywnego przypadku, bez sztucznego dopisywania wyniku.

Kontrole danych: przemianowanie wszystkich 28 ID z naprawieniem **wszystkich** referencji (authorized change, change_operations, requested_transition, wywołania P00, rozpoznane opisy), inna legalna topologia, inny zakres, różna początkowa wersja w próbach lokalnych, różna kolejność age i jawny inny numer wydania w izolacji. Każda kopia ma osobne oczekiwania; wiążący YAML nie jest edytowany.

## 7. Granice i warunki późniejszego pełnego E3

Wspólna relacja nie ma wpisanej głębokości 16 ani biznesowego zakazu czwartego pytania/wydania 3. `test_instance` pozostaje: osiem ID, trzy pytania, trzy wersje, dwa wydania. Uprzęże jednego kroku i konkretnych ścieżek są skończone z konstrukcji. `CHECK_DEADLOCK FALSE` jest w nich dopuszczalne wyłącznie jako obsługa końca próby lub oczekiwanej odmowy; nie jest dowodem braku zakleszczeń.

W granicy badania najpierw należy ocenić dozwoloną akcję, pełny następnik i monitory. Dopiero potem zaznaczyć przekroczenie. Osobne próby: czwarte pytanie P00/T12; W03 tworzące kilka pytań i przekraczające limit w środku listy; wersja 4 przez T05 i T06; W06 tworzące wydanie 3. E2 zgłasza `ExplorationBoundary` i zachowuje wejście. Jak w E3.4, następnik można odczytać przez izolowane powtórzenie ze zwiększonymi wyłącznie bounds, z zachowaniem dowodu oryginalnego wyjątku. Nie wolno wyłączać W06 na granicy i nazywać wyniku błędem procesu ani dowodem zakończenia.

**Pozostaje po E3.5:** pełna osiągalna relacja od Init, zamknięcie stanów w zadeklarowanej instancji albo jawny raport nieukończenia; S na całym grafie; L1 osobną metodą CTL; L2–L5 pod dokładnie zapisanymi F1–F3; mutanty temporalne z rzeczywistymi cyklami/ścieżkami; WIT do przeglądu U; OBS i odbiór E3. Dla CTL naturalnym kandydatem jest odwrotne domknięcie osiągalności od done na pełnym grafie i sprawdzenie, czy obejmuje wszystkie osiągalne stany. Ta metoda wymaga uprzedniej recenzji semantyki granic oraz kompletności grafu; graf obcięty głębokością nie spełnia założenia.

Mapowanie F i analizę wykonalności L prowadzi niezależny R przed kosztownym wykonaniem. Nie dopisujemy fairness, założenia „wszystkie testy kiedyś przejdą”, zakazu dalszego tworzenia pytań lub obowiązku U zatwierdzania zmian tylko po to, żeby formuły przeszły. Jeżeli przyjęta reguła daje legalny przebieg sprzeczny z L, zapisujemy osiągalny prefiks i cykl z oceną F, zgłaszamy U i pozostawiamy v0.7 bez zmian. Samo to mapowanie nie stwierdza, że L/F są spełnione.

## 8. Wykonanie, kryteria E3.5 i przekazanie

Przed generatorem R przegląda: macierz wszystkich 28 przejść, dynamiczny graf, wejścia/rekordy i atomowość P/W, świadki, rozdzielenie błędu/odmowy/granicy oraz granicę wnioskowania S/L. Ustalenia blokujące muszą być zamknięte; jeżeli dotyczą zamiaru, wracają do U. Niniejszy dokument jest gotowym przedmiotem tej recenzji, nie samą zgodą autora na implementację.

Kolejność wykonania po recenzji:

1. Osobna wyrocznia i pełny Init; RED braku wspólnej relacji T00/T03/T06–T10; minimalne uzupełnienie istniejącego kompilatora, GREEN i regresja dotychczasowych wycinków.
2. RED pytań general/P00/P03–P05 oraz pełnego kontraktu T07; GREEN z zachowaniem niezależnych oczekiwań i pełnych records.
3. RED W01–W06, snapshotów/priorytetu i atomowych uwag; GREEN oraz WIT1/WIT2/WIT4/WIT5 i nowy przykład 39 kroków.
4. RED dynamicznego grafu, T00 z poprzednikiem, T14/W07; GREEN oraz przyjęty WIT3 54 kroków i izolowane odmowy.
5. Wszystkie macierze, kontrolowane zmiany danych, mutanty i granice; niezależne odtworzenie dobrane do ryzyka, raport oraz manifest źródeł i surowych wyników. Dokumenty E3.1–4 i ich archiwa pozostają historią.

Kryteria zakończenia **przyrostu**, bez zmiany DoD projektu:

- Wszystkie 28 definicji YAML mają działającą wspólną translację; nieobsługiwane zmiany są jawnie odrzucane. Dla każdej operacji istnieje pozytywny przypadek osiągalny i istotne odmowy, z pełnym porównaniem świata oraz records.
- Pięć przyjętych WIT oraz opisany cykl po wycofaniu wykonane w TLC i E2 od rzeczywistego Init, zgodne z niezależnymi oczekiwaniami. Odtworzenie wybranej ścieżki nie jest opisane jako eksploracja wszystkich przeplotów.
- Każda nowa gałąź semantyki, każda nowa kontrola oraz wszystkie wymienione istotne granice mają wykonane próby; macierz czułości rozlicza wykrycia, równoważności i błędy narzędzia osobno. Nowe mechanizmy mają prawdziwy zapis RED → GREEN, a nie wyłącznie zielone testy po implementacji.
- Pełne stany TLC/E2/wyroczni zgodne w zadeklarowanych próbach, monitory czujne, niezmienny model v0.7 i wykonawca E2, właściwa regresja E2/E3.1–4 bez ukrywania usterek. Koszt i liczebność prób podane z rzeczywistego wykonania.
- Raport zawiera hashe źródeł, toolchain, jawne domeny, czas/liczby stanów tam, gdzie je mierzono, pełne logi/dump/kontrprzykłady i polecenie odtworzenia; R bez otwartych blokerów. Odbiór całego E3 i otwarte L/F/OBS nadal oznaczone jako niewykonane.

**Decyzja agenta E3.5-M1:** przyrost domyka relację krokową przed pełnym dowodem, ponieważ obecne oddzielne wycinki nie mogą obsłużyć dynamicznych powiązań i cyklu wydań. Zachowujemy wzorzec istniejącego kompilatora, a nie wprowadzamy frameworka/API/CLI. To kolejność techniczna wewnątrz E3, nie zmiana jego zakresu.

**Decyzja agenta E3.5-M2:** przykład wycofania r2 kończy się także wycofaniem a2, ponieważ przyjęte T14 wymaga superseded poprzednika. Naprawę z zachowaniem dostarczanego produktu pokazuje osobno przyjęty WIT3. Nie dopisujemy do modelu niezatwierdzonego „zastępowania withdrawn”.

Stan wykonania dokumentu: odczytano źródła zamiaru, YAML, mapowania E3.1–4, bieżące translatory, `execution.py`, predykaty grafu i kontrakt testów uwag wydania. Nie pisano generatora ani wyroczni wykonawczej, nie zmieniano src/tests ani wcześniejszych dowodów. Następny krok: niezależny przegląd tego mapowania oraz wynik badania L/F; potem zamrożenie wyroczni i pierwszy rzeczywisty RED.
