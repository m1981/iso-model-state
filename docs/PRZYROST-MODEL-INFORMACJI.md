# Przyrost analityczny — minimalny model informacji dla operatora i agenta

Data: 2026-10-28. Status: **plan N1–N3 przyjęty przez DEC-PRO-014; model informacji i wdrożenie jeszcze niewykonane**.

Podstawa: polecenie użytkownika „zapisz powyzsza role do pliku tego przyrostu i zaporponuj jak powinien wygladac efekt koncowy ktory pomoze uzytkownikowi”, [karta celu](KARTA-CELU-I-ZAKRESU.md), [plan](../PLAN.md), [stan i decyzje](STAN.md). Dokument przygotowuje propozycję do oceny; nie zmienia przyjętego modelu v0.7 ani DoD i kolejności E3–E5.

## 1. Problem i cel użytkowy

Operator potrzebuje wiedzieć: co jest do wykonania, co rzeczywiście ukończono, co blokuje dalszą pracę, na co udzielił zgody i czy istnieją podstawy do odbioru. Sam stan produktu pracy nie odpowiada na wszystkie te pytania.

Celem przyrostu jest zaproponowanie minimalnego zestawu informacji i reguł, który pozwoli udzielić tych odpowiedzi na podstawie zapisów projektu, również po zmianie agenta. Trzeba rozdzielić rzeczywisty proces, jego zapisy oraz abstrakcję badaną w symulacji. Nie zakładamy, że wszystko, co rejestruje projekt, musi stać się zmienną `process.yaml`.

## 2. Rola prowadząca i kompetencje

**Architekt procesu współpracy operator–agent i modelu informacji, z kompetencjami w ISO 29110 oraz weryfikacji formalnej.**

Jedna rola prowadząca łączy następujące perspektywy; nie oznacza to automatycznie pięciu agentów.

| Perspektywa | Odpowiedzialność |
|---|---|
| PO / analityk procesu | Uzasadnić każdą informację potrzebą operatora: postępem, blokadą, decyzją lub odbiorem. |
| Znawca ISO 29110 | Sprawdzić znaczenie produktów pracy i ich powiązań; oddzielić wymagania źródłowe od interpretacji i polityki projektu. |
| Architekt modelu informacji | Rozdzielić zadanie, aktywność, produkt pracy, zmianę, wynik sprawdzenia, decyzję i wydanie; określić tożsamość, wersje i relacje bez powielania danych. |
| Projektant symulacji | Wskazać konieczne stany, przejścia i niezmienniki oraz jawne uproszczenia i granice dowodów. |
| Architekt współpracy operator–agent | Określić działania agenta, decyzje operatora i powiązanie zgody oraz dowodów z konkretną operacją i wersją materiału. |

Agent przygotowuje propozycję i dowody. Operator akceptuje zmiany przyjętych zasad i zakresu. Niezależny recenzent ocenia kompletność i szuka kontrprzykładów; nie odbiera przyrostu za operatora. Recenzję należy wykonać przed przedstawieniem ukończonej analizy do zatwierdzenia, zgodnie z kontraktem współpracy.

## 3. Podstawy i granice analizy

- Dokumenty zamiaru, decyzje DEC-PRO, model v0.7, właściwości i interpretacje.
- Lokalne źródło ISO: `../iso-29110-5-1/chapters/` względem katalogu repozytorium, przede wszystkim rozdziały produktów pracy, PM, SI i ról; Aneks A w zakresie istotnym dla zmian. W analizie podajemy dokładne identyfikatory źródłowe, bez kopiowania normy.
- Dotychczasowe WIT, dowody E2/E3 i wnioski z vcs-lite, z rozróżnieniem wykonanych prób, opinii i propozycji.
- Zakres wskazany przez użytkownika: **WP.04, WP.09, WP.10, WP.11, WP.13, WP.15, WP.17, WP.19, WP.20, WP.21, WP.22, WP.23**, a także postęp, zadania i aktywności projektu.
- Poza pierwszym zakresem: budżet, terminy i harmonogramowanie oraz zarządzanie zasobami. Tożsamość wykonawcy/decydenta służy odpowiedzialności, a nie planowaniu obsady. Nie deklarujemy pełnej zgodności ISO przy świadomym ograniczeniu zakresu.
- API pozostaje odłożone zgodnie z DEC-PRO-011. Przyszły CLI ma jawny kontrakt i pomocne komunikaty; ten przyrost nie implementuje interfejsu ani nie ustala jego ostatecznych komend.

## 4. Metody i kolejność pracy

