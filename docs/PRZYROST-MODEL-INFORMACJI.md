# Przyrost analityczny — minimalny model informacji dla operatora i agenta

Data: 2026-10-28. Status: **N1/N2 wykonane; próba N3 dostarczona (§14), pakiet oczekuje odbioru U. Plan N1–N3 przyjęty przez DEC-PRO-014; profil informacji pozostaje propozycją, bez wdrożenia**.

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

## 7. Decyzje agenta i pierwotny punkt wznowienia

Poniższe punkty zachowują stan przygotowania. Aktualny wynik N2 i następny krok: §13.10 oraz STAN.md.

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

## 10. Założenia planu dla profilu i prób skuteczności

Opracowany profil N2 i oczekiwania N3: §13.5–13.7. Poniższa sekcja zachowuje założenia przyjętego planu.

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

MI-DA05, 2026-10-28: diagram logiczny w N2, ponieważ pozwala wykryć pomieszanie produktów, pracy, dowodów i zgód przed implementacją bez rozszerzania pakietu o projekt bazy danych. W chwili planowania diagram nie był wykonany. Dostawa N2 w §13.5 zawiera dwa widoki; propozycja nie jest jeszcze zatwierdzona.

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

## 13. N2 — wynik analizy zakresu informacji (2026-10-28)

**Status: opracowana propozycja do próby N3, nie zmiana modelu v0.7 ani przyjęcie nowego procesu.** N1 zapisano w commicie `0bf7add`. Podstawa wykonania N2: DEC-PRO-014 i polecenie U „zrob commit na moje polecenie teraz i wykonaj rzetelnie N2”. Bieżące statusy CA pozostają w [rejestrze](registers/n1-n3-changes.yaml).

### 13.1 Ustalenie zakresu i pochodzenie

Lista użytkownika z §3 zawiera **12**, nie 13 identyfikatorów: WP.04, .09, .10, .11, .13, .15, .17, .19, .20, .21, .22, .23. Wcześniejsze „13 WP” jest błędem zliczenia w opisie planu. Poniższa macierz obejmuje dokładnie tę listę; zadania, aktywności i postęp są dodatkową perspektywą, nie wymyślonym trzynastym WP. Zachowano historyczny zapis planu; nie dobierano brakującego produktu za użytkownika. **MI-DA06:** zakres wyznaczają jawnie wskazane ID, ponieważ korekta liczby nie powinna rozszerzać zlecenia.

Oznaczenia podstawy: **S** — treść lokalnego źródła; **I** — interpretacja i odwzorowanie na nasz przypadek; **P** — propozycja rozwiązania. S nie oznacza, że każde pole przykładowej charakterystyki produktu jest obligatoryjne. Rozdział 9 używa również sformułowań dopuszczających; wymagania czynności, wejścia/wyjścia i cele trzeba czytać razem z PM/SI. Nie deklarujemy pełnej zgodności przy wyłączeniu kosztów, harmonogramów i zasobów.

Źródła ISO odczytane w lokalnej wersji: [rozdział 9 — produkty pracy](../../iso-29110-5-1/chapters/09-description-of-work-products.md), [rozdział 6 — PM](../../iso-29110-5-1/chapters/06-project-management-pm-process.md), [rozdział 7 — SI](../../iso-29110-5-1/chapters/07-software-implementation-si-process.md). Dokładne kotwice to identyfikatory WP/tabel i zadań poniżej. Źródła SWE i ograniczenia ich kompletności: §8.1–8.2. Wersje plików wejściowych zapisano w §13.10. To analiza tych kopii, nie weryfikacja najnowszego wydania norm.

### 13.2 Macierz produktów pracy

„Obecnie” oznacza reprezentację w `model/process.yaml`, a nie brak danego raportu w repo. Istniejące raporty E2/E3 są rzeczywistymi dowodami, ale nie tworzą jeszcze ogólnego rejestru wyników dowolnego projektu. Żaden z poniższych wierszy nie oznacza pełnego wsparcia WP przez automat.

