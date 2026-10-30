# N3 — odczyt autora przed porównaniem z recenzentem

Data: 2026-10-28. Materiał: `case-data.yaml`, SHA-256 `1700ca8250fead545475d3315d55ba732729cbf77101ad6bc91ffd82cd5db71f`. Profil: N2-P1 (§13.3–13.6), SHA-256 `8691cac930e31efaee2179787f9a28cf98b336eb1191f05f7a3e6094f35de5b6`. Oczekiwania zapisano wcześniej w §13.7 dokumentu przyrostu. Poniższe oceny wynikają z odczytu i materializacji wariantów; nie są wynikiem automatycznego kontrolera gotowości. Wszystkie decyzje/wyniki CSV są fikcyjne.

## Wykonanie odczytów

| Wariant | Odczytane fakty i ocena autora | Reguła; właściciel i następny krok |
|---|---|---|
| N3-01 | Dwa wymagania mają odrębne procedury i pass, R ma protokół przeglądu, U ma protokół i podpis walidacji; komplet znanych wyników = release.evidence, generacja 4. W granicach danych brak blokady technicznej. Stan reviewed i acceptance=null: brak odbioru. | R01–11; U może rozpatrzyć odbiór tej fikcyjnej dostawy, A nie odbiera. Nie dowodzi to działania rzeczywistego programu. |
| N3-02a | current/REQ-CSV-02 oraz L02/L04 wskazują @1, którego brak w revision_ids wariantu. Wspólna biblioteka nie naprawia braku aktywnej definicji. Blocking. | R01; A przywraca definicję/referencje. |
| N3-02b | product_ids zawiera drugi REQ-CSV-02. Blocking, bez wyboru ostatniej definicji. | R01; A usuwa niejednoznaczność ID. |
| N3-02c | L05 typu implements łączy DEC-SCOPE z RUN-FIELDS; to Decision→Run zamiast Revision component/design→Revision. Blocking. | R01; A naprawia typ/końce, nie dopisuje fikcyjnego wymagania. |
| N3-03 | Próba na rzeczywistym inwentarzu N1 wykonywana oddzielnie; rekord CSV nie udaje wykrycia pliku. Dowód: checks.json/inventory_trial. | R02; A klasyfikuje nowy plik. Wynik nie świadczy o defekcie CSV. |
| N3-04 | CHK-UTF8@1 ma pustą listę targets, RUN-UTF8 nie znajduje się w run_ids. R i walidacja nadal odnoszą się do obu wymagań, ale nie zastępują testu UTF-8 wymaganego przez PLAN-CSV@1. Shared DES i pass pól nie dowodzą UTF-8. Dodatkowo release.evidence zachowuje odnośnik do nieobecnego Run. Blocking. | R01 (liczność/dowód), R03 (brak odrębnego testu); A uzupełnia metodę i aktualny wynik, R ocenia adekwatność. Nie jest to izolowana próba wyłącznie R03 — współwystępują jawne naruszenia struktury. |
| N3-05a | RUN-REVIEW ma method=review przez spec, rolę R-fixture, zapis checklisty i manifest. Odczyt możliwy bez uruchomienia Pythona jako testu dokumentu. | R03/R04/R11; wymagany protokół dostępny; odbiór osobno. |
| N3-05b | unavailable_materials=[RUN-REVIEW]: protokół jest niedostępny w świecie wariantu. Sam outcome=pass w Run nie wystarcza. Unknown blokujące potwierdzenie. | R01/R04; R/A przywracają dowód lub ponawiają przegląd. |
| N3-06a | Manifest wskazuje CODE-CSV@2, a znane wyniki badały @1. Hash materiału zmienił się. Stare pass nie potwierdzają nowego kodu; @2 jest też draft. Brak gotowości. | R04; A ponawia właściwe sprawdzenia, R ocenia wpływ. |
| N3-06b | Jak wyżej, mimo process_version 1→1. OP-EDIT/T13 i jawne stany draft pokazują rozróżnienie rewizji od licznika procesu; numer nie wystarcza do aktualności. | R04; A używa material_revision/hash. Nie twierdzimy, że odtworzono całą historię przejścia z bazowej migawki. |
| N3-07a | run_ids zawiera RUN-LATE (fail dla tej samej metody i materiału), release.evidence go nie zawiera; generacja 5, inspekcja 4. Nierozstrzygnięty fail blokuje. | R05; A rejestruje ustalenie, R analizuje rozbieżność i skuteczność korekty. |
| N3-07b | W04 przygotowano przy read_generation=4, przed zatwierdzeniem commit_generation=5. Kontrola nieaktualna, a nowy fail ma zastosowanie. Odbiór niedopuszczalny w proponowanym kontrakcie. | R05; A ponawia ocenę, U dostaje zaktualizowany przedmiot. To odczyt dwóch pozycji dziennika, nie test współbieżnego API. |
| N3-07c | Dodatkowy RUN-NEWPASS, generacja 6, nie wyjaśnia RUN-LATE. Fail nadal znany i nierozstrzygnięty. | R05; R musi rozstrzygnąć sprzeczność na podstawie dowodu, nie daty. |
| N3-08 | NOTE-CSV ma wyłącznie L06 references do DES. Nowy tekst o edytorze nie zmienia źródeł wymagań/projektu. Zbiór semantycznych zależnych do suspect pusty; zmieniony kontekst trzeba zachować w nowej rewizji. | R06; A aktualizuje zapis kontekstu, bez globalnego suspect. Nie oznacza to prawa do nadpisania starej rewizji. |
| N3-09 | TASK-FIX done i CODE-CSV@2 zapisane, ale brak wyniku skuteczności. F-UTF8 awaiting_verification i blocking=true. Zadań done 7, plan bazowy 6, dodano 1 — żadna z tych liczb nie daje odbioru. | R07/R10 oraz R04/R05; A dostarcza sprawdzenie, R ocenia skuteczność. |
| N3-10a | DEC-NO rejected, żądanie T05. Brak upoważnienia. | R08; U może później rozstrzygnąć nowy konkretny wniosek; A nie interpretuje odmowy jako zgody. |
| N3-10b | Zgoda obejmuje REQ-CSV-02@1/process_version=1, próba dotyczy @2/version=2. Brak upoważnienia. | R08; wymagany wniosek na właściwy przedmiot; istniejąca definicja @2 nie poszerza zgody. |
| N3-10c | Zgoda T05, próba T07. Brak upoważnienia. | R08; U musiałby udzielić zgody na T07. |
| N3-10d | operation_ids zawiera OP-PRIOR applied z DEC-CHANGE. Powtórna próba nie ma dostępnej jednorazowej zgody. | R08; odmowa nie dopisuje drugiego skutecznego użycia. |
| N3-10e | Approved, właściwy U-fixture, @1, version=1 i T05, brak wcześniejszego użycia. Próba ma upoważnienie do jednokrotnego zastosowania. Po zapisaniu applied kolejne użycie odpowiada wariantowi 10d i jest niedozwolone. | R08; odczyt upoważnienia, bez implementacji atomowego wykonania T05. |
| N3-11a | REL-CSV-1 accepted z DEC-ACCEPT; working_change/T06 dotyczy objętego zakresem CODE. next_release_required=true poza odebranym rekordem. | R09; A musi wykonać W06 przed dalszą pracą. Nowy zakres nie jest automatycznie zatwierdzony. |
| N3-11b | W06 otwiera REL-CSV-2/in_preparation z kopią scope, bez acceptance; REL-CSV-1 jest identyczne z 11a (hash w checks.json). | R09; A przygotowuje nowe wydanie; U odbiera je dopiero po właściwych bramkach. |
| N3-12a | F-UTF8 revision=2/closed ma RUN-FIX dla poprawionej @2, uzasadnienie skuteczności i R. To dodatnia kontrola zamknięcia konkretnej korekty, nie pełna gotowość wydania: pozostałe dowody nadal dla @1, przegląd magazynu stary. | R07; konkretne ustalenie zamknięte; A uzupełnia pozostałe dowody przed bramką. |
| N3-12b | RUN-RECURRENCE fail dotyczy @2; F-AGAIN open wskazuje recurrence_of=F-UTF8. Poprzednie closure i RUN-FIX zachowane. | R07/R05; A analizuje nawrót, R oceni kolejne sprawdzenie. Historyczne zamknięcie nie zamyka nowego zgłoszenia. |

## Oczekiwania a rozbieżności

Odczyty są zgodne z kierunkiem wszystkich 12 oczekiwań N2. Dodatkowe fakty są istotne: 04 współnarusza integralność, 06 ma draft, a 12a zamyka ustalenie bez gotowości całego wydania. Nie ukrywamy ich przez raportowanie wyłącznie głównej reguły. Nie wykonano ogólnego kontrolera, atomowości T05/W04 ani rzeczywistych testów CSV. Dodatnia kontrola 10e sprawdza warunki upoważnienia; zapis applied i niemożność ponownego użycia to odczyt dwóch wariantów, nie dowód implementacji.

Dane wymagają jeszcze niezależnego odczytu. Jeśli R znajdzie różnicę, pierwotny odczyt autora zostaje zachowany, a rozstrzygnięcie będzie dopisane w raporcie końcowym.
