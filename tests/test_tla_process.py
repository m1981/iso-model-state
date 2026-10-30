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


# S10: skończona rodzina kontekstów; nie pełny dowód indukcyjny.
def s10_seeds():
    from copy import deepcopy
    seeds=[]
    for case in oracle().golden_steps():
        if case['id']=='W03':
            for findings in ([],['q1'],['q1','q2']):
                changed=deepcopy(case);changed['event']['findings']=findings;seeds.append(changed)
        else: seeds.append(case)
    outside=deepcopy(next(s for s in seeds if s['id']=='T08'))
    assert outside['event']['item']=='r2'
    outside['before']['releases'][1]['scope'].remove('r2')
    assert 'a2' in outside['before']['releases'][1]['scope']
    outside['case']='outside_scope_with_dependent'
    seeds.append(outside)
    return seeds


def s10_archives():
    from copy import deepcopy
    world=oracle().initial_world()
    result=[]
    for scope,version,quote in ((['p1','r1'],1,'OLD-A'),(['r2','a2'],2,'OLD-B')):
        snapshot={i:{k:deepcopy(v) for k,v in world['items'][i].items() if k!='id'} for i in scope}
        for item in snapshot.values(): item.update(state='baselined',version=version)
        result.append(dict(number=1,state='accepted',scope=scope,snapshot=snapshot,acceptance=dict(number=1,quote=quote)))
    return result


def s10_before(seed, scenario, archives):
    from copy import deepcopy
    world=deepcopy(seed['before']);current=scenario['current']
    release=deepcopy(world['releases'][world['current_release']])
    release.update(number=current,state=scenario['state'],snapshot=None,acceptance=None)
    if release['state']=='accepted':
        release['snapshot']={i:{k:deepcopy(v) for k,v in world['items'][i].items() if k!='id'} for i in release['scope']}
        release['acceptance']=dict(number=current,quote='CURRENT-'+str(scenario['payload']))
    world['releases']={current:release}
    if current==2: world['releases'][1]=deepcopy(archives[scenario['payload']-1])
    world.update(current_release=current,next_release_required=scenario['pending'])
    return world


def test_s10_family_checks_full_steps_and_reports_nonvacuous_coverage(model,tmp_path):
    from copy import deepcopy
    from isomodel.tla_process import render_s10
    from isomodel.tla_impact_graph import parse_dump
    from isomodel.execution import execute_step,ExplorationBoundary
    import pytest
    seeds,archives=s10_seeds(),s10_archives()
    result=run_cases(model,seeds,tmp_path/'s10-family',renderer=lambda m,s:render_s10(m,s,archives))
    assert result['status']=='passed',result
    rows=[s for s in s10_dump(Path(result['states_file']).read_text()) if s['phase']==1]
    assert len(rows)==992 and result['distinct_states']==1984
    counts={s['id']:dict(legal=0,refused=0,protected=0,boundary=0) for s in seeds}
    ref=oracle();expanded=deepcopy(model);expanded['test_instance']['bounds']={k:10 for k in model['test_instance']['bounds']}
    def literal(value):
        if value is None:return 'NoValue'
        if value == 'none':return 'NoReference'
        if isinstance(value,dict):return {k:literal(v) for k,v in value.items()}
        if isinstance(value,list):return [literal(v) for v in value]
        return value
    for row in rows:
        scenario=row['scenario'];seed=seeds[scenario['seed']-1];before=s10_before(seed,scenario,archives)
        expected=ref.expected_step(model,before,seed['event'],seed['inputs'])
        assert expected['outcome'] in ('accepted','refused'),expected
        assert row['legal']==(expected['outcome']=='accepted')
        assert canonical(row['world'])==canonical(literal(expected['after']))
        entry=counts[seed['id']];entry['legal' if row['legal'] else 'refused']+=1
        if row['legal']:
            protected={n:r for n,r in before['releases'].items() if r['state']=='accepted'}
            if protected:entry['protected']+=1
            actual=execute_step(expanded,before,seed['event'],seed['inputs'])
            assert canonical(actual['after'])==canonical(expected['after'])
            if seed.get('case')=='outside_scope_with_dependent' and scenario['state']=='accepted':
                assert actual['after']['items']['a2']['suspect'] and actual['after']['next_release_required']
            assert all(actual['after']['releases'][n]==r for n,r in protected.items())
            if row['boundary']:
                entry['boundary']+=1
                with pytest.raises(ExplorationBoundary):execute_step(model,before,seed['event'],seed['inputs'])
    assert len(counts)==28 and all(v['protected']>0 for v in counts.values()),counts
    assert counts['W06']['boundary']==2
    (tmp_path/'s10-coverage.json').write_text(json.dumps(dict(contexts=len(rows),counts=counts),indent=2)+'\n')


