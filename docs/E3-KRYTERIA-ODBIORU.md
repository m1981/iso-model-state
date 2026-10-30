# E3 — kryteria odbioru i granica wykonania

2026-10-29. Podstawa: przyjęte DoD w PLAN.md i docs/WLASCIWOSCI.md, model v0.7, DEC-PRO-001/010/012/016. U: „zapisz kryteira odbioru E3 a potem przejdz do realizacji”. Dokument konkretyzuje dowody wymagane do odbioru; nie zmienia właściwości, założeń ani znaczenia zgód. Odbiór pozostaje decyzją U. Aktualizacja 2026-10-30: DEC-PRO-017 przyjęła warunkowe L2/L3/L5 i precyzję F; AC05 odnosi się do ich aktualnego brzmienia w WLASCIWOSCI, bez wymuszania pozytywnego odbioru. Bieżący stan wykonania: docs/STAN.md; ten dokument nie jest drugim rejestrem statusów.

## Wynik dla użytkownika

Sprawdzony mechanizm reguł ma chronić decyzje operatora, wskazywać konsekwencje zmian i zapewniać legalną kontynuację procesu. E3 bada model, nie jakość dowolnego programu ani zadowolenie, czas pracy lub koszt dokumentacji. Dowód dotyczy jawnie określonej instancji i przyjętych założeń.

| ID | Kryterium | Dowód wymagany przed odbiorem |
|---|---|---|
| E3-AC01 | Pełna relacja przyjętego procesu: T00–T14, P00–P05, W01–W07, razem 28 przejść, z argumentami, rolami, guard, skutkami i obserwatorami. | Macierz pokrycia, co najmniej legalny osiągalny przypadek każdego przejścia oraz istotne odmowy; zmienny predecessor/depends_on/scope, wszystkie typy T04, pełny cykl wydania. Nie zastępujemy całej relacji sumą rozłącznych wycinków. |
| E3-AC02 | Translator i wykonawca odpowiadają temu samemu YAML i jego zadeklarowanej semantyce. | Przed implementacją zamrożone niezależne oczekiwania; zachowaniowy RED/GREEN, porównanie pełnych następników/odmów i zapisów z Pythonem, kontrole zmian danych. Zgodność dwóch implementacji bez osobnej wyroczni nie wystarcza. Nieobsługiwana semantyka daje jawną odmowę. |
| E3-AC03 | Bezpieczeństwo S1–S15 (16 właściwości, S7a/S7b zamiast S7), także historyczne i dotyczące kroków. | Właściwe monitory/niezmienniki sprawdzone na pełnej relacji w granicach instancji, brak naruszeń modelu bazowego. Kontrola zgody i jej zużycia, wersji dowodu, kompletności odbioru, zakresu/zależności, budżetu odrzuceń i niezmienności odebranych rekordów. |
| E3-AC04 | L1: z każdego osiągalnego stanu istnieje droga do done (AG EF done). | Jawna metoda CTL — np. zweryfikowane obliczenie odwrotnej osiągalności done na kompletnym grafie skończonej instancji — i związek grafu z generowaną relacją. Sama jedna ścieżka do odbioru albo LTL eventual done nie spełnia L1. |
| E3-AC05 | L2–L5 przy dokładnie zadeklarowanych F1–F3, bez ukrytego założenia pozytywnej decyzji U. | Jawne formuły czasowe i założenia przypisane do akcji/obiektów; rzeczywiste sprawdzenie postępu i cykli. Wykazanie niewakuistyczności założeń oraz świadki ich spełnienia. Odróżnienie możliwości zakończenia od koniecznego postępu na wszystkich uczciwych przebiegach. Zmiana F lub L wymaga decyzji U. |
| E3-AC06 | Sprawdzenia są czułe: każda właściwość wymagająca dowodu ma odpowiedni mutant. Zakres właściwości zgodny z pełnym DoD 6 w docs/WLASCIWOSCI.md; G5 rozliczane według DoD 2 (DEC-PRO-018). | Pełna macierz właściwość → mutant → oczekiwane naruszenie → rzeczywisty kontrprzykład. Dla własności semantycznych błąd składni, środowiska lub timeout nie zastępuje naruszenia własności; taki wynik nie zalicza mutanta. Ślad naruszenia odtworzony i porównany z niezależnym oczekiwaniem. |
| E3-AC07 | WIT1–WIT5 odpowiadają modelowi i zachowanej decyzji/przeglądowi U; istotne zachowania są osiągalne. | Rzeczywiście wykonane świadki poprawnego odbioru, poprawek/odmów, zastąpienia, odłożenia/wznowienia i zmiany po odbiorze. Identyfikacja wersji modelu, dowodów i wcześniejszych decyzji; brak ponownego żądania tej samej zgody bez zmiany przedmiotu. Nie przypisujemy U nowego przeglądu bez jego wykonania. |
| E3-AC08 | Badanie jest odtwarzalne, ograniczenia nie maskują wyniku. | OBS: model/źródła/narzędzia i hashe, konfiguracje, granice, liczba stanów/krawędzi, czas, logi, komendy, wyniki poszczególnych kryteriów. Osobne wyniki: spełnione, naruszone, nieukończone, błąd narzędzia. Wersje/pytań/wydania przekraczające bounds to granica badania, nie odmowa procesu ani dowód zakończenia. Odcięty graf nie dowodzi L1/L bez osobnego uzasadnienia. |
| E3-AC09 | Materiał przeszedł niezależny przegląd i jest gotowy do decyzji U. | R ocenia mapowanie przed kodem, następnie niezależnie odtwarza dobrane wyniki i bada kompletność/czułość/ograniczenia; brak otwartych blokerów. Raport końcowy wskazuje jeden konkretny przedmiot do podpisu. Sam agent nie odbiera E3. |