1. **Analiza źródeł i śledzenie powiązań:** dla każdego WP ustalić podstawę, potrzebę użytkową, minimalną informację, obecną reprezentację i brak. Oznaczyć rozstrzygnięcia jako wymaganie źródłowe, interpretację albo propozycję projektową.
2. **Projektowanie na scenariuszach:** przejść przez mały projekt od zakresu do odbioru, następnie odmowę, wynik negatywny i zmianę po odbiorze. Pole bez zastosowania wymaga uzasadnienia albo odłożenia.
3. **Lekkie modelowanie dziedziny (DDD):** uzgodnić słownik, identyfikatory, wersje, relacje i źródła prawdy. Zadanie nie jest produktem; wykonanie zadania nie oznacza akceptacji; wynik testu nie zastępuje przeglądu ani walidacji.
4. **Jawna abstrakcja formalna:** dla każdej informacji wskazać reprezentację w symulacji, uproszczenie lub pozostawienie poza nią oraz konsekwencję dla dowodów. Ustalić, jak zapisy rzeczywistego projektu będą odwzorowywane na wejście kontroli.
5. **Scenariusze akceptacyjne i negatywne:** zapisać niezależne oczekiwania przed implementacją. TDD RED–GREEN–REFACTOR dotyczy późniejszego zatwierdzonego kodu; nie tworzymy sztucznych testów dla samego dokumentu.
6. **Niezależna recenzja:** sprawdzić pokrycie, koszt utrzymania i kontrprzykłady, zwłaszcza pozorny postęp, nieaktualny dowód i zgodę używaną poza zakresem. Zachować ustalenia i sposób ich rozstrzygnięcia.

## 5. Proponowany efekt końcowy

**Jeden spójny pakiet do decyzji: minimalny model informacji pokazany na kompletnym przykładzie projektu, z czytelnym widokiem sytuacji operatora.** To najpierw specyfikacja i przykład zapisów, nie gotowy program.

| Część dostawy | Co zawiera | Jak pomoże użytkownikowi |
|---|---|---|
| Krótki przewodnik operatora | Odpowiedzi: co obowiązuje, co zrobiono, co blokuje, jaka decyzja jest potrzebna i jaki jest następny krok. | Pozwala wznowić pracę bez czytania całej rozmowy. |
| Model informacji i diagram relacji | Minimalne encje, pola, identyfikatory, wersje, powiązania, autor zapisu i warunki jego zmiany; źródło prawdy dla każdej informacji. | Wyjaśnia, co prowadzi agent i co zatwierdza operator; ogranicza wielokrotne przepisywanie. |
| Macierz wskazanych WP | Dla wszystkich 13 WP: obecne pokrycie, potrzebny zapis, uproszczenie, wyłączenie i uzasadnienie źródłowe. | Ujawnia braki i świadome ograniczenia bez pozorowania pełnej zgodności. |
| Przykład projektu z zapisami | Spójny zestaw powiązanych danych oraz kolejne widoki po wykonaniu, odmowie, poprawce i zmianie po odbiorze. | Pokazuje, jak faktycznie pracować i co użytkownik otrzyma od agenta. |
| Reguły postępu i gotowości | Oddzielne oceny wykonania zadań, dojrzałości produktów, aktualności dowodów i odbioru wydania. | Zapobiega komunikatowi „gotowe”, gdy ukończono kodowanie, ale brakuje przeglądu lub zgody. |
| Wpływ i najmniejszy przyrost wdrożeniowy | Co pozostaje dokumentacją, co wymaga zmiany modelu, interpretera, testów lub dowodów E3; koszt obsługi i rekomendowane miejsce w E3–E5. | Daje konkretny zakres decyzji i chroni przed niekończącym się rozszerzaniem projektu. |

### Przykład widoku operatora — do zaprojektowania, nie aktualny raport systemu

Przypadek: niewielki program eksportujący listę zadań do CSV. Zatwierdzony zakres obejmuje eksport wybranych pól i poprawne kodowanie polskich znaków.

- **Wykonanie:** kod eksportu powstał; zadanie weryfikacji pozostaje otwarte.
- **Produkty:** wymaganie zatwierdzone; komponent oczekuje na ponowny przegląd po poprawce.
- **Dowody:** test polskich znaków nie przeszedł dla wskazanej wersji; poprzedni pozytywny wynik dotyczy innej wersji.
- **Blokada odbioru:** negatywny wynik i brak aktualnego przeglądu. Każda przyczyna ma odnośnik do zapisu.
- **Decyzja operatora:** brak potrzebnej decyzji, jeżeli poprawka mieści się w już udzielonym upoważnieniu; jeśli je przekracza, agent przedstawia konkretny wniosek.
- **Następne działanie agenta:** poprawić kod w dozwolonym zakresie, uruchomić testy i przygotować materiał do przeglądu.

