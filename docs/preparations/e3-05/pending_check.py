"""Osiągalny powód jawnej przesłanki pending w proponowanej L3."""
from copy import deepcopy
from pathlib import Path
import json
import sys
import argparse

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output', type=Path, required=True)
args = parser.parse_args()
if args.output.exists():
    parser.error('Plik wyjściowy już istnieje; wybierz nową ścieżkę.')
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'src'))
from isomodel import load_model
from isomodel.execution import initial_state, execute_step, StepRejected

model=load_model(ROOT/'model/process.yaml')
model['test_instance']['bounds']['max_releases']=5
model['test_instance']['bounds']['max_questions']=10
wit=json.loads((ROOT/'tests/fixtures/wit1/scenario.json').read_text())
inputs=wit['inputs']|{'checks_ok':wit['inputs']['checks_ok']|{'r3':True}}
evidence=dict(simulation=True,decision='SECOND-DEC',reference='SECOND-REF',quote='SECOND-QUOTE')
events=deepcopy(wit['events'][:26])
def event(t,a,**kw): return dict(transition=t,actor=a,**kw)
for t,a in [('T00','A'),('T01','A'),('T02','U'),('T04','U')]:
    e=event(t,a,item='r3')
    if t in {'T02','T04'}: e['evidence']=evidence
    events.append(e)
def change(item,q):
    return [event('P00','A',question=q,attributes=dict(kind='change',about=item,requested_transition='T05',blocking=True)),
            event('P01','A',question=q),event('P02','U',question=q,evidence=evidence,inputs=dict(unambiguous_answer=True,resolution='approved')),
            event('T05','U',item=item,question=q)]
events+=change('p1','change_p1')
events += [event('T01','A',item='p1'),event('T02','U',item='p1',evidence=evidence),event('T04','U',item='p1',evidence=evidence)]
events += [event('T11','A',item=i,evidence=evidence) for i in ('r1','r2','a1','a2','d1','c1')]
events+=change('a2','change_a2')+[event('T09','U',item='a2')]
events += [event('W01','A'),event('W02','R'),event('W04','U',evidence=evidence)]
start=len(events)
for i in range(3):
    events += [event('T10','U',item='a2'),event('W06','A'),event('T09','U',item='a2')]
    events += [event('P00','A' if i%2==0 else 'R',question=f'general_{i}',attributes={'blocking':True}),
               event('P01','A',question=f'general_{i}'),event('P02','U',question=f'general_{i}',evidence=evidence,inputs={'unambiguous_answer':True})]
    events += [event('W01','A'),event('W02','R'),event('W04','U',evidence=evidence)]
state=initial_state(model)
states=[deepcopy(state)]
for e in events:
    state=execute_step(model,state,e,inputs)['after']
    states.append(deepcopy(state))
availability=[]
for s in states[start:]:
    assert s['items']['r3']['state']=='baselined' and s['items']['r3']['suspect']
    assert 'r3' not in s['releases'][s['current_release']]['scope']
    assert s['items']['p1']['state']=='baselined' and not s['items']['p1']['suspect']
    try:
        execute_step(model,s,event('T11','A',item='r3',evidence=evidence),inputs)
    except StepRejected as error:
        assert error.code=='pending_release'
        assert s['next_release_required']
        availability.append(False)
    else:
        assert not s['next_release_required']
        availability.append(True)
assert availability.count(False)==3
assert state['current_release']==4
args.output.write_text(json.dumps(dict(events=events,states=states,stable_start=start,review_enabled=availability),indent=2)+'\n')
print(f'PASS: {start}-step reachable prefix, 3 release rounds, stable mature p1; r3 suspect outside scope; T11 interrupted by pending three times')
