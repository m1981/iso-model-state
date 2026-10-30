# Niezależny przegląd mapowania E3.5 przed kodem

2026-10-29. R: osobny przebieg `/root/e3_liveness_review`. Przedmiot: `docs/E3-05-MAPOWANIE.md`, przygotowanie pełnej relacji 28 przejść. **Nie stwierdzam otwartego blokera dla opisanego mapowania krokowego E3.5.** Nie jest to odbiór całego E3 ani potwierdzenie obecnych L/F. Ujawniona luka L2/L3/L5 nadal wymaga decyzji U, zgodnie z osobnym REPORT/PROPOSAL.

## Materiał i zakres

Porównano pełną tabelę przejść i kontrakt translatora z niezmienionym `model/process.yaml` v0.7, `docs/WLASCIWOSCI.md`, `docs/E3-KRYTERIA-ODBIORU.md`, przyjętym `model/proposals/wit3-replacement.md`, wykonawcą `execution.py`, jego obsługą dowodów/pytań/wydań i `dependencies.py`. Uwzględniono wcześniejsze odczytane źródła zamiaru PLAN, INTERPRETACJE i granicę E3.4. Przegląd obejmuje istotną zgodność semantyki i warunki rozpoczęcia implementacji, nie redakcję stylistyczną.

Potwierdzone elementy istotne dla ryzyka:

- Tabela zawiera dokładnie wszystkie 28 ID. Wcześniejsze częściowe rzuty nie są przedstawiane jako pełny dowód.
- Zachowano istotne niesymetrie: T06 nie czyści własnego suspect; T09/T10 nie zerują budżetu wersji; T11 wymaga dojrzałych zależności bez suspect, T13 nie ma tego warunku; T07 wymaga zgody na T07; T14 wymaga superseded, a nie withdrawn.
- Dynamiczny graf czyta bieżące zależności, a `pre_dependents` ma jawną ramę pre. Dokument nie udaje wykrycia równoważnego mutanta pre/post na legalnym DAG.
- W03/W05 wywołują wskazaną regułę zgłoszenia z rolą i semantyką, atomowo w kroku wydania. Pusta lista findings jest legalna. Normalizacja general/change i zakres records odpowiada E2.
- W06 tworzy nowy rekord bez stosowania `to` do historycznego accepted; priorytet jest powiązany z target, a nie nazwą operacji. Obserwatory działają po skutkach.
- Init, wyrocznia, historie monitorów i źródła oczekiwań są rozdzielone od wykonawcy. Wstrzyknięte stany, błędy wejścia, odmowy i granice mają być odrębnie rozliczone.
- Kryteria przyrostu nie zastępują pełnej eksploracji, L1/CTL, F ani OBS. Odcięcie i CHECK_DEADLOCK FALSE nie są przedstawiane jako dowód zakończenia.

## Niezależna próba konkretnego scenariusza

Wykonano własny `mapping_review.py` na niezmienionym YAML oraz oryginalnych bounds. Skrypt czyta przykład §5 jako ręcznie zapisane dziesięć zdarzeń po WIT1; nie importuje generatora TLA ani wyroczni autora mapowania.

Wynik: **PASS — dokładnie 28 ID, 39 legalnych kroków od Init, 40 pełnych stanów, siedem oczekiwanych odmów.** Sprawdzono niezmienność całego rekordu wydania 1 we wszystkich dalszych stanach, dokładnie a2 oznaczone po wycofaniu r2, pending/W06, zachowanie suspect na wycofanym a2, atomowe zgłoszenie q1, jego age/kind/resolution i records, oraz odmienne migawki końcowe r2/a2. Odmowy obejmują trzy akcje przed obowiązkowym W06, T11 przy withdrawn zależności, W01 przy suspect, W01 przy blockerze oraz bezpośredni W04 po uwagach bez ponownego przeglądu.

Pełny materiał i SHA-256 recenzowanego mapowania: `mapping_result.json`. Odtworzenie:

```
.venv/bin/python docs/preparations/e3-05/mapping_review.py --output /tmp/e3-lf-reproduction/mapping_result.json
```

To skończona próba zgodności przykładu z E2, nie zastępnik niezależnej wyroczni dla pełnego translatora, testów RED/GREEN, nowych przebiegów TLC ani dowodu S/L. Pozostałe WIT oceniono pod kątem zgodności opisu z istniejącymi źródłami, bez deklarowania nowego wykonania TLA.

## Warunek przekazania

Mapowanie może stanowić podstawę zamrożenia osobnej wyroczni i prac nad relacją krokową. Przed kodem nadal trzeba wykonać zadeklarowane w §4/§8 przygotowanie oczekiwań i domen wejściowych; brak gotowej wyroczni nie jest w tym dokumencie ukrywany. Prace zależne od obecnych niespełnionych L2/L3/L5 pozostają osobno zależne od decyzji U. Nie zmieniono generatora, modelu, interpretacji ani żadnego pliku repozytorium.
