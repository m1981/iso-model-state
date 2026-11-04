"""SQLite: jedna transakcja dla agregatu i potwierdzenia wykonania komendy."""
from contextlib import closing
import json
from pathlib import Path
import sqlite3

from .core import (Rejected, canonical, demo_state, digest, identifier, require,
                   nonempty, positive_int, transition, validate_actor, validate_arguments)

APPLICATION_ID = 0x50593031


def connect(path):
    path = Path(path).resolve()
    require(path.is_file(), 'store_missing')
    return sqlite3.connect(path.as_uri() + '?mode=rw', uri=True, timeout=5, isolation_level=None)


def storage_error(error):
    if isinstance(error, sqlite3.OperationalError) and getattr(error, 'sqlite_errorcode', None) in (
            sqlite3.SQLITE_BUSY, sqlite3.SQLITE_LOCKED):
        return Rejected('store_busy')
    return Rejected('store_error', 'Nie można odczytać lub zapisać magazynu PY-01.')


def validate_state(state, revision):
    """Kontrola formatu odczytu; nie podpis kryptograficzny ani ochrona przed administratorem."""
    def check(condition):
        require(condition, 'store_error', 'Uszkodzony lub nieobsługiwany dokument stanu.')
    def shape(value, fields):
        check(type(value) is dict and set(value) == set(fields.split()))
    shape(state, 'schema_version revision artifacts proposals assessments check_runs')
    check(type(state['schema_version']) is int and state['schema_version'] == 1
          and type(state['revision']) is int and state['revision'] >= 0 and state['revision'] == revision)
    shape(state['artifacts'], 'R TA TB')
    for artifact in state['artifacts'].values():
        shape(artifact, 'current versions')
        check(positive_int(artifact['current']) and type(artifact['versions']) is list
              and len(artifact['versions']) == artifact['current'])
        for number, version in enumerate(artifact['versions'], 1):
            shape(version, 'version content')
            check(type(version['version']) is int and version['version'] == number and nonempty(version['content']))
    check(type(state['proposals']) is dict)
    for ident, proposal in state['proposals'].items():
        check(identifier(ident))
        shape(proposal, 'artifact base_version operation content digest proposer decision applied')
        check(proposal['artifact'] in ('R', 'TA', 'TB') and positive_int(proposal['base_version'])
              and proposal['base_version'] <= state['artifacts'][proposal['artifact']]['current']
              and proposal['operation'] == 'revise' and nonempty(proposal['content'])
              and identifier(proposal['proposer']) and type(proposal['applied']) is bool)
        body = {key: proposal[key] for key in ('artifact', 'base_version', 'operation', 'content')}
        check(proposal['digest'] == digest(body))
        decision = proposal['decision']
        if decision is not None:
            shape(decision, 'resolution digest actor role reason')
            check(decision['resolution'] in ('approved', 'rejected') and decision['digest'] == proposal['digest']
                  and decision['role'] == 'U' and identifier(decision['actor']) and nonempty(decision['reason']))
        check(not proposal['applied'] or (decision is not None and decision['resolution'] == 'approved'))
    check(type(state['assessments']) is list and type(state['check_runs']) is list)
    pairs = set()
    for assessment in state['assessments']:
        shape(assessment, 'test test_version requirement_version verdict reason actor role')
        check(assessment['test'] in ('TA', 'TB') and positive_int(assessment['test_version'])
              and positive_int(assessment['requirement_version'])
              and assessment['test_version'] <= state['artifacts'][assessment['test']]['current']
              and assessment['requirement_version'] <= state['artifacts']['R']['current']
              and assessment['verdict'] in ('valid', 'invalid') and nonempty(assessment['reason'])
              and identifier(assessment['actor']) and assessment['role'] in ('A', 'R'))
        pair = (assessment['test'], assessment['test_version'], assessment['requirement_version'])
        check(pair not in pairs)
        pairs.add(pair)
    for run in state['check_runs']:
        shape(run, 'id test test_version requirement_version result evidence')
        check(identifier(run['id']) and run['test'] in ('TA', 'TB') and positive_int(run['test_version'])
              and positive_int(run['requirement_version']) and run['result'] in ('pass', 'fail')
              and nonempty(run['evidence']))