Po dostawie błąd zgłoszony dla odebranej wersji pozostaje widoczny i powiązany z tą wersją; wcześniejszy odbiór pozostaje historycznie niezmienny. Dalsza zmiana podlega regułom kolejnego wydania.

Nie proponujemy jednego procentu postępu mieszającego zadania, produkty i odbiór. Liczby ukończonych zadań muszą wskazywać zakres oraz kryterium ukończenia i nie są prognozą czasu. Przykład ma pokazać również wpływ zmiany zakresu i brak danych, zamiast przedstawiać niepewność jako sukces.

## 6. Proponowane kryteria ukończenia analizy

1. Wszystkie 13 wskazanych WP oraz zadania, aktywności i postęp mają rozstrzygnięcie w macierzy; częściowe pokrycie jest jawne.
2. Każda proponowana encja i obowiązkowe pole ma użytkownika informacji, cel i zastosowanie w przykładzie. Wspólne dane mają jedno źródło prawdy.
3. Przykład obejmuje zwykłą realizację, odmowę, późny negatywny wynik dla bieżącego materiału i zmianę po odbiorze. Pokazuje też różnicę między ukończeniem zadania a gotowością wydania.
4. Dla każdego widoku można przejść do konkretnych zapisów źródłowych. Nieaktualny albo brakujący dowód nie pozwala przedstawić gotowości jako potwierdzonej.
5. Osobny przebieg recenzenta, korzystający z pakietu bez historii rozmowy, poprawnie wskazuje obowiązujący zakres, wykonanie, blokady, wymagane decyzje i następny krok według wcześniej zapisanych oczekiwań. Rozbieżności zostają opisane i rozstrzygnięte.
6. Zmierzono liczbę ręcznie utrzymywanych zapisów i powtórzeń informacji w przykładzie; wskazano, co można wyprowadzać automatycznie. Użyteczność i akceptowalny narzut wymagają późniejszego pilotażu, nie deklaracji autora.
7. Zapisano mapowanie na obecną symulację i granice jej dowodów oraz konkretną listę wpływu na model, kod, testy, E3–E5 i DoD.
8. Pakiet kończy jedna rekomendacja najmniejszego wdrożenia z uzasadnieniem i skutkiem odmowy; odbiór i zmiana przyjętych zasad należą do operatora.

## 7. Decyzje agenta i punkt wznowienia

- **MI-DA01, 2026-10-28:** osobny dokument przyrostu analitycznego bez numeru E3.5, ponieważ wybór docelowych informacji użytkowych nie jest tożsamy z kontynuacją dowodów istniejącego modelu.
- **MI-DA02, 2026-10-28:** dostawa ma zawierać widok operatora oparty na zapisach przykładu, ponieważ sam katalog encji nie wystarcza do oceny użyteczności.
- **Wykonano:** zapis roli, metod, zakresu oraz propozycji efektu i kryteriów ukończenia. Kryteria nie zostały jeszcze spełnione przez analizę.
- **Następny krok / agent:** opracować macierz WP i minimalny model informacji wraz z przykładem oraz oceną wpływu; zmiany zaakceptowanego zakresu i kolejności przedstawić do decyzji przed wdrożeniem.
- **Recenzja / agent:** zapewnić niezależny przegląd gotowej analizy, kiedy będzie przygotowana do bramki.
- **Przyszła decyzja / operator:** wybrać wdrożenie na podstawie kompletnej propozycji. Na tym etapie nie ma gotowego pakietu zmian modelu do zatwierdzenia.


## 8. Analiza SWE-052/SWE-054 i granica akcji naprawczej

Opracowano 2026-10-28 na polecenie U dotyczące kompleksowego zaplanowania naprawy. Sekcje 8–12 konkretyzują wykonanie przyjętego planu N1–N3; DEC-PRO-014 nie stanowi przyjęcia nowych reguł modelu ani odbioru przyrostu.

### 8.1 Źródła i wiarygodność

