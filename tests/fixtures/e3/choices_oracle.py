"""Independent input-choice oracle for E3.5 mapping §11.2 (v0.7).

This is an enumeration of commands, not an evaluator of process transitions.
It does not import a normalizer, execution engine, or production choice catalog.
All three actors, guard refusals and first-boundary representatives are retained.
Fresh-name representation is explicitly limited to canonical q1..qN, N <= 3.
"""
from copy import deepcopy
from hashlib import sha256
from itertools import product
import json

MODEL_FINGERPRINT = 'c13dad5d18c84edd5ef083433283a7de3632cd0ae38f478ae1a337191566d6d5'
ROLES = ('A', 'R', 'U')
BOOLEANS = (False, True)
QUOTES = ('QUOTE-A', 'QUOTE-B', 'none')
EVIDENCE_READERS = frozenset({'T02', 'T04', 'T11', 'T14', 'P02', 'W04', 'W07'})
TRANSITIONS = tuple(f'T{i:02}' for i in range(15)) + tuple(f'P{i:02}' for i in range(6)) + tuple(f'W{i:02}' for i in range(1, 8))
# Literal normalized T00 skeleton. Evidence content is the agreed valid fixed
# representative even for actions that do not read it. "none" quote is text.
DEFAULT_COMMAND = {
    'operation': 0, 'actor': 'A', 'item': 'none', 'question': 'none',
    'checks': True, 'tests': True, 'unambiguous': True,
    'resolution': 'answered', 'evidence': True,
    'decision': 'SIM_DEC', 'quote': 'SIM_QUOTE',
    'kind': 'general', 'blocking': False, 'about': 'none',
    'requested_transition': 'none', 'findings': [],
    'predecessor': 'none', 'old_dependency': 'none', 'new_dependency': 'none',
}