def load(connection):
    require(connection.execute('PRAGMA application_id').fetchone()[0] == APPLICATION_ID,
            'store_error', 'To nie jest magazyn PY-01.')
    row = connection.execute('SELECT revision, payload FROM state WHERE id = 1').fetchone()
    require(row is not None, 'store_error', 'Brak stanu.')
    try:
        state = json.loads(row[1])
        validate_state(state, row[0])
    except (ValueError, TypeError, KeyError) as error:
        raise Rejected('store_error', 'Uszkodzony dokument stanu.') from error
    return state


def create_store(path, actor):
    validate_actor(actor)
    require(actor.role == 'U', 'forbidden')
    path = Path(path)
    try:
        with path.open('xb'):
            pass
    except FileExistsError as error:
        raise Rejected('already_initialized') from error
    except OSError as error:
        raise storage_error(error) from error
    try:
        with closing(connect(path)) as connection, connection:
            connection.execute('BEGIN IMMEDIATE')
            connection.execute(f'PRAGMA application_id = {APPLICATION_ID}')
            connection.execute('CREATE TABLE state (id INTEGER PRIMARY KEY CHECK(id=1), '
                               'revision INTEGER NOT NULL, payload TEXT NOT NULL)')
            connection.execute('CREATE TABLE receipts (command_id TEXT PRIMARY KEY, '
                               'request_digest TEXT NOT NULL, result TEXT NOT NULL)')
            connection.execute('INSERT INTO state VALUES (1, 0, ?)', (canonical(demo_state()),))
    except (sqlite3.Error, OSError) as error:
        # Tylko plik utworzony powyżej przez wyłączne xb; istniejących nie usuwamy.
        path.unlink(missing_ok=True)
        raise storage_error(error) from error
    return {'status': 'initialized', 'revision': 0}


def read_state(path):
    try:
        with closing(connect(path)) as connection:
            return load(connection)
    except (sqlite3.Error, OSError) as error:
        raise storage_error(error) from error


def execute(path, actor, command, *, before_lock=None, fault=None):
    """before_lock/fault to punkty wstrzyknięcia testów; CLI ich nie udostępnia."""
    validate_actor(actor)
    require(type(command) is dict and set(command) == {
        'command_id', 'expected_revision', 'operation', 'arguments'}, 'invalid_input')
    require(identifier(command['command_id']) and type(command['expected_revision']) is int
            and command['expected_revision'] >= 0, 'invalid_input')
    validate_arguments(command['operation'], command['arguments'])
    request_digest = digest(dict(command=command, actor=dict(role=actor.role, subject=actor.subject)))
    try:
        with closing(connect(path)) as connection:
            if before_lock:
                before_lock()
            with connection:
                connection.execute('BEGIN IMMEDIATE')
                state = load(connection)
                receipt = connection.execute('SELECT request_digest, result FROM receipts WHERE command_id = ?',
                                             (command['command_id'],)).fetchone()
                if receipt:
                    require(receipt[0] == request_digest, 'command_conflict')
                    try:
                        response = json.loads(receipt[1])
                        require(type(response) is dict and set(response) == {'status', 'revision', 'result'}
                                and response['status'] == 'applied' and positive_int(response['revision'])
                                and response['revision'] <= state['revision'] and type(response['result']) is dict,
                                'store_error', 'Uszkodzone potwierdzenie polecenia.')
                    except (ValueError, TypeError) as error:
                        raise Rejected('store_error', 'Uszkodzone potwierdzenie polecenia.') from error
                    return dict(response, status='replayed')
                require(state['revision'] == command['expected_revision'], 'stale_revision')
                updated, result = transition(state, actor, command['operation'], command['arguments'])
                updated['revision'] = state['revision'] + 1
                changed = connection.execute('UPDATE state SET revision = ?, payload = ? '
                                             'WHERE id = 1 AND revision = ?',
                                             (updated['revision'], canonical(updated), state['revision']))
                require(changed.rowcount == 1, 'stale_revision')
                if fault:
                    fault('after_state')
                response = dict(status='applied', revision=updated['revision'], result=result)
                connection.execute('INSERT INTO receipts VALUES (?, ?, ?)',
                                   (command['command_id'], request_digest, canonical(response)))
                if fault:
                    fault('after_receipt')
                return response
    except (sqlite3.Error, OSError) as error:
        raise storage_error(error) from error