def test_s10_mutants_violate_specific_checks_with_actual_successors(model,tmp_path):
    from copy import deepcopy
    import re
    from isomodel.tla_process import render_s10
    from isomodel.tla_impact_graph import parse_dump
    specs=[('old_state','W06','AcceptedImmutable'),('old_scope','W06','AcceptedImmutable'),
           ('number','W06','WorldReleaseIndex'),('snapshot_type','W04','WorldWellFormed')]
    seeds={s['id']:s for s in s10_seeds()}
    for name,op,invariant in specs:
        changed=deepcopy(model);t=next(t for t in changed['release_transitions'] if t['id']==op)
        if name=='old_state':t['effects'].insert(0,'release.state := in_preparation')
        elif name=='old_scope':t['effects'].insert(0,'release.scope := {}')
        elif name=='number':t['effects'][1]=t['effects'][1].replace('number: n + 1','number: n + 2')
        else:t['effects'][0]='release.snapshot := {number: 1}'
        selected=[seeds[op]]
        result=run_cases(changed,selected,tmp_path/name,renderer=lambda m,s:render_s10(m,s,s10_archives(),invariants=(invariant,)))
        assert result['status']=='invariant_violation' and result['invariant']==invariant,result
        blocks=re.findall(r'@!@!@STARTMSG 2217:4 @!@!@\s*(.*?)@!@!@ENDMSG 2217 @!@!@',Path(result['log_file']).read_text(),re.S)
        trace=s10_dump('\n'.join('State '+str(i+1)+':\n'+b.partition('\n')[2] for i,b in enumerate(blocks)))
        before,after=trace[0]['world'],trace[-1]['world'];n=before['current_release']
        assert trace[0]['phase']==0 and trace[-1]['phase']==1 and trace[-1]['legal']
        if name=='old_state':assert before['releases'][n]['state']=='accepted' and after['releases'][n]['state']=='in_preparation'
        elif name=='old_scope':assert before['releases'][n]['scope'] and after['releases'][n]['scope']==[]
        elif name=='number':assert after['current_release']==n+1 and after['releases'][n+1]['number']==n+2
        else:assert before['releases'][n]['state']=='reviewed' and after['releases'][n]['snapshot']=={'number':1}