| WP i podstawa S | Potrzeba operatora / minimum P | Obecnie I | Rozstrzygnięcie P i świadome ograniczenie |
|---|---|---|---|
| **WP.04 Correction register**, tab. 16; PM.03.02 | Co nie działa, co z tym robimy i czy korekta pomogła: Finding, Task(kind=corrective), odpowiedzialny, stan, działanie, dowód skuteczności i rozstrzygnięcie. | W03 tworzy pytania blokujące; brak cyklu ustalenie–korekta–sprawdzone zamknięcie. | Rejestr poza symulacją, widok z §13.3/13.6; nie osobny formularz na każdą korektę. Bez docelowych dat. „Wykonano” nie znaczy „zamknięto”. |
| **WP.09 Progress status record**, tab. 21; PM.02.01, PM.03.01 | Co wykonano względem przyjętego planu i celu: wersja planu, rewizje zadań, rezultaty, odchylenia/przyczyny, blokady, autor oceny. | Stany produktów i wydania; brak zadań i porównania wykonania z planem. | Widok bieżący oraz utrwalana rewizja raportu na bramce (§13.4). Bez terminów, kosztów, zasobów i prognozy procentowej. Publikacja/ocena raportu to odrębna informacja od odbioru produktu. |
| **WP.10 Project plan**, tab. 22; PM.01.03, PM.01.11–16 | Cel, zakres in/out, rezultaty i kryteria, wybrany cykl, zadania PM/SI z V&V/przeglądami, zależności, sposób wersjonowania i dostawy. | PLAN ma stan i powiązania, łączy WP.02/WP.10; treść planu jest poza automatem. | Product(kind=plan) z rewizjami i Task; jakościowe odchylenia/ryzyka w Finding. Strategie repo i dostawy jako sekcje planu z odnośnikami. Wyłączone budżet/harmonogram/obsada; nie pomijać instrukcji dostawy lub kryteriów tylko dlatego, że nie są zmiennymi YAML. |
| **WP.11 Project repository**, tab. 23; PM.04.02, §6.4.3 | Gdzie odnaleźć definicję, historię i dowód: RecordRef, katalog i strategia repo. | Brak encji repo; zapis T04 zakłada commit/tag; pliki/Git istnieją poza automatem. | Katalog N1 + wskazania wersji i sposobu odtworzenia. Git nie dowodzi sam uprawnień, backupu ani odtwarzalności środowiska; te zdolności pozostają niezweryfikowane. Nie nowy system przechowywania. |
| **WP.13 Requirements specification**, tab. 25; SI.O2, SI.02.03–05 | Jakie zachowanie i ograniczenia są uzgodnione: osobne ID, treść/kryteria, źródło, rewizja, uzgodnienie, pokrycie. | REQ, PLAN→REQ przez depends_on, T01/T02/T04 i suspect; sprawdzalność treści zakładana. | Product(kind=requirement) + kryteria i jawne relacje. Funkcjonalne, jakościowe i ograniczenia w tym samym mechanizmie; nie redukować wszystkich wymagań do testów akceptacyjnych. |
| **WP.15 Software components**, tab. 27; SI.O4, SI.04.05–06 | Co zbudowano i sprawdzono jednostkowo: komponent, rewizja kodu, powiązany projekt i wyniki. | CODE łączy WP.14 i WP.15; nie rozróżnia komponentu, integracji i dowodów unit testów. | Product(kind=component), materiał i wyniki poza automatem. Rozróżnienie zintegrowanego programu opisem rodzaju produktu; bez dodania nowych stanów v0.7. |
| **WP.17 Software product**, tab. 29; SI.06, PM.04.01 | Co dokładnie dostarczono: spójny pakiet wersji i dokumentów, instrukcje dostawy, identyfikacja, odbiór. | Release.scope/snapshot/acceptance i W01–W07, częściowy model cyklu dostawy. | Release z manifestem wersji produktów i rekordami dowodów. WP.17 jest pakietem, nie samym kodem lub konfiguracją. Źródło wymienia też m.in. instrukcję użytkownika, eksploatacji i utrzymania; pozostają poza zadanym wykazem i nie wolno ogłosić pełnego pokrycia WP.17. Manifest pokazuje braki/uzgodnione wyłączenia. |
| **WP.19 Test cases and test procedures**, tab. 31; SI.03.06/.08 | Co i jak sprawdzić: ID, kryterium, wejście, wynik oczekiwany, kroki, warunki/środowisko i zależności. | AT powiązane z REQ; tylko scenariusz akceptacyjny, bez odrębnej metody/wykonania. | CheckSpec jako widok rewizji produktu typu check; testy jednostkowe/integracyjne/akceptacyjne i odrębne metody przeglądu/analizy. Przegląd nie jest test case WP.19 tylko dlatego, że używa wspólnej struktury. |
| **WP.20 Test report**, tab. 32; SI.05.05 | Co faktycznie uruchomiono: metoda i materiał, wynik każdego kryterium, log, defekt, wykonawca, faktyczny moment wykonania. | checks_ok/tests_ok są założonymi wejściami bool; brak magazynu wyników. | CheckRun(method=test) i jego Finding, raport jako widok. Brak testu/przerwane wykonanie to unknown, nie pass. Czas wykonania służy pochodzeniu, nie planowaniu terminów. |
| **WP.21 Traceability record**, tab. 33; SI.03.04, SI.04.06, SI.05.06 | Dlaczego element istnieje, czym realizuje wymaganie i jak to sprawdzono: bezpośrednie relacje REQ–DES–CODE–metoda–wynik. | depends_on i predecessor, bez typowanej semantyki pokrycia i bez wyników. | Relacje §13.5 zapisywane raz; widoki w obie strony i manifest ich wersji. Częściowy profil dla wybranego zakresu, bez śledzenia każdej funkcji; wspólny DES nie przenosi pokrycia między REQ. |
| **WP.22 Validation record**, tab. 34; SI.02.05, SI.O7 | Czy rozwiązujemy właściwą potrzebę: kryteria walidacji, uczestnicy, materiał, wynik, niezgodności i wymagane potwierdzenia PM/CUS. | T02/U zatwierdza REQ; brak zapisu wykonania walidacji. Sama zgoda nie dowodzi walidacji. | CheckRun(purpose=validation) + Decision właściwych ról (w naszym modelu U). Bez automatycznego utożsamiania pass z podpisem. Miejsce/czas/uczestników zachować, gdy potrzebne do odtworzenia; bez udawania spotkania dla asynchronicznego przeglądu. |
| **WP.23 Verification record**, tab. 35; SI.O7, SI.02.04, SI.03.05/.08 | Czy produkt spełnia określone kryteria i jest spójny z wejściami: lista sprawdzeń, materiał, wynik/defekty, wykonawca, potwierdzenie. | T01/A i W02/R, checks_ok zakładane; brak materializowanego protokołu. | CheckRun(purpose=verification) i RecordRef; może być przeglądem dokumentu, analizą lub testem. Autor wyniku nie jest automatycznie odbierającym wydanie. Wymagana niezależność wynika z reguły konkretnego przeglądu, nie z nazwy pliku. |

Zależności poza listą: projekt WP.16 jest potrzebny dla istniejącego DES, zintegrowany program WP.14 dla CODE, a decyzje o odbiorze/zmianie mają odpowiedniki WP.01/WP.03. Wykorzystujemy je do wyjaśnienia powiązań, bez rozszerzania macierzy dostawy. Stany produktów z rozdziału 9 i stany wejść/wyjść PM/SI nie są jednym identycznym słownikiem (np. WP.09 published/evaluated); nie wprowadzamy jednego ogólnego `approved` dla wszystkich raportów.

### 13.3 Słownik i minimalny zapis

Wszystko poniżej oznacza P. Przykładowe identyfikatory CSV są **projektem danych N3, nie wykonanym pilotem**. Każdy rekord ma ID, autora, moment zapisu i lokalizację źródłową. Poprawka do utrwalonego rekordu tworzy nową rewizję z odnośnikiem do poprzedniej; odczyty historyczne używają konkretnych rewizji. Pliki są kontenerami: wiele rekordów może znajdować się w jednym YAML/Markdown, a kod jednego komponentu w wielu plikach.