- [SWE-054.txt](../SWE-054.txt), dostarczony przez U, 690 linii, sekcje 1–8, SHA-256 `6528f5f2ef46faaa7fa3589331cc4f3394f84d3e81a5748c3fd196b0343d1894`. Przeczytano całą dostarczoną treść. §1.2/1.3, §5 i §7.1 mają braki tabel/treści oraz pozostałości redakcyjne. Nie jest to potwierdzona kompletna kopia publikacji; nie rekonstruujemy braków z domysłu.
- [SWE-052 — lokalny poradnik](../../docs/sources/swe052.txt), SHA-256 `0d74fda4cb26ba7e01324efee9de9c963b40e6a187fe67cff901338b7c9f0006`; podstawowe wskazania §3.1–3.5, §4, §7–8. Link zależy od lokalnego układu sąsiednich repozytoriów.
- [NPR 7150.2D — lokalne źródło wymagań](../../docs/sources/npr-full.txt), §3.12.1 oraz §4.1.5–4.1.7. Wymaganie SWE-054 dotyczy identyfikowania niespójności, działań korygujących i śledzenia do zamknięcia. Poradnik rozwija sposoby wykonania; nie każde jego „must” lub przykład jest osobnym obowiązkiem naszego projektu.
- Punktem odniesienia repozytorium jest commit `bd98862ecb12d89bb68453ab491a3ef36c350c0d` wraz z jawnymi bieżącymi zmianami roboczymi. Nie traktować niezacommitowanych propozycji jako części tej linii bazowej.

Nie deklarujemy zgodności NASA. ISO pozostaje podstawą projektu, a SWE-052/054 są źródłem dobranych praktyk. Przykłady katastrof i numery lessons learned z §6 traktujemy jako ilustracje autora poradnika; nie zweryfikowano odrębnie raportów źródłowych i nie opieramy na nich nowych obowiązków. Nie przenosimy pierwszeństwa safety/security z §7.4 na uniwersalną regułę produktu.

### 8.2 Wytyczne i ich zastosowanie

| Podstawa | Wskazanie źródłowe | Dobór dla nas |
|---|---|---|
| SWE-052 §3.1–3.4 | Jednoznaczne ID, źródło wymagania, relacje w obie strony, wiele-do-wielu, uzasadnianie osieroconych elementów. | Jedna definicja elementu i jeden zapis relacji; odwrotne widoki wyliczane. Brak powiązania uruchamia ocenę, nie automatyczne usunięcie lub wymyślenie wymagania. |
| SWE-052 §3.5 | Powiązanie wymagania z weryfikacją, procedurami, skryptami, danymi i dowodami. | Osobno deklaracja metody, wykonanie i wynik dla wersji materiału; test, analiza i przegląd to różne metody. Istnienie testu nie dowodzi jego wystarczalności ani wykonania. |
| NPR §3.12.1 | Wymagania mają relacje także z niezgodnościami; zakres zależy od zastosowania. | Powiązać ustalenie z wymaganiem/produktem i działaniem naprawczym. Nie dodawać całego procesu zagrożeń NASA. |
| SWE-054 §1–2 | Spójność wymagań, planów i produktów; śledzenie korekt do zamknięcia. | Sprawdzać także zgodność przyrostu z celem i E3–E5. „Zmieniono plik” nie oznacza „przywrócono spójność”. |
| SWE-054 §3.1 | Zapisać źródło niespójności, ocenić wpływ i aktualizować zależne produkty oraz testy. | Każde ustalenie ma dowód, wpływ i następny krok. Wpływ określamy według typu relacji; połączenie w grafie nie oznacza obowiązku zmiany. |
| SWE-054 §3.2 | Kontrola zmian, eskalacja, archiwum oraz ochrona przyjętych oczekiwań. | U zatwierdza zmianę przyjętego zamiaru; A wykonuje; R ocenia istotne korekty. Nie tworzymy dodatkowej rady CCB. |
| SWE-054 §4 | Proste narzędzia, odpowiedzialność, przeglądy przy bramkach, priorytet ryzyka i sprawdzenie zamknięcia. | Jeden pakiet zapisów w repo, jeden właściciel działania, przegląd po zmianie i przed bramką. Bez nowej platformy lub rytuału cotygodniowych spotkań. |
| SWE-054 §5–6 | Materiały pomocnicze i doświadczenia. | Niepełne odnośniki nie są dowodem. Zachowujemy lokalną kopię źródła i własne wnioski z rzeczywistych WIT. |
| SWE-054 §7.2–7.5 | Przegląd wpływu, rozróżnienie korekty i nowego wymagania, regresja i obserwacja niespójności. | Raport rozdziela błąd zapisu, brak dowodu, defekt funkcji i propozycję rozszerzenia. Zamknięcie wymaga sprawdzenia właściwego dla zmiany. |
| SWE-054 §8 | Dowody wykrycia, działania, przeglądu, aktualizacji i skutecznego zamknięcia. | Zachować ślad ustalenie → działanie → zmienione wersje → sprawdzenie → rozstrzygnięcie. Licznik zamkniętych spraw sam nie wystarcza. |
| SWE-052 §4 oraz SWE-054 §4/7.3 | Skalowanie procesu i obserwacja skuteczności. | Liczyć otwarte/zamknięte/wznowione sprawy, fałszywe alarmy i ręczne aktualizacje. Bez harmonogramów, budżetów, obsady i procentu „gotowości projektu”. |

