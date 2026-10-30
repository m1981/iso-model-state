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