| Pojęcie / zapis | Minimalna informacja i źródło prawdy | Użytkownik informacji i przykład CSV |
|---|---|---|
| **Product** — trwały produkt/element | `id`, `kind`, tytuł, wskazanie bieżącej Revision; jedna definicja w rejestrze elementów. Kind m.in. plan, requirement, design, component, check, progress_record. | A/R/U odnajdują ten sam przedmiot: `REQ-CSV-01` (pola), `REQ-CSV-02` (polskie znaki). Zmiana ścieżki pliku nie tworzy nowego wymagania. |
| **Revision** — konkretny materiał produktu | `id`, `product_id`, `previous_revision` lub null, RecordRef materiału, manifest wejść, kryteria dla wymagań, ewentualny numer wersji procesu i stan z odnośnikiem do Operation. ID i materiał niezmienne. | `REQ-CSV-02@1`, `CODE-CSV@1`: R ocenia dokładnie wskazane bajty. Numer `item.version` v0.7 nie jest hash treści: T13 poprawia draft bez inkrementacji numeru. |
| **Task** — praca, nie produkt | ID/rewizja, `plan_revision`, `activity` (np. SI.04), `kind` (delivery/check/corrective), cel, właściciel, `state`, zależności zadań, produkty docelowe, kryterium ukończenia, uzyskane Revision/CheckRun, przyczyna blokady/odłożenia. | A prowadzi `TASK-CODE`, `TASK-TEST`, `TASK-FIX`. R/U widzą osobno wykonanie kodowania i wykonanie sprawdzenia. Brak terminu, estymaty, przydziału zasobów. |
| **CheckSpec** — metoda i kryteria | **Widok Revision rodzaju check**, a nie druga kopia definicji: `purpose` verification/validation, `method` test/review/analysis, jawne `(subject_revision, criterion_id)`, procedura/oczekiwania, wymagane środowisko/dane, wymóg niezależności/roli jeśli dotyczy. | `CHK-UTF8@1` testuje kryterium UTF-8; `CHK-REQ-REVIEW@1` przegląda jednoznaczność wymagań. A/R wiedzą, co stanowi pass. |
| **CheckRun** — wykonanie | Unikatowy ID; CheckSpec w konkretnej rewizji; pełny manifest badanego materiału/wejść i faktycznego środowiska; wykonawca, czas wykonania, wynik per kryterium pass/fail/unknown, RecordRef surowego zapisu, moment/pozycja zarejestrowania. | `RUN-UTF8-1` pass i `RUN-UTF8-2` fail mogą dotyczyć identycznego materiału. R zna podstawę rozbieżności; wyniki nie nadpisują siebie. |
| **Finding** — ustalenie | ID/rewizja, opis/klasyfikacja (defect/gap/inconsistency), źródłowy Run lub RecordRef obserwacji, dotknięte Revision/kryteria, wpływ/blokowanie z uzasadnieniem, właściciel, stan, następny krok; przy zamknięciu wynik weryfikacji i uzasadnienie. Opcjonalne `recurrence_of`. | `F-UTF8` wiąże fail z `TASK-FIX`; U widzi problem i jego skutek. Pole closure nie jest samym statusem zadania. |
| **Decision** — rozstrzygnięcie | ID, decydent/rola, źródłowy cytat+RecordRef, `outcome` approved/rejected/answered/deferred, dokładny przedmiot (Revision/Release/revision innego rekordu), operacja i warunki zakresu; dla zgody jednorazowej sposób konsumpcji przez Operation. | `DEC-CHANGE-1` approved dla T05/REQ-CSV-02/process-version=1 i wskazanego materiału; odmowa `DEC-NO-1` również istnieje, ale niczego nie upoważnia. U podpisuje, A rejestruje. |
| **Operation** — ślad rzeczywistej czynności | ID, nazwa/aktor, przedmiot, pre/post revision lub stan, użyta Decision jeśli wymagana, wynik applied/refused, przyczyna odmowy. Zapis wykonania i konsumpcja zgody mają jedną granicę zatwierdzenia. | `OP-CHANGE-1` pokazuje, czy zgodę rzeczywiście wykorzystano. A/R nie wywodzą wykonania T05 z samego istnienia zgody. Refused nie zużywa upoważnienia. |
| **Release** — wydanie | Numer/ID, stan, zakres ID i kwalifikacja dostawa/wyłączenie; w momencie odbioru niezmienny manifest Revision, dowodów i podstaw wyłączeń, wersja profilu kontroli, punkt odcięcia znanych wyników, Decision odbioru; powiązanie z poprzednim wydaniem. | `REL-CSV-1` pozostaje historyczne po `REL-CSV-2`; U podpisuje konkretny pakiet. Przed odbiorem robocze rewizje manifestu nie są snapshotem odbioru. |
| **RecordRef** — wartość lokalizatora | Repo/ścieżka+kotwica, commit lub digest, dla materiału wieloplikowego manifest ścieżek i hashy. Dla zapisu U również wskazanie pochodzenia cytatu. | U/R dochodzą z widoku do definicji, logu, decyzji. `src/export.py` to adres, nie tożsamość `CODE-CSV`. Hash całego dokumentu może wymagać ponownego wskazania niezmienionego fragmentu; nie zmienia automatycznie wszystkich produktów w tym pliku. |

**MI-DA07:** CheckSpec jest widokiem produktu, RecordRef wspólną wartością, a WP.04/.09/.20/.21/.22/.23 są widokami lub utrwalonymi zestawieniami tych rekordów; ogranicza to powielanie formularzy. Specyfikacja nazywa pojęcia, nie wymusza dziesięciu plików/tabel. Nie ma osobnych bytów „projekt Jira”, „sprint”, „budget” czy „resource”.

Rewizje zadań, ustaleń i roboczych wydań zachowuje Git lub jawny ciąg zapisów; odwołania w historycznych manifestach muszą wskazywać konkretny zapis, nie `latest`. Znaczniki czasu są danymi pochodzenia, nie dowodem kolejności; punkt odcięcia ustala kolejność rejestracji. Otwarte Finding/Task muszą mieć właściciela i następny krok. Nieznany materiał lub brak decydenta nie jest uzupełniany domysłem.

### 13.4 Zadania, aktywności i postęp

Aktywność to klasyfikacja zadania według PM.01–04/SI.01–06 (dopuszczalny lokalny opis z podstawą), nie drugi licznik wykonania. Jeden produkt może powstać w wielu zadaniach, a zadanie zmienić wiele produktów. Plan zawiera identyfikatory zadań i kryteria celu. Zmiana przyjętego zakresu planu nadal trafia do U; rozbicie pracy na kroki w tym zakresie prowadzi A. Brak dodatkowej zgody na każdy test lub zadanie.

