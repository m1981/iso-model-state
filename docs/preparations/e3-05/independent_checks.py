"""Drugie spojrzenie: legalność, rama, obowiązki A/R; bez dowodu TLC."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
import argparse

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--traces', type=Path, required=True)
args = parser.parse_args()
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'src'))
from isomodel.loader import load_model
from isomodel.execution import execute_step, StepRejected, InputError

OUT = args.traces.resolve()
model = load_model(ROOT / 'model/process.yaml')
model['test_instance']['bounds']['max_questions'] = 40
inputs = dict(checks_ok={i: True for i in model['test_instance']['items']}, tests_ok=True,
              unambiguous_answer=True)
evidence = dict(simulation=True, decision='SECOND-DEC', reference='SECOND-REF', quote='SECOND-QUOTE')

def commands(state):
    for actor in ('A', 'R'):
        for item in state['items']:
            for t in model['item_transitions']:
                command = dict(transition=t['id'],actor=actor,item=item)
                if t.get('evidence'):
                    command['evidence']=evidence
                if t['id']=='T12': command['question']='fresh_candidate'
                if t['id'] in {'T05','T07'}:
                    # Obie operacje należą do U; pominięcie pytania nie może
                    # zamaskować potencjalnego obowiązku A/R.
                    continue
                if t['id']=='T14':
                    command.update(old_dependency='r1',new_dependency='r3')
                yield command
        for blocking in (False,True):
            yield dict(transition='P00',actor=actor,question='fresh_candidate',attributes={'blocking':blocking})
        for q in state['questions']:
            for tid in ('P01','P05'):
                yield dict(transition=tid,actor=actor,question=q)
        for tid in ('W01','W02','W03','W06'):
            command=dict(transition=tid,actor=actor)
            if tid=='W03': command['findings']=[]
            yield command

results={}
for name,start,expected in (
    ('l2_priority_stream',32,{'P00','P01'}),
    ('l3_fair_stream',37,{'P00','P01','T12'}),
    ('l5_fair_stream',30,{'P00','P01','W01','W02','W03'}),
):
    data=json.loads((OUT/(name+'.json')).read_text())
    for state in data['states']:
        state['releases']={int(key):value for key,value in state['releases'].items()}
    states=data['states'][start:]
    enabled_union=set()
    enabled_by_phase=[]
    # Ścieżki te nigdy nie mają draft/none; nie istnieje ukryty obowiązek
    # T00/T01/T13/T14 zależny od innego wyboru argumentów.
    assert all(i['state'] in {'baselined','withdrawn'} for s in states for i in s['items'].values())
    for s in states:
        enabled=set()
        before=deepcopy(s)
        for command in commands(s):
            try:
                execute_step(model,s,command,inputs)
            except StepRejected:
                pass
            except InputError as exc:
                raise AssertionError((name,command,str(exc)))
            else:
                enabled.add((command['transition'],command['actor']))
        assert s==before
        enabled_union|={t for t,a in enabled}
        enabled_by_phase.append(sorted(enabled))
    assert enabled_union==expected,(name,enabled_union)
    events=data['events'][start:]
    assert {e['actor'] for e in events if e['transition']=='P00'}=={'A','R'}
    if name.startswith('l2'):
        assert all(s['questions']['old']['state']=='open' for s in states)
        assert all(any(q['blocking'] and q['state'] in {'open','asked'} for q in s['questions'].values()) for s in states)
    if name.startswith('l3'):
        assert all(s['items']['r1']['suspect'] and s['items']['r1']['state']=='baselined' and s['items']['p1']['state']=='withdrawn' for s in states)
        assert all(not(q['kind']=='change' and q['resolution']=='approved') for s in states for q in s['questions'].values())
    if name.startswith('l5'):
        assert all(s['items']==states[0]['items'] for s in states)
        assert all(s['releases'][1]['scope']==states[0]['releases'][1]['scope'] for s in states)
        assert all(s['releases'][1]['state'] in {'in_preparation','ready'} for s in states)
        assert all(not s['next_release_required'] for s in states)
        assert not set.intersection(*(set(map(tuple,e)) for e in enabled_by_phase)) & {('W02','R'),('W03','R')}
    results[name]={'states_checked':len(states),'enabled_union':sorted(enabled_union),'enabled_by_phase':enabled_by_phase}

sources=['model/process.yaml','docs/WLASCIWOSCI.md','src/isomodel/execution.py']
results['hashes']={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in sources}
(OUT/'independent_results.json').write_text(json.dumps(results,indent=2)+'\n')
print('PASS: independent A/R availability, both P00 roles, queue starvation, suspect persistence, fixed scope, no continuous W02/W03, no mutation')
