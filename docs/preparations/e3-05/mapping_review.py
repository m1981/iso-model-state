"""Niezależna próba mapowania E3.5: nowy przykład 39 kroków od Init."""
from copy import deepcopy
from pathlib import Path
import hashlib
import json
import re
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
from isomodel.execution import execute_step, initial_state, StepRejected

model=load_model(ROOT/'model/process.yaml')
mapping=(ROOT/'docs/E3-05-MAPOWANIE.md').read_text()
mapped=re.findall(r'^\| ((?:T|P|W)\d\d) `',mapping,re.M)
expected=[t['id'] for k in ['item','question','release'] for t in model[f'{k}_transitions']]
assert len(mapped)==28 and set(mapped)==set(expected)
wit=json.loads((ROOT/'tests/fixtures/wit1/scenario.json').read_text())
evidence={'simulation':True,'decision':'SIM-REVIEW','reference':'SIM-REF','quote':'Cytat demonstracyjny'}
def ev(t,a,**kw): return dict(transition=t,actor=a,**kw)
suffix=[ev('T08','U',item='r2'),ev('W06','A'),ev('T08','U',item='a2'),ev('W01','A'),
        ev('W03','R',findings=['q1']),ev('P01','A',question='q1'),
        ev('P02','U',question='q1',inputs={'unambiguous_answer':True},evidence=evidence),
        ev('W01','A'),ev('W02','R'),ev('W04','U',evidence=evidence)]
state=initial_state(model)
states=[deepcopy(state)]
records=[]
for event in wit['events']+suffix:
    step=execute_step(model,state,event,wit['inputs'])
    state=step['after']
    states.append(deepcopy(state));records.append(step['records'])
assert len(states)==40
accepted1=states[29]['releases'][1]
assert all(s['releases'][1]==accepted1 for s in states[29:])
assert states[30]['next_release_required'] and states[30]['items']['a2']['suspect']
assert [i for i in states[30]['items'] if states[30]['items'][i]['suspect']]==['a2']
assert states[31]['current_release']==2 and not states[31]['next_release_required']
assert states[31]['releases'][2]['snapshot'] is None
assert states[32]['items']['a2']['state']=='withdrawn' and states[32]['items']['a2']['suspect']
assert states[34]['questions']['q1']['state']=='open'
assert states[34]['questions']['q1']['kind']=='general'
assert states[34]['questions']['q1']['age']==1
assert states[36]['questions']['q1']['resolution']=='answered' and len(records[35])==1
assert state['releases'][2]['state']=='accepted'
for i in ['r2','a2']:
    assert accepted1['snapshot'][i]['state']=='baselined'
    assert state['releases'][2]['snapshot'][i]['state']=='withdrawn'

denials=[]
for index,event,code in [(30,ev('T01','A',item='a2'),'pending_release'),
                         (30,ev('P00','A',question='probe',attributes={'blocking':False}),'pending_release'),
                         (30,ev('W01','A'),'pending_release'),
                         (31,ev('T11','A',item='a2',evidence=evidence),'guard'),
                         (31,ev('W01','A'),'guard'),
                         (34,ev('W01','A'),'guard'),
                         (34,ev('W04','U',evidence=evidence),'state')]:
    try:
        execute_step(model,states[index],event,wit['inputs'])
    except StepRejected as err:
        assert err.code==code
        denials.append({'after_step':index,'event':event,'code':err.code})
    else:
        raise AssertionError('Oczekiwana odmowa')
out={'mapping_sha256':hashlib.sha256((ROOT/'docs/E3-05-MAPOWANIE.md').read_bytes()).hexdigest(),
     'events':wit['events']+suffix,'states':states,'records':records,'denials':denials,'mapped_ids':mapped}
args.output.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('PASS: 28 IDs; 39 legal E2 steps; full accepted1 immutability; withdrawal snapshot; 7 stated denials')