## 9. Diagnoza i rejestr działań naprawczych

To rejestr proponowanej akcji, nie nowy automat w `process.yaml`. Poniższa tabela określa zakres działań. Ich bieżące statusy, zmiany i dowody utrzymujemy w jednym [rejestrze pakietu](registers/n1-n3-changes.yaml); przeprowadzona analiza nie jest dowodem wykonania napraw.

| ID | Fakt i klasyfikacja | Korekta i zapobieganie nawrotowi | Właściciel / dowód zamknięcia |
|---|---|---|---|
| CA-MI-01 | Niespójność: README wymienia PROMPT-STARTOWY jako wiążący, zamknięta lista informative/README go pomija. | Uzgodnić jeden katalog autorytatywnych źródeł. Pozostałe miejsca odsyłają do niego; historię zmian zachować. Rozstrzygnięcie mocy dokumentu wymaga U. | A przygotowuje, U zatwierdza; wszystkie punkty wejścia dają tę samą odpowiedź, R sprawdza. |
| CA-MI-02 | Niejednoznaczność: README zachowuje historyczne zdania o niezakończeniu E2, STAN obejmuje obszerną historię i bieżące polecenia. | Oznaczyć kontekst historyczny i jednoznacznie wskazać aktualny punkt wznowienia; nie przepisywać dawnych wyników badań. | A; nowy przebieg czytający wskazane wejście poprawnie odróżnia odbiór E2 od trwającego E3. |
| CA-MI-03 | Luka orientacji: brak pełnego rejestru przeznaczenia/statusu 564 śledzonych plików; nowe propozycje/diagramy/źródło są nieśledzone. | Rejestr dokumentów i grup dowodów: rola, moc, status, źródło/wersja, następca. Archiwa grupować manifestem; odróżnić stan Git od akceptacji. Ustalić los plików roboczych bez automatycznego kasowania. | A; inwentarz na dzień dostawy obejmuje śledzone pliki i jawnie klasyfikuje nieśledzone, brak nieprzypisanych pozycji. |
| CA-MI-04 | Pytanie zakresowe: uproszczony model nie rozstrzyga docelowej reprezentacji 13 WP, zadań i postępu. To nie wykazany błąd v0.7. | Macierz 13 WP i minimalnych informacji z decyzją: obecny model / zapis zewnętrzny / kandydat do zmiany / świadome wyłączenie. Każde pole ma użycie w przykładzie. | A; wszystkie WP rozpatrzone, lista wpływu gotowa, brak milczącego rozszerzenia v0.7. |
| CA-MI-05 | Luka propozycji: brak uzgodnionej semantyki relacji, aktualności dowodów i zamykania ustaleń dla rzeczywistego repo. | Specyfikacja minimalnego profilu i prób z §10; wykorzystać doświadczenie sessions/vcs_lite, bez kopiowania całego silnika. | A; przykład poprawny i odmowy mają uzasadnione oczekiwania, R ocenia znaczenie relacji. |
| CA-MI-06 | Ryzyko rozrostu: rozmowa rozszerza analizę bez wspólnej granicy ukończenia i decyzji o wpływie na E3–E5. | Jedna ograniczona akcja z §11, jeden pakiet do decyzji, nowe pomysły odkładać. | A prowadzi, U rozstrzyga zakres; spełniona lista końcowa i jawny powrót do E3. |

Hipoteza przyczyn: status utrzymujemy w wielu miejscach, a przyrosty mają dobre lokalne dowody, lecz brak wspólnej klasyfikacji dokumentów i granicy między abstrakcją symulacji a zapisami projektu. To hipoteza do sprawdzenia podczas porządkowania, nie rozpoznana wada algorytmu ani zarzut nieskuteczności E2/E3.

