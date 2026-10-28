# N1 — rozstrzygnięcie statusu instrukcji startowej

Status: przyjęte przez DEC-PRO-015, 2026-10-28, cytat U „D1: tak”. Dotyczy CA-MI-01; poniżej zachowano treść zatwierdzonej propozycji. Zastosowanie opisuje REPORT.md.

## D1 — jedna rekomendacja

Traktować `PROMPT-STARTOWY.md` jako instrukcję operacyjną pochodną wobec dokumentów wiążących. Instrukcje rozpoczęcia sesji pozostają w użyciu, ale ten plik nie może sam ustanawiać lub zmieniać reguł modelu, zakresu, odbiorów i kontraktu współpracy. Katalog `docs/registers/artifacts.yaml` opisuje źródła oraz ich status; sam nie nadaje mocy wiążącej.

Wiążące źródła pozostają takie jak we wspólnej części istniejących list: WSPOLPRACA, KARTA-CELU-I-ZAKRESU, PLAN, process.yaml, WLASCIWOSCI, INTERPRETACJE oraz STAN z DEC-PRO. Pierwszeństwo kontraktu współpracy pozostaje. Pozostałe dokumenty mają różne przedmioty, nie tworzymy sztucznego całkowitego porządku między modelem i właściwościami: ich sprzeczność wraca do U. Decyzja o zmianie wskazuje przedmiot i wersję; samo późniejsze zapisanie pliku niczego nie akceptuje.

Plan przyrostu obowiązuje w zakresie przyjętym przez DEC-PRO-014 i PLAN; jego przyszłe propozycje modelu informacji nie są przez to zaakceptowane. Analogicznie STAN zawiera decyzje i historię: stare instrukcje nie stają się aktualnymi poleceniami. Katalog pozostaje indeksem opisowym, nie nowym źródłem reguł.

## Dokładny zakres zastosowania po zgodzie

1. README: usunąć instrukcję startową z listy „Wiążące”, pozostawić ją w wejściu do sesji jako instrukcję pochodną. Listę zastąpić odnośnikiem do jednej sekcji katalogu opisującej źródła i ich podstawy.
2. PROMPT-STARTOWY: dodać powyższy status, odesłać po klasyfikację do katalogu; zachować kolejność odczytu i polecenia operacyjne.
3. informative/README: zamienić powieloną listę wiążących plików na odnośnik do katalogu. Zachować regułę pierwszeństwa i niezmienność datowanych materiałów; ten README jest indeksem, nie historyczną migawką sesji.
4. WSPOLPRACA: w akapicie dotyczącym tego repo odesłać po katalog do wspólnego indeksu, zachowując obecne dokumenty zamiaru i wszystkie obowiązki.
5. Katalog: zmienić status PROMPT z disputed na operational, podać nową DEC. STAN: zapisać tę decyzję z cytatem oraz polami „Zmienia” i „Przejrzane”.

Dlaczego: usuwa rozbieżność między README a informative/README, zachowując jedno źródło reguł i użyteczne wejście do sesji.

Odmowa: pozostawić jawnie oznaczoną rozbieżność; CA-MI-01 i N1 nie mogą być uznane za zamknięte. Pozostała praca N1 pozostaje użyteczna.

Zmienia: klasyfikację PROMPT-STARTOWY i sposób utrzymywania indeksów; nie zmienia v0.7, DoD, praw U ani kolejności N1–N3 → E3. Wymóg decyzji: WSPOLPRACA §2 pkt 1/3 oraz przyjęty plan N1.