def test_s10_python_snapshot_alias_mutant_and_scope_isolation(model):
    from copy import deepcopy
    import types
    from isomodel import execution
    source=Path(execution.__file__).read_text()
    snapshot_copy='deepcopy(state["items"][ident][key])'
    assignment='target[field] = deepcopy(value)'
    assert source.count(snapshot_copy)==1 and source.count(assignment)==1
    source=source.replace(snapshot_copy,'state["items"][ident][key]')
    source=source.replace(assignment,'target[field] = value if kind == "release" and field == "snapshot" else deepcopy(value)')
    mutant=types.ModuleType('isomodel._snapshot_alias_mutant');mutant.__package__='isomodel'
    exec(compile(source,'<snapshot-copy-mutant>','exec'),mutant.__dict__)
    scenario=json.loads((ROOT/'tests/fixtures/wit5/scenario.json').read_text())
    # WIT5 prefix through first W04; the implementation mutation changes no values yet.
    accepted_prefix=next(i+1 for i,e in enumerate(scenario['events']) if e['transition']=='W04')
    prefix=deepcopy(scenario);prefix['events']=prefix['events'][:accepted_prefix]
    good=execution.replay(model,prefix)['final_state'];bad=mutant.replay(model,prefix)['final_state']
    assert good==bad
    frozen=deepcopy(good['releases'][1])
    assert bad['items']['r1']['depends_on'] is bad['releases'][1]['snapshot']['r1']['depends_on']
    # Representation stress, not an extra legal model transition: mutate nested live data.
    good['items']['r1']['depends_on'].clear();bad['items']['r1']['depends_on'].clear()
    assert good['releases'][1]==frozen and bad['releases'][1]!=frozen
    assert bad['releases'][1]['snapshot']['r1']['depends_on']==[]
    # Real WIT5 W06 creates an independent scope, including nested Python containers.
    next_prefix=deepcopy(scenario)
    next_prefix['events']=next_prefix['events'][:next(i+1 for i,e in enumerate(scenario['events']) if e['transition']=='W06')]
    world=execution.replay(model,next_prefix)['final_state'];old=deepcopy(world['releases'][1])
    assert world['releases'][1]['scope'] is not world['releases'][2]['scope']
    world['releases'][2]['scope'].clear()
    assert world['releases'][1]==old


def s10_dump(text):
    import re
    from isomodel.tla_impact_graph import parse_dump
    text=re.sub(r'"(?:[^"\\]|\\.)*"|\b(?:NoValue|NoReference)\b',
                lambda m:m[0] if m[0].startswith('"') else json.dumps(m[0]),text)
    def normalize(value,field=None):
        if isinstance(value,dict):return {k:normalize(v,k) for k,v in value.items()}
        if isinstance(value,list):
            if field=='releases':return {i+1:normalize(v) for i,v in enumerate(value)}
            if field in ('questions','snapshot') and not value:return {}
            return [normalize(v) for v in value]
        return value
    return [normalize(row) for row in parse_dump(text)]


def test_s10_predicates_classify_malformed_states_without_filtering(model,tmp_path):
    from copy import deepcopy
    from isomodel.tla_process import render_s10
    from isomodel.tla_impact import value_literal
    base=oracle().initial_world();worlds=[base];expected=[[True,True]]
    def add(change,wf,index=True):
        world=deepcopy(base);change(world);worlds.append(world);expected.append([wf,index])
    add(lambda w:w['releases'][1].update(number=2),True,False)
    def collision(w):
        w['releases'][2]=deepcopy(w['releases'][1]);w['releases'][2]['number']=2
    add(collision,True,False)
    add(lambda w:w['releases'][1].update(snapshot={}),True)
    add(lambda w:w['releases'][1].update(snapshot={'r1':{'state':'baselined'}}),False)
    add(lambda w:w['releases'][1].update(acceptance={'number':1}),False)
    add(lambda w:w['releases'][1].update(state='unknown'),False)
    add(lambda w:w['releases'][1].update(extra=True),False)
    add(lambda w:w['items']['r1'].update(depends_on=['absent']),False)
    add(lambda w:w['items']['r1'].update(rejections=3),False)
    # Initial canonical empty history and multiple variants must be tested, not filtered.
    def renderer(m,unused):
        module,_=render_s10(m,s10_seeds()[:1],s10_archives())
        prefix=module.split('VARIABLES scenario,')[0]
        data=value_literal(worlds).replace('"__null__"','NoValue').replace('"none"','NoReference')
        return prefix+'\nWorlds == '+data+'\nExpected == '+value_literal(expected)+'\nVARIABLE case_id\nInit == case_id \\in 1..'+str(len(worlds))+'\nNext == case_id = 0 /\\ UNCHANGED case_id\nClassified == <<WellFormed(Worlds[case_id]),ReleaseIndex(Worlds[case_id])>> = Expected[case_id]\n====\n', 'CONSTANTS NoValue = NoValue NoReference = NoReference\nINIT Init\nNEXT Next\nINVARIANT Classified\nCHECK_DEADLOCK FALSE\n'
    result=run_cases(model,[],tmp_path/'predicates',renderer=renderer)
    assert result['status']=='passed',result
