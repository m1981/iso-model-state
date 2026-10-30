# E3.5 — mapowanie pełnej relacji krokowej

**Aktualizacja 2026-10-30:** §1–8 zachowują przygotowanie relacji krokowej z 2026-10-29; jej wykonanie opisuje [raport E3.5](E3-05-RAPORT.md). [§9](#9-dobór-metod-dowodzenia-i-bezpiecznych-redukcji) rozwija metodę dalszego E3 na polecenie U, po analizie kosztu eksploracji. Jest planem zobowiązań dowodowych, nie wykonanym dowodem ani zmianą E3-AC01–09. Wcześniejsza recenzja mapowania nie obejmuje automatycznie tego dodatku. Obowiązują L/F z DEC-PRO-017 i retencja dowodów z E3-DA25; historyczne zapisy poniżej nie przywracają wcześniejszych gwarancji ani pełnych kopii danych roboczych.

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

## 9. Dobór metod dowodzenia i bezpiecznych redukcji

2026-10-30. Polecenie U: „Opracuj w dokumencie E3 na bazie powyzszych analiz”. Cel: uzasadnić gwarancje najtańszą adekwatną metodą, zachowując znaczenie wyniku. Nie uruchomiono nowej eksploracji, nie zmieniono modelu, właściwości, narzędzi ani kryteriów odbioru. Wykonane dotychczas dowody pozostają opisane w raportach; poniższe metody są kandydatami do sprawdzenia. Właściciel opracowania i wykonania: A; niezależna ocena przed implementacją redukcji i kosztownym badaniem: R.

### 9.1. Przedmiot i granice wiedzy

Norma opisuje obowiązki, produkty pracy i oczekiwane rezultaty. Nasz model nadaje wybranym zasadom konkretną semantykę wykonawczą: kolejkę pytań, powiązanie i zużycie zgody, suspect, wydania i W06. Przykłady własnych polityk wskazują INT-008/018/019. Nie traktujemy ich jako jedynej implementacji ISO. Opisany przez ISO proces eksperckich konsultacji i konsensusu [1] nie jest dowodem matematycznym wszystkich przebiegów projektu; opis profilu [2] nie ustanawia obowiązku takiego dowodu. Trudność naszego automatu nie rozstrzyga jakości normy.

| Przedmiot twierdzenia | Adekwatne uzasadnienie | Czego ono nie dowodzi |
|---|---|---|
| Reguła realizuje wymaganie i zamiar U | Odwołanie do normy, INT/DEC, przegląd znaczenia; G6 kontroluje same powiązania | Pełnej zgodności z ISO przez obecność etykiety `iso` |
| Mechanizm zachowuje określoną własność | Dowód/model checking wskazanej formuły, dziedziny i założeń | Poprawności pominiętych zachowań lub prawdziwości materiału wejściowego |
| Python i translator realizują model | Niezależna wyrocznia, testy zgodności, mutanty, przegląd implementacji | Ogólnego dowodu z samej zgodności dwóch implementacji |
| Mechanizm pomaga operatorowi | Historia projektu i zastosowanie użytkowe w E4/E5; koszt i fałszywe alarmy | Korzyści praktycznej z samego wyniku TLC |

Zapis wyniku testu nie jest jakością produktu, zapis zgody nie jest trafnością decyzji, a dozwolone przejście nie oznacza, że aktor je wykona. E3 zakłada działania przez modelowaną relację; nie dowodzi odporności przyszłego narzędzia na zmianę plików poza tym mechanizmem. Granice te wynikają z [karty celu](KARTA-CELU-I-ZAKRESU.md), a nie z nowego wyłączenia obowiązków modelu.

Eksploracja jawna rozwija osiągalne stany i przejścia, współdzieląc już odwiedzone stany; nie musi wyliczać osobno każdej historii. Mimo tego kombinacje produktów, pytań, wersji i historii monitorów mogą powodować eksplozję liczby stanów. Liczba odwiedzonych stanów jest miarą kosztu i zakresu badania, nie samodzielną miarą wiarygodności.

### 9.2. Mapa zobowiązań i metod

Formuły pozostają w [WLASCIWOSCI](WLASCIWOSCI.md), bez kopiowania ich do drugiego źródła. Poniższa mapa obejmuje wszystkie 16 właściwości S i L1–L5. Metody analityczne pomagają skonstruować i sprawdzić dowód; nie zastępują samodzielnie wymaganych dziś wyników TLC/CTL z AC03–05. G0–G6 i zgodność semantyczna AC01–02 pozostają odrębną warstwą, z wykorzystaniem istniejących sprawdzeń zamiast ponownego budowania E2.

| Gwarancja | Preferowana analiza przed dużym grafem | Warunek wiarygodności i wymagane interakcje |
|---|---|---|
| S1 — bramki U | Własność każdego kroku; sprawdzenie aktora we wszystkich bramkach | Rzeczywiste wywołania zagnieżdżone P00, odmowy bez skutków; nie tylko deklaracja listy ról |
| S2/S3/S8 — wcześniejsze zatwierdzenie, weryfikacja, przegląd | Niezmiennik indukcyjny z monitorami historii | Historia przypisana do ID/wersji lub numeru wydania, z pustego Init; nie wywnioskowana z aktualnego stanu |
| S4/S6 — dojrzałość zależności | Zachowanie niezmiennika przez wszystkie kroki | Aktualny graf, zmiany pośrednie, wyjątek suspect, wycofanie i czyszczenie flagi |
| S5/S12 — wpływ i powiązania | Własność kroku oraz lematy o domknięciu grafu i zachowaniu pozostałych pól | Zależni z pre, T14, typy/cykle, niezmienny predecessor po T00; nie zamrażać grafu |
| S7a/S7b/S14 — gotowość i odbiór | S7a jako niezmiennik; S7b/S14 jako własności kroku W04 | Produkt → helper/obserwator → wydanie; późny blocker po W02; pusty zakres i zmiana spoza zakresu |
| S9 — jedno asked | Niezmiennik indukcyjny licznika | Wszystkie operacje tworzące, pytające, odkładające i wznawiające pytania |
| S10 — niezmienność odbioru | Uniwersalna własność kroku dla każdego dawnego accepted rekordu | Wszystkie 28 operacji wraz z helperami/obserwatorami; brak mutacji współdzielonej migawki |
| S11 — konkretna zgoda | Warunek i skutek T05/T07 oraz zachowanie powiązania przez P | Approved/rejected, ID, wersja, operacja i consumed; sprawdzić ponowne użycie i zmianę wersji |
| S13 — rozszerzenie zakresu | Własność kroku W07 i zachowanie zakresu w pozostałych operacjach | W06 tworzy nowy rekord, W07 nie usuwa poprzednika, accepted chroni S10 |
| S15/L4 — budżet odrzuceń | Niezmiennik wiążący licznik z historią ID/wersji; argument, że kolejne T03 zużywają skończony budżet | T09/T10 nie odnawiają budżetu; T05/T06 tworzą nową wersję. Nie wynika z tego zakończenie projektu ani brak innych nieskończonych przebiegów |
| L1 — z każdego osiągalnego stanu istnieje droga do done | CTL przez odwrotną osiągalność na kompletnym grafie instancji; pomocniczo poszukiwanie konstruktywnej strategii dojścia | Żaden osiągalny stan pominięty; dokładne done, pending i granice. Strategia byłaby ogólnym uzasadnieniem dla wszystkich stanów, nie jednym WIT; nie zastępuje obecnego AC04 |
| L2 — brak zagłodzenia pod przesłankami | Argument o obsłudze skończonej grupy poprzedników, po ustaniu admit_ahead i pending; kontrola cykli przy F1/F2 | Uwzględnić priorytety, P03, P05 i wszystkie źródła pytań. Samo „kolejka jest skończona” nie dowodzi obsługi |
| L3 — usuwanie suspect pod przesłankami | Wyprowadzić dostępność właściwej akcji z warunków dziedzinowych, potem zastosować F1; sprawdzić cykle | T00 dla none, T11/T13, settled, stabilność zależności i brak pending; nie zastępować przesłanek założeniem wyniku |
| L5 — obsługa wydań | Trzy osobne zobowiązania: wyjście z ready, obsługa pending, powracająca gotowość; F1/F3 zgodnie z formułą | Tożsamość wydania, W01–W06, odsyłanie i odmowy; nie wymuszać pozytywnego odbioru |

Przykład indukcji: znaleźć pomocnicze `Inv`, wykazać `Init => Inv`, `Inv /\ Next => Inv'` i `Inv => S`. Dla własności kroku wykazać `Inv /\ Next => S_step(pre, post)`; S10 można sprawdzać w tej postaci dla dowolnego numeru n istniejącego w pre. Obejmuje to wszystkie przypadki dozwolone przez formułę, nie wyłącznie osiągalne przykłady z testów. Zbyt słabe Inv może dopuścić nieosiągalne kontrprzykłady — wzmocnienie też wymaga sprawdzenia inicjalizacji i zachowania. Formalny schemat opisuje Lamport [3]. Dowód ogólny może obejmować dowolną długość przebiegu; sprawdzenie jego zobowiązań przez TLC w skończonej dziedzinie nadal ogranicza dziedzinę wyniku.

Podział na produkty, pytania i wydania jest podziałem pracy dowodowej, nie usunięciem ich interakcji. Założenie jednej części musi wynikać z dowodu innej albo być jawnie przyjętym założeniem środowiska. Nie uzasadniać dwóch części wzajemnym, niewykazanym założeniem poprawności. Wspólna relacja, obserwatory i punkty styku z tabeli pozostają przedmiotem AC01/03.

### 9.3. Kandydaci na redukcje — każdy z osobnym obowiązkiem uzasadnienia

| Kandydat | Co może zmniejszyć koszt | Co trzeba zachować / sprawdzić przed użyciem |
|---|---|---|
| Projekcja danych nieczytanych przez regułę | Pominąć w stanie badania nieistotny tekst lub odtwarzalny zapis | Analiza odczytów reguł, monitorów i właściwości. Tekst protokołu jest częścią równości S10: jego niezmienności nie wolno pominąć; reprezentant wymaga uzasadnienia |
| Abstrakcja wersji | Relacje „ta sama / inna wersja” zamiast wielu liczb | Powiązania wszystkich istniejących zgód, historii, migawkowych wersji, świeżość i zużycie zgody; proste zawijanie licznika może przywrócić starą zgodę |
| Normalizacja age | Porządek względny zamiast wartości liczbowych | Priorytet, FIFO, zachowanie age w P03/P05, kolejność findings i dopisywanie nowych pytań; nie usuwać wcześniejszego pytania, które może wrócić |
| Symetria identyfikatorów | Jeden reprezentant stanów różniących się wyłącznie nazwami | Zamiana nazw zachowuje typy, role w grafie/scope/predecessor, reguły i właściwość. Różny typ lub szczególne ID może łamać symetrię; standardowej opcji SYMMETRY TLC nie używać do liveness [5] |
| Redukcja kolejności operacji | Pominąć równoważne przeploty niezależnych kroków | Wzajemne zachowanie enabled i wyniku oraz zachowanie badanej logiki, cykli i fairness. Wspólne pytania, pending i wydania mogą czynić operacje zależnymi [6] |
| Mniejsze instancje | Tanie szukanie błędów i porównywanie redukcji z bazą | PASS dotyczy tej instancji. Bez osobnego twierdzenia o wystarczającym rozmiarze nie uogólniać na większe projekty ani nie zastępować przyjętej test_instance |

Dla abstrakcji bezpieczeństwa potrzebne jest odwzorowanie stanów/kroków, które reprezentuje wszystkie konkretne zachowania i zachowuje interpretację własności. Nadprzybliżenie może dodawać zachowania: brak naruszeń daje wniosek dopiero z tym uzasadnieniem, a znaleziony kontrprzykład trzeba sprawdzić w modelu konkretnym. Pozorny kontrprzykład prowadzi do doprecyzowania abstrakcji (CEGAR [4]), nie do zmiany procesu, żeby test przeszedł. Odtworzenie przykładu jest kontrolą, nie pełnym dowodem poprawności abstrakcji.

Dla L1 `AG EF done` nadprzybliżenie może dodać fikcyjne wyjście i dać fałszywe PASS. Potrzebne jest osobne uzasadnienie zachowania tej formuły, np. odpowiednia równoważność rozgałęzień, albo konkretna strategia realizująca drogę z każdego reprezentowanego stanu. Dla L2/L3/L5 trzeba zachować nieskończone zachowania, enabled i F, również możliwość nieskończonych kroków niewidocznych po projekcji. Redukcja poprawna dla S nie jest automatycznie poprawna dla L ani CTL.

### 9.4. Kolejność wykonania i warunek zakończenia przygotowania

1. **A — skonkretyzować pierwsze zobowiązanie S10.** Na podstawie istniejącej relacji opisać ramę zapisu 28 operacji, helperów i obserwatorów; przygotować formułę kontroli kroku i potrzebne warunki Inv. Zachować mutant nadpisania starego wydania i mutacji migawki. To sprawdzi koszt metody bez budowania kolejnego frameworka.
2. **A — domknąć domeny i granice.** W istniejącym mapowaniu wskazać wszystkie wybory wejść Next, zależności między własnościami i jedną konkretną redukcję, jeśli uzasadnia ją analiza. Przed uruchomieniem zadeklarować limit czasu, pamięci i zapisu oraz warunki przerwania. Nie przyjmować niezmierzonych korzyści; bez korzystnej redukcji pozostaje jawna eksploracja.
3. **R — ocenić metodę przed implementacją.** Sprawdzić zgodność z formułą, kompletność przejść i domen, przeniesienie wyniku redukcji na model konkretny, tożsamość wersji/wydań oraz F. Porównanie z nią małej pełnej instancji i mutanty są kontrolą błędów, nie substytutem uzasadnienia.
4. **A/R — wykonać badania AC03–07 i rozliczyć koszt.** Indukcja/lematy wspierają wymagane TLC; pełna relacja i globalne interakcje pozostają. Dla L1 obowiązuje metoda CTL na kompletnym grafie instancji; dla warunkowych L wymagane są dopuszczalne zachowania spełniające przesłanki i F, przypadki poza przesłankami oraz właściwe mutanty. Ustanie napływu/zmian wskutek bounds nie jest takim świadkiem.
5. **A — złożyć OBS, R — ocenić, U — odebrać E3.** Przy każdym twierdzeniu: przedmiot i wersja, zakres, założenia, metoda, dowód/kontrprzykład, status i ograniczenia. Statusy: spełnione w podanym zakresie, naruszone, nieukończone, błąd narzędzia. Odtwarzalny kontrprzykład ma pokazać operatorowi blokadę lub obejście; PASS ma wskazać, czego nadal nie wiadomo.

Przygotowanie konkretnego badania jest gotowe, gdy ma formułę i AC, domenę wejść i stanów, uzasadnienie ewentualnej redukcji, sprawdzenie granic oraz niewakuistyczności, bazę i mutanta, komendę odtworzenia, budżet zasobów i ocenę R bez blokerów. Niniejsza sekcja określa sposób dojścia do tego wyniku; nie deklaruje jeszcze gotowej redukcji, ogólnego Inv ani liczbowego budżetu następnego uruchomienia.

Po przekroczeniu zasobów wynik pozostaje nieukończony. Nie zwiększać automatycznie budżetu, nie usuwać trudnych zachowań ani nie wzmacniać F. Najpierw wskazać przyczynę kosztu i czy istnieje uzasadniona redukcja. Zastąpienie wymaganego pełnego grafu innym dowodem, zmiana test_instance lub kryteriów odbioru wymaga osobnej konkretnej propozycji do U; samo opracowanie tej strategii tego nie zatwierdza. Nie instalować teraz nowego solvera — zmiana narzędzia nie zastępuje analizy przedmiotu dowodu.

Zgodnie z E3-DA25 aktualizujemy istniejące mapowanie, raport i STAN. Zachowujemy źródła, konfigurację/komendę umożliwiającą odtworzenie, kompaktowe wyniki, hashe i istotne kontrprzykłady; nie dublujemy generowanych modułów, pełnych grafów ani archiwum R. Retencja nie może usuwać jedynego świadectwa uzasadniającego wynik. To strategia dalszego E3, bez nowego etapu i bez przesuwania E4/E5.

### 9.5. Podstawy i zapis decyzji

Źródła metody, analizowane 2026-10-30; nie zastępują przyjętej wersji normy ani dokumentów zamiaru:

1. [ISO — Developing standards](https://www.iso.org/developing-standards.html): eksperci, konsultacje, konsensus.
2. [ISO/IEC 29110-5-1-2 — opis profilu Basic](https://www.iso.org/standard/82669.html): charakter wytycznych zarządzania i wytwarzania; bez migracji źródła normatywnego projektu.
3. [L. Lamport — Using TLC to Check Inductive Invariance](https://lamport.azurewebsites.net/tla/inductive-invariant.pdf): inicjalizacja, zachowanie i implikacja własności; ograniczenia sprawdzania w skończonej dziedzinie.
4. [E. Clarke i in. — Counterexample-guided abstraction refinement](https://www.cs.cmu.edu/~emc/papers/Papers%20In%20Refereed%20Journals/Counterexample-guided%20abstraction%20refinement.pdf): abstrakcja i weryfikacja pozornych kontrprzykładów.
5. [TLA+ — Symmetry Sets](https://learning.tlapl.us/blocking-queue/symmetry/): warunek symetrii specyfikacji/własności i ograniczenie TLC przy liveness.
6. [SPIN — Partial order reduction](https://www.spinroot.com/spin/Man/Quick.html): redukcja równoważnych przeplotów; nie oznacza dostępności takiej redukcji w naszym generatorze TLC.

**Decyzja agenta E3-DA26, 2026-10-30:** dobrać metodę do każdej gwarancji i uzasadniać redukcje przed zwiększaniem eksploracji, ponieważ rozmiar grafu nie zastępuje poprawnego związku między twierdzeniem a dowodem. Zmienia: sposób przygotowania dalszego badania w ramach E3; nie zmienia modelu, S/L/F, test_instance ani DoD. Analiza i tabela są opracowane; wykonanie zobowiązań pozostaje otwarte u A/R według §9.4.

**Przegląd niezależny R, 2026-10-30:** osobny przebieg `e3_liveness_review` ocenił §9 i adnotację statusu wobec E3-AC01–09 i WLASCIWOSCI; brak blokerów dla strategii. Potwierdzono pokrycie 16 S i L1–L5, zachowanie wymagań TLC/CTL, rozróżnienie nadprzybliżenia od dowodu L1 oraz F, niewakuistyczności i bounds. Ocena nie jest przeglądem gotowej redukcji ani odbiorem E3: konkretne Inv/domeny/wyjścia poza bounds oraz zachowania nieskończone dla L pozostają do opracowania według §9.4. Bez nowych plików, testów wykonawczych i TLC.

## 10. S10 — konkretne zobowiązanie i argument zachowania odebranych rekordów

2026-10-30, U: „Dalej”. Realizacja pierwszego kroku §9.4. Przedmiot: kanoniczny `process.yaml` v0.7 i semantyka pełnego atomowego kroku (operacja, helper, zagnieżdżenia, obserwatory). Poniżej jest ręczny argument oparty na ramie zapisów oraz specyfikacja przyszłej kontroli maszynowej. Nie jest to nowy wynik TLC ani odbiór AC03. Nie zmieniamy modelu, wykonawców ani test_instance.

### 10.1. Formuła i wystarczające warunki pomocnicze

Dla stanu w i legalnej, poprawnie uformowanej komendy c niech `Step(w,c,w2)` oznacza `RawEnabled(w,c)` i `w2 = RawResult(w,c).world`, przed odcięciem eksploracji przez bounds. Oceniana własność kroku jest dokładnie S10:

```text
PreserveAccepted(w,w2) ==
  forall n in DOMAIN w.releases:
    w.releases[n].state = accepted =>
      n in DOMAIN w2.releases and w2.releases[n] = w.releases[n]
```

Równość dotyczy całego rekordu: number, state, scope, snapshot (wraz z polami produktów i zależnościami) oraz acceptance z cytatem. Nie zastępujemy jej porównaniem numerów wersji. Chroniony jest każdy rekord accepted w pre, również niebieżący. W04 tworzy nowy odbiór, więc nowy accepted jest objęty ochroną w następnych krokach; poprawność jego początkowej treści należy do S7b/S8/S14.

Dla argumentu przyjmujemy zgodność typów, pól i odwołań z deklaracjami YAML (`WellFormed`) i wartościową semantykę rekordów. To nie założenie S10, poprawności historii ani spełnienia innych S. Konkretny wystarczający niezmiennik numeracji do zgodności W06 i zachowania dziedziny:

```text
ReleaseIndex(w) ==
  w.current_release is a positive integer
  and w.current_release in DOMAIN w.releases
  and DOMAIN w.releases subseteq 1..w.current_release
  and forall n in DOMAIN w.releases: w.releases[n].number = n
```

Stąd `current_release + 1` nie występuje w domenie. Nie trzeba zakładać ciągłości numeracji ani że wszystkie starsze rekordy są accepted. Nie wystarczy natomiast sama świeżość następnego numeru: dla domeny {1,3} i current=1 numer 2 jest wolny, ale po jego dodaniu numer 3 już nie. Silniejszy ReleaseIndex jest zachowywany: Init ma domenę {1}, current=1 i number=1; wyłącznie W06 zmienia domenę/current, dodaje c+1 z number=c+1 i przesuwa current; pozostałe operacje, helper i obserwatory tych pól nie zapisują.

S10 nie wymaga F, pozytywnej odpowiedzi U, kompletności zakresu, dojrzałości zależności, historii przeglądów ani założenia pending⇒accepted. Ich brak nie uprawnia do mutacji starego odbioru. Warunki guard ograniczają legalne kroki, lecz nie są dodatkowo wzmacniane na potrzeby dowodu.

### 10.2. Rama wszystkich 28 operacji

Tabela obejmuje główne skutki i zmianę `to`. Po każdym wierszu stosujemy osobno lematy helpera/obserwatorów poniżej. r oznacza bieżący rekord, c — current_release w pre; żaden wiersz nie zakłada, że S10 już zachodzi dla następstwa.

| Operacje (liczba) | Zapis do wydania / sterowania | Dlaczego accepted z pre pozostaje identyczne |
|---|---|---|
| T00–T04 (5) | Brak bezpośredniego zapisu wydania | Zmiany dotyczą produktów roboczych, nie wartości w snapshot |
| T05–T10 (6) | Wywołanie invalidate_release; produkty, zależni i ewentualnie zużycie zgody | Helper zapisuje r.state tylko przy ready/reviewed; przy accepted zmienia jedynie zewnętrzny pending |
| T11–T13 (3) | Brak bezpośredniego zapisu wydania | Flaga produktu lub utworzenie pytania nie zapisuje snapshot/acceptance/scope |
| T14 (1) | Graf produktów i helper | To samo rozumowanie helpera; wymagane in_preparation dodatkowo wyklucza accepted dla current |
| P00–P05 (6) | Brak bezpośredniego zapisu wydania | Zmieniają pytania i zapisy DEC; stary odbiór jest odrębnym rekordem |
| W01/W02 (2) | r.state | From odpowiednio in_preparation/ready, więc r nie było accepted; inne klucze zachowane |
| W03/W05 (2) | r.state, zagnieżdżone tworzenie pytań P00 | From ready/reviewed wyklucza accepted; skończone złożenie P00 zachowuje stare wydania |
| W04 (1) | r.state, r.snapshot, r.acceptance | From reviewed wyklucza accepted w pre dla r; pozostałe rekordy bez zmian |
| W06 (1) | Nowy releases[c+1], current, pending | ReleaseIndex zapewnia wolny klucz; target=new_release pomija zapis `to` do starego r; wszystkie stare klucze zachowane |
| W07 (1) | r.scope | From in_preparation wyklucza accepted; rozszerzenie zakresu nie modyfikuje starszego rekordu |

**Helper:** dla dowolnego chronionego klucza n: jeżeli n≠current, helper go nie zapisuje; jeżeli n=current i jest accepted, zapisuje tylko pending poza rekordem. Dla innych stanów może zapisać r.state, lecz taki r nie należy do chronionych rekordów z pre.

**Obserwatory:** detect_post_acceptance_change zapisuje tylko pending. detect_new_suspect_before_acceptance zapisuje stan wyłącznie ready/reviewed. Ponieważ główny skutek i helper zachowały chronione rekordy, ich stan nadal wynosi accepted, więc drugi obserwator nie może ich zmienić. To rozumowanie stosujemy w rzeczywistej kolejności skutków; guard obserwatora czyta stan po skutkach, a nie domyślnie pre.

**Zagnieżdżenia i atomowość:** P00 oraz jego obserwatory zachowują stare rekordy, zatem skończona lista findings również je zachowuje przez indukcję po długości listy. Błąd zgłoszenia nie publikuje częściowego kroku. Odmowa albo błąd komendy nie jest legalnym Step; wejście wykonawcy pozostaje niezmienione. Krok bez zmiany stanu również spełnia S10.

Wniosek ręcznego argumentu: z wartościowej semantyki przypisań, powyższej pełnej ramy i zachowania ReleaseIndex wynika `WellFormed(w) /\ ReleaseIndex(w) /\ Step(w,c,w2) => PreserveAccepted(w,w2)`. Do ponawiania tej implikacji potrzeba także `Init => WellFormed` oraz `WellFormed(w) /\ ReleaseIndex(w) /\ Step(w,c,w2) => WellFormed(w2)`. Nie wolno sprawdzać jedynie numeracji i milcząco zakładać dobrze określonych typów/odwołań w następnych krokach. Te zobowiązania inicjalizacji i zamkniętości dziedziny są częścią P1. Przy ich spełnieniu powtarzanie własności kroku daje niezmienność raz odebranego rekordu we wszystkich późniejszych stanach przebiegu. Nie trzeba wyliczać historii dochodzenia do odbioru. Argument nie zależy od liczby kroków, pytań lub wydań; jego przeniesienie na implementację wymaga jeszcze kontroli reprezentacji i realizacji skutków, a wymagany wynik TLC pozostaje otwarty.

### 10.3. Granica między modelem a implementacjami

- **TLA+:** rekordy i zbiory są wartościami. `ProcessCompiler.action` pomija zmianę to dla target=new_release; helper `Invalidate` i oba obserwatory mają rozdzielone zapisy. `Snapshot` buduje wartość z pól produktów. To podstawa argumentu ramy, nie dowód poprawności całego translatora.
- **Python:** `execute_step` pracuje na kopii wejścia; `_context.snapshot` kopiuje również wartości zagnieżdżone, a `_apply_effects` kopiuje wartości przy przypisaniu, także scope i nowy rekord W06. Potrzebne jest zachowanie rozdzielenia pamięci roboczych produktów, migawki i zakresów wydań od Init przez wszystkie przypisania. Samo `deepcopy` całego wejścia nie usuwa już istniejących aliasów wewnątrz wejścia. Wstrzyknięty obiekt, w którym snapshot współdzieli słownik z items, nie spełnia tej reprezentacji.
- **Znaleziona różnica poza ReleaseIndex:** w stanie z domeną {1,2}, current=1, accepted[1] i pending=true Python odrzuca W06, ponieważ klucz 2 istnieje (`execution._apply_effects`). Translator łączy mapy przez `releases @@ (index :> record)`; operator @@ z przypiętego modułu TLC zachowuje lewą wartość przy kolizji, a dalszy skutek przesuwa current na 2. Nie tworzy wtedy nowego rekordu. Takiego stanu nie osiąga kanoniczny Init/Next z ReleaseIndex. **S10 może mimo tej różnicy przejść: nie dowodzi więc poprawności całego W06.** Nie klasyfikujemy tego jako osiągalnego naruszenia S10 ani nie poprawiamy po cichu kontraktu wykonawców. A ma przy konkretyzacji generatora jawnie sprawdzić ReleaseIndex w kontekstach użytych do porównania semantyki; dowolny typowany wstrzyknięty stan nie wystarcza.

Badanie musi oceniać pełny legalny następnik przed bounds. W szczególności W06 z wydania 2 do 3 jest granicą obecnej test_instance, lecz argument zachowania starego rekordu nadal dotyczy tego następstwa. S10 nie uzasadnia ucinania grafu dla L1/L5 ani traktowania braku kontynuacji na granicy jako zakończenia.

### 10.4. Kontrakt kontroli maszynowej i czułości

Zobowiązania do realizacji na istniejącym generatorze, bez nowego frameworka:

| ID | Kontrola | Oczekiwany dowód / ograniczenie |
|---|---|---|
| S10-P1 | Init oraz zachowanie WellFormed i ReleaseIndex przez Next | `Init => WellFormed /\ ReleaseIndex` i `WellFormed /\ ReleaseIndex /\ Step => WellFormed(post) /\ ReleaseIndex(post)`. Jawne predykaty, nie filtr odrzucający błędne post. Wyłącznie pre może być ograniczony sprawdzanym Inv; post ma przejść kontrolę |
| S10-P2 | PreserveAccepted po pełnym kroku | Każda z 28 operacji, wszystkie legalne argumenty w zadeklarowanej dziedzinie, helper/obserwatory i zagnieżdżenia; obecność accepted w pre musi być osiągnięta w próbach, nie sam pusty warunek |
| S10-P3 | Poprawność reprezentacji Pythona | Zmiana produktu i zagnieżdżonej listy depends_on nie zmienia snapshot; zakres nowego wydania nie współdzieli listy ze starym. To odrębne od wartościowej równości TLA |
| S10-P4 | W06 mutuje stary rekord | Mutant dopisujący `release.state := in_preparation` przed utworzeniem nowego wydania ma naruszyć dokładnie PreserveAccepted/AcceptedImmutable, przy wyłączonej kontroli pełnego oczekiwanego następnika |
| S10-P5 | Mutacja migawki przez alias | Kontrolowane uszkodzenie implementacji kopii, a nie samo W04 z błędną treścią początkową. Trzeba wykazać późniejszą zmianę już odebranego snapshot; błąd początkowej kompletności sam w sobie dotyczy S7b |
| S10-P6 | Niepustość i granica | Stare accepted przy current in_preparation/ready/reviewed/accepted, W06 przy current accepted i pending, zmiana w/poza scope, pełny kandydat po przekroczeniu limitu wydań. Odmowa może mieć sens jako kontrola, ale nie zastępuje legalnego przypadku |

Istniejące punkty zaczepienia: `tests/test_tla_process.py::test_history_monitors_detect_mutants_without_successor_oracle` ma niezależny monitor AcceptedImmutable i mutanta W06; `test_all_witnesses_match_oracle_e2_and_tlc` oraz `test_two_release_withdrawal_and_resume_traces` odtwarzają konkretne legalne ślady; `test_full_relation_bounds_preserve_complete_candidate` obejmuje W06 poza bounds. `tests/test_execution.py::test_replay_is_deterministic_and_does_not_mutate_inputs` sprawdza izolację wyników i zagnieżdżonych wartości migawki. To istniejące, skończone próby z raportu E3.5, nie wykonanie P1–P6 dla całej dziedziny.

Do kontroli kroku wystarcza pamięć pre/post i wartość logiczna wyniku S10; nie trzeba przechowywać pełnej sekwencji wszystkich wcześniejszych światów w stanie model checkera. Nie usuwamy przy tym historii wydań z samego świata. Pominięcie pozostałych pól świata lub ograniczenie domeny to osobna redukcja, wymagająca uzasadnienia według §9.3. Powyższa tabela nie deklaruje zamkniętego grafu, gotowej dziedziny wszystkich komend ani zakończonego AC03.

**Decyzja agenta E3-DA27, 2026-10-30:** oprzeć konkretyzację S10 na ramie zapisów i indukcyjnym ReleaseIndex oraz oddzielić wartościowy model od reprezentacji Pythona, ponieważ sam PASS niezmienności może ukryć brak utworzenia nowego wydania. Zakres wykonany: analiza źródeł, pełna tabela 28 operacji, argument i kontrakt P1–P6. Otwarty właściciel A: domeny i budżet konkretnego sprawdzenia P1–P6; R: niezależna ocena tego sprawdzenia przed kodem. Model, AC i istniejące wyniki bez zmian.

**Przegląd niezależny R, 2026-10-30:** `e3_liveness_review` niezależnie przeanalizował YAML, helper, obserwatory, zapis Python/TLA i operator @@ w przypiętym JAR, następnie §10. Zgłoszona uwaga o konieczności inicjalizacji i zachowania WellFormed została uzupełniona w §10.2/P1 i zamknięta po ponownym odczycie. Brak otwartych blokerów dla konkretyzacji zobowiązania (§9.4.1); nie jest to potwierdzenie wykonania kontroli maszynowych P1–P6.

### 10.5. Pierwsza wykonywalna kontrola S10 — dziedzina i budżet

2026-10-30, kontynuacja na polecenie U „Dalej”. Zakres kontrolny (nie pełna indukcja): 28 niezależnych kontekstów `golden_steps()` × current ∈ {1,2} × cztery stany bieżącego wydania × pending ∈ {false,true} × dwa rozróżnialne warianty wartości historycznej migawki/protokołu. Przy current=2 wydanie 1 jest accepted; przy current=1 chroniony rekord występuje tylko dla stanu accepted. Dla każdej operacji zachowujemy jej jawny reprezentant komendy/argumentów z wyroczni; W03 obejmuje dodatkowo listy zero, jedna i dwie uwagi. Po przeglądzie R dodano kontekst T08(r2) poza bieżącym scope z zależnym a2 w scope: łącznie 31 seedów (w tym trzy warianty W03) × 32 = 992 konteksty. Reszta świata pochodzi z danego kontekstu. Rodzina jest skończona i wstrzyknięta: nie twierdzimy, że obejmuje wszystkie dobrze określone stany albo wszystkie komendy możliwe w test_instance. Nie jest to redukcja z udowodnionym przeniesieniem wyniku na całą relację.

Renderer wykorzysta istniejące `prelude/RawEnabled/RawResult`, bez E2 i wyroczni obliczającej następnik w trakcie wykonania TLC. Kontrole: WellFormed i ReleaseIndex w Init kanonicznym oraz wszystkich pre/post rodziny, niezmienność każdego accepted rekordu po pełnym legalnym kroku, liczby legalnych/odmów/niepustych kontroli oraz kandydatów poza bounds. Błędny post nie może zostać odfiltrowany. Każde z 28 ID musi mieć co najmniej legalny przypadek z accepted w pre; odmowy i puste przesłanki raportujemy osobno. Mała osobna macierz wadliwych wartości sprawdzi czułość predykatów typowania/numeracji. Oczekiwane wyniki zgodności kontekstów pochodzą z istniejącej niezależnej wyroczni, nie z translatora.

Mutanty rozdzielone według kontroli: zapis starego state przez W06 i zapis scope do accepted → naruszenie S10; błędna numeracja nowego wydania → ReleaseIndex; niewłaściwy typ snapshot → WellFormed. Kontrola reprezentacji Pythona: izolowana mutacja kopiowania snapshot, początkowa migawka równa bazowej po prefiksie WIT5 do pierwszego W04; potem kontrolowana mutacja listy depends_on w pamięci produktu ma zmienić starą migawkę tylko w uszkodzonej implementacji. Jest to próba reprezentacji poza Step, nie kontrprzykład legalnego przebiegu procesu. Nie zmieniać produkcyjnego wykonawcy. To kontrola późniejszej utraty niezmienności, nie błędnego początkowego odbioru.

Budżet pojedynczego pakietu: najwyżej 8 TLC, do 60 s i 256 MiB sterty Javy każde; cały pakiet do 300 s, 50 MiB roboczego zapisu. Po przekroczeniu budżetu wynik nieukończony, bez automatycznego zwiększania limitu. Reuse istniejącego runnera z wyborem pakietu; końcowy zapis kompaktowy według E3-DA25. Bazę i mutanty uruchamiamy po przeglądzie domeny/założeń, RED przed implementacją renderera. Ukończenie rodziny daje jedynie ograniczoną kontrolę P1/P2/P6 oraz czułości P3–P5; pełne zobowiązania §10.4 i AC03 pozostają szersze.

Przegląd domeny przez R: zakres dopuszczony jako kontrola skończona z czterema warunkami uwzględnionymi w implementacji: WellFormed jawnie obejmuje typy/pola/odwołania i nie zakłada S; wadliwy pre daje błąd konstrukcji, a post nie jest filtrowany; pokrycie jest mierzone na rzeczywistych RawEnabled (z zachowaniem scope W07 i świeżych findings); każdy mutant ma własną kontrolę, a uszkodzenie snapshot musi dać false zamiast błędu ewaluacji. Mutant Pythona uszkadza wyłącznie tworzenie/kopiowanie migawki, nie globalny deepcopy; niezależna wartość poprzedniego odbioru jest zamrożona przed późniejszą zmianą.

Doprecyzowanie dziedziny implementacji: zewnętrzne struktury są normalizowanymi rekordami/funkcjami świata; predykat WellFormed nie jest totalnym walidatorem dowolnych obiektów TLC. W tej rodzinie znaczniki `none` i `__null__` są kodowane jako dwa odrębne model values (NoReference/NoValue), aby nie mieszać typów w porównaniach TLC; nie występują jako zwykłe ID lub cytaty. To lokalne kodowanie, nie ogólne twierdzenie o abstrakcji dowolnych danych. Porównanie pełnych wyników z niezależną wyrocznią obejmuje także odmowy, a wykonanie porównawcze Pythona obejmuje legalne kroki. Mutant z liczbą 0 zamiast snapshot spowodował błąd ewaluacji TLC i nie jest zaliczony do czułości; finalny mutant używa obsługiwanego DSL `release.snapshot := {number: 1}`, którego domena nie jest katalogiem produktów migawki.

## 11. Dziedzina komend i granice pełnego grafu — kontrakt przed implementacją

2026-10-30, po kontroli S10 zapisanej w `13a6478`, na polecenie U „Dalej”. **Przedmiot tej dostawy: specyfikacja i niezależny przegląd; generator grafu i nowe dowody nie zostały jeszcze wykonane.** Reuse wspólnego `RawEnabled/RawResult`; nie budujemy kolejnego wykonawcy. Model v0.7, S/L/F, test_instance i AC pozostają obowiązujące. „Pełny graf w granicach” oznacza wszystkie osiągalne węzły i krawędzie mieszczące się w zadeklarowanej dziedzinie, z jawnym rejestrem wyjść; nie zamknięty model nieograniczonego procesu.

### 11.1. Stan i warunek kompletności

Stan rdzenia to cały `world` z §3, od kanonicznego Init, bez głębokości i bez zadanej sekwencji komend. Domena I zawiera wszystkie osiem ID, łącznie z r3. Granica B: liczba wszystkich pytań ≤3 (także resolved/deferred), wersja każdego produktu ≤3 i liczba rekordów wydań ≤2. Nie usuwamy historii pytań ani odebranych rekordów. Liczba kroków jest nieograniczona: ponowne odwiedzenie tej samej wartości stanu tworzy krawędź/cykl, nie nową kopię historii.

Dla własności historycznych stan badania rozszerzają deterministyczne monitory, inicjowane pustą historią: zweryfikowane i zatwierdzone pary (ID,version), przejrzane numery wydań, liczniki T03 per (ID,version). Ich aktualizacja musi pochodzić z faktycznego kroku, nie z dzisiejszego baselined/accepted. S krokowe sprawdzamy na pre/komenda/post przed połączeniem węzłów; historia records pozostaje wynikiem krawędzi, nie rosnącą sekwencją w stanie. Usunięcie monitorów dla analizy L1 wymaga osobno uzasadnienia projekcji, a nie przypadkowego utożsamienia stanów.

Niech C(w) będzie zbiorem poprawnie uformowanych komend według §11.2, wyznaczanym dla aktualnego w (istnienie i kind pytań, świeżość ID, istniejące produkty), nie jednorazowo normalizowanym od Init. Wymagane zobowiązanie generatora:

`dla każdego legalnego kroku Raw(w,c,w2) pozostającego w B istnieje reprezentant c* w C(w*), którego wynik to w2*; odwrotnie każdy legalny wygenerowany krok ma konkretny odpowiednik.`

Gwiazdka oznacza wyłącznie jawne kodowania z §11.3. Trzeba zachować etykiety operacji, roli i przedmiotu, prawdziwość badanych predykatów oraz dostępność akcji. Samo pokrycie 28 nazw nie wystarcza. Do spełnienia tych zobowiązań wynik nazywa się badaniem profilu reprezentantów, bez deklaracji kompletności względem modelu.

### 11.2. Macierz wyborów komend

W każdej pozycji wybieramy aktora z całego `{A,R,U}`; filtr roli pochodzi z RawReason/YAML, nie z ręcznej listy generatora. Pozwala to wykryć mutanta bramki. Identyfikatory operacji i deklaracje argumentów czytamy z modelu; poniższa tabela używa nazw kanonicznych. Katalog wyborów wejść ma kontrolę zgodności ze schematem i odczytami: nowy argument, nowy odczyt pola lub inny skutek nie może zostać milcząco pominięty.

| Operacja | Przedmiot i zmienne wejścia (poza rolą) |
|---|---|
| T00 | e∈I; predecessor∈I∪{brak}; bez ręcznego odrzucania obecnych produktów lub niedojrzałego poprzednika — rozstrzyga Raw |
| T01 | e∈I; checks_ok(e)∈{false,true}; nie wybieramy jednej flagi dla wszystkich produktów |
| T02/T04/T11 | e∈I; klasy poprawności evidence według akapitu poniżej |
| T03/T06/T08/T09/T10/T13 | e∈I, bez dodatkowych wyborów |
| T05/T07 | e∈I × q∈DOMAIN questions; wszystkie istniejące pytania, także odmowy, stare wersje, niewłaściwe operacje i zużyte zgody |
| T12 | e∈I; świeży ID pytania; pozostałe pola zgłoszenia wynikają ze skutku YAML |
| T14 | e∈I × old_dependency∈I × new_dependency∈I; guard ocenia krawędź, następcę, zakres, typy i cykl |
| P00 | świeży ID; general z blocking∈{false,true}, albo change z blocking=true, about∈istniejące produkty (state≠none), requested_transition∈change_operations. Wersja pobierana ze świata, nie wybierana przez generator |
| P01/P03/P04/P05 | q∈DOMAIN questions; P03 nie uzależniamy od dodatkowej flagi ambiguous, której nie ma w guard |
| P02 | q∈DOMAIN questions; unambiguous_answer∈{false,true}; dla general resolution=answered, dla change resolution∈{approved,rejected}; klasy evidence |
| W01 | bieżące wydanie; tests_ok∈{false,true} |
| W02/W06 | bieżące wydanie, bez dodatkowych argumentów |
| W03 | uporządkowana lista świeżych, różnych ID długości k=0..(3−liczba_pytań), a osobno reprezentant wyjścia k=(3−liczba_pytań)+1; cała lista atomowa |
| W04 | bieżące wydanie; klasy evidence oraz reprezentanci cytatu protokołu |
| W05 | bieżące wydanie i jeden świeży ID dla atomowego zagnieżdżenia P00 |
| W07 | item∈I; klasy evidence, resztę ocenia guard |

Evidence: poprawna, jawna demonstracyjna zawartość wymaganych pól; dodatkowo reprezentant `evidence=false` tam, gdzie poprawność jest odczytywana. W TLC jest to klasa wyniku walidacji, nie nowa zgoda ani ocena jakości materiału. Brak pola, puste wartości, niewłaściwy typ, nieznany aktor/ID i nadmiarowe atrybuty należą do testów adaptera; nie są dodatkowymi zmianami świata. Legalne, ale odmówione przez guard komendy muszą być policzone oddzielnie. Inne nieczytane wejścia mają stałe wartości; wykaz braku odczytu jest warunkiem takiego pominięcia. Nie zakładać, że brak wpisu `evidence` w metadanych oznacza brak wymogu: W04/P02 mają również skutki zapisujące protokół/DEC, a W03/W05 wywołują P00.

Generator może filtrować strukturalnie niepoprawne wejścia, ale nie wolno mu niezależnie przepisywać guardów lub uprzednio usuwać wszystkich niewłaściwych ról/stanów. Pełny legalny następnik, helper i obserwatory zawsze pochodzą ze wspólnej relacji. Stale dane wejściowe, np. resolution po zmianie wersji, nie są dziedziczone z poprzedniej komendy.

### 11.3. Skończone reprezentacje i obowiązki ich uzasadnienia

1. **Nazwy pytań.** Pytania nie są kasowane, a age rośnie przy każdym utworzeniu, także w W03. Nadajemy kanoniczne q1, q2, q3 według kolejności powstania; q4 służy pierwszemu przekroczeniu. Zachowujemy wszystkie odwołania i kolejność listy. Dla wnętrza B age jest dokładnie 1..liczba_pytań, więc nie zawijamy licznika ani nie odzyskujemy ID resolved. Konkretną dowolną nazwę, także napis `none` dopuszczany przez adapter, można mapować na nazwę kanoniczną, o ile audyt potwierdzi brak porównania z nazwą produktu, literałem lub tekstem dowodu. Istniejące pytanie pozostaje tym samym q w zobowiązaniu L2/F2. To uzasadnienie zmiany nazw danych; nie włączamy opcji SYMMETRY TLC dla liveness.
2. **Findings.** Różne nazwy świeżych ID przy tej samej długości listy są objęte powyższą zmianą nazw. Każda pozycja otrzymuje własny rekord i age w kolejności. Dla k≤wolne_miejsca generujemy wszystkie długości, nie tylko [] i jedno pytanie. Dla k>wolne_miejsca istnieje rodzina wyjść o dowolnej skończonej długości; minimalny reprezentant dowodzi tylko istnienia przekroczenia. Uzasadnienie klasyfikacji całej rodziny: kanoniczne P00 ma guard=true, nie zmienia wydania/pending, tworzy jeden nowy rekord, lista ma wyłącznie świeże ID. Nie uogólniamy kontroli pełnego post/S reprezentanta na dowolne dłuższe listy bez osobnego lematu. Zmiana semantyki zagnieżdżonego P00 unieważnia ten certyfikat.
3. **Cytaty i dowody.** Cytat zapisany w acceptance pozostaje częścią świata i równości S10. Wewnątrz B W04 zapisuje co najwyżej dwa protokoły; użyjemy trzech rozróżnialnych, poprawnych reprezentantów cytatu, zachowując wariant „ten sam co poprzednio” oraz „inny”. Trzeci obejmuje pierwszy odbiór poza granicą wydań, jeśli jest osobno badany. Uzasadnienie wymagane przed przeniesieniem wyniku: poza walidacją formy i równością rekordu żadna reguła ani monitor nie analizuje tekstu; konkretne różne cytaty można injektywnie przemianować w obrębie tych zapisów. Powtarzalne cytaty/ID DEC z P02 są wyjściem krawędzi, nie wpływają na następny stan; zgodność records pozostaje osobnym obowiązkiem. Nowy odczyt tekstu, dodatkowy zapis protokołu albo mutant wprowadzający szczególny literał wymaga aktualizacji dziedziny lub jawnej odmowy generowania, nie pozornego PASS.
4. **Znaczniki braku i typy.** Kodowanie musi rozróżnić None migawki, opcjonalny brak referencji i zwykły napis `none` w cytacie/ID. Lokalne globalne zastąpienie tekstu użyte w rodzinie S10 nie jest dopuszczonym koderem pełnego grafu. Potrzebna jest normalizacja zależna od pola/typu, z testami kolizji nazw i błędów typów TLC. Stany/enumeracje nie stają się automatycznie tym samym co brak wartości.
5. **Brak pozostałych redukcji.** Wersje, rejections, graf, scope, predecessor, flags, historia wydań i monitory pozostają jawne. Nie stosujemy zawijania wersji, usuwania pytań, ograniczenia liczby prób, zamrażania produktów, redukcji przeplotów ani odcinania głębokością. Ewentualny kolejny iloraz stanu wymaga własnego dowodu według §9.3.

### 11.4. Graf wnętrza oraz jawne wyjścia

Dla każdego osiągniętego w∈B i c∈C(w): odmowa nie zmienia świata; legalny krok daje pełne w2/records i kontrolę właściwości kroku. Jeżeli w2∈B, zapisujemy krawędź i eksplorujemy nowy węzeł. Jeżeli w2∉B, zapisujemy przyczynę, etykietę i pełny konkretny następnik reprezentanta; rodziny niewyliczonych wyjść, zwłaszcza W03, mają osobną klasyfikację. W06 2→3 oraz wersja 3→4 nie są wyłączane przez guard. Przy jednoczesnych przekroczeniach raport podaje cały zestaw przekroczonych ograniczeń, nawet gdy istniejący Boundary zwraca pierwsze z nich.

Nie łączymy wszystkich wyjść w węzeł `done` ani w zwykły stan z samopętlą. Krawędzie graniczne pozostają **nieznaną kontynuacją**. Raport rozróżnia:

- `interior_complete`: kolejka nowych stanów jest pusta, każdy osiągnięty węzeł ma rozliczone komendy i wyjścia, a zobowiązania reprezentacji są spełnione;
- `incomplete_resources`: czas, pamięć lub dysk zatrzymały badanie; brak uprawnienia do wniosku o wszystkich stanach;
- `violation`: rzeczywisty, odtwarzalny świadek, z zaznaczeniem czy mieści się w B;
- `tool_error` / `representation_unproven`: błąd wykonania lub niewykazane przeniesienie wyniku.

Zobowiązanie przed statusem kompletności: liczba rekordów pytań i wydań oraz wersja każdego produktu są niemalejące w kanonicznej relacji od Init. T00 tworzy tylko none z wersją 0, T05/T06 zwiększają wersję, pozostałe kroki jej nie obniżają; pytań i wydań nie usuwa się. Po wyjściu poza B nie ma więc powrotu do B: brak eksploracji zewnętrznych kontynuacji nie pomija nowej ścieżki do wnętrza. Mutant usuwający rekord lub obniżający wersję unieważnia ten argument i wymaga osobnej klasyfikacji badania.

Kompletność wnętrza nie wymaga braku wyjść, ale **nie jest** zamknięciem grafu nieograniczonego procesu. Liczymy wszystkie krawędzie, także równoległe z różnymi rolami/operacjami/odpowiedziami i legalne samopętle; zachowujemy albo odtwarzamy z pre/komendy/post także admit_ahead(q) i scope_change; drzewo odkrycia/ścieżka rodziców nie jest grafem do analizy cykli. Brak legalnej akcji Raw, wyłącznie wyjścia poza B, wyczerpanie zasobów oraz odmowa komendy są różnymi wynikami. Odmowy mogą reprezentować bezczynność, lecz nie wykonanie akcji wymaganej przez fairness. Jawny stutter nie uprawnia do nazwania procesu zakończonym.

### 11.5. CTL i postęp: czego ten graf nie rozstrzyga

**L1 — odwrotna osiągalność.** Na kompletnym wnętrzu obliczyć najmniejszy zbiór Win zawierający dokładnie stany spełniające obowiązujące done oraz wszystkie stany mające wewnętrzną krawędź do Win. Jeżeli każdy osiągnięty stan należy do Win, daje to drogi zakończenia wewnątrz B dla wszystkich tych stanów; nie dowodzi niczego o stanach osiągalnych dopiero po wyjściu. Dla stanów poza Win obliczyć możliwość dojścia do nieznanego wyjścia: takie stany mają wynik unknown, nie automatycznie naruszenie L1. Dopiero osiągalny stan poza Win, z którego nie ma drogi ani do done, ani do wyjścia, daje zamknięty zbiór bez możliwości zakończenia. Analiza L1 nie przyjmuje F jako dodatkowego filtra.

**Niepustość fairness — ustalenie analityczne A/R.** W kanonicznym modelu i F1 nie ma nieskończonego uczciwego przebiegu, który w całości pozostaje w B: pytania nie są kasowane, więc w B jest co najwyżej trzy ich utworzenia; W06 zwiększa numer, więc co najwyżej jedno wykonanie w B. Po ostatnim W06 albo pending pozostaje prawdziwe (W06 jest stale dostępne i WF nakazuje je wykonać), albo pending ostatecznie nie występuje. W drugim przypadku P00 z rolą A oraz z rolą R i świeżym ID jest stale dostępne, więc F1 nie pozwala na trwałe zaprzestanie tworzenia pytań. W obu przypadkach przebieg musi opuścić granice. Dotyczy to także stanu done: done nie wyłącza P00. Argument wymaga indukcyjnego pending⇒current.accepted i świeżości numeru, nie założenia, że bounds są regułą biznesową.

Skutek: zamknięcie grafu limitem trzech ID i liczenie F od przyciętego Next dałoby inną fairness; liczenie F od Raw przy zamkniętym grafie może dać puste założenia. **Żaden taki PASS nie zamknie AC05.** Nie zmieniamy F ani nie zabraniamy nowych pytań. Dla L2/L3/L5 pozostaje osobne zobowiązanie A/R: uzasadniona abstrakcja zachowująca nieograniczony napływ/odnawianie i zobowiązania do konkretnego q/e/n lub metoda dowodowa z jawnymi lematami i wymaganymi kontrolami TLC. Sama większa stała max_questions nie rozwiązuje problemu.

Przyszłe mapowanie temporalne musi zachować F1 per przedmiot/operacja/rola A/R, F2 per q z alternatywą approved/rejected i F3 jako wybór U opuszczający verified/reviewed. Świeże ID oraz legalne dane pozostają egzystencjalnym wyborem. Nie dodajemy SF(W04), obowiązku pozytywnej odpowiedzi ani osobnego obowiązku każdej wartości wejścia. `tests_ok` jest dzisiaj wejściem kroku; przed kodowaniem `FG tests_ok` trzeba opisać obserwację środowiska również poza W01 i podczas stutter oraz wykazać zgodność z przyjętą dostępnością. Dopisywanie domyślnego true do nieczytanych pól komendy nie jest takim uzasadnieniem. To otwarte mapowanie temporalne, nie blokada wykonania grafu S/CTL ani nowe założenie procesu.

**Pomocniczy kandydat certyfikatu L1:** z dowolnego osiągalnego stanu najpierw W06, jeżeli pending. Gdy current jest accepted i brak pending, done już zachodzi. W przeciwnym razie T00(predecessor=none) dla elementów none, a T08 dla każdego istniejącego nieterminalnego elementu, aż wszystkie są superseded/withdrawn. Przy nieaccepted helper/obserwatory nie ustawiają pending. Ranga `2·liczba(none) + liczba(draft,verified,approved,baselined,deferred)` maleje o jeden na każdym kroku produktu: najwyżej 16 takich kroków plus jedno W06. Pytania nie blokują T00/T08. Potrzebne lematy: aktualny graf zachowuje typy i acykliczność (T14), pending implikuje accepted, numer W06 jest świeży. Strategia może przekroczyć B przez W06; jest kandydatem uzasadnienia kontynuacji, a nie wykonanym certyfikatem ani zastępstwem AC04. Odpowiada też sensowi L1: możliwość zakończenia obejmuje rezygnację z produktów, nie obietnicę wartościowej dostawy.

### 11.6. TDD, budżet i warunek zakończenia najbliższego przyrostu

Najbliższe wykonanie obejmuje generator wyborów, jawne wyjścia i próbę eksploracji; nie obiecuje zamknięcia całego E3 jednym przebiegiem. DoD tego przyrostu:

1. Przed kodem R ocenia tabelę i obowiązki reprezentacji. Niezależne oczekiwania obejmują Init, trzy zajęte miejsca pytań, P02 w obu rodzajach, zgodę approved/rejected/stara wersja/consumed, T00 poprzednika, T14/W07 i atomowe W03 długości 0..4. RED ma wykazać rzeczywisty brak generatora lub zachowania, nie sztucznie odwrócone oczekiwanie.
2. Implementacja korzysta ze wspólnego translatora. Kompletność wyborów sprawdzana przez porównanie zbiorów z niezależnym enumeratorem na małych domenach i konkretnych kontekstach; enumerator nie importuje katalogu wyborów implementacji. Kontrole przemianowania pytań/cytatów obejmują równość/różność, kolizję napisu none i porządek findings. Uzasadnienia §11.3 muszą być zamknięte przed nadaniem statusu interior_complete względem modelu.
3. Mutant generatora pomijający rejected, T07 jako requested_transition, drugie pytanie, rolę R dla P00, W03 z kilkoma uwagami albo W06 poza B musi zostać wykryty przez właściwą kontrolę zbioru/wyjść. Mutant zakwalifikowania boundary jako done ma dać błędny wynik CTL na ręcznie ustalonym małym grafie. Osobno cykl bez done, droga do done i droga tylko do unknown. Brak narzędzia i timeout nie są zabitymi mutantami.
4. Graf od kanonicznego Init z całą instancją: kolejka, pełne następstwa i etykiety, granice, monitory zgodnie z zakresem aktualnego sprawdzenia. Porównać wybrane krawędzie z niezależną wyrocznią/Pythonem oraz odtworzyć świadków; nie zastępować tym kompletności. Przy nieukończeniu podać rozmiar odwiedzonego fragmentu i pozostałą kolejkę, bez PASS S/L całości.
5. Niezależny R odtwarza mały test kompletności i przypadki granic oraz sprawdza uczciwość raportu. Dopiero właściwe wyniki rozliczają odpowiednie AC; odbiór E3 pozostaje po stronie U.

**Dolne oszacowanie kosztu, sprawdzone niezależnie przez R:** nawet bez weryfikacji, bazowania, zmian wersji, zależności i odbiorów istnieje co najmniej `4^8 × (1+2+4+8) = 983 040` różnych osiągalnych worldów wewnątrz B. Każdy produkt może mieć stan none/draft/deferred/withdrawn przez brak kroku, T00, T00→T09 lub T00→T08. Niezmieniony graf ma właściwe typy i jest acykliczny; suspect od T08 nie blokuje tych kroków. Przy wydaniu in_preparation i pending=false można niezależnie utworzyć i rozwiązać kolejno 0–3 pytania general z dowolną kombinacją blocking (2^q). Projekcje na stany produktów i rekordy pytań rozróżniają te światy, niezależnie od dodatkowych różnic suspect. To konstruktywny dolny szacunek, **nie wynik enumeracji/TLC ani prognoza sekund/bajtów**. Już ten podzbiór uzasadnia brak obietnicy zakończenia pełnego grafu w poniższym budżecie. Nie uruchamiać kolejnych coraz większych limitów tylko dlatego, że pierwsza próba nie domknie grafu.

**Budżet próby wykonawczej:** najwyżej 8 TLC do sprawdzeń generatora po 60 s / 256 MiB sterty oraz jedna eksploracja do 300 s / 512 MiB sterty, jeden worker. Łącznie do 900 s czasu, 100 MiB danych roboczych; używamy istniejącego toolchainu, bez instalacji i bez automatycznego zwiększania limitów. Limit czasu/dysku kontrolowany z interwałem i końcowym pomiarem, ograniczenie sterty przekazywane Javie. Pozostała pamięć procesu/JVM nie jest ograniczona samym Xmx. Przekroczenie oznacza incomplete_resources, nie redukcję głębokości ani zmianę YAML. Po zbyt kosztownej próbie A analizuje liczby i proponuje uzasadnioną redukcję, zamiast ponawiać identyczne badanie z większym limitem.

W Git zachować aktualizację istniejących plików, kod/testy i jedną kompaktową paczkę dowodów. Pełny roboczy graf tylko w ignorowanym katalogu, jeżeli mieści się w budżecie; do dowodu CTL potrzebna jest kompletna relacja krawędzi, nie tylko drzewo TLC. Jeżeli ekspozycja wszystkich krawędzi lub zasoby nie pozwolą na kompletny odczyt, CTL ma status niewykonany. Przed usunięciem własnych odtwarzalnych danych zachować logi, kontrprzykłady, parametry, hashe, liczby stanów/krawędzi i wynik kontroli kompletności eksportu; hash nie zastępuje treści nieodtwarzalnego świadectwa.

**Decyzja agenta E3-DA29:** najpierw uzasadnić kompletny generator wyborów i jawne wyjścia, a wyniki S/CTL oddzielić od wymagającego odrębnej metody postępu; nie przycinać legalnego P00/W06, żeby uzyskać temporalny PASS. Otwarta odpowiedzialność A: implementacja w TDD i zobowiązania reprezentacji; R: recenzja przed implementacją i odtworzenie; A/R: metoda L/F z niepustymi przesłankami poza samym skończonym wnętrzem. Nie zmieniono przyjętych gwarancji ani kolejności E3–E5.


**Przegląd R — 2026-10-30:** `e3_liveness_review` niezależnie sprawdził źródła oraz końcowy §11. Brak blokerów specyfikacji przyrostu; osobno potwierdził konstrukcję dolnego oszacowania 983 040 stanów. Zamknięto uwagi o stanowym C(w), zachowaniu wszystkich rekordów pytań, rodzinie wyjść W03, braku powrotu do B, cytatach, etykietach zdarzeń, tests_ok i niepustości fairness. Warunki przed interior_complete — reprezentacja, monotoniczność, kompletność wyborów i eksportu — pozostają zadaniami wykonawczymi. Recenzja nie jest dowodem S/L, wykonaniem TLC ani odbiorem U.

### 11.7. Realizacja reprezentacji — przed próbą wykonawczą

Generator `tla_choices.py` opisuje iloczyny wyborów w jednym katalogu odczytywanym przez backend Python i TLA+. Niezależny `choices_oracle.py` ma własny literalny katalog; nie importuje implementacji ani normalizatora. Semantyczny hash zamyka guard/skutki/argumenty i helpery z v0.7; nowy odczyt albo zapis wymaga przeglądu, zamiast automatycznej deklaracji kompletności. Dopuszczone bounds są nie większe od 3/3/2; role wybierane są wszystkie, także gdy kontrolny mutant zmienia rolę przejścia. Mniejszy graf kontrolny jest wyraźnie osobnym profilem.

Uzasadnienia reprezentacji dla tej zamrożonej relacji: nazwy q są używane wyłącznie jako klucze/ID rekordu oraz wskazanie pytania w komendzie/records. Reguły nie porównują ich z ID produktu lub treścią dowodu; priority/FIFO czyta blocking/age. Utworzenie dodaje jedno age=max+1, nic go nie usuwa ani nie zmienia, więc kanoniczne nazwy według kolejności utworzenia zachowują wszystkie odwołania i porządek (także w W03). P03/P05 nie odnawiają wieku. W03 z większą listą tworzy wyłącznie dodatkowe świeże blocking/general, zatem długość remaining+1 świadczy o istnieniu wyjścia, a indukcja po dalszych pozycjach potwierdza pozostawanie poza limitem; nie utożsamiamy wszystkich ich post.

W04 jest jedynym zapisem acceptance; nie analizuje cytatu, a każde wydanie może być odebrane najwyżej raz. Wewnątrz dwóch wydań istnieją najwyżej dwa zapisane cytaty: ich wzorce równości/różności mieszczą się w trzech reprezentantach. Pola quote z P02 nie wracają do świata. Pozostawienie cytatu w równości S10 i test różniących się wartości jest konieczne; nie dowodzi autentyczności ani prawdziwości dowodu. Semantyczny pin chroni te przesłanki przed nowym odczytem tekstu lub dodatkowym zapisem. Wykonane w TLC przemianowania pytań obejmują none i p1; wpis q3→__null__ w słowniku testu nie został użyty przez konteksty golden. Dla __null__ wykonano test literalnego kodowania, nie ten wariant TLC. Zwykły cytat none jest badany w rzeczywistym W04.

`graph_literal` koduje None wyłącznie w polach snapshot/acceptance jako model value NoValue. Nie zastępuje globalnie napisów. Opcjonalne referencje zachowują literal none w swoim polu, a takie samo brzmienie zwykłego ID pytania lub cytatu pozostaje tekstem w innej roli. Całe definicje Init/NormalizeRelease mają osobne typowane kodowanie; NormalizeRelease jest wywoływane wyłącznie dla nowego, pustego rekordu W06, co gwarantuje przypięty skutek. Parser rozróżnia model value od napisu i zachowuje klucze historii (ID,version).

Eksport wykorzystuje dwa techniczne kroki TLC: Choose przechowuje pełne pre, command i post/records/historię/granice, Commit przechodzi do wewnętrznego następnika. Wybór pozostaje legalnym krokiem procesu, a Commit jest techniczną fazą eksportu, nie dodatkową akcją aktora. Krawędź graniczna nie ma Commit. Fazy nie są używane do temporalnego PASS; CTL analizuje odtworzone wierzchołki procesu, nie fazy. Daje to w dumpie osobny rekord każdej równoległej etykiety, nawet gdy P00 A/R/U tworzy tę samą wartość świata. Kompletność eksportu wymaga zakończenia TLC, zgodności liczby stanów, braku duplikatów, obecności źródeł i wewnętrznych celów oraz osiągalności wszystkich wierzchołków od Init. Narzut pamięci/dysku podlega temu samemu budżetowi; nie obiecujemy zakończenia eksploracji.

Zakres monitorów tej próby: S1/S2/S3/S8/S10/S15, numeracja/pending i monotoniczność bounds. Pozostałe S nie są zaliczane. Wyjściowe records są zachowane na krawędzi; testy następników porównują je osobno. Nie przyjmujemy jeszcze dowodu L/F. Różnica kolejności diagnostyki pozostaje jawna: dla niedostępnego T12 na none niezależna wyrocznia może wcześniej wskazać wadliwy link pytania, podczas gdy Raw odmawia from; oba wyniki są bez skutków, zgodność legalności jest badana osobno.

**Ograniczenie wykonania, 2026-10-30 — DEC-PRO-019:** dalsze prace §9.4/11.5–11.6 podlegają przyjętej kampanii [E3-LIMIT-01](E3-KRYTERIA-ODBIORU.md#propozycja-granicy-prac-e3--e3-limit-01); po K1 brak gotowej metody prowadzi do raportu K3. Dotychczasowe argumenty i kryteria bez zmiany; limity nie odnawiają się po przekazaniu sesji.

## 12. K1 E3-LIMIT-01 — wykonalność domknięcia

2026-10-30, DEC-PRO-019. Analiza kanonicznego modelu v0.7 i kodu `f90efc9`, bez nowego TLC. Poniższe są argumentami ręcznymi i oceną metody, nie nowym wynikiem model checkera ani zmianą AC. Niezależny R: `e3_limit_review`.

### 12.1. Konstruktywny argument L1 i jego granica

Dla skończonego zbioru N produktów niezmienniki potrzebne do strategii z §11.5 można uzasadnić po klasach zapisów pełnej relacji:

| Lemat | Init i zachowanie przez wszystkie 28 operacji |
|---|---|
| Typy produktów i poprawność typów zależności | Init ma stały zbiór ID i typów, zgodne zależności. Żadna operacja nie zmienia typu/zbioru produktów. T00 pozostawia depends_on bez zmiany; T14 jest jedyną zmianą krawędzi i wymaga dependency_types_ok. Pozostałe operacje pozostawiają graf. |
| Acykliczność grafu | Init jest DAG; jedyna zmiana krawędzi T14 wymaga acyclic_dependencies dla całego grafu po zmianie. T00 sprawdza tę samą własność bez zmiany krawędzi. Zmiany state/suspect nie tworzą krawędzi. |
| Indeks wydań i świeżość | Init: domena wydań={1}, current=1, number=1. Tylko W06 tworzy rekord i zmienia current, dodając n+1 do domeny 1..n; nie usuwa poprzednich. Pozostałe przejścia nie zmieniają number/current ani domeny. |
| pending ⇒ current.accepted | Init pending=false. Ustawienie true w invalidate_release lub obserwatorze następuje tylko dla accepted. Gdy pending=true, priorytet dopuszcza wyłącznie W06; ten tworzy in_preparation i kasuje pending atomowo. Pozostałe przejścia nie mogą zastać pending=true i pozostawić go przy nieaccepted. |

Dowód konstruktywny dotyczy legalnych komend z właściwymi aktorami i dostępnym poprawnym formalnie dowodem, zgodnie z przyjętą abstrakcją evidence. Nie twierdzi, że operator zechce je wykonać.

Strategia: jeżeli done, zakończ. W przeciwnym razie przy pending wykonaj W06 jako A (from/guard i świeży numer wynikają z lematów). Aktualne wydanie jest teraz nieaccepted: gdyby accepted bez pending, done już zachodziłoby. Dla każdego none wykonaj T00(predecessor=none) jako A; guard wynika z typów/DAG i nie zależy od dojrzałości zależności ani suspect. Dla każdego draft/verified/approved/baselined/deferred wykonaj T08 jako U; guard=true. Kolejność produktów może być dowolna. Propagacja suspect nie zmienia ich stanów, a nieaccepted nie ustawia pending, więc strategia pozostaje dostępna. Stan końcowy: wszystkie produkty superseded/withdrawn i pending=false, czyli dokładnie obowiązujące done.

Ranga `2·count(none) + count(draft,verified,approved,baselined,deferred) + bool(pending)` jest nieujemna i na każdym wybranym kroku maleje o jeden. W06 zmniejsza ostatni składnik, T00 zamienia wagę 2 na 1, T08 zamienia 1 na 0. Co najwyżej 2N+1 kroków, dla N=8 najwyżej 17; wcześniejsze accepted bez pending kończy strategię od razu. Produkty w superseded/withdrawn nie wymagają działania. Pytania nie blokują tych trzech przejść.

**Co ustalono:** ręczny argument istnienia skończonej drogi w modelu konkretnym, obejmującej prawo U do wycofania pracy. **Czego nie ustalono:** maszynowo sprawdzonego certyfikatu ani CTL na kompletnym grafie wymaganym przez DoD4/AC04. W06 może wyjść do wydania3; nie wolno na tej podstawie zaliczyć brakującego fragmentu grafu ani utożsamić drogi wycofania z wartościową dostawą. Nie zmieniamy AC04, aby ten argument sam wystarczył.

### 12.2. Jedyny kandydat redukcji: usunięcie technicznych wierzchołków

Wybrano kontrakcję Choose→Commit do jednego kroku na `(world,history)`. Motywacja: w poprzednim fragmencie 20 495 z 25 340 pełnych rekordów stanowiły krawędzie; usunięcie ich jako wierzchołków nie wymaga od razu nowej abstrakcji danych biznesowych. To redukcja reprezentacji, nie liczby różnych światów.

Warunki poprawności: każda legalna komenda Raw daje ten sam pełny następnik i aktualizację historii; wszystkie kontrole kroku są wykonane przed bounds, również dla wyjść. Po ukończeniu eksploracji trzeba odtworzyć wszystkie etykiety/wyjścia z pełnego Commands i Raw, sprawdzić domknięcie i dopiero użyć CTL. Drzewo rodziców nie wystarcza. Zachowanie bezpieczeństwa i takiego grafu nie stanowi osobnego dowodu zachowania fairness/LTL. Nie implementowano tego kandydata.

**Konstruktywna dolna granica kosztu:**

1. Każdy z 8 produktów może niezależnie mieć stan none, draft (T00), deferred (T00,T09) albo withdrawn (T00,T08). Wydanie pozostaje in_preparation; pending=false. Propagacja suspect nie blokuje tych kroków, nie zmienia typów/DAG ani wyboru stanów. Otrzymujemy co najmniej 4^8 różnych projekcji stanów produktów; inne wartości mogą tylko zwiększyć liczbę światów.
2. W każdym z tych światów utworzyć trzy general/nonblocking przez P00 i natychmiast odkładać przez P04. Dla dowolnie wybranych pytań docelowo resolved wykonywać pojedynczo P05→P01→P02 (odpowiedź jednoznaczna, poprawny evidence); inne nierozwiązane są deferred, więc P01 ma dokładnie jedno open i nie ma asked. Na końcu P05 dla docelowo open; pozostałe pozostają deferred. Daje to wszystkie 3^3 kombinacje stanów pytań, bez zależności od stanu produktów. Bounds są zachowane.
3. Zatem co najmniej **4^8·3^3 = 1 769 472 różnych osiągalnych światów**. To dolna granica, nie wynik enumeracji TLC ani szacunek całego grafu.
4. Dotychczasowy tekstowy dump pełnego world zawiera w każdym z 8 rekordów co najmniej nazwy pól version(7), rejections(10), suspect(7), predecessor(11), depends_on(10): 45 bajtów ASCII na rekord, 360 na świat. Same te nazwy zajmują co najmniej **637 009 920 B = 607,5 MiB**, bez wartości, innych pól, pytań, historii, metadanych i wszystkich krawędzi. Kod `run_graph` nadal wymaga takiego dumpu; format potwierdzono w zachowanym `visited.dump` poprzedniej próby.

**Wniosek K1:** nawet po usunięciu edge ten format kompletnego grafu przekroczyłby 100 MiB. Nie uruchamiamy eksperymentu o z góry wykazanej niezgodności z limitem. Nie jest to dowód niemożliwości innych algorytmów: kompresja/strumieniowanie, inne kodowanie albo abstrakcja danych stanowią inną metodę, której nie opracowano i nie oceniono w tej kampanii (najwyżej jeden kandydat). Wniosek dotyczy wybranego formatu, nie wszystkich zastosowań TLC.

### 12.3. Postęp i rozliczenie gotowości K2

Argument §11.5 pozostaje: w ograniczonym rejestrze nie istnieje nieskończony uczciwy przebieg przy obecnym F1/P00. Po ostatnim możliwym W06 pending albo wymaga dalszego W06 poza bounds, albo P00 A/R stale może tworzyć świeże pytania. Uczciwość wymusza wyjście poza trzy ID. Zablokowanie P00 na granicy zmieniłoby enabled i F, zaś pozostawienie F bez wyjść prowadziłoby do pustego zbioru uczciwych przebiegów. Sam większy limit tego nie naprawia.

`tests_ok` występuje jako wejście W01; dotychczasowy świat i historia nie określają jego obserwacji przy innych krokach/stutter. Kodowanie FG tests_ok wymaga jawnego odwzorowania zachowań środowiska, nie domyślnego true. Do AC05 brakuje abstrakcji zachowującej napływ, priorytet/FIFO, konkretne zobowiązania q/e/n, fairness i przesłanki oraz modelu obserwacji tests_ok. Te braki nie są kontrprzykładem dla samego L/F i nie zostały usunięte zmianą reguł.

Osobno oceniono niezależne S: dostępne monitory grafu obejmują S1/S2/S3/S8/S10/S15 i pomocniczy indeks; pełne S4–S7a/b, S9, S11–S14 nie są podłączone jako kompletny pakiet dowodu na całej relacji osiągalnej. Skończone rodziny i ślady mają wartość, ale nie zastępują AC03. Nowy pełny argument indukcyjny wymagałby jawnej dziedziny/Inv, inicjalizacji, zachowania i implikacji każdego S; nie otrzymaliśmy gotowej takiej kontroli z istniejącego pakietu S10. Nie rozszerzamy go bez konkretnej luki (E3-DA28).

**Rozstrzygnięcie A w K1:** nie dopuszczać K2. Nie dlatego, że L blokuje wszystkie S, lecz dlatego, że oceniony kandydat pełnego grafu nie mieści się w limicie, a dla niezależnych zobowiązań nie przygotowano gotowej metody zamykającej brakujące AC zamiast kolejnych częściowych przykładów. Przejść do K3 zgodnie z DEC-PRO-019; niewykorzystany nakład K1/K2 nie staje się nową kampanią. Bez nowego kodu, TLC lub zmiany kryteriów. Ostateczny zakres recenzji i macierz AC: raport E3-05, sekcja kampanii.
