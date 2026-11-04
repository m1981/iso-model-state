"""PY-01 DoD 2–4: trwałość, ponowienia, atomowość i kontrolowane przeploty."""
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from threading import Barrier, Event

import pytest

from isowork.core import Actor, Rejected, build_view
from isowork.store import create_store, execute, read_state

A, U, R = Actor('A', 'agent'), Actor('U', 'operator'), Actor('R', 'reviewer')


@pytest.fixture
def db(tmp_path):
    path = tmp_path / 'work.db'
    create_store(path, U)
    return path


def command(ident, revision, operation='propose', **arguments):
    if not arguments:
        arguments = dict(proposal_id=ident, artifact='R', base_version=1, content='Tylko aktywne rekordy.')
    return dict(command_id=ident, expected_revision=revision, operation=operation, arguments=arguments)


def call(db, actor, ident, operation, **arguments):
    return execute(db, actor, command(ident, read_state(db)['revision'], operation, **arguments))


def change(db, artifact='R', content='Tylko aktywne rekordy.', pid='cp1'):
    call(db, A, pid, 'propose', proposal_id=pid, artifact=artifact,
         base_version=read_state(db)['artifacts'][artifact]['current'], content=content)
    digest = read_state(db)['proposals'][pid]['digest']
    call(db, U, pid+'-decide', 'decide', proposal_id=pid, digest=digest,
         resolution='approved', reason='Decyzja operatora.')
    return call(db, U, pid+'-apply', 'apply', proposal_id=pid, digest=digest)


def test_command_persists_and_replay_precedes_stale_revision(db):
    cmd = command('cp1', 0)
    first = execute(db, A, cmd)
    assert first['revision'] == 1
    assert read_state(db)['proposals']['cp1']['content'] == 'Tylko aktywne rekordy.'
    execute(db, A, command('cp2', 1))
    before = read_state(db)
    again = execute(db, A, cmd)
    assert again == dict(first, status='replayed')
    assert read_state(db) == before


@pytest.mark.parametrize('alter', ['content', 'subject', 'role', 'revision'])
def test_command_id_cannot_represent_different_request_or_identity(db, alter):
    cmd = command('cp1', 0)
    execute(db, A, cmd)
    before = read_state(db)
    actor = A
    if alter == 'content':
        cmd['arguments']['content'] = 'Podmieniona treść.'
    elif alter == 'revision':
        cmd['expected_revision'] = 1
    elif alter == 'subject':
        actor = Actor('A', 'other-agent')
    else:
        actor = R
    with pytest.raises(Rejected) as error:
        execute(db, actor, cmd)
    assert error.value.code == 'command_conflict'
    assert read_state(db) == before


def test_rejection_does_not_reserve_command_id_or_write_state(db):
    cmd = command('cp1', 0)
    before = read_state(db)
    with pytest.raises(Rejected) as error:
        execute(db, U, cmd)
    assert error.value.code == 'forbidden' and read_state(db) == before
    assert execute(db, A, cmd)['status'] == 'applied'


@pytest.mark.parametrize('point', ['after_state', 'after_receipt'])
def test_exception_rolls_back_data_and_receipt(db, point):
    before = read_state(db)
    cmd = command('cp1', 0)
    def fault(stage):
        if stage == point:
            raise RuntimeError('injected')
    with pytest.raises(RuntimeError, match='injected'):
        execute(db, A, cmd, fault=fault)
    assert read_state(db) == before  # Nowe połączenie, nie cache wykonawcy.
    assert execute(db, A, cmd)['status'] == 'applied'
    assert read_state(db)['revision'] == 1


def test_controlled_race_rejects_stale_change_without_partial_effect(db):
    both = Barrier(2)
    winner_done = Event()
    def loser():
        def before_lock():
            both.wait(timeout=5)
            assert winner_done.wait(timeout=5)
        try:
            execute(db, A, command('loser', 0), before_lock=before_lock)
        except Rejected as error:
            return error.code
        return 'unexpected_success'
    def winner():
        try:
            return execute(db, A, command('winner', 0), before_lock=lambda: both.wait(timeout=5))
        finally:
            winner_done.set()
    with ThreadPoolExecutor(max_workers=2) as pool:
        stale, fresh = pool.submit(loser), pool.submit(winner)
        assert fresh.result(timeout=10)['status'] == 'applied'
        assert stale.result(timeout=10) == 'stale_revision'
    state = read_state(db)
    assert state['revision'] == 1
    assert set(state['proposals']) == {'winner'}


