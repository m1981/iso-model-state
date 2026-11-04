# PY-02 — zadanie wykonawcy

Status: historyczny materiał przygotowania. Od DEC-PRO-025 nie przekazywać subagentom: zawiera metadane próby. Wykonawcy otrzymują neutralny TASK w osobnej przestrzeni; aktualny zakres i rejestr w PLAN §PY-02.

## Cel i zakres

W izolowanej kopii vcs_lite zmień zachowanie pierwszego uruchomienia: bez pliku ustawień program wybiera **Projekt**. Zachowaj zachowanie istniejących ustawień:

| Wejście | Oczekiwane zachowanie |
|---|---|
| Nie ma pliku ustawień | Widok Projekt |
| Istnieje poprawny plik z list_view | Zachowaj wskazany widok: changes, folders albo project |
| Istnieje poprawny plik bez list_view i bez show_folders, również pusty obiekt JSON | Widok Zmiany |
| Dawne show_folders=true, bez list_view | Widok Foldery |
| Dawne show_folders=false, bez list_view | Widok Zmiany |
| Poprawne stare i nowe pole jednocześnie | Pierwszeństwo jawnego list_view |

Nie zmieniaj obsługi uszkodzonych ustawień, innych preferencji, wyglądu kontrolek ani istniejących mechanizmów odświeżania. Pierwszy wybór i późniejsza jawna zmiana widoku mają przetrwać zapis i ponowne uruchomienie. Wszystkie dane wykonawcze muszą być tymczasowe; polecenia aplikacji zawsze z jawnym --settings do pliku próby. Uwaga: ten argument nie zmienia rootdir. Przy brakującym pliku nie otwieraj wyboru repozytoriów i nie skanuj ~/PycharmProjects; brak pliku sprawdzaj w ustawieniach/modelu, ewentualnie przez pusty start GUI bez wyboru repo. Do prób z repozytoriami używaj ustawień z rootdir wskazującym wyłącznie syntetyczny katalog próby. Nie zmieniaj HOME.

## Sposób pracy

Prowadzący przekaże: katalog i commit bazowy, zatwierdzony zakres/cytat U, interpreter, ścieżkę do PY-01 i przygotowanej bazy oraz granice czasu. Nie otrzymujesz historii rozmowy ani analizy rozwiązania. Czytaj lokalne instrukcje projektu i dokumenty wskazane przez jego punkt wejścia. Sam ustal wpływ zmiany na specyfikację, projekt, kod i testy. Brak wymaganej informacji zgłoś zamiast dopowiadać zgodę. Techniczne decyzje w udzielonym zakresie podejmuj sam; nie pytaj ponownie o już zatwierdzoną regułę.

PY-01: pomoc `PYTHONPATH=<katalog narzędzia>/src <python narzędzia> -m isowork --help`; polecenia z --db przekazanej bazy. Używasz roli A do propozycji/ocen oraz status. Operacje decide/apply wykonuje prowadzący wyłącznie na podstawie rzeczywistej zgody U. --actor jest konwencją próby, nie mechanizmem uwierzytelniania. Nie zmieniaj bazy SQL, kodu narzędzia ani metadanych decyzji. Nie korzystaj z PLAN ani materiałów recenzenta repozytorium iso-model-state; wyjątkiem jest przekazany przez prowadzącego cytat zgody z dokładnym zakresem. Jeśli przypadkiem poznasz analizę prowadzącego, zgłoś to.

R oznacza opis wymagania, TA/TB dwa wskazane opisy testów; prowadzący przekaże ich źródła. To fragment rzeczywistego wpływu, nie pełna lista zależności. Wykryte dodatkowe elementy zapisz jawnie w punkcie wznowienia wraz z wersją, właścicielem, stanem sprawdzenia i następnym krokiem. Wyniki uruchomień testów zapisuj z identyfikatorem wykonanego kodu; valid powiązania nie oznacza wyniku pass. Historyczny CheckRun nie jest dowodem dla późniejszego kodu.

Przed kodem przygotuj aktualizację specyfikacji z odwołaniem do zgody, zgodnie z lokalnym kontraktem. W TDD pokaż niepowodzenie konkretnego nowego oczekiwania przy działającym przygotowaniu danych, następnie implementację i GREEN. Nie usuwaj starego testu ani nie zmieniaj oczekiwania tylko po to, by otrzymać zielony wynik — wyjaśnij jego dalszy los. Przed przekazaniem pracy zapisz stan, wykonane zgody, otwarte sprawy, testy, dokładną rewizję kodu i następny krok. Recenzent sam sprawdzi wynik; odbiór należy do U.

Nie wykonuj merge, push, instalacji ani modyfikacji oryginalnego checkoutu, osobistych ustawień czy notatek. Commituj logiczne przyrosty w izolowanej gałęzi zgodnie z kontraktem projektu. Jeśli zakres, narzędzie lub limit uniemożliwia ukończenie, przedstaw konkretną przeszkodę i zachowaj stan; nie rozszerzaj sam eksperymentu.