## Kolejność i warunek zatrzymania

1. Zachować historyczne E3.1–E3.4; sprawdzić ich zakres i zgodność źródeł, wyznaczyć brakujące pokrycie.
2. Zanim rozszerzymy translator, sprawdzić spójność deklarowanych L/F na konkretnych legalnych przebiegach istniejącego wykonawcy. To część realizacji E3, nie dodatkowy etap.
3. Przed kodem zapisać mapowanie kolejnego przyrostu i niezależne oczekiwania, przeprowadzić R; następnie TDD i rzeczywiste badanie.
4. Złożyć pełną relację oraz monitory, wykonać bazę/mutanty/świadki i odtworzenie niezależne; zakończyć raportem OBS i bramką U.

Wykazana sprzeczność przyjętej właściwości z legalnym zachowaniem jest wynikiem negatywnym E3. Nie osłabiamy właściwości ani nie wzmacniamy F po cichu, aby uzyskać pass. Zachowujemy minimalny odtwarzalny przypadek, ocenę R i konkretną rekomendację do U. Wstrzymujemy tylko pracę zależną od rozstrzygnięcia, pozostałe rozpoznanie/mapowanie może być dokończone. Brak zasobów lub timeout daje wynik nieukończony, nie zmianę kryterium.

**Po odbiorze:** E4 (historia rzeczywistego projektu), potem E5 (zastosowanie). Bez P5, N4, nowego pilotażu produktu ani implementacji CLI/API w E3.

Decyzja agenta E3-DA22, 2026-10-29: najpierw sprawdzamy wykonalność przyjętych zobowiązań L/F na krótkich legalnych przebiegach, ponieważ translator nie powinien utrwalać niezauważonej sprzeczności specyfikacji. Zachowuje to kolejność model → oczekiwania → implementacja → dowody.

## Propozycja granicy prac E3 — E3-LIMIT-01

2026-10-30. **Status: przyjęta — DEC-PRO-019; U: „D1 tak wykonaj”.** U: „prygotuj” po propozycji skończonego planu domknięcia. Baza techniczna: `f90efc9`; wcześniejsze dowody pozostają ważne w swoim zakresie. Ta sekcja nie zmienia AC01–09 ani DoD 1–10. Rozdziela zakończenie finansowania/pracy nad badaniem od pozytywnego odbioru etapu.

### Przedmiot i rezultat

Jedna końcowa, ograniczona kampania E3 na obecnym modelu v0.7: rozliczyć każde AC01–09, wykonać tylko badania mające uzasadnioną metodę i dostarczyć raport pozwalający zdecydować o dalszym losie projektu. Nie obiecujemy dowiedzenia wszystkich właściwości w tym budżecie. Nie otwieramy nowego frameworka, narzędzia, pilotażu, API/CLI, N4 ani P5.

| Pakiet / właściciel | Maksymalny nakład A i R łącznie | Dostawa i warunek wyjścia |
|---|---:|---|
| K1 — wykonalność / A, niezależny R | 90 minut | Macierz AC01–09: dowód istniejący, brak, metoda, zależności, status. Skonkretyzować kandydata strategii L1 i jego lematy; wskazać najwyżej jedną redukcję oraz sposób obsługi niepustych F i obserwacji tests_ok. R ocenia argument przed kodem. Jeśli metoda nie jest gotowa, zapisać dokładnie brakujące zobowiązanie i przejść do K3, bez K1bis. |
| K2 — ograniczone wykonanie / A, niezależny R | 180 minut | TDD, minimalne uzupełnienia istniejącego wykonania, baza/mutanty/świadki i odtworzenie dobrane do ryzyka. Wykonywać tylko zobowiązania dopuszczone w K1, najpierw te odblokowujące najwięcej pozostałych AC. Jedna runda napraw po uwagach R; jej ponowna kontrola mieści się w tym samym limicie. Brak pełnej metody L/F nie blokuje niezależnej kontroli S, ale pozostawia AC05 otwarte. |
| K3 — rozliczenie / A, niezależny R, decyzja U po dostawie | 90 minut | Jeden raport OBS z macierzą wszystkich AC, dowodami, kosztami, ograniczeniami i rekomendacją. R sprawdza zgodność wniosków z materiałem. Raport powstaje również po wyniku negatywnym, timeout lub braku metody. Niezamknięta uwaga R pozostaje jawna; nie uruchamia kolejnej rundy badań. |

