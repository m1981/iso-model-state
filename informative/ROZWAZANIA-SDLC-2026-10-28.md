# Rozważania o praktycznym SDLC — zapis rozmowy verbatim

Data zapisu: 2026-10-28. Materiał informacyjny: zapis rozmowy, nie redakcja jej treści.

Zakres: od wiadomości użytkownika zaczynającej się od „Jestem troche sceptyczny do naszej pracy” do polecenia zapisania rozmowy, włącznie. Zachowano treść siedmiu wiadomości użytkownika i asystenta, w tym dwóch komentarzy roboczych asystenta, pisownię, formatowanie Markdown i odnośniki. Dodano wyłącznie niniejszą metrykę oraz separatory i oznaczenia autorów. Techniczne wywołania narzędzi i ich wyniki nie są częścią poniższego zapisu wypowiedzi.

---

## 1. Użytkownik

Jestem troche sceptyczny do naszej pracy lub troche zawiedziony bo proboujemy i jakos nie idzie. Zastanawiam co robimy zle alb jak radza sobie zespoly pracujace w malych firmach softwerowych? Jak oni zarzadaja projektem od wymagan ich sporjnosci niesprzecznosci, designu, architektury, codu, testow, procedur wdrozenia i innch skladnikow kluczowych dla rozwojue projektu? My tez mamy Git, CI to Co oni uzywaja z Twowjej wiedzy treningowej?

---

## 2. Asystent — komentarz roboczy

Przyjrzę się temu od strony codziennej pracy małego zespołu: co zapewniają Git i CI, co wymaga ustaleń oraz gdzie nadmiernie rozbudowaliśmy nasze podejście. Sprawdzę też kilka źródeł praktyk inżynierskich, żeby oddzielić moją ocenę od udokumentowanych zaleceń.

---

## 3. Asystent — odpowiedź

**Moja ocena: za długo rozwijaliśmy opis i weryfikację procesu przed sprawdzeniem, czy pomaga Ci on wykonać rzeczywistą zmianę w programie.** Powstały wartościowe ustalenia, ale ich koszt i objętość rosły szybciej niż bezpośrednia korzyść dla Ciebie. Ja również się do tego przyczyniłem, proponując kolejne przyrosty analityczne.

Połączyliśmy trzy duże zadania: interpretację ISO, formalne badanie automatu i projektowanie praktycznego środowiska operator–agent. Każde ma sens. Prowadzenie ich razem utrudniło ocenę, kiedy otrzymasz coś użytecznego.

**W małym zespole punktem organizującym pracę jest zazwyczaj konkretna zmiana produktu.** Nie ma jednego standardowego zestawu narzędzi dla wszystkich firm. Rozpoznawalny, praktyczny sposób pracy wygląda tak:

| Obszar | Lekki sposób prowadzenia |
|---|---|
| **Cel i zakres** | Krótki opis produktu: dla kogo powstaje, jaki problem rozwiązuje, co obejmuje i czego obecnie nie obejmuje. Osoba odpowiedzialna rozstrzyga priorytety. |
| **Wymagania** | Zadanie w trackerze z opisem zachowania, przykładami i kryteriami akceptacji. Trwałe reguły biznesowe mają wspólny opis, do którego zadania odsyłają. |
| **Design i architektura** | Schemat głównych części systemu, kontrakty interfejsów i krótkie zapisy istotnych decyzji. Szczegółowość rośnie przy zmianach trudnych do odwrócenia. |
| **Kod i spójność zmiany** | Mały pull request powiązany z zadaniem. Recenzent sprawdza kod, testy, zgodność z wymaganiem oraz potrzebne aktualizacje dokumentacji. |
| **Testy** | Testy jednostkowe, integracyjne i wybrane scenariusze użytkowe. Kryteria akceptacji pomagają ustalić, co sprawdzić; CI uruchamia sprawdzenia dla konkretnej wersji. |
| **Wdrożenie i utrzymanie** | Wersjonowany artefakt, powtarzalne wdrożenie, obsługa migracji, sposób wycofania lub naprawy, podstawowy monitoring i informacja zwrotna od użytkowników. |

Krótkie zapisy decyzji architektonicznych, czyli ADR, właśnie temu służą: zachowują **kontekst, decyzję i konsekwencje**, bez obowiązku tworzenia dużej dokumentacji projektowej. [Pierwotny opis ADR](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions).

Technicznie taki zestaw można oprzeć na GitHub Issues, pull requestach, CI i kilku dokumentach w repozytorium. Powiązanie zadania z PR daje podstawową identyfikowalność zmiany. [Dokumentacja powiązań GitHub](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue).

