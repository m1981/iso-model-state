"""PY-01: ograniczone reguły danych; to nie wykonawca całego process.yaml."""
from copy import deepcopy
from dataclasses import dataclass
import hashlib
import json
import re


@dataclass(frozen=True)
class Actor:
    role: str
    subject: str


class Rejected(Exception):
    def __init__(self, code, detail=''):
        self.code = code
        self.detail = detail
        super().__init__(code)


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False)


def digest(value):
    return hashlib.sha256(canonical(value).encode('utf-8')).hexdigest()


def require(condition, code, detail=''):
    if not condition:
        raise Rejected(code, detail)


def identifier(value):
    return isinstance(value, str) and re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.:-]{0,63}', value) is not None


def positive_int(value):
    return type(value) is int and value > 0


def nonempty(value):
    if not isinstance(value, str) or not 0 < len(value) <= 4096 or not value.strip():
        return False
    try:
        value.encode('utf-8')
    except UnicodeEncodeError:
        return False
    return True


def validate_actor(actor):
    require(isinstance(actor, Actor) and actor.role in ('A', 'U', 'R')
            and identifier(actor.subject), 'invalid_input', 'Niepoprawny kontekst wykonawcy.')


def validate_arguments(operation, args):
    fields = {
        'propose': {'proposal_id', 'artifact', 'base_version', 'content'},
        'decide': {'proposal_id', 'digest', 'resolution', 'reason'},
        'apply': {'proposal_id', 'digest'},
        'assess': {'test', 'test_version', 'requirement_version', 'verdict', 'reason'},
    }
    require(isinstance(operation, str) and operation in fields, 'invalid_input', 'Nieznana operacja.')
    require(type(args) is dict and set(args) == fields[operation], 'invalid_input', 'Niepełne lub nieznane pola.')
    if operation in ('propose', 'decide', 'apply'):
        require(identifier(args['proposal_id']), 'invalid_input', 'Niepoprawne ID propozycji.')
    if operation == 'propose':
        require(args['artifact'] in ('R', 'TA', 'TB') and positive_int(args['base_version'])
                and nonempty(args['content']), 'invalid_input', 'Sprawdź przedmiot, wersję i treść.')
    if operation in ('decide', 'apply'):
        require(isinstance(args['digest'], str) and re.fullmatch('[0-9a-f]{64}', args['digest']) is not None,
                'invalid_input', 'Wymagany digest propozycji ze statusu.')
    if operation == 'decide':
        require(args['resolution'] in ('approved', 'rejected') and nonempty(args['reason']),
                'invalid_input', 'Podaj jawną decyzję i uzasadnienie.')
    if operation == 'assess':
        require(args['test'] in ('TA', 'TB') and positive_int(args['test_version'])
                and positive_int(args['requirement_version']) and args['verdict'] in ('valid', 'invalid')
                and nonempty(args['reason']), 'invalid_input', 'Podaj test, obie wersje, ocenę i uzasadnienie.')


def transition(state, actor, operation, arguments):
    """Czysta reguła: zwraca nową wartość, nigdy nie modyfikuje wejścia."""
    validate_actor(actor)
    validate_arguments(operation, arguments)
    allowed = {'propose': ('A',), 'decide': ('U',), 'apply': ('U',), 'assess': ('A', 'R')}
    require(actor.role in allowed[operation], 'forbidden')
    state = deepcopy(state)
    args = arguments
    proposals = state['proposals']
    if operation == 'propose':
        require(args['proposal_id'] not in proposals, 'proposal_exists')
        artifact = state['artifacts'][args['artifact']]
        require(artifact['current'] == args['base_version'], 'stale_version')
        require(artifact['versions'][-1]['content'] != args['content'], 'no_change')
        body = dict(artifact=args['artifact'], base_version=args['base_version'],
                    operation='revise', content=args['content'])
        proposals[args['proposal_id']] = dict(body, digest=digest(body), proposer=actor.subject,
                                              decision=None, applied=False)
        return state, dict(proposal_id=args['proposal_id'], digest=digest(body))
    if operation in ('decide', 'apply'):
        require(args['proposal_id'] in proposals, 'unknown_proposal')
        proposal = proposals[args['proposal_id']]
        require(args['digest'] == proposal['digest'], 'proposal_mismatch')
        artifact = state['artifacts'][proposal['artifact']]
        if operation == 'decide':
            require(proposal['decision'] is None, 'decision_exists')
            require(artifact['current'] == proposal['base_version'], 'stale_version')
            proposal['decision'] = dict(resolution=args['resolution'], digest=proposal['digest'],
                                        actor=actor.subject, role=actor.role, reason=args['reason'])
            return state, dict(proposal_id=args['proposal_id'], resolution=args['resolution'])
        require(not proposal['applied'], 'already_applied')
        require(proposal['decision'] is not None, 'missing_approval')
        require(proposal['decision']['resolution'] == 'approved', 'rejected_proposal')
        require(artifact['current'] == proposal['base_version'], 'stale_version')
        artifact['current'] += 1
        artifact['versions'].append(dict(version=artifact['current'], content=proposal['content']))
        proposal['applied'] = True
        return state, dict(artifact=proposal['artifact'], version=artifact['current'])
    test = args['test']
    require(state['artifacts'][test]['current'] == args['test_version']
            and state['artifacts']['R']['current'] == args['requirement_version'], 'stale_assessment')
    previous = [a for a in state['assessments'] if a['test'] == test
                and a['test_version'] == args['test_version']
                and a['requirement_version'] == args['requirement_version']]
    if previous:
        require(previous[-1]['verdict'] != 'invalid', 'repair_required')
        raise Rejected('assessment_exists')
    state['assessments'].append(dict(args, actor=actor.subject, role=actor.role))
    return state, dict(test=test, verdict=args['verdict'])