def _domains(model, world):
    semantic = {key: value for key, value in model.items() if key != 'test_instance'}
    digest = sha256(json.dumps(semantic, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    if digest != MODEL_FINGERPRINT:
        raise ValueError('Unsupported model semantics: independent v0.7 oracle must be reviewed')
    definitions = [t for kind in ('item', 'question', 'release') for t in model[f'{kind}_transitions']]
    operation = {t['id']: index for index, t in enumerate(definitions)}
    if set(operation) != set(TRANSITIONS) or len(definitions) != 28:
        raise ValueError('Expected the 28 reviewed transition definitions')
    items = tuple(sorted(world['items']))
    questions = tuple(sorted(world['questions']))
    limit = model['test_instance']['bounds']['max_questions']
    if limit != 3 or len(questions) > limit:
        raise ValueError('Only the reviewed three-question interior is represented')
    if set(questions) != {f'q{i}' for i in range(1, len(questions) + 1)}:
        raise ValueError('Canonicalize question names to q1..qN before enumeration')
    if any(q['kind'] not in {'general', 'change'} for q in world['questions'].values()):
        raise ValueError('Unknown question kind')
    return operation, items, questions, limit


def expected_commands(model, world):
    """Return all normalized input representatives from §11.2, without guards.

    The world must be a typed canonical interior world. No flags, maturity,
    source-state/role predicates, pending or version/release bounds filter an
    operation. P00 change needs an existing product solely for input well-formedness.
    Findings includes lengths 0..remaining+1; fresh IDs also remain available when
    all three question slots are occupied. Output dictionaries are independent.
    """
    operation, items, questions, limit = _domains(model, world)
    existing = tuple(i for i in items if world['items'][i]['state'] != 'none')
    fresh = f'q{len(questions) + 1}'
    fresh_list = tuple(f'q{i}' for i in range(len(questions) + 1, limit + 2))
    requested_operations = tuple(model['question_semantics']['change_operations'])
    result = []
    for op in TRANSITIONS:
        variants = []
        if op == 'T00':
            variants = [dict(item=i, predecessor=p) for i, p in product(items, ('none',) + items)]
        elif op == 'T01':
            variants = [dict(item=i, checks=b) for i, b in product(items, BOOLEANS)]
        elif op in {'T02', 'T03', 'T04', 'T06', 'T08', 'T09', 'T10', 'T11', 'T13'}:
            variants = [dict(item=i) for i in items]
        elif op in {'T05', 'T07'}:
            variants = [dict(item=i, question=q) for i, q in product(items, questions)]
        elif op == 'T12':
            variants = [dict(item=i, question=fresh) for i in items]
        elif op == 'T14':
            variants = [dict(item=i, old_dependency=old, new_dependency=new)
                        for i, old, new in product(items, repeat=3)]
        elif op == 'P00':
            variants = [dict(question=fresh, kind='general', blocking=b) for b in BOOLEANS]
            variants += [dict(question=fresh, kind='change', blocking=True,
                              about=i, requested_transition=requested)
                         for i, requested in product(existing, requested_operations)]
        elif op in {'P01', 'P03', 'P04', 'P05'}:
            variants = [dict(question=q) for q in questions]
        elif op == 'P02':
            for q in questions:
                resolutions = ('answered',) if world['questions'][q]['kind'] == 'general' else ('approved', 'rejected')
                variants += [dict(question=q, unambiguous=b, resolution=r)
                             for b, r in product(BOOLEANS, resolutions)]
        elif op == 'W01':
            variants = [dict(tests=b) for b in BOOLEANS]
        elif op in {'W02', 'W06'}:
            variants = [{}]
        elif op == 'W03':
            variants = [dict(findings=list(fresh_list[:length]))
                        for length in range(limit - len(questions) + 2)]
        elif op == 'W04':
            variants = [dict(quote=q) for q in QUOTES]
        elif op == 'W05':
            variants = [dict(question=fresh)]
        elif op == 'W07':
            variants = [dict(item=i) for i in items]
        else:
            raise AssertionError(f'Unrepresented operation: {op}')
        evidence_classes = BOOLEANS if op in EVIDENCE_READERS else (True,)
        for variant, role, evidence in product(variants, ROLES, evidence_classes):
            command = deepcopy(DEFAULT_COMMAND)
            command.update(operation=operation[op], actor=role, evidence=evidence)
            command.update(deepcopy(variant))
            result.append(command)
    return result


def expected_counts(world):
    """Independent arithmetic expectations, not a count of expected_commands.

    E is the number of existing products; Qg/Qc count question kinds. Assumes
    the canonical three-question interior used by expected_commands.
    """
    n = len(world['items'])
    q = len(world['questions'])
    e = sum(i['state'] != 'none' for i in world['items'].values())
    g = sum(i['kind'] == 'general' for i in world['questions'].values())
    c = q - g
    return {
        'T00': 3*n*(n+1), 'T01': 6*n, 'T02': 6*n, 'T03': 3*n,
        'T04': 6*n, 'T05': 3*n*q, 'T06': 3*n, 'T07': 3*n*q,
        'T08': 3*n, 'T09': 3*n, 'T10': 3*n, 'T11': 6*n,
        'T12': 3*n, 'T13': 3*n, 'T14': 6*n**3,
        'P00': 6+6*e, 'P01': 3*q, 'P02': 12*g+24*c,
        'P03': 3*q, 'P04': 3*q, 'P05': 3*q,
        'W01': 6, 'W02': 3, 'W03': 3*(5-q), 'W04': 18,
        'W05': 3, 'W06': 3, 'W07': 6*n,
    }


def literal_checkpoints():
    """Selected reviewable expectations, not generated by the enumerator."""
    return {
        'init_total': 3750,
        'init_counts': {
            'T00': 216, 'T01': 48, 'T02': 48, 'T03': 24, 'T04': 48,
            'T05': 0, 'T06': 24, 'T07': 0, 'T08': 24, 'T09': 24,
            'T10': 24, 'T11': 48, 'T12': 24, 'T13': 24, 'T14': 3072,
            'P00': 6, 'P01': 0, 'P02': 0, 'P03': 0, 'P04': 0, 'P05': 0,
            'W01': 6, 'W02': 3, 'W03': 15, 'W04': 18, 'W05': 3,
            'W06': 3, 'W07': 48,
        },
        'init_findings': [[], ['q1'], ['q1', 'q2'], ['q1', 'q2', 'q3'], ['q1', 'q2', 'q3', 'q4']],
        # Seven existing products, three questions (one general, two change).
        'filled_total': 4023,
        'filled_counts': {'T05': 72, 'T07': 72, 'P00': 48, 'P02': 60, 'W03': 6, 'W06': 3},
        'filled_findings': [[], ['q4']],
        'acceptance_quotes': ['QUOTE-A', 'QUOTE-B', 'none'],
        'all_roles': ['A', 'R', 'U'],
        'init_t00_r3_r1_wrong_role': {
            'operation': 0, 'actor': 'R', 'item': 'r3', 'question': 'none',
            'checks': True, 'tests': True, 'unambiguous': True,
            'resolution': 'answered', 'evidence': True, 'decision': 'SIM_DEC',
            'quote': 'SIM_QUOTE', 'kind': 'general', 'blocking': False,
            'about': 'none', 'requested_transition': 'none', 'findings': [],
            'predecessor': 'r1', 'old_dependency': 'none', 'new_dependency': 'none',
        },
        'init_w04_none_quote_bad_evidence': {
            'operation': 24, 'actor': 'U', 'item': 'none', 'question': 'none',
            'checks': True, 'tests': True, 'unambiguous': True,
            'resolution': 'answered', 'evidence': False, 'decision': 'SIM_DEC',
            'quote': 'none', 'kind': 'general', 'blocking': False,
            'about': 'none', 'requested_transition': 'none', 'findings': [],
            'predecessor': 'none', 'old_dependency': 'none', 'new_dependency': 'none',
        },
    }