Wpis działania uzupełniamy o: źródło ustalenia, dotknięte elementy i wersje, zakres zmiany, decyzję jeśli potrzebna, wynik sprawdzenia, recenzenta i rozstrzygnięcie. Proponowany przebieg: `planned → in_progress → awaiting_verification → closed`; `deferred` i `rejected` opisują odłożenie/odrzucenie działania i nie oznaczają usunięcia niespójności. Nieskuteczna naprawa wraca do pracy z zachowaniem wcześniejszego wyniku. R potwierdza wynik weryfikacji; U zatwierdza zmiany zamiaru, przyjęcie ryzyka i odbiór pakietu. A może dokumentować zamknięcie rutynowej korekty na podstawie jej dowodu, lecz nie zastępować wymaganej decyzji U.

## 10. Minimalny profil i próby skuteczności — do opracowania

### 10.1 Granica rozwiązania

Trzy różne warstwy:

1. **Rejestr dokumentów:** gdzie jest definicja, co obowiązuje, czego dotyczy raport. Plik może zawierać wiele elementów i historyczne sekcje; jego status nie akceptuje automatycznie całej treści.
2. **Relacje elementów:** potrzeba/wymaganie, projekt, komponent, metoda sprawdzenia, wynik, ustalenie, działanie, decyzja i wydanie. Zadanie opisuje pracę nad produktem, nie zastępuje produktu ani zgody.
3. **Reguły procesu:** kto może wykonać zmianę i kiedy dowód jest wystarczający. Obecny automat jest źródłem swoich reguł; nowe reguły są propozycją, dopóki U ich nie przyjmie.

Kandydaci na relacje: `derives_from`, `implements`, `verifies`, `result_of`, `affects`, `resolves`, `authorized_by`, `included_in`. W analizie należy ustalić dozwolone końce, kierunki wpływu, zakres wersji i metodę weryfikacji każdej relacji. Relacja `references` służy nawigacji i nie daje pokrycia ani zgody. Wspólny DES nie nadaje automatycznie pokrycia wszystkich jego REQ. Nie narzucamy acykliczności całemu grafowi; bada się odpowiednie relacje hierarchii/zależności.

Wynik sprawdzenia wiąże się z materiałem i zakresem, nie tylko datą lub nazwą testu. Wszystkie znane i mające zastosowanie negatywne wyniki muszą być uwzględnione przy ocenie gotowości, także jeszcze niepodpięte do bieżącego widoku; nowszy pass nie kasuje automatycznie fail. To wymaganie proponowanego rozwiązania dowodowego, nie twierdzenie o implementacji v0.7. Niezmienność odebranego wydania zachowujemy; późniejsze ustalenie może dotyczyć starej wersji, lecz nie przepisuje jej odbioru.

Hash wykrywa zmianę bajtów, nie uczciwość agenta. Nieaktualność nie oznacza automatycznie błędności; wymaga ponownego sprawdzenia zastosowania dowodu. Oddzielenie uprawnień i ochrony przed celowym fałszowaniem pozostaje poza tą akcją.

### 10.2 Próby z oczekiwanym wynikiem

Próby najpierw opisujemy i wykonujemy na danych przykładu; nie deklarujemy testów działającego CLI. Jeśli później powstaje kod, każde zachowanie przechodzi RED–GREEN–REFACTOR.

| Próba | Oczekiwany wynik |
|---|---|
| Poprawny zakres z aktualnymi, wystarczającymi dowodami | Brak blokad kontroli; osobno brak/obecność odbioru U. |
| Brak definicji, duplikat ID lub niedozwolony typ relacji | Dokładna lokalizacja i reguła naruszenia, bez cichego pominięcia. |
| Nowy plik produktu nieujęty w rejestrze | Wykryty przez niezależny inwentarz; nie oznacza automatycznie martwego kodu. |
| REQ współdzieli DES z innym REQ, lecz nie ma własnego pokrycia | Brak dowodu dla tego REQ pozostaje widoczny. |
| Metoda weryfikacji to przegląd dokumentu | Wymaga zapisu przeglądu i przedmiotu; nie wymaga fikcyjnego testu Python. |
| Zmieniony materiał po pozytywnym teście | Stary wynik pozostaje w historii, nie jest potwierdzeniem nowej wersji. |
| Późny negatywny wynik dla tego samego materiału, jeszcze niepodpięty | Blokada gotowości do rozstrzygnięcia; nie można zamknąć ustalenia samym odnośnikiem lub wcześniejszym pass. |
| Zmiana treści dokumentu tylko kontekstowego | Nie powoduje automatycznego suspect wszystkich połączonych elementów. |
| Naprawa oznaczona jako wykonana, brak dowodu skuteczności | Działanie czeka na weryfikację; ustalenie nie jest naprawione. |
| Odmowa U albo zgoda na inną wersję/operację | Brak upoważnienia do proponowanej zmiany. |
| Zmiana po odbiorze | Poprzedni odbiór i zakres niezmienne; dalsza praca według reguł następnego wydania. |
| Ponowna obserwacja tej samej niespójności po naprawie | Wznowienie sprawy lub jawnie powiązany nawrót, bez utraty wcześniejszych dowodów. |