Proponowane stany Task: `planned → in_progress → done`, z `blocked`, `deferred`, `cancelled`. Done wymaga wskazanych rezultatów i spełnienia **kryterium tego zadania**; kodowanie może być done przed testem. Task(kind=corrective) z kryterium „poprawić kod” może być done, podczas gdy Finding pozostaje `awaiting_verification`. Finding: `open → in_progress → awaiting_verification → closed`; odłożenie/odrzucenie działania nie usuwa problemu. Zamknięte ustalenie wymaga pozytywnego sprawdzenia skuteczności adekwatnego do opisanego problemu. Nowa obserwacja wznawia je albo tworzy `recurrence_of`, zachowując stare dowody.

Widok operatora ma pięć oddzielnych odpowiedzi:

1. **Zakres:** wersja planu i bieżącego wydania, wymagania i jawne wyłączenia.
2. **Wykonanie:** liczba zadań done w ustalonej liście planu; osobno blocked/deferred/cancelled i dodane po przyjęciu planu. Zmiana mianownika jest jawna; nie jest to procent gotowości ani prognoza czasu.
3. **Produkty i dowody:** stan produktu, suspect, brak/nieaktualność/negatywny wynik, wymagany przegląd lub walidacja.
4. **Decyzje:** czego i jakiej wersji dotyczy zgoda/odmowa, czy została wykorzystana; osobno odbiór.
5. **Następny krok:** blokada → właściciel → działanie; brak danych pokazany jako unknown.

WP.09 na bramce jest utrwaloną Revision `progress_record`: wskazuje rewizję planu, listę rewizji zadań i dowodów, odchylenia/przyczyny oraz autora oceny. Widok bieżący jest wyliczany z tych samych danych; nie prowadzimy drugiej ręcznej listy statusów. Przykład N3: kodowanie done, test wykonany z fail, korekta in_progress — **wykonanie testu done nie oznacza zaliczenia produktu**.

### 13.5 Profil relacji i diagramy

Relacja ma `id`, `type`, dokładne końce, uzasadnienie/źródło, autora i rewizję zapisu. Przechowujemy jedną krawędź; wyszukiwanie odwrotne jest widokiem. Relacje semantyczne dotyczą Revision (nie ruchomego wskaźnika Product). Kryterium to lokalny ID w niezmiennej rewizji wymagania/metody. Nie istnieje domyślna relacja „pokrywa wszystko z tego dokumentu”.

| Relacja, kierunek zapisu | Dozwolone końce / liczność | Znaczenie, wpływ i przykład |
|---|---|---|
| `derives_from` | Revision wymagania → Revision planu/źródła lub wymagania; M:N | Uzasadnia pochodzenie `REQ-CSV-02@1` z `PLAN-CSV@1`; zmiana źródła wymaga oceny wymagań pochodnych. Nie dowodzi implementacji. |
| `implements` | Revision design/component → Revision requirement/design; M:N | `DES-CSV@1` projektuje oba REQ; `CODE-CSV@1` realizuje DES. Zmiana celu oznacza ocenę zależnego źródła. Sama ścieżka nie dowodzi spełnienia kryteriów. |
| `verifies` | CheckSpec → (Revision, criterion_id); M:N | Jawne cele sprawdzenia. `CHK-UTF8@1` obejmuje kryterium REQ-CSV-02@1, nie pola REQ-CSV-01@1. Obejmuje też purpose=validation; purpose pozostaje jawne. Zmiana celu wymaga oceny specyfikacji i zastosowania wyników. |
| `result_of` | CheckRun → dokładnie 1 CheckSpec; CheckSpec → 0..N Run | Wiąże wynik z metodą. Zmiana metody nie przepisuje historii i wymaga ponownej oceny zastosowania wyniku. |
| `evaluates` | CheckRun → 1..N Revision badanego materiału/wejść | Wynik dla REQ/kodu/danych/konfiguracji z manifestu. To kryteria+materiał określają zastosowanie, nie sam link w raporcie. Zmiana manifestu odbiera automatyczne użycie pass dla nowego materiału. |
| `affects` | Finding → 1..N Revision | Ustalenie dotyczy wskazanego materiału; nie jest zależnością produkcyjną. `F-UTF8` dotyczy CODE-CSV@1 i REQ-CSV-02@1. |
| `addresses` | Task(kind=corrective) → 1..N Finding; Finding → 0..N Task | Działanie jest zamiarem korekty. `TASK-FIX` może naprawić kilka ustaleń; istnienie tej relacji nie zamyka żadnego. |
| `resolves` | CheckRun → Finding; M:N, z oceną adekwatności | Tylko pozytywny wynik sprawdzenia skuteczności, uzasadniający zamknięcie konkretnego ustalenia. Run może badać poprawioną rewizję; Finding zachowuje pierwotne affects. |
| `authorized_by` | Operation → 0..1 Decision; Decision → 0..N Operation prób, najwyżej jedno applied dla zgody jednorazowej | Wymagane dla operacji chronionych, a nie wszystkich działań A. Odmowa/próba złego zakresu pozostaje refused. |
| `included_in` | Revision → Release; M:N | W odbiorze dokładnie jedna wybrana rewizja danego Product; wyłączenia mają podstawę, nie znikają z historii. Nowa rewizja nie zmienia odebranego manifestu. |
| `references` | Dowolne istniejące rekordy; M:N | Nawigacja/kontekst (np. opracowanie o CSV). Nie daje pokrycia, uprawnień ani automatycznej propagacji suspect. |

Relacje strukturalne (własność rewizji, plan zadania, cele/rezultaty zadania, RecordRef, podmiot decyzji, odbiór wydania) mają pola w §13.3 i nie są drugim zapisem krawędzi typowanych. `previous_revision`, `recurrence_of` i zależności zadań są również jawnymi polami. Acykliczne muszą być: łańcuch poprzednich rewizji, poprzednich wydań/nawrotów, zależności wykonania zadań i zależności produkcyjne derives_from/implements; references nie wymaga DAG. Odwrotne widoki nie tworzą cykli danych.

**Widok 1 — praca i produkty.** CheckSpec jest wyróżnionym widokiem Revision; krawędź 0..1 oznacza, że nie każda rewizja jest specyfikacją sprawdzenia. Revision obejmuje także plan i raport postępu; wynikowe krawędzie Task nie oznaczają akceptacji.

```mermaid
erDiagram
    Product ||--o{ Revision : has
    Revision ||--o| CheckSpec : exposes
    Revision ||--o{ Task : plan_for
    Task }o--|{ Product : targets
    Task }o--o{ Revision : produces
    Task }o--o{ Task : depends_on
    Revision }o--o{ Revision : derives_or_implements
    Revision }|--|| RecordRef : located_by
    Revision }o--o{ Release : included_in
```

