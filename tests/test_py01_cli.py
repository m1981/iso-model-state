"""PY-01: rzeczywiste procesy CLI; każdy krok otwiera magazyn od nowa."""
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]


def cli(path, *args, actor='A', machine=True):
    command = [sys.executable, '-m', 'isowork', '--db', str(path), '--actor', actor]
    if machine:
        command.append('--json')
    env = dict(os.environ, PYTHONPATH=str(ROOT / 'src'))
    return subprocess.run(command + list(args), env=env, text=True, capture_output=True,
                          timeout=15, cwd=ROOT)


def ok(path, *args, actor='A'):
    result = cli(path, *args, actor=actor)
    assert result.returncode == 0, (result.stdout, result.stderr)
    return json.loads(result.stdout)


def view(path):
    return ok(path, 'status')['view']


def cmd(path, operation, ident, *args, actor='A'):
    return ok(path, operation, '--command-id', ident, '--expected-revision',
              str(view(path)['revision']), *args, actor=actor)


def change(path, pid='cp1', artifact='R', content='Eksport tylko aktywnych rekordów.'):
    v = view(path)
    result = cmd(path, 'propose', pid, '--proposal-id', pid, '--artifact', artifact,
                 '--base-version', str(v['artifacts'][artifact]['current']), '--content', content)
    digest = result['result']['digest']
    cmd(path, 'decide', pid+'-decide', '--proposal-id', pid, '--digest', digest,
        '--resolution', 'approved', '--reason', 'Zgoda na wskazaną treść.', actor='U')
    revision = view(path)['revision']
    applied = ok(path, 'apply', '--command-id', pid+'-apply', '--expected-revision', str(revision),
                 '--proposal-id', pid, '--digest', digest, actor='U')
    # Osobny proces: receipt działa również przy starej expected-revision.
    replay = ok(path, 'apply', '--command-id', pid+'-apply', '--expected-revision', str(revision),
                '--proposal-id', pid, '--digest', digest, actor='U')
    assert replay == dict(applied, status='replayed')


def test_full_demo_restart_repair_and_human_readable_view(tmp_path):
    path = tmp_path / 'demo.db'
    ok(path, 'init-demo', actor='U')
    initial = view(path)
    change(path)
    current = view(path)
    assert [x['verdict'] for x in current['links']] == ['suspect', 'suspect']
    for test, verdict in [('TA', 'valid'), ('TB', 'invalid')]:
        cmd(path, 'assess', 'review-'+test, '--test', test, '--test-version', '1',
            '--requirement-version', '2', '--verdict', verdict, '--reason', 'Powód '+test, actor='R')
    before_repair = view(path)
    assert before_repair['links'][1]['owner'] == 'A'
    text = cli(path, 'status', machine=False)
    assert text.returncode == 0 and 'Powód TB' in text.stdout
    assert 'TB@1' in text.stdout and 'R@2' in text.stdout
    assert 'fail' in text.stdout and 'odbior' in text.stdout.lower()
    change(path, 'repair', 'TB', 'Sprawdź liczbę aktywnych rekordów.')
    cmd(path, 'assess', 'review-fixed-TB', '--test', 'TB', '--test-version', '2',
        '--requirement-version', '2', '--verdict', 'valid', '--reason', 'Zgodny z nowym zakresem.', actor='R')
    final = view(path)
    assert final['review_complete'] is True
    assert final['artifacts']['TA'] == initial['artifacts']['TA']
    assert final['links'][0] == before_repair['links'][0]
    assert final['check_runs'] == initial['check_runs']
    assert final['revision'] == 9
    assert [p['status'] for p in final['proposals']] == ['applied', 'applied']


