"""PY-01 DoD 1/2/4: niezależne oczekiwania dla reguł, bez bazy i CLI."""
from copy import deepcopy

import pytest

from isowork.core import Actor, Rejected, transition

A, U, R = Actor('A', 'agent'), Actor('U', 'operator'), Actor('R', 'reviewer')


@pytest.fixture
def state():
    return {
        'schema_version': 1, 'revision': 0,
        'artifacts': {key: {'current': 1, 'versions': [
            {'version': 1, 'content': content}
        ]} for key, content in {
            'R': 'Eksport zawiera wszystkie rekordy.',
            'TA': 'Sprawdź nagłówki CSV.',
            'TB': 'Sprawdź liczbę wszystkich rekordów.',
        }.items()},
        'proposals': {},
        'assessments': [dict(test=test, test_version=1, requirement_version=1,
                             verdict='valid', reason='Stan początkowy.', actor='fixture')
                        for test in ('TA', 'TB')],
        'check_runs': [dict(id='run1', test='TB', test_version=1,
                            requirement_version=1, result='fail', evidence='fixture:run1')],
    }


def propose(state, artifact='R', content='Eksport zawiera tylko aktywne rekordy.', pid='cp1'):
    return transition(state, A, 'propose', dict(
        proposal_id=pid, artifact=artifact,
        base_version=state['artifacts'][artifact]['current'], content=content))[0]


def decide(state, pid='cp1', resolution='approved'):
    return transition(state, U, 'decide', dict(
        proposal_id=pid, digest=state['proposals'][pid]['digest'],
        resolution=resolution, reason='Jawna decyzja operatora.'))[0]


def apply(state, pid='cp1'):
    return transition(state, U, 'apply', dict(
        proposal_id=pid, digest=state['proposals'][pid]['digest']))[0]


def change(state, artifact='R', content='Eksport zawiera tylko aktywne rekordy.', pid='cp1'):
    return apply(decide(propose(state, artifact, content, pid), pid), pid)


def assess(state, test='TA', verdict='valid', **overrides):
    args = dict(test=test, test_version=state['artifacts'][test]['current'],
                requirement_version=state['artifacts']['R']['current'],
                verdict=verdict, reason='Uzasadnienie oceny.')
    args.update(overrides)
    return transition(state, R, 'assess', args)[0]


def rejected(state, actor, operation, args, code):
    before = deepcopy(state)
    with pytest.raises(Rejected) as error:
        transition(state, actor, operation, args)
    assert error.value.code == code
    assert state == before


def test_exact_proposal_and_decision_are_immutable_and_input_not_mutated(state):
    original = deepcopy(state)
    proposed = propose(state)
    p = proposed['proposals']['cp1']
    assert p['artifact'] == 'R' and p['base_version'] == 1
    assert p['operation'] == 'revise' and len(p['digest']) == 64
    approved = decide(proposed)
    assert approved['proposals']['cp1']['decision']['resolution'] == 'approved'
    changed = apply(approved)
    assert state == original
    assert changed['artifacts']['R']['current'] == 2
    assert changed['artifacts']['R']['versions'][0] == original['artifacts']['R']['versions'][0]
    assert changed['artifacts']['R']['versions'][1]['content'] == p['content']
    assert changed['proposals']['cp1']['applied'] is True
    rejected(changed, U, 'apply', dict(proposal_id='cp1', digest=p['digest']), 'already_applied')
    rejected(approved, U, 'decide', dict(proposal_id='cp1', digest=p['digest'],
        resolution='rejected', reason='Zmiana zdania.'), 'decision_exists')


@pytest.mark.parametrize('resolution,code', [(None, 'missing_approval'), ('rejected', 'rejected_proposal')])
def test_no_implicit_approval(state, resolution, code):
    state = propose(state)
    if resolution:
        state = decide(state, resolution=resolution)
    rejected(state, U, 'apply', dict(proposal_id='cp1', digest=state['proposals']['cp1']['digest']), code)