def demo_state():
    return {
        'schema_version': 1, 'revision': 0,
        'artifacts': {key: {'current': 1, 'versions': [{'version': 1, 'content': content}]}
                      for key, content in {
                          'R': 'Eksport zawiera wszystkie rekordy.',
                          'TA': 'Sprawdź nagłówki CSV.',
                          'TB': 'Sprawdź liczbę wszystkich rekordów.',
                      }.items()},
        'proposals': {},
        'assessments': [dict(test=test, test_version=1, requirement_version=1,
                             verdict='valid', reason='Założenie syntetycznego przykładu.',
                             actor='bootstrap', role='R') for test in ('TA', 'TB')],
        'check_runs': [dict(id='run1', test='TB', test_version=1,
                            requirement_version=1, result='fail', evidence='synthetic:run1')],
    }


def repair_guidance(test, proposals):
    """Wskazówka nie ocenia, czy treść propozycji rzeczywiście naprawia test."""
    candidates = sorted((p for p in proposals if p['artifact'] == test
                         and p['status'] in ('pending', 'approved')), key=lambda p: p['id'])
    if not candidates:
        return 'A', 'Zaproponuj poprawkę; po zgodzie i zmianie wykonaj nowy przegląd.'
    if len(candidates) > 1:
        choices = ', '.join(f"{p['id']} ({p['status']})" for p in candidates)
        return 'U', (f'Wybierz właściwą propozycję dotyczącą testu: {choices}. '
                     'Dla pending podejmij decyzję (decide); zatwierdzoną można zastosować (apply). '
                     'Po zmianie wymagany jest nowy przegląd.')
    proposal = candidates[0]
    if proposal['status'] == 'pending':
        action = f"Sprawdź treść istniejącej propozycji {proposal['id']} i podejmij decyzję (decide)."
    else:
        action = f"Zastosuj zatwierdzoną propozycję {proposal['id']} (apply)."
    return 'U', action + ' Po zmianie wymagany jest nowy przegląd; sama propozycja nie dowodzi naprawy.'


def build_view(state):
    proposals = []
    for ident, proposal in state['proposals'].items():
        decision = proposal['decision']
        stale = state['artifacts'][proposal['artifact']]['current'] != proposal['base_version']
        if proposal['applied']:
            stage, owner, action = 'applied', None, 'Zmiana zastosowana.'
        elif decision and decision['resolution'] == 'rejected':
            stage, owner, action = 'rejected', 'A', 'Jeśli potrzebna zmiana, przygotuj nową propozycję.'
        elif stale:
            stage, owner, action = 'stale', 'A', 'Odczytaj nową wersję i przygotuj aktualną propozycję.'
        elif decision:
            stage, owner, action = 'approved', 'U', 'Zastosuj zatwierdzoną propozycję.'
        else:
            stage, owner, action = 'pending', 'U', 'Sprawdź treść i podejmij decyzję approved/rejected.'
        proposals.append(dict(id=ident, **deepcopy(proposal), status=stage, owner=owner, next_action=action))
    links = []
    for test in ('TA', 'TB'):
        tv, rv = state['artifacts'][test]['current'], state['artifacts']['R']['current']
        found = [a for a in state['assessments'] if a['test'] == test
                 and a['test_version'] == tv and a['requirement_version'] == rv]
        verdict = found[-1]['verdict'] if found else 'suspect'
        owner = 'A/R' if verdict == 'suspect' else ('A' if verdict == 'invalid' else None)
        action = {'suspect': 'Oceń aktualność powiązania i podaj uzasadnienie.',
                  'invalid': 'Zaproponuj poprawkę; po zgodzie i zmianie wykonaj nowy przegląd.',
                  'valid': 'Brak działania dla tego powiązania.'}[verdict]
        if verdict == 'invalid':
            owner, action = repair_guidance(test, proposals)
        links.append(dict(test=test, test_version=tv, requirement_version=rv, verdict=verdict,
                          reason=found[-1]['reason'] if found else 'Brak oceny bieżącej pary wersji.',
                          owner=owner, next_action=action))
    return dict(revision=state['revision'], artifacts=deepcopy(state['artifacts']),
                links=links, proposals=proposals, check_runs=deepcopy(state['check_runs']),
                review_complete=all(link['verdict'] == 'valid' for link in links),
                notice='Rozliczenie przeglądów nie jest wynikiem testów ani odbiorem wydania.')
