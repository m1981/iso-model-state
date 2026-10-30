"""Pełna relacja: niezależna wyrocznia przed kodem, rzeczywiste TLC."""
import importlib.util
import json
from pathlib import Path

from isomodel.tla_process import render_probes
from isomodel.tlc import run_tlc

ROOT = Path(__file__).resolve().parents[1]


def oracle():
    spec = importlib.util.spec_from_file_location('process_oracle', ROOT/'tests/fixtures/e3/process_oracle.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_cases(model, cases, directory, renderer=render_probes):
    directory.mkdir(parents=True, exist_ok=True)
    module, config = renderer(model, cases)
    (directory/'Process.tla').write_text(module)
    (directory/'Process.cfg').write_text(config)
    pin = json.loads((ROOT/'tools/tla-toolchain.json').read_text())
    return run_tlc(directory/'Process.tla', directory/'Process.cfg', directory/'runs',
                   java=pin['java_default'], jar=ROOT/pin['jar_default'])


def test_full_relation_matches_independent_golden_steps(model, tmp_path):
    cases = [c | {'expected': {'world': c['after'], 'records': c['records']}} for c in oracle().golden_steps()]
    result = run_cases(model, cases, tmp_path/'golden')
    assert result['status'] == 'passed', result


def canonical(value, field=None):
    if isinstance(value, dict): return {k:canonical(v,k) for k,v in value.items()}
    if isinstance(value, (list,set)):
        values=[canonical(v) for v in value]
        return sorted(values) if field in ('scope','depends_on') else values
    return value


def test_all_witnesses_match_oracle_e2_and_tlc(model,tmp_path):
    from copy import deepcopy
    from isomodel.execution import execute_step, initial_state
    from isomodel.tla_process import initial_world
    ref=oracle()
    assert canonical(initial_world(model)) == canonical(initial_state(model)) == canonical(ref.initial_world())
    covered=set();cases=[];traces=[]
    paths=[ROOT/f'tests/fixtures/wit{n}/scenario.json' for n in range(1,6)]
    paths+=sorted((ROOT/'tests/fixtures/e2').glob('reachability-*.json'))
    for path in paths:
        scenario=json.loads(path.read_text());state=ref.initial_world();trace=[]
        for event in scenario['events']:
            event=deepcopy(event)
            if 'evidence' in event: event['evidence']=deepcopy(ref.EVIDENCE)
            expected=ref.expected_step(model,state,event,scenario['inputs'])
            assert expected['outcome']=='accepted',(path,event,expected)
            actual=execute_step(model,state,event,scenario['inputs'])
            assert canonical(actual['after'])==canonical(expected['after']),(path,event)
            assert actual['records']==expected['records']
            case=dict(before=state,event=event,inputs=scenario['inputs'],expected=expected)
            cases.append(case);trace.append(case)
            state=expected['after'];covered.add(event['transition'])
        traces.append(trace)
    assert len(covered)==28
    from isomodel.tla_process import render_traces
    result=run_cases(model,traces,tmp_path/'witnesses',renderer=render_traces)
    assert result['status']=='passed',result


def test_role_state_guard_evidence_and_pending_refusals(model,tmp_path):
    ref=oracle();cases=[]
    for c in ref.refusal_cases()+ref.guard_cases():
        expected=ref.expected_step(model,c['before'],c['event'],c['inputs'])
        assert expected['outcome']=='refused',(c['id'],expected)
        cases.append(c|{'expected':expected})
    result=run_cases(model,cases,tmp_path/'refusals')
    assert result['status']=='passed',result


def test_invalid_commands_are_not_process_refusals(model):
    from copy import deepcopy
    import pytest
    from isomodel.tla_process import normalize_command
    from isomodel.tla_projection import ProjectionError
    from isomodel.execution import execute_step
    from isomodel.expressions import InputError
    base={c['id']:c for c in oracle().golden_steps()}
    changes=[('T00',{'question':'ignored'}),('T00',{'attributes':{}}),
             ('P01',{'item':'r1'}),('P01',{'attributes':{}}),('W02',{'item':'r1'}),
             ('T14',{'old_dependency':'missing'}),('T00',{'predecessor':'missing'}),
             ('W03',{'findings':['q1','q1']}),('W03',{'findings':['q1','']}),
             ('P00',{'attributes':{'blocking':1}}),('P00',{'attributes':{'blocking':True,'about':'r1'}}),
             ('P00',{'attributes':{'blocking':True,'kind':'change','about':'r1','requested_transition':'T08'}}),
             ('T01',{'inputs':{'checks_ok':{'r2':1}}}),('W01',{'inputs':{'tests_ok':1}}),
             ('P02',{'inputs':{'resolution':'approved'}}),('T00',{'unknown':True})]
    cases=[]
    for op,delta in changes:
        c=deepcopy(base[op]);c['event'].update(delta);cases.append(c)
    for op,field in [('W03','findings'),('T12','question'),('P00','question'),('T14','new_dependency'),('W07','item')]:
        c=deepcopy(base[op]);c['event'].pop(field);cases.append(c)
    for c in cases:
        before=deepcopy(c['before'])
        with pytest.raises(InputError): execute_step(model,c['before'],c['event'],c['inputs'])
        with pytest.raises(ProjectionError): normalize_command(model,c['before'],c['event'],c['inputs'])
        assert c['before']==before


def test_full_relation_bounds_preserve_complete_candidate(model,tmp_path):
    from copy import deepcopy
    import pytest
    from isomodel.execution import execute_step,ExplorationBoundary
    ref=oracle();base={c['id']:c for c in ref.golden_steps()};cases=[]
    for op in ('T05','T06','T12','P00','W03','W05','W06'):
        c=deepcopy(base[op]);before=c['before']
        if op in ('T05','T06'):
            before['items'][c['event']['item']]['version']=3
            if op=='T05': before['questions']['q1']['about_version']=3
        elif op=='W06':
            before['current_release']=2;before['releases'][2]=deepcopy(before['releases'][1]);before['releases'][2]['number']=2
        else:
            for i in range(3):
                before['questions'][f'old{i}']=dict(id=f'old{i}',state='resolved',blocking=True,age=i+1,kind='general',about='none',about_version='none',requested_transition='none',resolution='answered',consumed=False)
        expected=ref.expected_step(model,before,c['event'],c['inputs'],bounds=model['test_instance']['bounds'])
        assert expected['outcome']=='boundary',(op,expected)
        original=deepcopy(before)
        with pytest.raises(ExplorationBoundary): execute_step(model,before,c['event'],c['inputs'])
        expanded=deepcopy(model);expanded['test_instance']['bounds']={k:10 for k in model['test_instance']['bounds']}
        result=execute_step(expanded,before,c['event'],c['inputs'])
        assert canonical(result['after'])==canonical(expected['after'])
        assert before==original
        cases.append(c|{'expected':expected})
    result=run_cases(model,cases,tmp_path/'bounds')
    assert result['status']=='passed',result


def test_unknown_semantics_are_rejected_even_when_inactive(model):
    from copy import deepcopy
    import pytest
    from isomodel.tla_process import prelude
    from isomodel.tla_projection import ProjectionError
    changes=[('effect',None),('helper',None),('description',None),('argument',None),('target',None)]
    for name,_ in changes:
        altered=deepcopy(model)
        if name=='effect': altered['item_transitions'][10]['effects'].append('unsupported := true')
        elif name=='helper': altered['helper_effects']['invalidate_release(e)']='unknown'
        elif name=='description': altered['release_semantics']['frame']='unknown'
        elif name=='argument': altered['item_transitions'][0]['arguments']['predecessor']['type']='unknown'
        else: altered['release_transitions'][5]['target']='unknown'
        with pytest.raises(ProjectionError): prelude(altered)


def test_model_schema_and_unsupported_checks_argument_fail_closed(model):
    from copy import deepcopy
    import pytest
    from isomodel.tla_process import prelude
    from isomodel.tla_projection import ProjectionError
    mutations=[('control',None),('type',None),('initial',None),('checks',None)]
    for name,_ in mutations:
        changed=deepcopy(model)
        if name=='control': changed['release_control_variables']['extra']={'type':'bool','initial':True}
        elif name=='type': changed['question_variables']['consumed']['type']='unrecognized_type'
        elif name=='initial': changed['question_variables']['kind']['initial']='change'
        else: changed['item_transitions'][1]['guard']=changed['item_transitions'][1]['guard'].replace('checks_ok(e)','(forall d in deps(e): checks_ok(d))')
        with pytest.raises(ProjectionError): prelude(changed)


def test_independent_invalid_input_catalog(model,tmp_path):
    from copy import deepcopy
    import pytest
    from isomodel.execution import execute_step,StepRejected
    from isomodel.expressions import InputError
    from isomodel.tla_process import normalize_command
    from isomodel.tla_projection import ProjectionError
    ref=oracle()
    refusals=[]
    for c in ref.invalid_input_cases():
        expected=ref.expected_step(model,c['before'],c['event'],c['inputs'])
        original=deepcopy(c['before'])
        if expected['outcome']=='invalid':
            with pytest.raises(InputError): execute_step(model,c['before'],c['event'],c['inputs'])
            with pytest.raises(ProjectionError): normalize_command(model,c['before'],c['event'],c['inputs'])
        else:
            with pytest.raises(StepRejected) as raised: execute_step(model,c['before'],c['event'],c['inputs'])
            assert raised.value.code==expected['code']
            refusals.append(c|{'expected':expected})
        assert c['before']==original
    result=run_cases(model,refusals,tmp_path/'refused_inputs')
    assert result['status']=='passed',result


def test_controls_rename_all_ids_and_change_data(model,tmp_path):
    from copy import deepcopy
    import re
    from isomodel.tla_process import CANONICAL_IDS
    ref=oracle();base={c['id']:c for c in ref.golden_steps()}
    cases=[c|{'expected':dict(world=c['after'],records=c['records'])} for c in base.values()]
    rename={old:f'X{i:02}' for i,old in enumerate(CANONICAL_IDS)}
    pattern=re.compile(r'\b('+'|'.join(CANONICAL_IDS)+r')\b')
    def renamed(value):
        if isinstance(value,str): return pattern.sub(lambda m:rename[m[0]],value)
        if isinstance(value,dict): return {renamed(k):renamed(v) for k,v in value.items()}
        if isinstance(value,list): return [renamed(v) for v in value]
        return value
    result=run_cases(renamed(model),renamed(cases),tmp_path/'renamed')
    assert result['status']=='passed',result
    altered=deepcopy(model);altered['test_instance']['items']['a1']['depends_on']=['r2']
    c=deepcopy(base['T08']);c['before']['items']['a1']['depends_on']=['r2']
    expected=ref.expected_step(altered,c['before'],c['event'],c['inputs'])
    assert {i for i,v in expected['after']['items'].items() if v['suspect']}=={'a1','a2','c1'}
    result=run_cases(altered,[c|{'expected':expected}],tmp_path/'topology')
    assert result['status']=='passed',result
    empty=deepcopy(model);empty['test_instance']['release_scope']=[]
    scope_cases=[]
    for tests_ok,blocker in [(True,False),(False,False),(True,True)]:
        c=deepcopy(base['W01']);c['before']['releases'][1]['scope']=[];c['inputs']['tests_ok']=tests_ok
        if blocker: c['before']['questions']=deepcopy(base['P01']['before']['questions'])
        expected=ref.expected_step(empty,c['before'],c['event'],c['inputs'])
        assert expected['outcome']==('accepted' if tests_ok and not blocker else 'refused')
        scope_cases.append(c|{'expected':expected})
    result=run_cases(empty,scope_cases,tmp_path/'empty_scope')
    assert result['status']=='passed',result
    c=deepcopy(base['P02']);c['event']['inputs']={'resolution':None}
    expected=ref.expected_step(model,c['before'],c['event'],c['inputs'])
    assert expected['outcome']=='accepted'
    result=run_cases(model,[c|{'expected':expected}],tmp_path/'null_resolution')
    assert result['status']=='passed',result


def test_nested_findings_obey_referenced_question_rule(model,tmp_path):
    from copy import deepcopy
    ref=oracle();base={c['id']:c for c in ref.golden_steps()}
    for field,value,code in [('guard','false','guard'),('actor','A','actor')]:
        changed=deepcopy(model);changed['question_transitions'][0][field]=value
        cases=[]
        for op in ('W03','W05'):
            c=deepcopy(base[op]);expected=dict(outcome='refused',after=c['before'],records=[],code=code)
            cases.append(c|{'expected':expected})
        result=run_cases(changed,cases,tmp_path/field)
        assert result['status']=='passed',result
    c=deepcopy(base['W03']);c['event']['findings']=[]
    expected=ref.expected_step(model,c['before'],c['event'],c['inputs'])
    assert expected['outcome']=='accepted' and expected['after']['questions']=={}
    result=run_cases(model,[c|{'expected':expected}],tmp_path/'empty_findings')
    assert result['status']=='passed',result


def test_semantic_mutants_have_actual_counterexamples(model,tmp_path):
    from copy import deepcopy
    ref=oracle();base={c['id']:c for c in ref.golden_steps()}
    refusals={c['id']:c for c in ref.guard_cases()+ref.refusal_cases()}
    specs=ref.mutant_expectations()
    controls=[];mutants=[]
    for spec in specs:
        c=deepcopy(spec['case'])
        expected=ref.expected_step(model,c['before'],c['event'],c['inputs'])
        c['expected']=expected;controls.append(c)
        changed=deepcopy(model)
        t=next(t for k in ('item','question','release') for t in changed[k+'_transitions'] if t['id']==spec['transition'])
        field,value=spec['field'],spec['value']
        if field=='remove': t['effects'].remove(value)
        elif field=='append': t['effects'].append(value)
        elif field=='prepend': t['effects'].insert(0,value)
        elif field=='replace_resolution': t['effects'][0]='resolution := approved'
        elif field=='replace_snapshot': t['effects'][0]='release.snapshot := snapshot({})'
        else: t[field]=value
        mutants.append((spec,changed,c))
    control=run_cases(model,controls,tmp_path/'controls')
    assert control['status']=='passed',control
    from isomodel.execution import execute_step,StepRejected
    import pytest
    for spec,changed,c in mutants:
        name=spec['id']
        result=run_cases(changed,[c],tmp_path/name/'violation')
        assert result['status']=='invariant_violation' and result['invariant']==spec['invariant'],(name,result)
        bad=dict(outcome=spec['expected_outcome'],after=spec['after'],records=spec['records'],code='guard' if spec['expected_outcome']=='refused' else None)
        if bad['outcome']=='accepted':
            actual=execute_step(changed,c['before'],c['event'],c['inputs'])
            assert canonical(actual['after'])==canonical(bad['after']),(name,actual,bad)
            assert actual['records']==bad['records']
        else:
            with pytest.raises(StepRejected) as raised: execute_step(changed,c['before'],c['event'],c['inputs'])
            assert raised.value.code=='guard'
        replay=run_cases(changed,[c|{'expected':bad}],tmp_path/name/'replay')
        assert replay['status']=='passed',(name,replay)


def test_history_monitors_detect_mutants_without_successor_oracle(model,tmp_path):
    from copy import deepcopy
    from isomodel.tla_process import render_traces
    ref=oracle();inputs=dict(checks_ok={i:True for i in ref.initial_world()['items']},tests_ok=True,unambiguous_answer=True)
    def event(op,item=None):
        actors={'T00':'A','T01':'A','T02':'U','T03':'U','T04':'U','T09':'U','T10':'U'}
        return dict(transition=op,actor=actors[op],item=item,evidence=ref.EVIDENCE)
    def trace(events):
        state=ref.initial_world();result=[]
        for e in events:
            e=deepcopy(e)
            if 'evidence' in e:e['evidence']=deepcopy(ref.EVIDENCE)
            expected=ref.expected_step(model,state,e,inputs)
            assert expected['outcome'] in ('accepted','refused'),expected
            result.append(dict(before=state,event=e,inputs=inputs,expected=expected));state=expected['after']
        return result
    wit1=json.loads((ROOT/'tests/fixtures/wit1/scenario.json').read_text())['events']
    wit2=json.loads((ROOT/'tests/fixtures/wit2/scenario.json').read_text())['events']
    wit5=json.loads((ROOT/'tests/fixtures/wit5/scenario.json').read_text())['events']
    specs=[('VerifiedHistory',[event('T00','p1'),event('T02','p1')],'T02','from',['draft']),
           ('ApprovedHistory',[event('T00','p1'),event('T01','p1'),event('T04','p1')],'T04','guard','true'),
           ('ReviewedHistory',[e for index,e in enumerate(wit5) if index != max(i for i,v in enumerate(wit5) if v['transition']=='W02')],'W04','from',['ready','reviewed']),
           ('AcceptedImmutable',wit5,'W06','prepend','release.state := in_preparation'),
           ('RejectionBudget',wit2[:10]+[event('T09','r1'),event('T10','r1'),event('T01','r1'),event('T03','r1')],'T10','append','rejections := 0')]
    for invariant,events,op,field,value in specs:
        cases=[trace(events)]
        renderer=lambda m,c:render_traces(m,c,invariants=(invariant,))
        control=run_cases(model,cases,tmp_path/(invariant+'_base'),renderer=renderer)
        assert control['status']=='passed',control
        changed=deepcopy(model);t=next(t for k in ('item','question','release') for t in changed[k+'_transitions'] if t['id']==op)
        if field=='prepend':t['effects'].insert(0,value)
        elif field=='append':t['effects'].append(value)
        else:t[field]=value
        result=run_cases(changed,cases,tmp_path/(invariant+'_mutant'),renderer=renderer)
        assert result['status']=='invariant_violation' and result['invariant']==invariant,result


def test_nested_question_effects_also_require_their_own_evidence(model,tmp_path):
    from copy import deepcopy
    from isomodel.execution import execute_step,StepRejected
    import pytest
    ref=oracle();changed=deepcopy(model)
    changed['question_transitions'][0]['effects']=['record DEC with user quote']
    cases=[]
    for c in ref.golden_steps():
        if c['id'] not in ('W03','W05'): continue
        with pytest.raises(StepRejected) as raised: execute_step(changed,c['before'],c['event'],c['inputs'])
        assert raised.value.code=='evidence'
        cases.append(c|{'expected':dict(outcome='refused',after=c['before'],records=[],code='evidence')})
    result=run_cases(changed,cases,tmp_path/'nested_evidence')
    assert result['status']=='passed',result


def test_release_and_dependency_edge_cases(model,tmp_path):
    from copy import deepcopy
    ref=oracle();base={c['id']:c for c in ref.golden_steps()};cases=[]
    def add(c):
        expected=ref.expected_step(model,c['before'],c['event'],c['inputs'])
        assert expected['outcome'] in ('accepted','refused'),expected
        cases.append(deepcopy(c)|{'expected':expected})
    for state in ('open','asked','resolved','deferred'):
        c=deepcopy(base['W04']);q=deepcopy(base['P01']['before']['questions']['q1']);q['state']=state
        c['before']['questions']['late']=q|{'id':'late'};add(c)
    for defect in ('duplicate','self','cycle','wrong_type','missing_old'):
        c=deepcopy(base['T14']);item=c['event']['item'];old=c['event']['old_dependency'];new=c['event']['new_dependency']
        if defect=='duplicate': c['before']['items'][item]['depends_on'].append(new)
        elif defect=='self': c['event']['new_dependency']=item
        elif defect=='cycle': c['before']['items'][new]['depends_on']=[item]
        elif defect=='wrong_type': c['before']['items'][new]['type']='PLAN'
        else: c['before']['items'][item]['depends_on']=[]
        add(c);assert cases[-1]['expected']['outcome']=='refused',defect
    for defect in ('already_in_scope','missing_dependency'):
        c=deepcopy(base['W07'])
        if defect=='already_in_scope': c['before']['releases'][1]['scope'].append(c['event']['item'])
        else:c['before']['releases'][1]['scope'].remove('p1')
        add(c);assert cases[-1]['expected']['outcome']=='refused'
    for state in ('ready','reviewed','accepted'):
        c=deepcopy(base['T08']);c['event']['item']='p1';c['before']['releases'][1].update(state=state,scope=['a1']);add(c)
        out=cases[-1]['expected']['after']
        assert out['next_release_required'] if state=='accepted' else out['releases'][1]['state']=='in_preparation'
    c=deepcopy(base['P01']);q=c['before']['questions']['q1'];q.update(blocking=False,age=10)
    c['before']['questions']['q2']=dict(q,id='q2',blocking=True,age=20);add(c)
    c['event']['question']='q2';add(deepcopy(c))
    for c in ref.valid_input_cases(): add(deepcopy(c))
    result=run_cases(model,cases,tmp_path/'edge_cases')
    assert result['status']=='passed',result


def test_two_release_withdrawal_and_resume_traces(model,tmp_path):
    from copy import deepcopy
    from isomodel.tla_process import render_traces
    from isomodel.execution import execute_step
    ref=oracle();wit=json.loads((ROOT/'tests/fixtures/wit1/scenario.json').read_text())
    def e(op,**kw):return dict(transition=op,actor=ref.RULES[op][0][0],evidence=deepcopy(ref.EVIDENCE),**kw)
    withdrawal=wit['events']+[e('T08',item='r2'),e('W06'),e('T08',item='a2'),e('W01'),e('W03',findings=['q1']),e('P01',question='q1'),e('P02',question='q1',inputs={'unambiguous_answer':True}),e('W01'),e('W02'),e('W04')]
    resume=wit['events'][:26]+[e('P00',question='q1',attributes=dict(kind='change',about='a2',requested_transition='T05',blocking=True)),e('P01',question='q1'),e('P02',question='q1',inputs=dict(unambiguous_answer=True,resolution='approved')),e('T05',item='a2',question='q1'),e('T09',item='a2'),e('W01'),e('W02'),e('W04'),e('T10',item='a2'),e('W06')]
    traces=[]
    for events in (withdrawal,resume):
        state=ref.initial_world();trace=[]
        for event in events:
            event=deepcopy(event)
            if 'evidence' in event:event['evidence']=deepcopy(ref.EVIDENCE)
            expected=ref.expected_step(model,state,event,wit['inputs'])
            assert expected['outcome']=='accepted',(event,expected)
            actual=execute_step(model,state,event,wit['inputs'])
            assert canonical(actual['after'])==canonical(expected['after'])
            trace.append(dict(before=state,event=event,inputs=wit['inputs'],expected=expected));state=expected['after']
        traces.append(trace)
    assert len(traces[0])==39
    result=run_cases(model,traces,tmp_path/'release_traces',renderer=render_traces)
    assert result['status']=='passed',result
