"""Odtwarzalne prefiksy; nie jest dowodem model checking ani eksploracją całości."""
from copy import deepcopy
from pathlib import Path
import hashlib
import json
import sys
import argparse

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--repo', type=Path, default=Path(__file__).resolve().parents[3])
parser.add_argument('--output', type=Path, required=True, help='Nowy katalog na ślady; istniejącego nie nadpisujemy.')
args = parser.parse_args()
ROOT = args.repo.resolve()
sys.path.insert(0, str(ROOT / 'src'))
from isomodel.loader import load_model
from isomodel.execution import execute_step, initial_state, ExplorationBoundary, StepRejected

OUT = args.output.resolve()
OUT.mkdir(parents=True, exist_ok=False)
base = load_model(ROOT / 'model/process.yaml')
wit = json.loads((ROOT / 'tests/fixtures/wit1/scenario.json').read_text())
inputs = wit['inputs'] | {'checks_ok': wit['inputs']['checks_ok'] | {'r3': True}}
evidence = {'simulation': True, 'decision': 'SIM-REVIEW', 'reference': 'SIM-REF', 'quote': 'Cytat demonstracyjny'}

def event(t, actor, **fields):
    return dict(transition=t, actor=actor, **fields)

def all_baselined():
    events = deepcopy(wit['events'][:26])
    for t, actor in [('T00','A'),('T01','A'),('T02','U'),('T04','U')]:
        e = event(t, actor, item='r3')
        if t in {'T02','T04'}:
            e['evidence'] = evidence
        events.append(e)
    return events

def raise_q(q, blocking=True, actor='A'):
    return event('P00',actor,question=q,attributes={'blocking':blocking})

def answer(q, resolution=None):
    return event('P02','U',question=q,evidence=evidence,inputs={'unambiguous_answer':True, **({'resolution':resolution} if resolution else {})})

def resolve(q, resolution=None):
    return [event('P01','A',question=q), answer(q,resolution)]

def run(name, events, cap):
    model = deepcopy(base)
    model['test_instance']['bounds']['max_questions'] = cap
    state = initial_state(model)
    states = [deepcopy(state)]
    records = []
    boundary = None
    for index,e in enumerate(events,1):
        try:
            result = execute_step(model,state,e,inputs)
        except ExplorationBoundary as err:
            boundary = {'step':index,'event':e,'error':str(err)}
            break
        state = result['after']
        states.append(deepcopy(state))
        records.append(result['records'])
    result = {'name':name,'max_questions':cap,'events':events,'states':states,'records':records,'boundary':boundary}
    (OUT/f'{name}.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    return model,state,states,boundary

# Ścisła równość pełnego stanu w cyklu W01/W03, bez narastania historii.
prefix = all_baselined()
cycle = [event('W01','A'),event('W03','R',findings=[])]
_,_,states,boundary = run('l5_exact_cycle',prefix+cycle*3,3)
assert boundary is None and states[len(prefix)] == states[len(prefix)+2] == states[-1]

# Pełne F1 może wymagać P00: rozszerzamy cykl o obsługiwany strumień nowych pytań.
l5 = prefix.copy()
for i in range(6):
    q=f'l5_{i}'
    l5 += [raise_q(q,actor='A' if i%2==0 else 'R')] + resolve(q) + cycle
_,_,states,boundary = run('l5_fair_stream',l5,20)
assert boundary is None
assert all(s['releases'][1]['state']!='accepted' for s in states)
assert all(s['items']==states[len(prefix)]['items'] for s in states[len(prefix):])
assert run('l5_original_bound',l5,3)[3] is not None

# Baseline r1 podejrzane po wycofaniu p1; pozostali są wycofani.
l3 = prefix + [event('T08','U',item=i) for i in base['test_instance']['items'] if i!='r1']
stable_start = len(l3)
for i in range(6):
    c,g=f'change_{i}',f'general_{i}'
    l3 += [event('T12','A',item='r1',question=c)] + resolve(c,'rejected')
    l3 += [raise_q(g,actor='A' if i%2==0 else 'R')] + resolve(g)
model,state,states,boundary = run('l3_fair_stream',l3,20)
assert boundary is None
assert all(s['items']['r1']['suspect'] and s['items']['r1']['state']=='baselined' for s in states[stable_start:])
try:
    execute_step(model,state,event('T11','A',item='r1',evidence=evidence),inputs)
except StepRejected as err:
    assert err.code=='guard'
else:
    raise AssertionError('T11 powinno być niedozwolone przy withdrawn p1')
assert run('l3_original_bound',l3,3)[3] is not None

# Starsze nieblokujące pytanie stale wyprzedzane przez blokujące.
l2 = prefix + [raise_q('old',False),raise_q('b0')]
stable_start=len(l2)
for i in range(6):
    l2 += [event('P01','A',question=f'b{i}'),raise_q(f'b{i+1}',actor='A' if i%2==0 else 'R'),answer(f'b{i}')]
model,state,states,boundary=run('l2_priority_stream',l2,20)
assert boundary is None
assert all(s['questions']['old']['state']=='open' for s in states[stable_start:])
for s in states[stable_start:]:
    try:
        execute_step(model,s,event('P01','A',question='old'),inputs)
    except StepRejected as err:
        assert err.code=='guard'
    else:
        raise AssertionError('Starsze pytanie nie powinno wygrać z blockerami')
assert run('l2_original_bound',l2,3)[3] is not None

# L1: legalne zakończenie przez T08, pomimo otwartego zagłodzonego pytania.
exit_events=l2 + [event('T08','U',item=i) for i in base['test_instance']['items']]
_,state,_,boundary=run('l1_exit_from_l2',exit_events,20)
assert boundary is None
assert not state['next_release_required'] and all(i['state'] in {'superseded','withdrawn'} for i in state['items'].values())

sources=['model/process.yaml','docs/WLASCIWOSCI.md','docs/INTERPRETACJE.md','docs/E3-04-RAPORT.md','src/isomodel/execution.py','tests/fixtures/wit1/scenario.json']
manifest={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in sources}
(OUT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('PASS: exact W01/W03 cycle; 6 rounds each of L2/L3/L5 stream prefixes; original bounds stop explicitly; L1 exit; no model rule edits')
