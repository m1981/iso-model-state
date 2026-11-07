"""CLI PY-01: lokalny przykład, jawnie symulowane role A/U/R."""
import argparse
import json
import sys

from .core import Actor, Rejected, build_view, validate_actor
from .store import create_store, execute, read_state

MESSAGES = {
    'invalid_input': ('Niepoprawne lub niepełne polecenie.', 'Sprawdź --help oraz pomoc konkretnego polecenia.'),
    'forbidden': ('Ta rola nie może wykonać operacji.', 'A przygotowuje; U decyduje i stosuje; A/R ocenia.'),
    'store_missing': ('Brak magazynu PY-01.', 'Wskaż istniejącą bazę albo jako U wykonaj init-demo dla nowego pliku.'),
    'store_error': ('Nie można odczytać lub zapisać magazynu PY-01.', 'Sprawdź ścieżkę, format i uprawnienia; nie nadpisuj istniejącego pliku.'),
    'store_busy': ('Magazyn jest zajęty.', 'Po zakończeniu równoległej operacji ponów tę samą komendę z tym samym ID.'),
    'already_initialized': ('Plik już istnieje; niczego nie nadpisano.', 'Użyj status lub wybierz nową ścieżkę dla demonstracji.'),
    'proposal_exists': ('ID propozycji już istnieje.', 'Odczytaj propozycję; dla innej treści użyj nowego ID.'),
    'unknown_proposal': ('Nie znaleziono propozycji.', 'Użyj status i wybierz istniejące ID propozycji.'),
    'proposal_mismatch': ('Digest nie odpowiada treści propozycji.', 'Odczytaj status, sprawdź treść i użyj jej dokładnego digest.'),
    'decision_exists': ('Propozycja ma już niezmienną decyzję.', 'Nie nadpisuj decyzji; ewentualną zmianę przedstaw jako nową propozycję.'),
    'already_applied': ('Propozycja została już zastosowana.', 'Odczytaj status; przy retry użyj całej oryginalnej komendy i jej ID.'),
    'missing_approval': ('Brak decyzji zatwierdzającej.', 'Przedstaw operatorowi konkretną propozycję do decyzji.'),
    'rejected_proposal': ('Operator odrzucił tę propozycję.', 'Uszanuj odmowę; jeśli potrzebna korekta, przedstaw nową propozycję.'),
    'stale_version': ('Propozycja dotyczy nieaktualnej wersji.', 'Odczytaj status i przygotuj propozycję dla bieżącej treści.'),
    'stale_assessment': ('Ocena dotyczy nieaktualnej pary wersji.', 'Odczytaj aktualne wersje testu i wymagania; wykonaj nowy przegląd.'),
    'stale_revision': ('Stan zmienił się od ostatniego odczytu.', 'Odczytaj status, sprawdź zmianę i przygotuj aktualne polecenie.'),
    'command_conflict': ('ID polecenia użyto dla innej treści lub tożsamości.', 'Odtwórz dokładną pierwotną komendę albo użyj nowego ID dla nowej operacji.'),
    'repair_required': ('Ta para wersji ma ocenę invalid.', 'Odczytaj status i sprawdź istniejące propozycje oraz ich następny krok; po rzeczywistej zmianie oceń nową parę.'),
    'assessment_exists': ('Ta para wersji ma już niezmienną ocenę.', 'Odczytaj status; retry wykonaj z oryginalnym ID polecenia.'),
    'no_change': ('Proponowana treść jest identyczna z bieżącą.', 'Przygotuj rzeczywistą zmianę; sam numer wersji nie stanowi naprawy.'),
}


class Parser(argparse.ArgumentParser):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault('allow_abbrev', False)
        super().__init__(*args, **kwargs)

    def error(self, message):
        raise Rejected('invalid_input', message)