**Git i CI zapewniają część mechanizmu, ale nie ustalają znaczenia wymagań.** Git zachowuje wersje. CI wykonuje zaprogramowane sprawdzenia. Nadal trzeba określić, jakie zachowanie jest prawidłowe, które reguły obowiązują i kto rozstrzyga sprzeczność. Zielony test napisany według błędnego założenia pozostaje zielony.

Spójność utrzymuje się więc kilkoma uzupełniającymi sposobami:

- **Jedna definicja ważnej reguły.** Przykładowo zasada zaokrąglania kwot ma swoje miejsce; kolejne zadania jej nie wymyślają ponownie.
- **Konkretne przykłady przed implementacją.** „Co ma się wydarzyć dla pustych danych, odmowy, ponowienia operacji?” Tak najłatwiej ujawnić różne rozumienie wymagania.
- **Przegląd całej zmiany.** Recenzent ocenia również wpływ na inne zachowania, dokumentację i wdrożenie.
- **Małe zmiany i szybka informacja zwrotna.** Łatwiej zauważyć sprzeczność i ustalić jej przyczynę. Takie podejście wspierają praktyki opisane przez DORA. [Małe przyrosty](https://dora.dev/capabilities/working-in-small-batches/), [ciągła integracja](https://dora.dev/capabilities/continuous-integration/).

Przykład: **dodajemy eksport faktur do CSV**. Zadanie określa kolumny, format kwot i uprawnienia. Developer zauważa niejasność dotyczącą faktur anulowanych; właściciel produktu ją rozstrzyga. PR zawiera implementację, testy przykładów i aktualizację opisu eksportu. CI sprawdza zmianę. Recenzent ocenia również istniejące reguły kwot i uprawnień. Wydanie wskazuje konkretny artefakt, a po wdrożeniu sprawdzamy działanie eksportu. W tym przebiegu powstają powiązania wymaganie–kod–test–wydanie, nawet jeśli nikt nie prowadzi osobnej macierzy każdej relacji.

Ważne zastrzeżenie: **zamknięte zadania opisują historię pracy; potrzebny jest również czytelny opis aktualnego zachowania systemu.** Sam backlog po dwóch latach może być równie trudny do zrozumienia jak nasze rozbudowane dokumenty.

Dla nas widzę następującą korektę myślenia: **proces powinien przede wszystkim prowadzić jedną zmianę od potrzeby do sprawdzonego wyniku.** Nasze ustalenia o zgodzie, aktualności dowodu i niezmienności odbioru mogą pilnować tego przebiegu. Część informacji powinna wynikać z istniejących danych Git, PR i CI. „43 rekordy” nie muszą oznaczać 43 ręcznych formularzy.

**Dalej:** rekomenduję ocenić nasze rozwiązanie przez jeden praktyczny przebieg: czy operator i agent potrafią wykonać rzeczywistą zmianę, zachować jej uzasadnienie i pokazać dowód działania przy akceptowalnym nakładzie. To propozycja korekty kierunku; dotychczasowego planu jeszcze nie zmieniam.

---

## 4. Użytkownik

Przyjmuje propozycje. Przywolaj z twoej wiedzy trudne scenariusze z SDLC bo moim zdaniem liniowe dodawnie fucknji do proejktu to banalny przyrost. Co jak zmiana wycofuje czesc starej funkcjonalnosci lub wdraza rownlolegle funnkjonalnosc wzorcem StragnlerFig i za pomoca fueature flags. Albo jak rozwiazuje sprzecznosci nowej zmiany z istniejacymi zalozeniami itp. Przemysl i przedstaw realne logiczne trudne przypadki

---

## 5. Asystent — komentarz roboczy

Przygotuję przypadki, w których trzeba utrzymać spójność starego i nowego zachowania: wycofanie funkcji, migrację Strangler Fig, flagi, dane oraz sprzeczne wymagania. Dla każdego wskażę trudność, potrzebne rozstrzygnięcie i dowód, który pozwala uznać zmianę za poprawną.

---

## 6. Asystent — odpowiedź

**Przyjmuję ten kierunek: sprawdzian powinien obejmować zmianę istniejącego systemu, z konfliktem wymagań, okresem współistnienia i możliwością niepowodzenia.** Dodanie odizolowanej funkcji sprawdza tylko część procesu SDLC.

Kluczowe pytanie brzmi: **czy system zachowuje uzgodnione własności podczas przechodzenia między wersjami?** Poprawność starej i nowej wersji osobno nie wystarcza. AWS opisuje ten problem wprost przy analizie bezpieczeństwa wdrożeń i wycofań. [Rollback safety](https://aws.amazon.com/builders-library/ensuring-rollback-safety-during-deployments/).

Poniżej autorskie, realistyczne scenariusze oparte na znanych problemach inżynierskich. Przy każdym wskazuję, czego powinien dowieść nasz proces.

1. **Wycofanie funkcji, z której nadal korzystają stare procesy**

   System pozwala trwale usuwać zadania. Nowe wymaganie zastępuje usuwanie archiwizacją, ale istnieją stare klienty API, automatyczne skrypty oraz oczekujące zadania czyszczące.

   Trudność: usunięcie przycisku pozostawia inne drogi wykonania operacji. Zmiana znaczenia istniejącego `DELETE` może z kolei zaskoczyć integracje.

   Potrzebujemy rozstrzygnięcia: od kiedy i dla kogo obowiązuje nowa zasada, co robimy ze starym API oraz operacjami już przyjętymi. Historycznie usuniętych danych nie odzyskamy samą zmianą funkcji.

   **Dowód:** wszystkie wejścia realizują uzgodnioną politykę; oczekujące operacje mają określony los; testy dawnego zachowania są świadomie zastąpione lub zachowane dla okresu zgodności. Usunięcie starego testu wymaga uzasadnienia zmianą wymagania.

2. **Strangler Fig: nowa implementacja współistnieje ze starą**

   Zastępujemy mechanizm rezerwacji zasobów. Część klientów korzysta już z nowego rozwiązania, pozostali ze starego. Jedna rezerwacja może trwać dłużej niż wdrożenie.

   Trudność: początek operacji obsłuży stary mechanizm, a anulowanie trafi do nowego. Oba mogą też uznać się za właściciela zapisu i zarezerwować ten sam zasób.

   Trzeba określić właściciela danych i operacji, regułę kierowania ruchu oraz obsługę spraw rozpoczętych przed przełączeniem. Uruchomienie nowej ścieżki „w cieniu” nie może przypadkowo wykonywać drugi raz rzeczywistych skutków.

   **Dowód:** kompletne przebiegi utworzenie–zmiana–anulowanie działają podczas współistnienia, bez utraty i powielania operacji. Stary komponent można usunąć dopiero po spełnieniu jawnych warunków. To istotna część migracji przyrostowej. [Patterns of Legacy Displacement](https://martinfowler.com/articles/patterns-legacy-displacement/).

3. **Feature flags tworzą niedozwolone konfiguracje**

   Mamy dwie flagi: `new_writer` i `new_reader`. Nowy zapis wykorzystuje format, którego stary odczyt nie rozumie.

   | Konfiguracja | Ocena |
   |---|---|
   | Stary zapis, stary odczyt | Stan wyjściowy |
   | Stary zapis, nowy odczyt | Możliwy etap migracji, jeśli nowy czytnik obsługuje oba formaty |
   | Nowy zapis, nowy odczyt | Stan docelowy |
   | Nowy zapis, stary odczyt | Potencjalna awaria |

   Trudność: poprawnie przetestowany kod można uruchomić w błędnej konfiguracji bez nowego commitu. Różne instancje mogą również przez chwilę widzieć różne wartości flag.

   **Dowód:** dopuszczalne konfiguracje i przejścia są określone, konfiguracje niebezpieczne blokowane, a zachowanie przy niedostępności usługi flag sprawdzone. Dla flag przejściowych istnieje warunek ich usunięcia. Flagi zwiększają liczbę wariantów zachowania wymagających kontroli. [Feature Toggles](https://martinfowler.com/articles/feature-toggles.html).

4. **Migracja danych ogranicza możliwość rollbacku**

   Zmieniamy pojedynczy status zamówienia na osobne stany płatności i realizacji. Nowa aplikacja zapisuje kombinacje, których stary model nie potrafi przedstawić.

   Trudność: cofnięcie obrazu aplikacji nie przywraca poprzedniego znaczenia danych. W trakcie uzupełniania nowych pól stare instancje nadal wykonują zapisy.

   Potrzebujemy etapów: rozszerzenie schematu, zapewnienie zgodności, migracja danych, przełączenie użycia, a dopiero potem usunięcie starej reprezentacji. Taką kolejność opisuje wzorzec *expand–migrate–contract*. [Parallel Change](https://martinfowler.com/bliki/ParallelChange.html).

   **Dowód:** migrację można wznowić po przerwaniu, zapisy równoległe nie giną, a możliwość powrotu jest sprawdzona dla danych utworzonych **po** wdrożeniu. Trzeba też wskazać moment, po którym potrzebna będzie naprawa naprzód zamiast prostego rollbacku.

5. **Nowe wymaganie przeczy dotychczasowej zasadzie biznesowej**

   Dotychczas: „adres dostawy jest niezmienny po zatwierdzeniu zamówienia”. Nowa funkcja: „klient może poprawić adres do momentu wysyłki”.

   Trudność: adres mógł już trafić do etykiety, rezerwacji przewoźnika i systemu magazynowego. Sama edycja pola w bazie nie realizuje poprawnie nowego wymagania.

   Właściciel produktu musi rozstrzygnąć, kiedy zmiana jest dopuszczalna oraz co zrobić, gdy przygotowanie wysyłki już się rozpoczęło. Architekt i developer przedstawiają konsekwencje możliwych rozstrzygnięć.

   **Dowód:** istnieje spójna reguła dla każdego istotnego stanu zamówienia, stare założenie ma wskazanego następcę, a testy obejmują granicę „zmiana adresu równocześnie z rozpoczęciem wysyłki”.

6. **Dwa poprawne przyrosty po połączeniu łamią regułę**

   Jeden PR dodaje pamięć podręczną uprawnień. Drugi umożliwia natychmiastowe odebranie użytkownikowi dostępu. Oba przechodzą własne testy; Git nie zgłasza konfliktu.

   Trudność: cache przedłuża dostęp po jego odebraniu. Konflikt dotyczy znaczenia zmian, więc zwykłe scalanie plików go nie wykryje.

   **Dowód:** wspólna reguła dotycząca czasu odebrania dostępu jest jawna, a test integracyjny sprawdza oba mechanizmy razem. Ocena i wymagane sprawdzenia odnoszą się do wersji rzeczywiście przeznaczonej do połączenia. Proces powinien umieć oznaczyć wcześniejszą ocenę wpływu jako nieaktualną.

7. **Hotfix w trakcie migracji dwóch implementacji**

   Podczas wdrażania nowego naliczania limitów wykrywamy błąd w starym mechanizmie. Poprawka trafia do używanej wersji, ale nowa implementacja powstała na podstawie wcześniejszego zachowania.

   Trudność: zakończenie migracji może ponownie wprowadzić naprawiony błąd. Zagrożenie dotyczy też ścieżki awaryjnej — wyłączenie flagi może przywrócić wadliwą wersję.

   **Dowód:** ustalenie obejmuje wszystkie nadal aktywne implementacje i możliwe ścieżki powrotu. Wspólny przypadek regresyjny przechodzi dla każdej z nich albo istnieje uzasadnienie, dlaczego danej nie dotyczy. Zamknięcie jednego PR nie zamyka automatycznie całego problemu.

8. **Częściowe wykonanie operacji pozostawia skutki poza systemem**

   Nowa ścieżka zleca przesyłkę przewoźnikowi, po czym lokalny zapis kończy się błędem. Klient ponawia żądanie, a operator wyłącza nową funkcję flagą.

   Trudność: przesyłka została już zlecona. Wyłączenie flagi lub rollback kodu nie usuwa tego skutku; ponowienie może utworzyć drugą przesyłkę.

   **Dowód:** operacja ma trwałą identyfikację, ponowienie nie powiela skutku, a stan niepewny można uzgodnić z systemem zewnętrznym. Jeśli potrzebna jest czynność kompensująca, znamy jej ograniczenia i właściciela. Przypadek „nie wiemy, czy wykonano” ma własną obsługę.

Z tych przykładów wynika ważne wymaganie dla naszego podejścia: **musimy umieć opisać również reguły obowiązujące podczas przejścia.** Ocenie podlegają wersja kodu, dane, konfiguracja flag, grupa użytkowników oraz operacje będące w toku. Sam status „funkcja ukończona” tego nie wyraża.

**Jako pierwszy sprawdzian wybrałbym zastąpienie trwałego usuwania archiwizacją w istniejącym, małym programie.** Możemy połączyć w jednym ograniczonym przebiegu konflikt starej i nowej reguły, zgodność starego interfejsu, dwie implementacje, flagę przełączającą oraz warunek usunięcia starej ścieżki. Przerwanie migracji i ponowienie operacji dadzą istotne przypadki negatywne. Strangler Fig można tu zrealizować wewnątrz jednej aplikacji.

**Dalej:** proponuję oprzeć próbę na tym jednym przebiegu i sprawdzić, czy nasze zapisy pomagają podejmować właściwe decyzje na każdym etapie zmiany.

---

## 7. Użytkownik

ZApisz prosze nasze rozwazania do pliku verbatim od momentu "Jestem troche sceptyczny do nas..."