**Widok 2 — dowody i decyzje.** Uzupełnia widok 1 tymi samymi Revision/Task/Release. Krawędź CheckRun–Finding `resolves` jest dowodem skuteczności, a nie samym faktem wykonania zadania. Lokatory i źródła obserwacji pozostałych zapisów oraz techniczne łańcuchy rewizji pominięto dla czytelności; są obowiązujące według słownika.

```mermaid
erDiagram
    CheckSpec }o--|{ Revision : verifies
    CheckSpec ||--o{ CheckRun : result_of
    CheckRun }o--|{ Revision : evaluates
    Finding }o--|{ Revision : affects
    Task }o--o{ Finding : addresses
    Task }o--o{ CheckRun : produces
    CheckRun }o--o{ Finding : resolves
    Decision |o--o{ Operation : authorizes_attempt
    Operation }o--o{ Revision : records_change
    Release |o--o| Decision : accepted_by
```

Legenda: `||` dokładnie 1, `o|` 0..1, `o{` 0..N, `|{` 1..N; lustrzane symbole mają to samo znaczenie. `--` pokazuje związek, nie kierunek propagacji lub następstwo czasowe. Diagram pokazuje maksymalne dozwolone liczności; warunki typów i stanów doprecyzowują tabele (np. zwykłe zadanie nie wymaga Finding, korekta wymaga ≥1; Release ma dokładnie jeden odbiór dopiero w accepted). Decyzje odmowy i zgody na zmianę nie należą do związku accepted_by. RecordRef może lokalizować wiele rewizji w jednym manifeście, każda Revision ma dokładnie jeden taki lokalizator. Kryteria relacji verifies są w tabeli, nie w dodatkowej encji.

### 13.6 Reguły luk, aktualności i wpływu

**Profil N2-P1** jest wersjonowaną propozycją do oceny w N3. Kontrola otrzymuje wersję profilu, etap (praca/bramka), zakres/manifest wydania oraz kompletny względem zadeklarowanego magazynu zbiór znanych wyników do punktu odcięcia. Wynik reguły: `ok`, `blocking`, `unknown` lub `not_applicable` z uzasadnieniem. Unknown nie daje zielonej bramki; nie dotyczy nie oznacza arbitralnego pominięcia. Komunikat zawiera ID reguły, lokalizację/ID materiału, powód, właściciela i następny krok. Nie wprowadza nowych automatycznych uprawnień U/A/R.

| ID | Reguła i moment oceny | Oczekiwane działanie |
|---|---|---|
| N2-R01 | ID unikatowe, końce relacji istnieją, typy i liczności poprawne, rewizje nie nadpisane; przy zapisie i przed bramką. | Naruszenie → blocking z dokładnym polem. Brak materiału/nieodtwarzalny RecordRef → unknown; bez akceptacji domyślnej. |
| N2-R02 | Niezależny inwentarz plików vs katalog N1, przy zmianie i bramce. | Nieujęty plik → luka klasyfikacji. Nie oznaczać automatycznie defektem/martwym kodem. Plik ignorowany poza deklarowanym zakresem to ograniczenie kontroli; log dowodowy musi mieć zachowany RecordRef lub manifest archiwum. |
| N2-R03 | Dla każdego kryterium wymagania w zakresie istnieje jawna, adekwatna metoda, wynik i odpowiedni materiał; przy bramce. | Brak własnego verifies/result_of/evaluates → blocking lub unknown dla nieocenionej adekwatności. Wspólny DES nie dziedziczy dowodu innego REQ; R ocenia treść, automat tylko strukturę. |
| N2-R04 | Wynik odnosi się do dokładnego materiału, kryterium, metody i warunków zastosowania; po zmianie i przy bramce. | Pass starej rewizji jest historyczny. Ponowne użycie wymaga jawnej oceny równoważności/nieoddziaływania przez uprawnioną rolę albo nowego wykonania. Nie przepisujemy hashy starego Run. |
| N2-R05 | Wszystkie znane, mające zastosowanie wyniki, również niepodpięte, są ocenione przed odbiorem. | Nierozstrzygnięty fail blokuje. Zastosowanie: ta sama rewizja/kryterium lub udokumentowany wpływ na bieżący materiał; nieznany wpływ → unknown. Sam nowy pass nie usuwa fail: potrzebny Finding, wyjaśnienie i dowód skuteczności lub uzasadniona ocena fałszywego alarmu przez właściwego R. Przyjęcie ryzyka/odstępstwo wymaga U i nie jest „naprawiono”. |
| N2-R06 | Zmiana wpływa według znaczenia relacji, nie całej składowej grafu. | Kandydaci: zależne wymagania/projekt/kod, metody, wyniki i manifesty. Ocena podaje ścieżkę wpływu. Nie propagować przez references, samą lokalizację w pliku, autoryzację czy nawigację odwrotną. Kandydat do przeglądu nie oznacza automatycznie wadliwego elementu. |
| N2-R07 | Korekta i zamknięcie Finding wymagają wyników adekwatnych do problemu. | Done zadania bez skuteczności → awaiting_verification; odrzucenie/odłożenie akcji zostawia problem. Nawrót → ponowne otwarcie lub recurrence_of, zachować pierwotny wynik/odbiór. |
| N2-R08 | Decyzja upoważnia tylko dla approved, właściwego aktora, przedmiotu/wersji i operacji/warunków; przy wykonaniu. | Rejected/answered/deferred albo zły zakres → refused. Dla jednorazowej zgody najwyżej jedno applied; odmowa nie zużywa zgody. Cytat nie jest interpretowany automatycznie przez dopasowanie słowa „tak”. |
| N2-R09 | Odebrany zakres, migawka i decyzja pozostają niezmienne. | Zmiana po odbiorze zachowuje historię; obsługa kolejnego wydania według W06/INT-017. W06 nie zatwierdza nowego wymagania i nie daje zgody na dowolny nowy zakres. Późny fail dotyczący starego wydania dopisuje Finding, nie cofa accepted. |
| N2-R10 | Raport postępu wskazuje plan, rewizje zadań i dowody; przy publikacji/bramce. | Done bez własnego rezultatu lub zmiana mianownika bez wykazania → luka postępu. Nie zastępować gotowości wydania liczbą ukończonych zadań. |
| N2-R11 | Role i wymagane przeglądy/podpisy wynikają z rodzaju czynności; przy bramce. | Agent nie odbiera produktu. Validation ≠ verification ≠ acceptance. Wymagany R nie jest spełniony przez samo nazwanie raportu „niezależny”. |