### 10.3 Diagram encji przed implementacją — decyzja agenta MI-DA05

Diagram logiczny jest częścią N2, przed próbami N3. Pomaga ocenić granice pojęć i relacje, zanim powstanie schemat zapisu lub kod. Nie przedstawia obecnego YAML jako pełnego modelu informacji i nie jest schematem bazy danych.

**Pytania, które ma rozstrzygnąć:**

- Czy zadanie ma wskazany produkt lub wynik i czy kilka zadań może dotyczyć tego samego produktu?
- Czy wynik sprawdzenia wskazuje konkretną wersję materiału i metodę, a jeden materiał może mieć wiele, także sprzecznych wyników?
- Czy decyzja ma rozstrzygnięcie, przedmiot i zakres operacji; czy odmowa może istnieć bez upoważnienia?
- Czy ustalenie, działanie naprawcze i dowód jego zamknięcia są rozróżnialne?
- Czy wydanie wskazuje niezmienny zestaw wersji i własny odbiór?
- Czy dokument jest miejscem zapisu elementu, a nie jego tożsamością lub automatyczną zgodą na całą zawartość?

**Forma dostawy:** Mermaid ER w dokumencie przyrostu, z nazwami encji po angielsku, opisami po polsku, legendą i licznościami 0/1/wiele. Jeden widok ogólny; tylko jeżeli czytelność tego wymaga, dwa powiązane widoki: praca/produkty oraz dowody/decyzje. Encje i relacje otrzymają wskazanie do słownika i macierzy WP. Wersja elementu będzie odróżniona od jego trwałej tożsamości. Nie dodajemy na tym etapie kolumn SQL ani szczegółów technologii.

**Sprawdzenie diagramu:** każda relacja ma znaczenie i zastosowanie w przykładzie CSV; liczności dopuszczają wiele wyników dla tego samego materiału, a brak danych nie staje się potwierdzeniem. Diagram i słownik muszą być zgodne. Uzupełnia je tabela reguł i 12 scenariuszy z §10.2: sam diagram nie dowodzi uprawnień, kolejności, atomowości ani niezmienności odbioru. Projekt nie może zakładać, że każda strzałka wywołuje propagację suspect.

MI-DA05, 2026-10-28: diagram logiczny w N2, ponieważ pozwala wykryć pomieszanie produktów, pracy, dowodów i zgód przed implementacją bez rozszerzania pakietu o projekt bazy danych. Diagram jest zaplanowany; nie został jeszcze wykonany ani zatwierdzony.

## 11. Plan wykonania i wpływ na roadmapę

**Przyjęte — DEC-PRO-014 (2026-10-28):** jeden ograniczony pakiet naprawczy N1–N3 przed dalszym rozszerzaniem E3. Bezpośrednio po zamknięciu N3 wracamy do E3; nie dodajemy N4 ani implementacji narzędzia do tego pakietu. Pakiet zamyka bieżący wątek analizy; nie staje się oddzielnym produktem.

| Krok | Działanie / wynik | Zależność i odpowiedzialność |
|---|---|---|
| N0 — przygotowanie | Analiza źródeł, rejestr CA-MI-01–06, zakres, plan i bramka — niniejszy dokument. | Wykonano przygotowanie na polecenie U; bez deklaracji wykonania napraw. |
| N1 — orientacja | Jedno wejście dla operatora, rejestr dokumentów/grup, uzgodniona hierarchia i oznaczenie historii. Aktualizacja punktów wejścia, bez usuwania archiwów. | DEC-PRO-014; A przygotowuje, U rozstrzyga propozycję statusu dokumentów przed jej zastosowaniem, R sprawdza wynik. CA01–03. |
| N2 — zakres informacji | Macierz 13 WP, zadania/postęp, minimalne encje i diagram logiczny (§10.3), profil relacji, reguły luk oraz mapa wpływu na v0.7 i E3–E5. | Po N1; A. CA04–05. Szczegóły przedstawione w tym dokumencie lub jednym załączniku danych, bez nowego serwera/CLI. |
| N3 — próba i zamknięcie | Jeden przykład CSV, przypadki z §10.2, widok operatora, niezależny przegląd i ocena narzutu; gotowa propozycja wdrożenia. | Po N2; A wykonuje, R ocenia, U odbiera pakiet. CA06 i ocena skuteczności pozostałych działań. |