@pytest.mark.parametrize('operation', ['decide', 'apply'])
@pytest.mark.parametrize('actor', [A, R])
def test_agent_and_reviewer_cannot_decide_or_apply(state, operation, actor):
    state = propose(state)
    args = dict(proposal_id='cp1', digest=state['proposals']['cp1']['digest'])
    if operation == 'decide':
        args.update(resolution='approved', reason='Próba.')
    rejected(state, actor, operation, args, 'forbidden')


@pytest.mark.parametrize('operation', ['decide', 'apply'])
def test_wrong_digest_does_not_authorize_other_content(state, operation):
    state = decide(propose(state)) if operation == 'apply' else propose(state)
    args = dict(proposal_id='cp1', digest='0' * 64)
    if operation == 'decide':
        args.update(resolution='approved', reason='Decyzja.')
    rejected(state, U, operation, args, 'proposal_mismatch')


def test_refusal_cannot_be_replaced_with_approval(state):
    state = decide(propose(state), resolution='rejected')
    rejected(state, U, 'decide', dict(proposal_id='cp1', digest=state['proposals']['cp1']['digest'],
        resolution='approved', reason='Jednak tak.'), 'decision_exists')


def test_old_approval_does_not_cover_new_version(state):
    state = decide(propose(state))
    state = change(state, content='Eksport nie zawiera danych usuniętych.', pid='cp2')
    rejected(state, U, 'apply', dict(proposal_id='cp1', digest=state['proposals']['cp1']['digest']), 'stale_version')


def test_review_repair_keeps_unchanged_test_and_check_run(state):
    original = deepcopy(state)
    state = change(state)
    state = assess(state, 'TA')
    state = assess(state, 'TB', 'invalid')
    saved_ta = deepcopy(state['assessments'][-2])
    rejected(state, R, 'assess', dict(test='TB', test_version=1, requirement_version=2,
        verdict='valid', reason='Samo zamknięcie problemu.'), 'repair_required')
    state = change(state, 'TB', 'Sprawdź liczbę aktywnych rekordów.', 'repair')
    state = assess(state, 'TB')
    assert state['artifacts']['TA'] == original['artifacts']['TA']
    assert saved_ta in state['assessments']
    assert state['check_runs'] == original['check_runs']
    assert state['artifacts']['TB']['current'] == 2
    assert state['assessments'][-1]['test_version'] == 2
    assert state['assessments'][-1]['requirement_version'] == 2


@pytest.mark.parametrize('artifact', ['R', 'TA'])
def test_stale_assessment_checks_each_endpoint(state, artifact):
    state = change(state)
    state = change(state, artifact, 'Inna treść po rozpoczęciu przeglądu.', 'cp2')
    rejected(state, R, 'assess', dict(test='TA', test_version=1, requirement_version=2,
        verdict='valid', reason='Ocena starej pary.'), 'stale_assessment')


def test_noop_change_cannot_manufacture_repair_revision(state):
    state = change(state)
    state = assess(state, 'TB', 'invalid')
    rejected(state, A, 'propose', dict(proposal_id='noop', artifact='TB', base_version=1,
        content=state['artifacts']['TB']['versions'][0]['content']), 'no_change')


@pytest.mark.parametrize('patch', [dict(base_version=True), dict(artifact='unknown'),
    dict(content=''), dict(content='   '), dict(actor='U'), dict(operation='delete')])
def test_invalid_proposal_fields_do_not_change_state(state, patch):
    args = dict(proposal_id='cp1', artifact='R', base_version=1, content='Nowa treść.')
    args.update(patch)
    rejected(state, A, 'propose', args, 'invalid_input')


def test_proposal_ids_cannot_be_overwritten(state):
    state = propose(state)
    rejected(state, A, 'propose', dict(proposal_id='cp1', artifact='R', base_version=1,
        content='Podmieniona treść.'), 'proposal_exists')


def test_digest_binds_target_version_and_content(state):
    digests = []
    for target, content in [('R', 'Nowa treść.'), ('TA', 'Nowa treść.'), ('R', 'Inna treść.')]:
        digests.append(propose(state, target, content)['proposals']['cp1']['digest'])
    state = change(state)
    digests.append(propose(state, 'R', 'Nowa treść.', 'cp2')['proposals']['cp2']['digest'])
    assert len(set(digests)) == 4