**Domknięcie późnego wyniku (R05):** projekt przyszłego adaptera musi ustalić magazyn wejściowy oraz granicę rejestracji i zatwierdzenia. Odczyt wyników z pozycji `k`, przygotowanie zgody, a następnie zatwierdzenie tylko gdy magazyn nadal ma tę samą generację i nie ma nierozstrzygniętych zastosowalnych wyników; przy dopisaniu wyniku ponowna ocena. Alternatywą implementacyjną jest jedna transakcja. To wymaganie przyszłego kontraktu, nie wdrożona blokada v0.7. „Znane” obejmuje wyniki zarejestrowane w zadeklarowanym magazynie, nie prywatny stan runnera; brak potwierdzonego zakończenia wymaganych uruchomień lub niepełny import daje unknown. Wynik przybyły po atomowym odbiorze jest późniejszym ustaleniem, bez przepisywania odbioru.

**Ocena wpływu:** od zmienionego źródła idziemy do zależnych przez odwrotność derives_from/implements, następnie do CheckSpec po verifies i do oceny Run po evaluates/result_of. Dla niezmienionych pośrednich materiałów można przerwać propagację wyłącznie po uzasadnionej ocenie braku wpływu; bez niej oznaczyć do przeglądu, nie „poprawne”. Zmiana samego CheckSpec wymaga oceny wyników, nie automatycznej zmiany wymagania. Zmiana Finding daje blokadę/akcję, nie zmianę treści wszystkich produktów. Niezmienny odebrany Release jest adresem historycznego wpływu; nie celem mutacji.

### 13.7 Oczekiwania przekazywane do N3

To **wyrocznia przed wykonaniem próby**. N3 używa jednego projektu CSV i odizolowanych wariantów tego samego zestawu; nie wymaga implementacji kontrolera. Każdy wariant zapisze wejście/zmianę, oczekiwanie, odczytany wynik, rozbieżność i dowód. R najpierw otrzyma wejścia/profil, a dopiero po własnym odczycie porówna wyniki z oczekiwaniami.

| Próba §10.2 | Konkretna zmiana danych / odczyt N3 | Reguła i wynik oczekiwany |
|---|---|---|
| N3-01 poprawny | PLAN-CSV, dwa REQ, wspólny DES, CODE, dwie metody pokrywające osobne kryteria, bieżące pass, wymagane przeglądy i walidacja, brak otwartych blokad. | R01–R11: brak blokad technicznych, ale bez Decision U wydanie pozostaje nieodebrane. |
| N3-02 integralność | Osobno trzy odmiany: brak końca REQ, powtórzone ID, implements z Decision do Run. | R01: każda wskazuje własne pole; nie pomijać uszkodzonego rekordu. |
| N3-03 inwentarz | Nowy plik produktu poza artifacts.yaml, w nieignorowanym zakresie Git. | R02: nieprzypisany plik, bez wniosku o błędzie funkcjonalnym; usunięcie tylko próbnego pliku przywraca bazę. |
| N3-04 wspólny projekt | DES obejmuje REQ-CSV-01 i -02, usunięto verifies/metodę dla -02. | R03: kryterium -02 niepokryte mimo pass dla -01. |
| N3-05 przegląd | CHK-REQ-REVIEW method=review, zapis checklisty i materiału; osobno brak tego zapisu. | R03/R04/R11: poprawny przegląd bez Pythona możliwy; brak zapisu nie daje potwierdzenia. |
| N3-06 stary pass | CODE-CSV@2 po zmianie, jedyny pass evaluates @1; także wariant poprawki draft T13 bez zmiany process_version. | R04: brak aktualnego dowodu; hash/revision wykrywa różnicę, mimo tego samego numeru wersji automatu. |
| N3-07 późny fail | Po przeglądzie dopisano Run fail dla tego samego materiału; brak linku w raporcie. Osobno dopisanie między kontrolą a odbiorem. | R05: blokada/ponowna ocena punktu odcięcia. W N3 próba na zapisach, nie dowód współbieżności działającego API. |
| N3-08 kontekst | Zmieniono dokument z jedyną relacją references. | R06: brak globalnej propagacji suspect; zaktualizować nawigację/katalog, jeśli potrzebne. |
| N3-09 korekta | TASK-FIX done, brak Run skuteczności dla F-UTF8. | R07: Finding awaiting_verification, blokada pozostaje; nie utożsamiać z task done. |
| N3-10 zgoda | Osobno rejected, approved dla innej rewizji, innej operacji oraz ponowne użycie już zużytej zgody. | R08: refused w każdej odmianie; pozytywna kontrola dokładnej zgody zastosowana raz. |
| N3-11 następne wydanie | Zmiana objętego zakresem produktu po REL-CSV-1/accepted. | R09: stary manifest i odbiór identyczne, next_release_required → W06 → REL-CSV-2; brak automatycznego odbioru nowego. |
| N3-12 nawrót | Po udokumentowanej skutecznej korekcie nowa obserwacja tego samego problemu. | R07: otwarte ustalenie/nawrót z historią; stary pozytywny wynik nie znika ani nie zamyka nowego zgłoszenia. |

Dodatkowe odczyty tego samego przykładu, bez nowego scenariusza: R10 (wykonany test z fail, jawny mianownik zadań) i R11 (walidacja/przegląd/odbiór). N3 policzy unikatowe ręcznie utrzymywane rekordy, aktualizacje i powtórzenia faktów; nie będzie liczył wygenerowanych wierszy jako dodatkowych obowiązków operatora. Akceptowalny narzut oceni U; wcześniej nie nazywamy rozwiązania użytecznym produkcyjnie.

### 13.8 Projekcja do v0.7 i granice dowodu

Projekcja jest **częściowa i stratna**, nie automatycznym importerem ani dowodem równoważności. Dane spoza słownika/zakresu nie mogą być po cichu odrzucane jako nieistotne. Badanie ograniczonej instancji nie dowodzi działania na dowolnym projekcie.

