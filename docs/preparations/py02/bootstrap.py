"""Jednorazowe przygotowanie danych PY-02; nie jest API produkcyjnym."""
import ast
import hashlib
from pathlib import Path
import re
import sqlite3

from isowork.core import canonical
from isowork.store import APPLICATION_ID, validate_state

NODES = {
    'TA': 'test_req_vcs_025_list_view_choice_is_stored',
    'TB': 'test_des_vcs_019_defaults_when_no_settings_file_exists',
}


def seed(database, settings_tests, source_commit, evidence):
    """Wynik pass jest potwierdzonym wejściem prowadzącego, nie własnym uruchomieniem testów."""
    if not re.fullmatch(r'[0-9a-f]{40}', source_commit):
        raise ValueError('Wymagany pełny commit źródła.')
    if not isinstance(evidence, str) or not evidence.strip():
        raise ValueError('Wymagane źródło wyniku bazowego.')
    source = Path(settings_tests).read_text()
    nodes = {node.name: ast.get_source_segment(source, node) for node in ast.parse(source).body
             if isinstance(node, ast.FunctionDef)}
    references = {key: {'node': name, 'sha256': hashlib.sha256(nodes[name].encode()).hexdigest()}
                  for key, name in NODES.items()}
    requirement = ('Ustawienia widoku: brak pliku albo brak klucza oznacza wartości domyślne; '
                   'domyślny list_view to changes. Jawny list_view zachowuje wybór; dawne '
                   'show_folders=true daje folders, false daje changes. Poprawny list_view '
                   'ma pierwszeństwo. Niepoprawne ustawienia zgłaszają błąd. '
                   'Źródło: DES-VCS-019, REQ-VCS-025, DEC-VCS-091; commit '+source_commit)
    descriptions = {
        'R': requirement,
        'TA': 'Sprawdź zapis list_view=project i odczyt project po ponownym uruchomieniu. ',
        'TB': 'Sprawdź brak pliku ustawień: odczyt ma zwrócić list_view=changes. ',
    }
    for key in NODES:
        descriptions[key] += ('Źródło: tests/core/test_settings.py::'+references[key]['node']+
                              '; commit '+source_commit+'; SHA-256 funkcji '+references[key]['sha256'])
    state = {
        'schema_version': 1, 'revision': 0,
        'artifacts': {key: {'current': 1, 'versions': [{'version': 1, 'content': content}]}
                      for key, content in descriptions.items()},
        'proposals': {},
        'assessments': [dict(test=test, test_version=1, requirement_version=1, verdict='valid',
                             reason='Przegląd zgodności bazowego testu z dotychczasowym kontraktem.',
                             actor='baseline-review', role='R') for test in NODES],
        'check_runs': [dict(id='baseline-'+test, test=test, test_version=1, requirement_version=1,
                            result='pass', evidence=evidence+'#'+test+'@'+source_commit) for test in NODES],
    }
    validate_state(state, 0)
    path = Path(database)
    with path.open('xb'):
        pass
    try:
        connection = sqlite3.connect(path, isolation_level=None)
        try:
            with connection:
                connection.execute('BEGIN IMMEDIATE')
                connection.execute(f'PRAGMA application_id={APPLICATION_ID}')
                connection.execute('CREATE TABLE state (id INTEGER PRIMARY KEY CHECK(id=1), revision INTEGER NOT NULL, payload TEXT NOT NULL)')
                connection.execute('CREATE TABLE receipts (command_id TEXT PRIMARY KEY, request_digest TEXT NOT NULL, result TEXT NOT NULL)')
                connection.execute('INSERT INTO state VALUES (1, 0, ?)', (canonical(state),))
        finally:
            connection.close()
    except BaseException:
        path.unlink(missing_ok=True)
        raise
    return dict(source_commit=source_commit,
                test_file_sha256=hashlib.sha256(Path(settings_tests).read_bytes()).hexdigest(), sources=references)