@pytest.mark.parametrize('args,code,exit_code', [
    (['status'], 'store_missing', 2),
    (['init-demo'], 'forbidden', 1),
    (['propose'], 'invalid_input', 2),
    (['not-a-command'], 'invalid_input', 2),
    (['status', '--actor', 'U'], 'invalid_input', 2),
])
def test_errors_are_machine_readable_and_actionable(tmp_path, args, code, exit_code):
    path = tmp_path / 'missing.db'
    result = cli(path, *args)
    assert result.returncode == exit_code
    data = json.loads(result.stdout)
    assert data['status'] == 'rejected' and data['code'] == code
    assert data['message'] and data['next_action']
    assert 'Traceback' not in result.stderr
    assert not path.exists()


def test_help_discloses_roles_and_trust_boundary(tmp_path):
    result = cli(tmp_path / 'demo.db', '--help', machine=False)
    assert result.returncode == 0
    for word in ('init-demo', 'status', 'propose', 'decide', 'apply', 'assess', 'symulowany'):
        assert word in result.stdout


def test_foreign_database_is_not_changed(tmp_path):
    path = tmp_path / 'foreign.db'
    path.write_text('To nie jest magazyn.')
    result = cli(path, 'status')
    assert result.returncode == 2
    assert json.loads(result.stdout)['code'] == 'store_error'
    assert path.read_text() == 'To nie jest magazyn.'


def test_operator_sees_proposed_content_before_decision(tmp_path):
    path = tmp_path / 'demo.db'
    ok(path, 'init-demo', actor='U')
    result = cmd(path, 'propose', 'cp1', '--proposal-id', 'cp1', '--artifact', 'R',
                 '--base-version', '1', '--content', 'Tylko aktywne rekordy.')
    text = cli(path, 'status', machine=False)
    assert result['result']['digest'] in text.stdout
    assert 'Tylko aktywne rekordy.' in text.stdout and 'pending' in text.stdout


@pytest.mark.parametrize('damage', ['artifact', 'proposal', 'assessment', 'check_run', 'revision'])
def test_corrupt_payload_is_actionable_and_never_written(tmp_path, damage):
    import sqlite3
    path = tmp_path / 'damaged.db'
    ok(path, 'init-demo', actor='U')
    with sqlite3.connect(path) as connection:
        state = json.loads(connection.execute('SELECT payload FROM state').fetchone()[0])
        if damage == 'artifact':
            state['artifacts']['TA'] = {}
        elif damage == 'proposal':
            state['proposals']['cp1'] = {'digest': '0' * 64}
        elif damage == 'assessment':
            state['assessments'][0]['test_version'] = []
        elif damage == 'check_run':
            state['check_runs'] = [{}]
        else:
            state['revision'] = False
        connection.execute('UPDATE state SET payload = ?', (json.dumps(state),))
    before = path.read_bytes()
    result = cli(path, 'status')
    assert result.returncode == 2
    assert json.loads(result.stdout)['code'] == 'store_error'
    result = cli(path, 'propose', '--command-id', 'cp1', '--expected-revision', '0',
                 '--proposal-id', 'cp1', '--artifact', 'R', '--base-version', '1', '--content', 'Nowa treść.')
    assert result.returncode == 2 and json.loads(result.stdout)['code'] == 'store_error'
    assert 'Traceback' not in result.stderr and path.read_bytes() == before


@pytest.mark.parametrize('broken_receipt', ['{broken', '{}', '[]'])
def test_corrupt_receipt_is_reported_without_mutation(tmp_path, broken_receipt):
    import sqlite3
    path = tmp_path / 'receipt.db'
    ok(path, 'init-demo', actor='U')
    args = ['propose', '--command-id', 'cp1', '--expected-revision', '0',
            '--proposal-id', 'cp1', '--artifact', 'R', '--base-version', '1', '--content', 'Nowa treść.']
    ok(path, *args)
    with sqlite3.connect(path) as connection:
        connection.execute('UPDATE receipts SET result = ?', (broken_receipt,))
    before = path.read_bytes()
    result = cli(path, *args)
    assert result.returncode == 2
    assert json.loads(result.stdout)['code'] == 'store_error'
    assert 'Traceback' not in result.stderr and path.read_bytes() == before