| Informacja P | Reprezentacja w v0.7 | Co pozostaje poza dowodem / wpływ przyszłej zmiany |
|---|---|---|
| Product i dojrzałość | Item PLAN/REQ/AT/DES/CODE, state, depends_on, predecessor, version, suspect | Kind plan/req/design/component/wybrane acceptance checks dają się przypisać częściowo. Pozostałe raporty/metody/zadania nie mają typu. Treść, kryteria, hashe i manifesty wejść nie są sprawdzane. |
| Revision | item.version i snapshot wybranych zmiennych | Procesowa wersja nie wystarcza dla treści; T13 nie zmienia licznika. Dokładna rewizja materiału musi pozostać zapisem zewnętrznym. Zmiana tego faktu w YAML wymaga decyzji i nowego mapowania/testów. |
| Relacje trace | depends_on, predecessor; T14 | Typy pochodzenia/pokrycia i kryteria są utracone. Nie kopiować wszystkich krawędzi profilu do depends_on, szczególnie references. T14 nie jest dowolną edycją grafu. |
| CheckSpec i CheckRun | AT tylko dla scenariuszy akceptacyjnych; checks_ok(e)/tests_ok wejściami założonymi | Nie istnieje mechanizm wyliczający bool z rejestru wyników. Adekwatność, świeżość, fail w magazynie i R05 są obowiązkiem przyszłej granicy systemu. Dodatkowy fail nie musi sam zmienić stanu YAML. |
| Finding i Task | P00 pytanie blokujące; W03/W05 tworzą pytania | Pytanie nie modeluje zadania, naprawy i skutecznego zamknięcia. Projekcja Finding jako pytania zachowuje tylko wybraną blokadę, nie cały cykl R07. |
| Decision i Operation | P02 rozstrzyga kind=change; about/about_version/requested_transition/resolution/consumed; T05/T07 zużywają zgodę | Gwarancja dokładnej zgody dotyczy tych przejść, nie wszystkich operacji projektu. T06 jest bezpośrednią czynnością U; nie wymyślać dla niego wymogu q. Źródło cytatu, integralność magazynu i rzeczywista tożsamość aktora są poza automatem. |
| Release | scope/snapshot/acceptance, W01–W07, current_release, next_release_required | Snapshot to wartości modelu, nie bajty kodu i pakiet dokumentów. W06 kopiuje zakres, W07 obejmuje określonego następcę; dowolne rozszerzenie manifestu nie ma automatycznej projekcji. |
| Postęp/strategie repo | Brak; PLAN jest abstrakcją treści | R10 i praktyki WP.11 są zapisami poza symulacją. Nie dodawać zmiennych tylko po to, by YAML stał się bazą dokumentów. |

Szczególnie W04 v0.7 sprawdza otwarte blokujące pytania, **nie** atomowy magazyn CheckRun. Można w przykładzie zobrazować fail przez P00 przed W04, ale zapewnienie, że każdy wynik wywoła P00 we właściwym czasie, nie zostało dowiedzione przez model. To znana granica kontraktu adaptera, nie nowe wykazanie błędu wykonawcy E2. Accepted i W06 zachowujemy zgodnie z DEC-PRO-003/004/010, INT-017; nie cofamy starych odbiorów.

### 13.9 Wpływ, koszt i rekomendacja do sprawdzenia

| Obszar | Co robimy / co z tego wynika |
|---|---|
| N2 teraz | Jedna specyfikacja w istniejącym dokumencie, aktualizacja rejestru/statusu/katalogu. Brak nowego formatu produkcyjnego, migracji starych raportów i nowych zależności. |
| N3 następne | Jeden zestaw danych CSV, 12 prób i warianty §13.7, pięć odpowiedzi operatora, pomiar kosztu i niezależny R. Dane i raport N3 będą sklasyfikowane w katalogu N1. R oceni także minimalność pól i semantykę diagramów. |
| Model / interpreter / testy obecnie | **Bez zmian.** Nowy profil nie rozszerza tego, co dowodzą 514 testów E3.4 lub 413 kontroli spójności. Nie uruchamiamy ich jako fikcyjnej walidacji encji. |
| E3 po N3 | Powrót do istniejącego zakresu T06–T10/T14, W/P, S/L/F, L1 i OBS. Mapowanie dokumentuje nadal zewnętrzne założenia checks_ok/tests_ok. Brak uzasadnienia, by z N2 wstawiać cały rejestr informacji do przestrzeni stanów. |
| E4 | Kandydat do doboru zapisów historii: tożsamość i rewizja materiału, jawna decyzja/operacja, metoda/wynik, Finding i skutek korekty. Sprawdzić, które dane rzeczywiste sesje mają, a których nie da się rzetelnie odtworzyć. Dostęp do historii wymaga zapisanej zgody. |
| E5 / ewentualny CLI | Dopiero po N3/E4 wybrać najmniejszy kontrakt kontroli: integralność/aktualność/powiązania, diagnoza z ID i następnym krokiem. Jeśli powstanie kod — wyrocznie N3, RED–GREEN–REFACTOR, mutacje i R dla granicy odbioru/zgody. R05 wymaga spójnego magazynu i zatwierdzania, nie tylko komendy generującej raport. |
| DoD / prawa U | Bez zmiany. U nadal odbiera etapy/wydania; techniczny brak blokad nie jest odbiorem. Zmiana przyjętej reguły wymaga osobnej DEC z wpływem na istniejące dowody przed implementacją. |

Wstępna rekomendacja do próby: **zachować automat v0.7 jako model sterowania, a informacje WP prowadzić w jednym małym zestawie zapisów z pochodnymi widokami**. N3 ma pokazać, czy koszt jest uzasadniony; ostateczna rekomendacja należy do zamknięcia N3. Bez tego rozszerzenia E3 może być kontynuowane, ale symulacja nadal nie odpowie sama na pytania o rzeczywisty postęp zadań i wiarygodność dowodów repozytorium. Nie dodajemy N4.

**MI-DA08:** w N2 zamrażamy oczekiwania prób przed danymi N3, ponieważ samo narysowanie poprawnego grafu nie sprawdza zachowania. **MI-DA09:** rozróżniamy rewizję materiału i wersję procesu, ponieważ poprawki draft oraz wiele wyników tej samej wersji nie mieszczą się w jednym liczniku. **MI-DA10:** R05 wymaga punktu odcięcia i kontroli zmiany magazynu, ponieważ jednokrotny odczyt przed podpisem pozostawia okno na późny fail. Wszystkie MI-DA06–10: 2026-10-28, decyzje projektowe A do oceny, bez zmiany obowiązującego automatu.