**Łącznie najwyżej 360 minut aktywnej pracy A i R, z czego ostatnie 90 jest zarezerwowane na K3.** Limity pakietów nie przenoszą się i nie odnawiają po zmianie sesji/agenta. To przyjęty limit inwestycji, nie estymata gwarantująca sukces. 90 minut K1 wystarcza na ograniczoną ocenę jednej drogi; 180 minut K2 ogranicza jedną implementację i rundę napraw; 90 minut K3 chroni dostarczenie wyniku przed zużyciem całego budżetu na kod. Liczby nie wynikają z przewidywania rozmiaru pełnego grafu.

K1 może dopuścić K2 tylko dla konkretnie rozliczalnych zobowiązań: formuła/AC, domena, argument zachowania własności przy redukcji, granice, oczekiwany wynik bazy i mutanta, koszt i sposób odtworzenia. Sam argument L1 o możliwości wycofania wszystkich produktów nie zastępuje AC04 ani nie dowodzi wartościowej dostawy. Jeżeli K1 wykaże konieczność zmiany AC, F lub instancji, zapisuje gotową propozycję w K3; nie wdraża jej w tej kampanii.

### Zasoby, liczniki i reguła stop

- Start liczników następuje dopiero po przyjęciu E3-LIMIT-01. A zapisuje w raporcie datę rozpoczęcia, podstawę zgody i stan źródeł. Przygotowanie niniejszej propozycji i historyczne badania nie zużywają nowego limitu.
- Nakład to suma mierzonych przedziałów pracy każdego A/R, włącznie z oczekiwaniem na własne narzędzia; równoległe przedziały różnych agentów sumują się. Nie liczymy oczekiwania na U ani przerwy między sesjami. Każdy wykonawca otrzymuje własny podlimit, którego suma nie przekracza limitu pakietu. A aktualizuje rejestr co najwyżej co 15 minut aktywnej pracy i przed przekazaniem sesji; brakujący pomiar rozlicza konserwatywnie, bez zerowania budżetu.
- Łącznie do **32 małych uruchomień TLC**, każde do 60 s i 256 MiB sterty, oraz **jedna próba pełnej instancji z uzasadnioną redukcją**, do 300 s i 512 MiB sterty. Drugie duże uruchomienie dopuszczalne wyłącznie jako niezależne odtworzenie zakończonej pierwszej próby, z tymi samymi limitami. Liczymy też nieudane uruchomienia, mutanty i próby R. Nie ponawiamy niezmienionego grafu z `f90efc9`.
- Daje to najwyżej 42 minuty czasu uruchomień TLC, wliczone w nakład pakietów. Limit **100 MiB nowych danych roboczych całej kampanii**, również pracy R, jest wspólny, nie na każdy katalog. Pomiar co najwyżej co 0,25 s podczas TLC; możliwe niewielkie przekroczenie do zakończenia procesu należy podać. Przekroczenie kończy część wykonawczą, bez kasowania dowodów w celu odnowienia limitu. Historyczne dane nie należą do tego nowego limitu.
- Przed uruchomieniem rezerwować jego maksymalny czas i miejsce na kompaktowy raport; nie startować, gdy zabraknie przydzielonego czasu. Błąd środowiska/narzędzia również zużywa limit. Bez nowych instalacji lub zależności.
- Pierwszy osiągnięty limit kończy odpowiednią pracę. Potwierdzona sprzeczność reguły zatrzymuje badania od niej zależne; nie zmieniamy po cichu reguły. Do K3 przechodzimy także wcześniej, jeżeli nie ma już uzasadnionych zadań lub wszystkie zostały rozliczone.
- Brak dostępnego R lub przerwana sesja nie daje domyślnego PASS. A zachowuje częściowy raport i punkt wznowienia; bez R wynik nie jest gotowy do pozytywnego odbioru. Ten plan daje skończoną granicę pracy pod kontrolą agentów, **nie bezwarunkową gwarancję terminu kalendarzowego**, dostępności usług lub podpisu U.

### Wynik końcowy i dalszy los projektu

