# Widoki architektury iso-model-state

Stan: 2026-10-27, podstawa kodu `bd98862` na gałęzi `e3-checks`. To dokument informacyjny opisujący stan istniejący, nie nowa specyfikacja ani odbiór E3. Model procesu v0.7 pozostaje źródłem reguł.

## 1. Kontekst i granice

```mermaid
flowchart LR
    U[Operator] -->|uruchamia i odczytuje wynik| S[Skrypty badawcze Python]
    A[Agent wykonujący] -->|uruchamia i analizuje| S
    S --> M[Model procesu YAML]
    S --> P[Wykonawca i sprawdzenia Python]
    S --> T[Generator TLA+ i TLC]
    P --> R[Raporty i ślady symulacji]
    T --> R
    U -->|podejmuje rzeczywiste decyzje| D[Dokumenty decyzji i stanu]
```

Operator i agent korzystają obecnie z lokalnych skryptów badawczych. Symulowane decyzje w wynikach nie są rzeczywistymi zatwierdzeniami. Propozycja API pozostaje w `informative/`; serwer API ani produktowe CLI do prowadzenia projektu nie są tu zaimplementowane.

## 2. Komponenty wykonania Python

```mermaid
flowchart TD
    Y[model/process.yaml] --> L[loader: wczytanie i walidacja]
    F[Scenariusze WIT / dane prób] --> RUN[run_scenario / run_e2]
    L --> RUN
    RUN --> X[execution: wykonanie kroków]
    X --> E[expressions: warunki i skutki]
    X --> DEP[dependencies: graf zależności]
    RUN --> EX[exploration i probes]
    EX --> X
    RUN --> SAFE[safety: niezależne wyrocznie śladów]
    RUN --> EV[evidence i hardening]
    EV --> X
    EV --> SAFE
    RUN --> REP[reporting i raporty]
```

Wykonawca czyta reguły z modelu i przeprowadza zdarzenia w symulowanej instancji. `safety` analizuje ślady niezależnie od wykonawcy; eksploracja i mutanty dostarczają próby. Raporty opisują wyniki badania, a nie podpis użytkownika.

## 3. Badania formalne E3

```mermaid
flowchart LR
    YAML[Model YAML] --> GEN[Translatory wycinków TLA+]
    CASE[Przypadki i niezależne wyrocznie] --> RUN[Skrypty E3.1–E3.4]
    YAML --> RUN
    RUN --> GEN
    GEN --> TLA[Moduł TLA+ i konfiguracja]
    TLA --> TLC[TLC: ograniczone badanie]
    RUN --> PY[Wykonawca Python]
    PY --> CMP[Porównanie wyników]
    TLC --> CMP
    CASE --> CMP
    CMP --> OUT[Raporty, logi, manifesty i archiwa]
```

E3.1–E3.4 badają oddzielne wycinki, a nie pełną relację całego procesu. Wynik TLC, rzeczywiste wykonanie Python i niezależne oczekiwania są porównywane; błąd narzędzia i przekroczenie granicy nie są kontrprzykładami procesu. Pełne S/L/F i pozostałe przejścia czekają na dalsze prace.

## 4. Przepływ pojedynczego scenariusza

```mermaid
sequenceDiagram
    actor U as Operator / agent
    participant S as run_scenario
    participant M as Model YAML
    participant X as execution.replay
    participant R as Raport
    U->>S: Wybiera scenariusz WIT
    S->>M: Wczytuje reguły
    S->>X: Przekazuje model i zdarzenia
    loop Każdy krok
        X->>X: Sprawdza rolę, warunki i dowody
        X->>X: Wykonuje skutki albo zapisuje odmowę
    end
    X-->>S: Ślad i wynik symulacji
    S->>R: Tworzy raport i dane
    R-->>U: Wynik do analizy
```

## 5. Automatycznie wygenerowane widoki kodu

`py-diagram --help` opisuje analizę klas, typów, modułów i funkcji. Format Mermaid generuje diagram klas; format token zachowuje także wykryte importy. Narzędzie nie wyprowadza z tego kompletnej architektury ani nie dowodzi rzeczywistych wywołań i przepływu danych. Diagramy 1–4 są opracowaniem na podstawie kodu i dokumentów, nie wyjściem `py-diagram`.

| Zakres | Diagram Mermaid | Inwentarz z importami |
|---|---|---|
| Implementacja `src/` | [Widok](src.md) · [surowy Mermaid](src.mmd) | [src.token](src.token) |
| Polecenia `scripts/` | [Widok](scripts.md) · [surowy Mermaid](scripts.mmd) | [scripts.token](scripts.token) |
| Testy i wyrocznie `tests/` | [Widok](tests.md) · [surowy Mermaid](tests.mmd) | [tests.token](tests.token) |
| Historyczna diagnostyka `model/proposals/` | [Widok](diagnostyka.md) · [surowy Mermaid](diagnostyka.mmd) | — |
| Sprawdzenie przygotowania `docs/preparations/` | [Widok](przygotowanie.md) · [surowy Mermaid](przygotowanie.mmd) | — |

Wynik narzędzia: `src` — 10 klas i 4 relacje; `scripts` — 1 klasa, 0 relacji; `tests` — 3 klasy i 2 relacje. Liczby dotyczą relacji klas rozpoznanych przez narzędzie, nie pokrycia zależności między modułami. Funkcjonalny charakter repozytorium sprawia, że diagram klas sam nie pokazuje większości połączeń.

Odtworzenie z katalogu głównego, po zainstalowaniu tego samego `py-diagram`:

```sh
py-diagram src --format mermaid --include-private --include-dunder --output informative/architektura-2026-10-27/src.mmd
py-diagram scripts --format mermaid --include-private --include-dunder --output informative/architektura-2026-10-27/scripts.mmd
py-diagram tests --format mermaid --output informative/architektura-2026-10-27/tests.mmd
py-diagram src --format token --include-private --include-dunder --output informative/architektura-2026-10-27/src.token
py-diagram scripts --format token --include-private --include-dunder --output informative/architektura-2026-10-27/scripts.token
py-diagram tests --format token --output informative/architektura-2026-10-27/tests.token
py-diagram model/proposals --format mermaid --include-private --include-dunder --output informative/architektura-2026-10-27/diagnostyka.mmd
py-diagram docs/preparations --format mermaid --include-private --include-dunder --output informative/architektura-2026-10-27/przygotowanie.mmd
```

Widoki Markdown obok plików `.mmd` zawierają ten sam tekst w bloku Mermaid. Generator jest dostępny lokalnie, lecz jego wersja nie została przypięta w repozytorium; po aktualizacji narzędzia wynik może się różnić. Nie zmieniono modelu ani przyjętej architektury.
