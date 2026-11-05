# Karta celu i zakresu projektu iso-model-state

Data przyjęcia: 2026-10-24. Status: **przyjęta — DEC-PRO-007**, odpowiedź użytkownika: „d1 tak”. Karta jest dokumentem zamiaru i określa cel użytkowy. Aktualny kierunek techniczny, etapy A–E i odniesienie do CLI-D1–D8 wskazuje [PLAN.md](../PLAN.md), zgodnie z DEC-PRO-028 (2026-11-06). Cel użytkowy i kryteria korzyści poniżej pozostają bez zmiany.

## Cel użytkowy

**Opracować i sprawdzić na jednym rzeczywistym projekcie lekki sposób współpracy operatora z agentem, który zachowuje kontekst, pilnuje zatwierdzeń i pokazuje skutki zmian.**

Operator ma zachować kontrolę nad zamiarem i ważnymi decyzjami, a agent samodzielnie wykonywać pracę w uzgodnionych granicach. Dokumenty i narzędzia mają ograniczać ręczne pilnowanie spójności projektu. Norma ISO/IEC 29110 jest podstawą doboru reguł; model i testy służą sprawdzeniu ich działania.

## Problemy i oczekiwane korzyści

| Problem w pracy | Oczekiwany rezultat dla operatora |
|---|---|
| Po przerwie albo zmianie agenta trzeba odtwarzać ustalenia | Wiadomo, co obowiązuje, co jest otwarte i jaki jest następny krok |
| Propozycja, decyzja i wykonanie mieszają się ze sobą | Można odróżnić pomysł od zatwierdzonego wymagania i wskazać źródło zgody |
| Zmiana wymagania pozostawia nieaktualne dokumenty, testy lub kod | Widoczna jest lista zależnych elementów wymagających przeglądu |
| Po kolejnych zmianach nie wiadomo, co zostało odebrane | Odbiór wskazuje konkretną, niezmienną migawkę wydania |
| Każdy projekt wymaga ponownego ustalania sposobu pracy | Sprawdzony zestaw zasad, dokumentów i poleceń można zastosować ponownie |

## Zakres pierwszego zastosowania

Jeden operator, agent wykonujący, niezależny przegląd i jedno repozytorium. Operator ustala zamiar, granice i podejmuje wymagane decyzje; agent przygotowuje propozycje, wykonuje pracę, weryfikuje ją i utrzymuje zapisy.

Przećwiczymy trzy sytuacje:

1. Zwykła realizacja: od ustalenia zakresu i wymagań do przeglądu oraz odbioru.
2. Odrzucenie propozycji lub niejednoznaczna odpowiedź: poprawa, kolejka pytań i rozstrzygnięcie bez domyślania się zgody.
3. Zmiana zaakceptowanego elementu: ocena wpływu na zależności, wymagane zatwierdzenia i następne wydanie z zachowaniem wcześniejszego odbioru.

Historyczny plan wskazywał `vcs-lite` do odtworzenia historii; E4 zakończyło się ograniczeniami źródeł. Późniejsze próby P0–P4 i PY-02 mają własne wyniki i odbiory. Kolejną próbę K1–K3 określa przyjęty profil PY-P1; jej start, projekt i granice wymagają ustalenia przed wykonaniem.

Poza pierwszym zastosowaniem są: zarządzanie wieloma zespołami, rozbudowany interfejs graficzny, certyfikacja lub pełny audyt zgodności z normą oraz przewidywanie czasu, kosztu i produktywności. Obecna symulacja bada dopuszczalne przebiegi procesu.

## Co ma powstać

- **Zasady współpracy:** odpowiedzialności operatora i agenta, bramki decyzji oraz sposób obsługi zmian.
- **Minimalny zestaw zapisów:** cel i zakres, wymagania, decyzje, powiązania, punkt wznowienia i odbiór; zakres dokumentacji dopasowany do przypadku użycia.
- **Program sprawdzający:** raport naruszeń z konkretnymi elementami i dowodami, możliwy do użycia na wybranym repozytorium.
- **Sprawdzony przykład:** odtwarzalny przebieg oraz instrukcja zastosowania w kolejnym projekcie.
- **Ocena użyteczności:** wykryte problemy, fałszywe alarmy i nakład pracy na utrzymanie procesu.

## Kryteria sukcesu użytkowego

| Kryterium | Jak je sprawdzimy |
|---|---|
| Można wznowić pracę bez ponownego opowiadania historii | Nowy przebieg agenta poprawnie wskazuje obowiązujący zakres, ostatnie decyzje, otwarte sprawy i następny krok na podstawie repozytorium |
| Zgody są przypisane do właściwych działań | W przygotowanych przypadkach kontrolnych wykrywane są próby pominięcia wymaganej zgody; poprawne przebiegi przechodzą |
| Zmiana ma widoczny wpływ | Dla wybranej zmiany raport wskazuje uzgodniony zbiór zależnych elementów; przegląd potwierdza kompletność tej listy |
| Historia odbiorów jest wiarygodna | Zmiana po odbiorze prowadzi do kolejnego wydania, a wcześniejszy zakres, migawka i protokół pozostają identyczne |
| Narzędzie pomaga podjąć działanie | Operator potrafi na podstawie raportu ustalić, co wymaga poprawy, przeglądu lub decyzji |
| Koszt procesu jest akceptowalny | W pilotażu mierzymy czas przygotowania decyzji i utrzymania zapisów oraz liczbę fałszywych alarmów; porównujemy z dotychczasową pracą. Dopuszczalny narzut ustalamy przed pilotażem |

Powyższe kryteria określają ocenę korzyści. Techniczną bramką dalszej dostawy jest CLI-D1–D8 w profilu PY-P1 wskazanym przez PLAN.md (DEC-PRO-028); nie oznacza to wykazania wszystkich korzyści ani oszczędności czasu U.

## Jak kierować dalszymi pracami

Każdy kolejny przyrost powinien wskazywać: **problem operatora → regułę procesu → sprawdzalny przypadek → dowód działania → koszt obsługi**. Pozwala to oceniać wartość pracy technicznej i utrzymywać zakres.

Poniższa tabela zachowuje motywację historycznych E2–E5. Bieżąca realizacja celu przebiega przez kroki A–E profilu PY-P1; dawne E3/E4 nie są obowiązkowymi bramkami tego profilu.

| Historyczny etap | Jego znaczenie dla celu użytkowego |
|---|---|
| E2 — wykonanie i testy modelu | Sprawdza, czy reguły poprawnie obsługują sytuacje, z którymi spotka się operator |
| E3 — dowody w granicach instancji | Ogranicza ryzyko obejść i zakleszczeń niewidocznych w pojedynczych przykładach |
| E4 — odtworzenie historii projektu | Sprawdza, czy model rozpoznaje znane problemy i poprawne przebiegi rzeczywistej pracy |
| E5 — zastosowanie w szablonie | Dostarcza sposób użycia; proponowany ograniczony pilotaż pozwoli ocenić użyteczność i nakład pracy |

Bieżący stan realizacji i następny krok są w [STAN.md](STAN.md). Przyjęcie karty nie oznacza osiągnięcia jej celów ani odbioru etapu. DEC-PRO-028 zmieniła kierunek techniczny; kolejne zmiany przyjętego zakresu lub kolejności nadal wymagają osobnej decyzji.