| Wynik kampanii | Wniosek i następny krok |
|---|---|
| Wszystkie AC spełnione, R bez blokerów | A przedstawia konkretny materiał do odbioru E3 przez U; po odbiorze E4, następnie E5 zgodnie z PLAN. |
| Wykazano naruszenie | Raport zawiera minimalny odtwarzalny kontrprzykład, wpływ i propozycję rozstrzygnięcia. To wartościowy wynik badania, lecz brak pozytywnego odbioru E3. U decyduje o naprawie/zmianie zamiaru lub zakończeniu projektu. |
| Nierozstrzygnięte, w tym brak metody/zasobów lub błąd narzędzia | Zachować rozdzielone statusy per AC i dokładną przyczynę; zakończyć kampanię raportem. Rekomendacja domyślna: nie odnawiać badań automatycznie. E3 pozostaje nieodebrane; E4/E5 nie startują bez odrębnej decyzji zmieniającej plan. |

Wyniki mogą być mieszane: wykryte naruszenie nie usuwa informacji o innych nierozstrzygniętych AC. Raport obejmuje wszystkie AC01–09, również niewykonane, oraz ich powiązanie z DoD; liczniki czasu/uruchomień/zapisu, identyfikację źródeł, zakres R i jeden rekomendowany następny krok. Brak czasu na wymagane sprawdzenie oznacza „nieukończone”, nie usunięcie kryterium.

Po K3 nie ma K4 ani dalszych prób na podstawie samego „Dalej”. Nowa kampania wymaga konkretnego zakresu, dodatkowego limitu i nowej zgody U; samo zużycie poprzedniego budżetu nie uzasadnia przedłużenia. To warunek zakończenia kampanii badawczej, nie automatycznego zakończenia całego projektu sukcesem.

### Decyzja do podpisu i zapis wykonania

**D1: przyjąć E3-LIMIT-01 jako jedną końcową kampanię do 6 godzin aktywnej pracy A/R, z powyższymi limitami i obowiązkowym raportem także przy wyniku nierozstrzygniętym.** Dlaczego: zachowuje wymagania jakościowe, a usuwa nieograniczone ponawianie badań. Przy odmowie dotychczasowy DoD pozostaje, lecz brakuje łącznej granicy pracy; A nie rozpoczyna proponowanej kampanii.

**Zmienia po zgodzie:** organizację dalszego E3 w PLAN i STAN, warunki zatrzymania w tym dokumencie oraz wykonanie §9.4/11.5–11.6 mapowania w zakresie limitów. **Nie zmienia:** modelu v0.7, G/S/L/F, test_instance, DoD 1–10, AC01–09, kolejności E4/E5 ani dotychczasowych odbiorów. Zamknięcie kampanii bez sukcesu nie jest spełnieniem DoD. Pytanie wynika z WSPOLPRACA §2 pkt 5/6/7: nowy limit może zakończyć pracę bez spełnienia przyjętej bramki; potrzebna jest decyzja U, nie samodzielne odebranie etapu przez A.

**Przejrzane przy przygotowaniu:** KARTA-CELU-I-ZAKRESU, PLAN, WLASCIWOSCI (DoD i F), E3-AC01–09, E3-05-MAPOWANIE §9–11, E3-05-RAPORT, STAN i WSPOLPRACA. Propozycja nie ma jeszcze niezależnej recenzji; K1 obejmuje recenzję konkretnej metody, K3 — wyniku. Bez nowych testów i TLC na etapie przygotowania planu.

**Rejestr:** 2026-10-30 — A przygotował E3-LIMIT-01 na polecenie U; status oczekuje decyzji, liczniki nieuruchomione. Decyzja agenta E3-DA31: zapisać propozycję w istniejącym dokumencie kryteriów, a liczniki i wyniki przyszłego wykonania w E3-05-RAPORT, aby nie tworzyć kolejnego zestawu dokumentów. Właściciel decyzji: U; po zgodzie A zapisuje DEC z cytatem i rozpoczyna K1; do tego czasu bez nowych eksperymentów.

**Przyjęcie, 2026-10-30:** U „D1 tak wykonaj” — DEC-PRO-019. Start K1 21:52:05 UTC; podlimity A 60 min, R 30 min. Rejestr wykonania i zużycia: E3-05-RAPORT, sekcja E3-LIMIT-01. Powyższe sformułowania propozycji/do podpisu zachowują przedmiot decyzji; nie oznaczają ponownego pytania o tę zgodę.

**Wykonanie:** K1 zakończone oceną A/R; wybrana metoda grafu nie mieści się w limicie, K2 pominięte, K3 rozlicza kampanię z wynikiem nierozstrzygniętym. [OBS i rejestr czasu](E3-05-RAPORT.md#kampania-e3-limit-01) są wynikiem wykonania DEC-PRO-019, nie nowym odbiorem E3.