def test_existing_repair_guidance_survives_restart_and_respects_gates(tmp_path):
    path = tmp_path / 'guidance.db'
    ok(path, 'init-demo', actor='U')
    change(path)
    cmd(path, 'assess', 'bad-tb', '--test', 'TB', '--test-version', '1',
        '--requirement-version', '2', '--verdict', 'invalid', '--reason', 'Wymaga poprawki.')
    result = cmd(path, 'propose', 'repair', '--proposal-id', 'repair', '--artifact', 'TB',
                 '--base-version', '1', '--content', 'Sprawdź aktywne rekordy.')
    digest = result['result']['digest']
    pending = view(path)
    assert pending['links'][1]['owner'] == 'U'
    assert 'repair' in pending['links'][1]['next_action']
    assert 'decide' in pending['links'][1]['next_action']
    result = cli(path, 'apply', '--command-id', 'no-consent', '--expected-revision',
                 str(pending['revision']), '--proposal-id', 'repair', '--digest', digest, actor='U')
    assert json.loads(result.stdout)['code'] == 'missing_approval'
    assert view(path) == pending
    cmd(path, 'decide', 'consent', '--proposal-id', 'repair', '--digest', digest,
        '--resolution', 'approved', '--reason', 'Zgoda na tę treść.', actor='U')
    approved = view(path)
    link = approved['links'][1]
    assert link['owner'] == 'U' and 'apply' in link['next_action']
    assert 'repair' in link['next_action'] and link['verdict'] == 'invalid'
    assert link['next_action'] in cli(path, 'status', machine=False).stdout
    # Odmowa próby nadpisania oceny nie kieruje do zbędnej propozycji.
    args = ['assess', '--command-id', 'overwrite', '--expected-revision', str(approved['revision']),
            '--test', 'TB', '--test-version', '1', '--requirement-version', '2',
            '--verdict', 'valid', '--reason', 'Próba pominięcia naprawy.']
    refusal = json.loads(cli(path, *args).stdout)
    assert refusal['code'] == 'repair_required' and 'status' in refusal['next_action']
    assert 'Zaproponuj' not in refusal['next_action']
    assert refusal['next_action'] in cli(path, *args, machine=False).stderr
    result = cli(path, 'apply', '--command-id', 'wrong-role', '--expected-revision',
                 str(approved['revision']), '--proposal-id', 'repair', '--digest', digest)
    assert json.loads(result.stdout)['code'] == 'forbidden'
    assert view(path) == approved
    cmd(path, 'apply', 'apply-repair', '--proposal-id', 'repair', '--digest', digest, actor='U')
    assert view(path)['links'][1]['verdict'] == 'suspect'
    cmd(path, 'assess', 'fixed', '--test', 'TB', '--test-version', '2',
        '--requirement-version', '2', '--verdict', 'valid', '--reason', 'Naprawa sprawdzona.')
    final = view(path)
    assert final['links'][1]['owner'] is None
    assert len(final['proposals']) == 2
    assert final['check_runs'] == pending['check_runs']


def test_repair_required_redirects_to_current_status(tmp_path):
    path = tmp_path / 'repair-required.db'
    ok(path, 'init-demo', actor='U')
    change(path)
    cmd(path, 'assess', 'invalid', '--test', 'TB', '--test-version', '1',
        '--requirement-version', '2', '--verdict', 'invalid', '--reason', 'Wymaga naprawy.')
    result = cli(path, 'assess', '--command-id', 'retry-review', '--expected-revision',
                 str(view(path)['revision']), '--test', 'TB', '--test-version', '1',
                 '--requirement-version', '2', '--verdict', 'valid', '--reason', 'Próba.')
    error = json.loads(result.stdout)
    assert error['code'] == 'repair_required'
    assert 'status' in error['next_action'] and 'Zaproponuj' not in error['next_action']