### 13.10 Sprawdzenie dostawy N2 i punkt wznowienia

**Kontrola autora, 2026-10-28:**

- Macierz zawiera dokładnie 12 ID z listy U; każdy potwierdzono w rozdziale 9, wraz z nazwą i numerem tabeli. Przejrzano powiązane czynności PM/SI. Rozdzielono opis źródła, istniejącą abstrakcję oraz propozycję.
- Słownik i dwie specyfikacje Mermaid mają 19 związków; sprawdzono nazwy końców, zapis liczności i zgodność znaczenia z tabelami. Nie wykonano renderowania: lokalnego `mmdc` nie znaleziono i nie instalowano zależności. Kontrola tekstu nie zastępuje oceny czytelności przez R w N3.
- Reguły N2-R01–11 i oczekiwania N3-01–12 są kompletne i mają unikatowe ID. To kontrola specyfikacji; **próby N3 nie zostały jeszcze wykonane**. Integralność/zgody mają jawne warianty negatywne; granicę późnego fail opisano bez przypisywania jej obecnej implementacji.
- Sprawdzono istnienie 123 lokalnych odnośników plikowych w trzech zmienionych dokumentach Markdown. Odnośniki do źródeł ISO/SWE zależą od układu sąsiednich repozytoriów; nie są zdalnymi publikacjami.
- `.venv/bin/python docs/preparations/n1/check_catalog.py`: 588/588 śledzonych plików, 48 grup, zero nieprzypisanych pozycji i błędów, 8 kontroli własnych OK. Widok KATALOG i rejestr opisują N2 jako propozycję.
- Porównanie bajtowe z `0bf7add`: **583 pliki poza pięcioma celowo aktualizowanymi dokumentami/rejestrami są identyczne**, w tym model, interpreter, testy, właściwości, interpretacje i historyczne raporty. `git diff --check` bez błędów. Nie powtarzano testów niezmienionego wykonawcy; nie przedstawiamy ich jako sprawdzenia nowego profilu.

| Odczytane źródło | SHA-256 bajtów (nie hash kanoniczny modelu) |
|---|---|
| ISO rozdział 6 / PM | `803d8ed0c10b9d5cb7d0a9448bc69306219cdde58632a60a3be328b53510fdb8` |
| ISO rozdział 7 / SI | `379a7d471b17c33903ce67a74495f6343cbc8967136d31d71a484f93d3619b65` |
| ISO rozdział 9 / WP | `6143fb0feb5acde25d80638a567fec0a8a7d1ec1665d6e1ca9bff790d3f390e5` |
| `model/process.yaml` | `2d329822e239555c1642d0a5a20aae0eb28fee17a6f2ff13968e48d7f428fc07` |
| `docs/WLASCIWOSCI.md` | `c03a3a87e1312ccf1b1362852c85624a9fbc92bfea0ab8c5bd5438946c2cb7fc` |
| `docs/INTERPRETACJE.md` | `c3feb17fe1f86c787711755839f48ffb6b90a11d1ea7005b780cb6b9c0aeb110` |

**Rozstrzygnięcie wykonania:** N2 dostarczone jako analiza; CA-MI-04 zamknięte w znaczeniu opracowania macierzy i wpływu. CA-MI-05 ma status awaiting_verification — specyfikacja bez wykonanych prób nie jest dowodem skuteczności. Nie ma odbioru całego pakietu, wdrożenia nowych reguł ani niezależnej recenzji N2.

**Następny krok / A:** N3 według §13.7: konkretne dane CSV, wykonane odczyty/próby i porównanie oczekiwań, widok operatora, liczba ręcznych zapisów/aktualizacji, osobny R bez historii tworzenia, gotowa rekomendacja do jednej decyzji U. **U:** odbiór pakietu po tej dostawie. **A po bramce:** bezpośredni powrót do E3; bez N4. Statusy i otwarte sprawy: rejestr pakietu oraz STAN. Decyzje A do oceny: MI-DA06–10 w §13.


## 14. N3 — wykonana próba i bramka pakietu (2026-10-28)

[Raport N3](preparations/n3/REPORT.md) zawiera odczyty 12 scenariuszy w 25 wariantach jednego syntetycznego projektu CSV, widoki operatora, pomiar narzutu, rozliczenie usterek i jedną rekomendację. [Dane](preparations/n3/case-data.yaml), [sprawdzenia mechaniczne](preparations/n3/checks.json), [ślepy odczyt R](preparations/n3/reviewer-readings.md), [końcowy przegląd](reviews/N3-PRZEGLAD-2026-10-28.md). Wszystkie decyzje i wyniki CSV są fikcyjne; rzeczywiste wykonanie N3 to odczyt danych, kontrola inwentarza i porównanie zapisów. Nie jest to uruchomienie CSV, API ani pilot produkcyjny.

R ujawnił brakujące źródła operacji/zgody, niespójny stan draft i nieaktualny raport postępu; poprawiono dane, zachowując v1/v2 i pierwotne odczyty. Dodatkowy wariant 04b izoluje brak pokrycia przy wspólnym DES. Guard suspect dla T13 jest jawnym założeniem wycinka; nie dowodzono osiągalności całego prefiksu. Oczekiwania §13.7 oraz profil §13.3–13.6 zachowano bez zmiany.

**Wniosek użytkowy:** rozróżnienia materiału, wyniku, zgody, wykonania i skuteczności korekty pomagają znaleźć właściwe działanie. Pełny ręczny zapis P1 ma jednak 43 rekordy bazowe dla dwóch wymagań; próba nie dowodzi akceptowalnego kosztu. Rekomendacja: odebrać N1–N3 jako uporządkowanie i analizę, zachować katalog N1 oraz wnioski do doboru minimalnych zapisów w E4/E5, bez narzucania całego P1 i bez implementacji CLI/API teraz.

**Następny krok U:** odbiór pakietu z ograniczeniami raportu. **A po odbiorze:** bezpośredni powrót do E3 (T06–T10/T14, W/P, pełna relacja, S/L/F, L1 i OBS), bez N4. Bieżące statusy CA i podpis pozostają w rejestrze oraz STAN. Decyzje A MI-DA11–14 wraz z uzasadnieniami: raport N3. Sekcje §13.9–13.10 zachowują stan z końca N2, nie są aktualną deklaracją niewykonania próby.