Zakres N1–N3: porządkowanie informacji, projekt rozwiązania i próba na danych. Nie obejmuje migracji wszystkich historycznych artefaktów do nowego grafu, śledzenia każdej funkcji, budowy frameworka, automatyzacji zarządzania projektem, certyfikacji, budżetów, terminów ani zasobów. Można wykorzystać istniejące skrypty i raporty; napisanie nowego narzędzia użytkowego nie jest warunkiem zamknięcia.

N1–N3 nie zmieniają kodu interpretera, YAML ani właściwości. Wpływ na przyszłe prace:

- **E3:** zachowane dowody v0.7 i pozostały zakres. Po pakiecie wracamy do zapisanego mapowania T06–T10/T14 i W/P. Jeśli N2 wykaże konieczną zmianę przyjętej reguły, przygotowujemy osobną decyzję z listą dotkniętych dowodów, zamiast dowodzić po cichu innego modelu.
- **E4:** wykorzystujemy wyniki jako propozycję doboru zapisów i kryteriów odtwarzania historii; nie rozpoczynamy teraz replay ani importu sesji.
- **E5:** docelowy CLI i automatyczne kontrole rozważamy na podstawie wyniku przykładu/E4; pełny silnik sessions nie jest przyjętą zależnością.

Przy nowych ustaleniach A przypisuje właściciela i następny krok. Do tego pakietu wchodzą wyłącznie sprawy konieczne do jego kryteriów końcowych. Inne trafiają do STAN jako odłożone propozycje. Nowa luka blokująca przyjęty model trafia do U; nie zwiększamy samodzielnie zakresu pakietu.

## 12. Bramka końcowa i decyzja o rozpoczęciu napraw

### Gotowość pakietu N1–N3 do odbioru

- CA-MI-01–03 mają dowód uporządkowania bieżącej orientacji; każdy plik/grupa i wyjątek ma klasyfikację. Historyczne dowody są zachowane.
- CA-MI-04: wszystkie 13 WP oraz zadania/postęp mają rozstrzygnięcie projektowe, również gdy rekomendacją jest wyłączenie lub zapis poza symulacją.
- CA-MI-05: profil i przykład przechodzą wszystkie oczekiwania z §10.2; wynik nie jest przedstawiany jako dowód działania przyszłego CLI.
- CA-MI-06: A dostarcza jedną rekomendację wdrożenia lub rezygnacji, z wpływem na plan; pozostałe pomysły mają właścicieli i miejsce poza pakietem.
- R bez historii rozmowy potrafi odnaleźć obowiązujący zakres, stan E2/E3, następny krok, źródło zgody i przyczynę blokady przykładu. Zapisuje własne odpowiedzi i porównanie z oczekiwaniami.
- Każda informacja źródłowa w przykładzie jest utrzymywana w jednym miejscu; dodatkowe widoki są pochodne. Raport podaje liczbę ręcznych edycji i ujawnione dublowanie. Nie przypisujemy akceptowalnego narzutu bez oceny U; rzeczywistą użyteczność potwierdzi pilotaż.
- Brak nierozstrzygniętych ustaleń blokujących. Odłożenie nie jest naprawą; ewentualny wyjątek wymaga jawnej decyzji U. Nie odbieramy całego E3 ani nie ogłaszamy realizacji celu użytkowego.

**Warunek stop:** po N3 i decyzji U kończymy tę akcję oraz wracamy do E3; nie rozszerzamy jej o pełną automatyzację. Jeżeli przykład pokazuje brak korzyści lub nadmierny narzut, dostawą jest uzasadniona rekomendacja ograniczenia/rezygnacji, a nie kolejny nieograniczony etap badawczy.

**D1 przyjęte — DEC-PRO-014:** U: „Tak jak mowisz wracamy do E3 zaraz po N3.” Przyjęto wykonanie N1–N3 i powrót do E3. Zgoda dotyczy kolejności i granic pakietu, nie nieopracowanych jeszcze zmian modelu. Źródłem decyzji jest STAN.md; rejestr zmian odsyła do niej.

Decyzje agenta: **MI-DA03**, 2026-10-28 — plan w istniejącym dokumencie przyrostu, aby nie mnożyć równoległych planów; **MI-DA04** — jedna próba na przykładzie i jawny stop przed implementacją narzędzia, aby koszt naprawy nie stał się osobnym projektem. Stan: N0 przygotowane, plan N1–N3 przyjęty; niezależna recenzja wyniku pakietu jeszcze nieprzeprowadzona. Bieżący postęp w rejestrze pakietu.