def test_concurrent_duplicate_has_one_effect(db):
    barrier = Barrier(2)
    def run():
        return execute(db, A, command('same', 0), before_lock=lambda: barrier.wait(timeout=5))
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = [pool.submit(run) for _ in range(2)]
        results = [f.result(timeout=10) for f in futures]
    assert sorted(r['status'] for r in results) == ['applied', 'replayed']
    assert read_state(db)['revision'] == 1
    assert set(read_state(db)['proposals']) == {'same'}


def test_view_reports_versions_reason_owner_next_action_and_separate_fail(db):
    change(db)
    for test, verdict in [('TA', 'valid'), ('TB', 'invalid')]:
        call(db, R, 'assess-'+test, 'assess', test=test, test_version=1,
             requirement_version=2, verdict=verdict, reason='Powód '+test)
    view = build_view(read_state(db))
    ta, tb = view['links']
    assert ta['owner'] is None and ta['verdict'] == 'valid'
    assert (tb['test_version'], tb['requirement_version'], tb['verdict'], tb['owner']) == (1, 2, 'invalid', 'A')
    assert tb['reason'] == 'Powód TB' and tb['next_action']
    assert view['check_runs'][0]['result'] == 'fail' and not view['review_complete']
    saved = deepcopy(read_state(db)['assessments'])
    change(db, 'TB', 'Sprawdź liczbę aktywnych rekordów.', 'repair')
    call(db, R, 'reassess-TB', 'assess', test='TB', test_version=2,
         requirement_version=2, verdict='valid', reason='Poprawiony zakres.')
    assert read_state(db)['assessments'][:-1] == saved
    view = build_view(read_state(db))
    assert view['review_complete'] is True and view['check_runs'][0]['result'] == 'fail'


def test_initialization_never_overwrites_existing_file(db):
    before = db.read_bytes()
    with pytest.raises(Rejected) as error:
        create_store(db, U)
    assert error.value.code == 'already_initialized' and db.read_bytes() == before


def test_read_nonexistent_store_does_not_create_it(tmp_path):
    path = tmp_path / 'missing.db'
    with pytest.raises(Rejected) as error:
        read_state(path)
    assert error.value.code == 'store_missing' and not path.exists()


@pytest.mark.parametrize('actor', [A, R])
def test_demo_initialization_is_operator_action(tmp_path, actor):
    path = tmp_path / 'missing.db'
    with pytest.raises(Rejected) as error:
        create_store(path, actor)
    assert error.value.code == 'forbidden' and not path.exists()


@pytest.mark.parametrize('patch', [dict(expected_revision=True), dict(expected_revision=-1),
    dict(command_id=''), dict(actor='U'), dict(arguments=[]), dict(operation='accept_release')])
def test_bad_command_is_rejected_without_mutation(db, patch):
    cmd = command('c1', 0)
    cmd.update(patch)
    before = read_state(db)
    with pytest.raises(Rejected) as error:
        execute(db, A, cmd)
    assert error.value.code == 'invalid_input' and read_state(db) == before


def test_requirement_change_wins_race_with_old_review(db):
    change(db)
    call(db, A, 'cp2', 'propose', proposal_id='cp2', artifact='R', base_version=2,
         content='Eksport aktywnych rekordów z jawną kolejnością.')
    digest = read_state(db)['proposals']['cp2']['digest']
    call(db, U, 'approve-cp2', 'decide', proposal_id='cp2', digest=digest,
         resolution='approved', reason='Druga zmiana.')
    revision = read_state(db)['revision']
    old = read_state(db)
    barrier, applied = Barrier(2), Event()
    def stale_review():
        def before_lock():
            barrier.wait(timeout=5)
            assert applied.wait(timeout=5)
        with pytest.raises(Rejected) as error:
            execute(db, R, command('late-review', revision, 'assess', test='TA',
                test_version=1, requirement_version=2, verdict='valid', reason='Stara para.'),
                before_lock=before_lock)
        return error.value.code
    def apply_change():
        try:
            return execute(db, U, command('apply-cp2', revision, 'apply',
                proposal_id='cp2', digest=digest), before_lock=lambda: barrier.wait(timeout=5))
        finally:
            applied.set()
    with ThreadPoolExecutor(max_workers=2) as pool:
        stale, fresh = pool.submit(stale_review), pool.submit(apply_change)
        assert fresh.result(timeout=10)['status'] == 'applied'
        assert stale.result(timeout=10) == 'stale_revision'
    assert read_state(db)['artifacts']['R']['current'] == 3
    assert read_state(db)['assessments'] == old['assessments']