def parser():
    root = Parser(description='PY-01: lokalna demonstracja zmiany i przeglądu wpływu.',
                  epilog='Kontekst --actor/--subject jest symulowany, nie uwierzytelniony. '
                         'Nie stanowi bariery dla niezaufanego agenta z dostępem do CLI/bazy. '
                         'Opcje globalne podawaj przed nazwą polecenia. Brak operacji odbioru wydania.')
    root.add_argument('--db', required=True, help='Ścieżka pliku SQLite; katalog musi istnieć.')
    root.add_argument('--actor', choices=('A', 'U', 'R'), default='A', help='Rola demonstracyjna (domyślnie A).')
    root.add_argument('--subject', default='local-demo', help='ID wykonawcy w symulowanym kontekście.')
    root.add_argument('--json', action='store_true', help='Wyniki i błędy jako JSON; kody wyjścia 0/1/2.')
    subs = root.add_subparsers(dest='operation', required=True)
    subs.add_parser('init-demo', help='U: utwórz NOWY magazyn syntetyczny R/TA/TB; bez nadpisania.')
    subs.add_parser('status', help='A/U/R: wersje, treści, decyzje, przeglądy i następne kroki.')
    for operation, help_text in (
        ('propose', 'A: zaproponuj zmianę treści.'), ('decide', 'U: podejmij jednorazową decyzję.'),
        ('apply', 'U: zastosuj dokładnie zatwierdzoną propozycję.'),
        ('assess', 'A/R: zapisz ocenę powiązania konkretnych wersji.')):
        sub = subs.add_parser(operation, help=help_text, description=help_text)
        sub.add_argument('--command-id', required=True, help='Unikalne ID; retry zachowuje całą komendę i tożsamość.')
        sub.add_argument('--expected-revision', required=True, type=int, help='Numer stanu z ostatniego status.')
        if operation in ('propose', 'decide', 'apply'):
            sub.add_argument('--proposal-id', required=True)
        if operation == 'propose':
            sub.add_argument('--artifact', choices=('R', 'TA', 'TB'), required=True)
            sub.add_argument('--base-version', type=int, required=True)
            sub.add_argument('--content', required=True, help='Dokładna nowa treść (do 4096 znaków).')
        if operation in ('decide', 'apply'):
            sub.add_argument('--digest', required=True, help='SHA-256 konkretnej propozycji, widoczny w status.')
        if operation == 'decide':
            sub.add_argument('--resolution', required=True, choices=('approved', 'rejected'))
        if operation == 'assess':
            sub.add_argument('--test', choices=('TA', 'TB'), required=True)
            sub.add_argument('--test-version', type=int, required=True)
            sub.add_argument('--requirement-version', type=int, required=True)
            sub.add_argument('--verdict', choices=('valid', 'invalid'), required=True)
        if operation in ('decide', 'assess'):
            sub.add_argument('--reason', required=True, help='Uzasadnienie decyzji/oceny (do 4096 znaków).')
    return root


def render(result):
    if result['status'] == 'ok':
        view = result['view']
        lines = [f"Stan {view['revision']}. {view['notice']}"]
        for ident, artifact in view['artifacts'].items():
            lines.append(f"{ident}@{artifact['current']}: {artifact['versions'][-1]['content']}")
        for link in view['links']:
            lines.append(f"{link['test']}@{link['test_version']} → R@{link['requirement_version']}: "
                         f"{link['verdict']}; powód: {link['reason']}; właściciel: {link['owner'] or '—'}. "
                         f"Dalej: {link['next_action']}")
        for proposal in view['proposals']:
            lines.append(f"Propozycja {proposal['id']} ({proposal['artifact']}@{proposal['base_version']}): "
                         f"{proposal['status']}; treść: {proposal['content']}; digest: {proposal['digest']}; "
                         f"właściciel: {proposal['owner'] or '—'}. Dalej: {proposal['next_action']}")
        for run in view['check_runs']:
            lines.append(f"Wynik wykonania {run['id']}: {run['test']}@{run['test_version']} / "
                         f"R@{run['requirement_version']} = {run['result']}; dowód: {run['evidence']}.")
        return '\n'.join(lines)
    if result['status'] == 'rejected':
        return (f"{result['code']}: {result['message']} {result.get('detail', '')}\n"
                f"Dalej: {result['next_action']}")
    suffix = json.dumps(result.get('result', {}), ensure_ascii=False)
    label = {'initialized': 'Utworzono przykład', 'applied': 'Zapisano', 'replayed': 'Odtworzono wcześniejszy wynik'}
    return f"{label[result['status']]}; stan {result['revision']}. {suffix}\nDalej: użyj status."


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    machine = '--json' in argv
    try:
        args = vars(parser().parse_args(argv))
        path = args.pop('db')
        actor = Actor(args.pop('actor'), args.pop('subject'))
        machine = args.pop('json')
        operation = args.pop('operation')
        validate_actor(actor)
        if operation == 'init-demo':
            result = create_store(path, actor)
        elif operation == 'status':
            result = dict(status='ok', view=build_view(read_state(path)))
        else:
            command = dict(command_id=args.pop('command_id'), expected_revision=args.pop('expected_revision'),
                           operation=operation, arguments=args)
            result = execute(path, actor, command)
        exit_code = 0
    except Rejected as error:
        message, next_action = MESSAGES[error.code]
        result = dict(status='rejected', code=error.code, message=message,
                      detail=error.detail, next_action=next_action)
        exit_code = 2 if error.code in ('invalid_input', 'store_missing', 'store_error', 'store_busy') else 1
    output = json.dumps(result, ensure_ascii=False) if machine else render(result)
    print(output, file=sys.stderr if exit_code and not machine else sys.stdout)
    return exit_code


if __name__ == '__main__':
    sys.exit(main())
