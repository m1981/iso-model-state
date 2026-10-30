"""Dziedzina komend i jawne granice — niezależne oczekiwania przed kodem."""
import importlib.util
import json
from pathlib import Path

from isomodel.tla_choices import commands, classify_ctl, boundary_reasons
from isomodel.tla_process import initial_world

ROOT = Path(__file__).resolve().parents[1]


def load_oracle():
    spec = importlib.util.spec_from_file_location('choices_oracle', ROOT/'tests/fixtures/e3/choices_oracle.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def frozen(commands):
    return {json.dumps(c, sort_keys=True) for c in commands}


def test_choices_match_independent_domains(model):
    expected = load_oracle()
    world = initial_world(model)
    actual = list(commands(model, world))
    assert len(actual) == 3750
    assert frozen(actual) == frozen(expected.expected_commands(model, world))


def test_ctl_distinguishes_exit_from_completion():
    assert classify_ctl({0,1}, {(0,1),(1,1)}, set(), {1}) == dict(win=set(), unknown={0,1}, violation=set())
    assert classify_ctl({0,1}, {(0,1),(1,1)}, set(), set()) == dict(win=set(), unknown=set(), violation={0,1})
    assert classify_ctl({0,1,2}, {(0,1),(0,2),(2,2)}, {1}, {2}) == dict(win={0,1}, unknown={2}, violation=set())
    assert classify_ctl({0,1}, {(0,1)}, {1}, set()) == dict(win={0,1}, unknown=set(), violation=set())


def test_boundary_reports_every_exceeded_bound(model):
    from copy import deepcopy
    world = initial_world(model)
    world['items']['r1']['version'] = 4
    world['questions'] = {f'q{i}': {} for i in range(4)}
    world['releases'][2] = deepcopy(world['releases'][1])
    world['releases'][3] = deepcopy(world['releases'][1])
    assert boundary_reasons(model,world) == {'max_questions','max_version','max_releases'}


def process_oracle():
    spec=importlib.util.spec_from_file_location('process_oracle',ROOT/'tests/fixtures/e3/process_oracle.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


def filled_world(model):
    from copy import deepcopy
    world=deepcopy(next(c for c in process_oracle().golden_steps() if c['id']=='T05')['before'])
    q=deepcopy(world['questions']['q1'])
    world['questions']['q1']['consumed']=True
    world['questions']['q2']=q|dict(id='q2',age=2,kind='general',about='none',about_version='none',requested_transition='none',resolution='answered')
    world['questions']['q3']=q|dict(id='q3',age=3,resolution='rejected',about_version=0)
    return world


def test_choices_all_contexts_and_small_domain(model):
    from copy import deepcopy
    ref=load_oracle()
    worlds=[c['before'] for c in process_oracle().golden_steps()]+[filled_world(model)]
    for world in worlds:
        saved=deepcopy(world)
        actual=list(commands(model,world))
        assert frozen(actual)==frozen(ref.expected_commands(model,world))
        assert len(actual)==len(frozen(actual)) and world==saved
    small=deepcopy(model);small['test_instance']['items']={'p1':{'type':'PLAN','depends_on':[]}}
    small['test_instance']['release_scope']=['p1']
    world=initial_world(small)
    assert frozen(commands(small,world))==frozen(ref.expected_commands(small,world))


def test_choice_omission_mutants_are_detected(model):
    from copy import deepcopy
    from isomodel.tla_choices import choice_specs
    world=filled_world(model);world['next_release_required']=True;world['current_release']=2
    expected=frozen(load_oracle().expected_commands(model,world))
    baseline=list(commands(model,world));assert frozen(baseline)==expected
    # Rzeczywiste mutacje katalogu: usunięcie wybranego wariantu, nie zmiana oczekiwań.
    predicates=[lambda c:c['operation']==17 and c['resolution']=='rejected',
                lambda c:c['operation']==15 and c['requested_transition']=='T07',
                lambda c:c['question']=='q2',lambda c:c['operation']==15 and c['actor']=='R',
                lambda c:c['operation']==26]
    for omitted in predicates:
        mutated=[c for c in baseline if not omitted(c)]
        assert expected-frozen(mutated) and frozen(mutated)<expected
    empty=initial_world(model);expected=frozen(load_oracle().expected_commands(model,empty))
    actual=list(commands(model,empty));mutated=[c for c in actual if len(c['findings'])<2]
    assert expected-frozen(mutated)
    # To samo IR obsługuje backend TLA; usunięcie całej gałęzi daje brak komend.
    specs=[s for s in choice_specs(model) if s[0]!=26]
    assert frozen(commands(model,world,specs=specs))<frozen(baseline)


def test_contract_rejects_unreviewed_read_and_preserves_roles(model):
    from copy import deepcopy
    import pytest
    from isomodel.tla_projection import ProjectionError
    changed=deepcopy(model);changed['release_transitions'][1]['guard']='tests_ok'
    with pytest.raises(ProjectionError,match='przegląd'): list(commands(changed,initial_world(model)))
    changed=deepcopy(model);changed['item_transitions'][4]['actor']='A'
    assert {c['actor'] for c in commands(changed,initial_world(model)) if c['operation']==4}=={'A','R','U'}


def test_tlc_choices_equal_independent_enumerator(model,tmp_path):
    from isomodel.tla_choices import render_choices_probe
    from isomodel.tla_impact_graph import parse_dump
    from test_tla_process import run_cases
    worlds=[initial_world(model),filled_world(model)]
    result=run_cases(model,worlds,tmp_path/'choices',renderer=render_choices_probe)
    assert result['status']=='passed',result
    rows=parse_dump(Path(result['states_file']).read_text())
    assert len(rows)==2
    for row in rows:
        assert frozen(row['choices'])==frozen(load_oracle().expected_commands(model,worlds[row['case_id']-1]))


def test_typed_literals_preserve_ordinary_none_and_null_text(model):
    from isomodel.tla_choices import graph_literal,graph_prelude
    import pytest
    from isomodel.tla_projection import ProjectionError
    value={'snapshot':None,'acceptance':{'quote':'none','number':1},'question':'none','quote':'__null__','predecessor':'none'}
    literal=graph_literal(value)
    assert 'snapshot |-> NoValue' in literal
    assert 'quote |-> "none"' in literal and 'quote |-> "__null__"' in literal
    assert 'question |-> "none"' in literal and 'predecessor |-> "none"' in literal
    with pytest.raises(ProjectionError): graph_literal({'quote':None})
    assert 'quote |-> c.quote' in graph_prelude(model)


def event_from_command(model,c):
    ident=[t['id'] for k in ('item','question','release') for t in model[k+'_transitions']][c['operation']]
    event=dict(transition=ident,actor=c['actor'])
    if ident.startswith('T') or ident=='W07': event['item']=c['item']
    if ident.startswith('P') or ident in ('T05','T07','T12','W05'): event['question']=c['question']
    if ident=='T00': event['predecessor']=c['predecessor']
    if ident=='T14': event.update(old_dependency=c['old_dependency'],new_dependency=c['new_dependency'])
    if ident=='P00':
        event['attributes']=dict(kind=c['kind'],blocking=c['blocking'])
        if c['kind']=='change':event['attributes'].update(about=c['about'],requested_transition=c['requested_transition'])
    if ident=='W03':event['findings']=c['findings']
    if c['evidence']:event['evidence']=dict(simulation=True,decision=c['decision'],quote=c['quote'],reference='SIM_REF')
    inputs={}
    if ident=='T01':inputs['checks_ok']={c['item']:c['checks']}
    if ident=='W01':inputs['tests_ok']=c['tests']
    if ident=='P02':inputs.update(unambiguous_answer=c['unambiguous'],resolution=c['resolution'])
    return event,inputs


def test_commands_roundtrip_and_initial_legality(model):
    from copy import deepcopy
    from isomodel.tla_process import normalize_command
    worlds=[initial_world(model)]
    full=initial_world(model)
    general=filled_world(model)['questions']['q2']
    full['questions']={f'q{i}':general|dict(id=f'q{i}',age=i) for i in range(1,4)}
    worlds.append(full)
    ref=process_oracle()
    for world in worlds:
        legal=[];inside=[];outside=[]
        for c in commands(model,world):
            event,inputs=event_from_command(model,c)
            normalized=normalize_command(model,world,event,inputs)
            # Przy odmowie braku dowodu tekst DEC/cytatu nie jest odczytywany.
            assert normalized == (c if c['evidence'] else c|dict(decision='',quote=''))
            result=ref.expected_step(model,world,event,inputs)
            assert result['outcome'] in ('accepted','refused','invalid'),result
            if result['outcome']=='invalid':
                # Wyrocznia może walidować wewnętrzny link T12 przed odmową from.
                assert result['after']==world and not result['records']
            if result['outcome']=='accepted':
                legal.append(c)
                (outside if boundary_reasons(model,result['after']) else inside).append(c)
        assert len(legal)==14
        assert len(inside)==(8 if world['questions'] else 14)
        assert len(outside)==(6 if world['questions'] else 0)
        assert all(c['question']=='q4' for c in outside)


def test_tlc_full_successors_for_all_operations_and_boundaries(model,tmp_path):
    from copy import deepcopy
    from isomodel.tla_choices import graph_prelude,graph_literal
    from isomodel.tla_process import normalize_command
    from test_tla_process import run_cases
    ref=process_oracle();cases=[]
    for sample in ref.golden_steps():
        before=sample['before'];event=deepcopy(sample['event'])
        if sample['id']=='W04':event['evidence']['quote']='none'
        c=normalize_command(model,before,event,sample['inputs'])
        result=ref.expected_step(model,before,event,sample['inputs'])
        assert result['outcome']=='accepted'
        cases.append(dict(before=before,command=c,expected=dict(world=result['after'],records=result['records'])))
        # Injektywna zmiana nazw istniejących i nowych pytań, także kolizja z ID produktu.
        names={'q1':'none','q2':'p1','q3':'__null__','q4':'Q-4'}
        renamed=deepcopy(before)
        renamed['questions']={names.get(q,q):r|{'id':names.get(q,q)} for q,r in before['questions'].items()}
        renamed_event=deepcopy(event)
        if 'question' in event:renamed_event['question']=names.get(event['question'],event['question'])
        if 'findings' in event:renamed_event['findings']=[names.get(q,q) for q in event['findings']]
        rc=normalize_command(model,renamed,renamed_event,sample['inputs'])
        rr=ref.expected_step(model,renamed,renamed_event,sample['inputs'])
        assert rr['outcome']=='accepted'
        wanted=deepcopy(result['after'])
        wanted['questions']={names.get(q,q):r|{'id':names.get(q,q)} for q,r in wanted['questions'].items()}
        assert rr['after']==wanted
        cases.append(dict(before=renamed,command=rc,expected=dict(world=rr['after'],records=rr['records'])))
    # Świeży zwykły ID none i cytat __null__ nie są modelem braku wartości.
    before=initial_world(model);event=dict(transition='P00',actor='R',question='none',attributes={'blocking':True})
    c=normalize_command(model,before,event);result=ref.expected_step(model,before,event)
    cases.append(dict(before=before,command=c,expected=dict(world=result['after'],records=result['records'])))
    for ident in ('W03','W06','T06'):
        sample=deepcopy(next(s for s in ref.golden_steps() if s['id']==ident));before=sample['before'];event=sample['event']
        if ident=='W03': event['findings']=['q1','q2','q3','q4']
        if ident=='W06':
            before['releases'][2]=deepcopy(before['releases'][1]);before['releases'][2]['number']=2;before['current_release']=2
        if ident=='T06': before['items'][event['item']]['version']=3
        c=normalize_command(model,before,event,sample['inputs']);result=ref.expected_step(model,before,event,sample['inputs'])
        assert result['outcome']=='accepted' and boundary_reasons(model,result['after'])
        cases.append(dict(before=before,command=c,expected=dict(world=result['after'],records=result['records'])))
    def renderer(m,data):
        module=graph_prelude(m)+'\nCases == '+graph_literal(data)+'''
VARIABLE case_id
Init == case_id \\in 1..Len(Cases)
Next == case_id=0 /\\ UNCHANGED case_id
Legal == RawEnabled(Cases[case_id].before,Cases[case_id].command)
Successor == RawResult(Cases[case_id].before,Cases[case_id].command) = Cases[case_id].expected
====
'''
        return module,'CONSTANT NoValue = NoValue\nINIT Init\nNEXT Next\nINVARIANT Legal\nINVARIANT Successor\nCHECK_DEADLOCK FALSE\n'
    result=run_cases(model,cases,tmp_path/'successors',renderer=renderer)
    assert result['status']=='passed',result


def test_graph_parser_preserves_model_values_and_history_keys():
    from isomodel.tla_impact_graph import parse_value
    value=parse_value('[edge |-> NoValue, quote |-> "NoValue", rejected |-> (<<"r1", 1>> :> 2)]',model_values={'NoValue':None})
    assert value==dict(edge=None,quote='NoValue',rejected={('r1',1):2})


def test_ctl_all_reachable_branches_and_incomplete():
    import pytest
    assert classify_ctl({0,1,2},{(0,1),(0,2),(2,2)},{1},set())==dict(win={0,1},unknown=set(),violation={2})
    assert classify_ctl({0},set(),{0},{0})==dict(win={0},unknown=set(),violation=set())
    with pytest.raises(ValueError,match='niekompletny'):classify_ctl({0,1},{(0,1)},set(),set(),complete=False)
    with pytest.raises(ValueError,match='poza'):classify_ctl({0,1},{(0,1),(3,3)},{1},set())
    # Mutant boundary=done zmienia unknown w nieuprawniony pozytywny wynik.
    correct=classify_ctl({0,1},{(0,1),(1,1)},set(),{1})
    mutant=classify_ctl({0,1},{(0,1),(1,1)},{1},set())
    assert correct['unknown']=={0,1} and mutant['win']=={0,1}


def test_tlc_graph_exports_parallel_labels_and_small_closed_graph(model,tmp_path):
    from copy import deepcopy
    from isomodel.tla_choices import render_graph,choices_tla,choice_specs,export_graph,decode_graph_row
    from isomodel.tla_impact_graph import parse_dump
    from test_tla_process import run_cases
    # Jawnie mniejszy profil testowy sprawdza Commit i zamknięcie eksportu.
    # Nie jest dowodem dla kanonicznego procesu; osobny test bada pełny Init.
    small=deepcopy(model);small['test_instance']['items']={'p1':{'type':'PLAN','depends_on':[]}}
    small['test_instance']['release_scope']=['p1']
    specs=[s for s in choice_specs(small) if s[0] in (0,8)]
    def renderer(m,unused):
        module,config=render_graph(m)
        module=module.replace(choices_tla(m),choices_tla(m,specs=specs))
        return module,config
    result=run_cases(small,[],tmp_path/'small',renderer=renderer)
    assert result['status']=='passed',result
    rows=parse_dump(Path(result['states_file']).read_text(),model_values={'NoValue':None})
    exported=export_graph(rows,small,complete=True)
    assert len(exported['vertices'])==3 and len(exported['edges'])==2
    assert len(exported['ctl']['win'])==3 and not exported['ctl']['violation']
    assert {e['command']['operation'] for e in exported['edges']}=={0,8}
    import pytest
    with pytest.raises(ValueError,match='Powtórzone'):export_graph(rows+[rows[0]],small,complete=True)
    with pytest.raises(ValueError,match='niekompletny'):export_graph(rows,small,complete=False)


def test_tlc_initial_edges_include_every_legal_actor(model,tmp_path):
    from isomodel.tla_choices import render_graph,decode_graph_row
    from isomodel.tla_impact_graph import parse_dump
    from test_tla_process import run_cases
    def renderer(m,unused):
        module,config=render_graph(m)
        return module.replace('Next == Choose \\/ Commit','Next == Choose'),config
    result=run_cases(model,[],tmp_path/'initial_edges',renderer=renderer)
    assert result['status']=='passed',result
    rows=[decode_graph_row(r) for r in parse_dump(Path(result['states_file']).read_text(),model_values={'NoValue':None})]
    edges=[r['edge'] for r in rows if r['edge'] is not None]
    assert len(rows)==15 and len(edges)==14
    questions=[e for e in edges if e['command']['operation']==15]
    assert len(questions)==6 and {e['command']['actor'] for e in questions}=={'A','R','U'}
    assert len({json.dumps(e['world'],sort_keys=True) for e in questions})==2


def test_runner_retention_includes_graph_and_preserves_failed_data(tmp_path):
    spec=importlib.util.spec_from_file_location('run_e3_process',ROOT/'scripts/run_e3_process.py')
    runner=importlib.util.module_from_spec(spec);spec.loader.exec_module(runner)
    for successful in (False,True):
        for keep_raw in (False,True):
            out=tmp_path/f'{successful}-{keep_raw}';out.mkdir()
            for name in ('probes','graph'):
                (out/name).mkdir();(out/name/'own-generated-data').write_text('data')
            (out/'report.json').write_text('report')
            runner.cleanup_raw(out,successful=successful,keep_raw=keep_raw)
            assert (out/'report.json').read_text()=='report'
            assert (out/'probes').exists()==(not successful or keep_raw)
            assert (out/'graph').exists()==(not successful or keep_raw)
