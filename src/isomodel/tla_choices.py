"""Stanowe wybory komend E3; wspólna relacja pozostaje w tla_process.

Trace: E3-05-MAPOWANIE §11. Nie jest to pełny dowód S/L ani produktowe CLI.
"""
from copy import deepcopy
import hashlib
from itertools import product
import json
import re

from .tla_process import CANONICAL_IDS, initial_world, prelude, required_evidence
from .tla_impact import value_literal
from .tla_projection import ProjectionError

QUOTES = ('QUOTE-A', 'QUOTE-B', 'none')
CONTRACT_HASH = '6f160cb82c29067430ad742d0786847616b1a4f1f92ab901f20ecb2f0d74c134'


def validate_contract(model):
    """Nie dopuszcza nowych odczytów/skutków bez przeglądu dziedzin.

    Role nie są przypięte: wszystkie trzy są generowane także dla mutanta bramki.
    Instancje produktów/bounds mogą być mniejsze w testach kontrolnych.
    """
    data = {k: model[k] for k in ('item_transitions','question_transitions','release_transitions',
                                 'question_semantics','release_semantics','post_step_effects','helper_effects')}
    for key in ('item_transitions','question_transitions','release_transitions'):
        data[key] = [{f:t[f] for f in ('id','from','to','guard','effects','arguments','target','evidence') if f in t} for t in data[key]]
    if hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest() != CONTRACT_HASH:
        raise ProjectionError('Zmienione reguły: wymagany przegląd dziedziny komend §11; bez domyślnego pokrycia')
    if set(model['actors']) != {'A','R','U'}:
        raise ProjectionError('Zmienione role wymagają przeglądu dziedziny')
    for name,maximum in dict(max_questions=3,max_version=3,max_releases=2).items():
        value=model['test_instance']['bounds'][name]
        if type(value) is not int or not 1<=value<=maximum:
            raise ProjectionError('Granice poza zrecenzowanym profilem: '+name)
    if 'none' in model['test_instance']['items']:
        raise ProjectionError('ID produktu none koliduje ze znacznikiem referencji')


def base_command(index):
    return dict(operation=index, actor='A', item='none', question='none', checks=True, tests=True,
                unambiguous=True, resolution='answered', evidence=True, decision='SIM_DEC',
                quote='SIM_QUOTE', kind='general', blocking=False, about='none',
                requested_transition='none', findings=[], predecessor='none',
                old_dependency='none', new_dependency='none')


def choice_specs(model):
    """Mała deklaracja iloczynów; jej dwa backendy to Python i TLA+."""
    validate_contract(model)
    definitions = [t for k in ('item','question','release') for t in model[k+'_transitions']]
    specs=[]
    for index,t in enumerate(definitions):
        ident=t['id'];domains={'actor':'actors'};fixed={}
        if ident.startswith('T'): domains['item']='items'
        if required_evidence(t): domains['evidence']='bool'
        if ident=='T00': domains['predecessor']='predecessors'
        if ident=='T01': domains['checks']='bool'
        if ident in ('T05','T07'): domains['question']='questions'
        if ident in ('T12','W05'): domains['question']='fresh'
        if ident=='T14': domains.update(old_dependency='items',new_dependency='items')
        if ident in ('P01','P03','P04','P05'): domains['question']='questions'
        if ident=='W01': domains['tests']='bool'
        if ident=='W03': domains['findings']='findings'
        if ident=='W04': domains['quote']='quotes'
        if ident=='W07': domains['item']='items'
        if ident=='P00':
            specs.append((index,domains|{'question':'fresh','blocking':'bool'},fixed))
            specs.append((index,domains|{'question':'fresh','about':'existing_items','requested_transition':'changes'},dict(kind='change',blocking=True)))
        elif ident=='P02':
            specs.append((index,domains|{'question':'general_questions','unambiguous':'bool'},fixed))
            specs.append((index,domains|{'question':'change_questions','unambiguous':'bool','resolution':'answers'},fixed))
        else: specs.append((index,domains,fixed))
    return specs


def command_domains(model, world):
    n=len(world['questions']);limit=model['test_instance']['bounds']['max_questions']
    if n>limit or set(world['questions'])!={f'q{i}' for i in range(1,n+1)}:
        raise ProjectionError('Wymagane kanoniczne q1..qN w granicach badania, bez recyklingu ID')
    return dict(actors=['A','R','U'],items=sorted(world['items']),bool=[False,True],
                predecessors=['none']+sorted(world['items']),questions=sorted(world['questions']),
                fresh=[f'q{n+1}'],quotes=list(QUOTES),
                findings=[[f'q{i}' for i in range(n+1,n+k+1)] for k in range(limit-n+2)],
                existing_items=[i for i,r in world['items'].items() if r['state']!='none'],
                general_questions=[q for q,r in world['questions'].items() if r['kind']=='general'],
                change_questions=[q for q,r in world['questions'].items() if r['kind']=='change'],
                changes=model['question_semantics']['change_operations'],answers=['approved','rejected'])


def commands(model, world, *, specs=None):
    domains=command_domains(model,world)
    for index,fields,fixed in choice_specs(model) if specs is None else specs:
        for values in product(*(domains[d] for d in fields.values())):
            yield base_command(index)|fixed|dict(zip(fields,values))


def boundary_reasons(model,world):
    bounds=model['test_instance']['bounds']
    return {name for name, exceeded in dict(
        max_questions=len(world['questions'])>bounds['max_questions'],
        max_releases=len(world['releases'])>bounds['max_releases'],
        max_version=any(r['version']>bounds['max_version'] for r in world['items'].values())).items() if exceeded}


def classify_ctl(nodes,edges,done,exits,*,complete=True):
    """AG EF na dostarczonym osiągalnym wnętrzu; exits to nieznana kontynuacja."""
    if not complete: raise ValueError('CTL niewykonane: niekompletny graf')
    nodes=set(nodes);done=set(done);exits=set(exits);edges=set(edges)
    if not done|exits <= nodes or any(a not in nodes or b not in nodes for a,b in edges):
        raise ValueError('Odwołanie poza grafem')
    def ancestors(seed):
        found=set(seed)
        while True:
            expanded=found|{a for a,b in edges if b in found}
            if expanded==found: return found
            found=expanded
    win=ancestors(done);unknown=ancestors(exits)-win
    return dict(win=win,unknown=unknown,violation=nodes-win-unknown)


def graph_literal(value,field=None):
    """Kodowanie strukturalne: tylko None migawki/protokołu to model value.

    Zwykłe napisy none/__null__ pozostają tekstem, także w ID i cytacie.
    Opcjonalne referencje mają napis none w swoim polu zgodnie z DSL.
    """
    if value is None:
        if field not in ('snapshot','acceptance'): raise ProjectionError('None poza polem migawki/protokołu')
        return 'NoValue'
    if isinstance(value,dict):
        if not value: return '[emptyKey \\in {} |-> 0]'
        if all(isinstance(k,str) and re.fullmatch(r'[A-Za-z_][A-Za-z_0-9]*',k) for k in value):
            return '['+', '.join(k+' |-> '+graph_literal(v,k) for k,v in sorted(value.items()))+']'
        return '('+' @@ '.join('('+value_literal(k)+' :> '+graph_literal(v,k)+')' for k,v in value.items())+')'
    if isinstance(value,(list,tuple,set)):
        is_set=field in ('scope','depends_on') or isinstance(value,set)
        return ('{' if is_set else '<<')+', '.join(graph_literal(v) for v in (sorted(value) if is_set else value))+('}' if is_set else '>>')
    return value_literal(value,field)


def graph_prelude(model):
    text=prelude(model)
    # Podmiana całych definicji mających zadeklarowany typ, nigdy globalna tekstu danych.
    text=re.sub(r'^InitialWorld == .*$',lambda _: 'InitialWorld == '+graph_literal(initial_world(model)),text,flags=re.M)
    text=re.sub(r'^NormalizeRelease\(r\) == .*$',lambda _: 'NormalizeRelease(r) == [r EXCEPT !.snapshot = NoValue, !.acceptance = NoValue]',text,flags=re.M)
    text=text.replace('EXTENDS Integers, Sequences, FiniteSets, TLC','EXTENDS Integers, Sequences, FiniteSets, TLC\nCONSTANT NoValue')
    return text


def choices_tla(model,*,specs=None):
    specs=choice_specs(model) if specs is None else specs
    maximum=model['test_instance']['bounds']['max_questions']
    domains=dict(actors='{"A","R","U"}',items='DOMAIN w.items',bool='BOOLEAN',
        predecessors='DOMAIN w.items \\cup {"none"}',questions='DOMAIN w.questions',
        fresh='{QuestionNames[Cardinality(DOMAIN w.questions)+1]}',quotes=value_literal(set(QUOTES)),
        findings='{SubSeq(QuestionNames, Cardinality(DOMAIN w.questions)+1, Cardinality(DOMAIN w.questions)+k) : k \\in 0..('+str(maximum)+'-Cardinality(DOMAIN w.questions)+1)}',
        existing_items='{i \\in DOMAIN w.items: w.items[i].state # "none"}',
        general_questions='{q \\in DOMAIN w.questions: w.questions[q].kind = "general"}',
        change_questions='{q \\in DOMAIN w.questions: w.questions[q].kind = "change"}',
        changes='ChangeOperations',answers='{"approved","rejected"}')
    parts=[]
    for index,fields,fixed in specs:
        record=base_command(index)|fixed
        entries=[k+' |-> '+('v_'+k if k in fields else value_literal(v,k)) for k,v in sorted(record.items())]
        parts.append('{['+', '.join(entries)+'] : '+', '.join('v_'+k+' \\in '+domains[d] for k,d in fields.items())+'}')
    return 'QuestionNames == '+value_literal([f'q{i}' for i in range(1,maximum+2)])+'\nCommands(w) == '+'\n \\cup '.join(parts)+'\n'


def render_choices_probe(model,worlds):
    module=graph_prelude(model)+'\n'+choices_tla(model)+'\nSeeds == '+graph_literal(worlds)+'''
VARIABLES case_id, choices
Init == /\\ case_id \\in 1..Len(Seeds) /\\ choices = Commands(Seeds[case_id])
Next == case_id = 0 /\\ UNCHANGED <<case_id,choices>>
====
'''
    return module,'CONSTANT NoValue = NoValue\nINIT Init\nNEXT Next\nCHECK_DEADLOCK FALSE\n'


def render_graph(model):
    validate_contract(model)
    module=graph_prelude(model)+'\n'+choices_tla(model)+r'''
AllBounds(w) == {k \in {"max_questions","max_version","max_releases"}:
 CASE k = "max_questions" -> Cardinality(DOMAIN w.questions) > Bounds.max_questions
 [] k = "max_version" -> \E i \in DOMAIN w.items: w.items[i].version > Bounds.max_version
 [] OTHER -> Cardinality(DOMAIN w.releases) > Bounds.max_releases}
Done(w) == ~w.next_release_required /\ (w.releases[w.current_release].state = "accepted" \/
 (\A i \in DOMAIN w.items: w.items[i].state \in {"superseded","withdrawn"}))
Preserved(a,b) == \A n \in DOMAIN a.releases: a.releases[n].state = "accepted" =>
 IF n \in DOMAIN b.releases THEN b.releases[n] = a.releases[n] ELSE FALSE
EmptyHistory == [verified |-> {}, approved |-> {}, reviewed |-> {}, rejected |-> [k \in {} |-> 0]]
Count(h,k) == IF k \in DOMAIN h.rejected THEN h.rejected[k] ELSE 0
History(h,w,c) == LET key == <<c.item, IF c.item \in DOMAIN w.items THEN w.items[c.item].version ELSE 0>> IN
 [verified |-> h.verified \cup (IF c.operation = 1 THEN {key} ELSE {}),
 approved |-> h.approved \cup (IF c.operation = 2 THEN {key} ELSE {}),
 reviewed |-> h.reviewed \cup (IF c.operation = 22 THEN {w.current_release} ELSE {}),
 rejected |-> IF c.operation = 3 THEN (key :> (Count(h,key)+1)) @@ h.rejected ELSE h.rejected]
HistoryOK(w,h) ==
 /\ (\A i \in DOMAIN w.items: w.items[i].state \in {"approved","baselined"} => <<i,w.items[i].version>> \in h.verified)
 /\ (\A i \in DOMAIN w.items: (w.items[i].state = "baselined" /\ Types[w.items[i].type].requires_approval) => <<i,w.items[i].version>> \in h.approved)
 /\ (\A n \in DOMAIN w.releases: w.releases[n].state = "accepted" => n \in h.reviewed)
 /\ (\A k \in DOMAIN h.rejected: h.rejected[k] <= MAX_REJECTIONS_VALUE)
IndexOK(w) == /\ DOMAIN w.releases \subseteq 1..w.current_release
 /\ w.current_release \in DOMAIN w.releases /\ (\A n \in DOMAIN w.releases: w.releases[n].number=n)
 /\ (w.next_release_required => w.releases[w.current_release].state="accepted")
StepOK(w,h,c,r) == /\ Preserved(w,r.world) /\ HistoryOK(r.world,History(h,w,c)) /\ IndexOK(r.world)
 /\ (c.operation \in {2,3,4,5,6,7,8,9,10,17,18,19,24,25,27} => c.actor="U")
 /\ (\A i \in DOMAIN w.items: r.world.items[i].version >= w.items[i].version)
 /\ DOMAIN w.questions \subseteq DOMAIN r.world.questions
 /\ DOMAIN w.releases \subseteq DOMAIN r.world.releases
VARIABLES world, history, edge
Init == /\ world = InitialWorld /\ history = EmptyHistory /\ edge = NoValue
Choose == /\ edge = NoValue
 /\ \E c \in Commands(world):
      /\ RawEnabled(world,c)
      /\ LET r == RawResult(world,c) IN
           edge' = [command |-> c, world |-> r.world, history |-> History(history,world,c),
                    records |-> r.records, boundary |-> AllBounds(r.world), ok |-> StepOK(world,history,c,r)]
 /\ UNCHANGED <<world,history>>
Commit == /\ edge # NoValue /\ edge.boundary = {}
 /\ world' = edge.world /\ history' = edge.history /\ edge' = NoValue
Next == Choose \/ Commit
Safety == /\ HistoryOK(world,history) /\ IndexOK(world) /\ (IF edge = NoValue THEN TRUE ELSE edge.ok)
====
'''
    module=module.replace('MAX_REJECTIONS_VALUE',str(model['parameters']['MAX_REJECTIONS']))
    config='CONSTANT NoValue = NoValue\nINIT Init\nNEXT Next\nINVARIANT Safety\nCHECK_DEADLOCK FALSE\n'
    return module,config


def graph_key(value,field=None):
    """Stabilna tożsamość wartości z dumpu, także map o kluczach ID/version."""
    if isinstance(value,dict):
        return ('map',tuple(sorted(((graph_key(k),graph_key(v,k)) for k,v in value.items()),key=repr)))
    if isinstance(value,(list,tuple,set)):
        parts=[graph_key(v) for v in value]
        if field in ('scope','depends_on','verified','approved','reviewed','boundary'): parts.sort(key=repr)
        return ('collection',tuple(parts))
    return (type(value).__name__,value)


def done(world):
    return not world['next_release_required'] and (world['releases'][world['current_release']]['state']=='accepted'
        or all(i['state'] in ('superseded','withdrawn') for i in world['items'].values()))


def decode_graph_row(row):
    """TLC drukuje mapę 1..n jako tuple; puste funkcje jako ()."""
    def normalize(value,field=None):
        if isinstance(value,dict): return {k:normalize(v,k) for k,v in value.items()}
        if isinstance(value,list):
            if field=='releases': return {i+1:normalize(v) for i,v in enumerate(value)}
            if field in ('questions','snapshot','rejected') and not value:return {}
            return [normalize(v) for v in value]
        return value
    return normalize(row)


def export_graph(rows,model,*,complete):
    """Wymaga potwierdzonego końca TLC i całego dumpu Choose/Commit.

    Każdy edge-state jest pełną etykietowaną krawędzią. To nie drzewo rodziców.
    """
    if not complete: raise ValueError('Eksport/CTL niewykonane: niekompletny graf')
    rows=[decode_graph_row(r) for r in rows]
    if len({graph_key(r) for r in rows})!=len(rows):raise ValueError('Powtórzone stany dump')
    vertices={graph_key((r['world'],r['history'])):r for r in rows if r['edge'] is None}
    edges=[];pairs=set();exits=set()
    for row in rows:
        edge=row['edge']
        if edge is None:continue
        source=graph_key((row['world'],row['history']))
        target=graph_key((edge['world'],edge['history']))
        if source not in vertices:raise ValueError('Brak źródła krawędzi w eksporcie')
        if edge['boundary']:exits.add(source)
        else:
            if target not in vertices:raise ValueError('Brak celu krawędzi w eksporcie')
            pairs.add((source,target))
        edges.append(dict(source=source,target=target,command=edge['command'],boundary=edge['boundary'],records=edge['records']))
    root=graph_key((initial_world(model),dict(verified=[],approved=[],reviewed=[],rejected={})))
    if root not in vertices:raise ValueError('Brak kanonicznego Init')
    reachable={root}
    while True:
        expanded=reachable|{b for a,b in pairs if a in reachable}
        if expanded==reachable:break
        reachable=expanded
    if reachable!=set(vertices):raise ValueError('Nieosiągalne wierzchołki eksportu')
    return dict(vertices=vertices,edges=edges,ctl=classify_ctl(set(vertices),pairs,
                {k for k,r in vertices.items() if done(r['world'])},exits),exits=len(exits))


def run_graph(model, directory, *, budget_root=None, timeout=300, max_bytes=100*1024*1024):
    """Jedna próba TLC; brak automatycznego ponawiania lub zwiększania budżetu."""
    from pathlib import Path
    import subprocess
    import time
    from .tlc import toolchain_info,classify_output
    if not 0<timeout<=300 or not 0<max_bytes<=100*1024*1024:raise ValueError('Budżet poza §11.6')
    directory=Path(directory).resolve();directory.mkdir(parents=True,exist_ok=False)
    budget_root=Path(budget_root or directory)
    root=Path(__file__).resolve().parents[2]
    pin=json.loads((root/'tools/tla-toolchain.json').read_text())
    info=toolchain_info(pin['java_default'],root/pin['jar_default'])
    module,config=render_graph(model)
    (directory/'Process.tla').write_text(module);(directory/'Process.cfg').write_text(config)
    command=[info['java'],'-XX:+UseParallelGC','-Xmx512m','-cp',info['jar'],'tlc2.TLC',
             '-tool','-workers','1','-fp','0','-seed','1','-config','Process.cfg',
             '-metadir',str(directory/'states'),'-dump',str(directory/'visited'),'Process.tla']
    def size():
        total=0
        for path in budget_root.rglob('*'):
            try:
                if path.is_file():total+=path.stat().st_size
            except FileNotFoundError:pass
        return total
    reason=None;peak=0;started=time.monotonic()
    with (directory/'tlc.log').open('w') as log:
        with subprocess.Popen(command,cwd=directory,stdout=log,stderr=subprocess.STDOUT) as process:
            try:
                while process.poll() is None:
                    peak=max(peak,size())
                    if time.monotonic()-started>=timeout:reason='elapsed_seconds'
                    if peak>max_bytes:reason='raw_bytes'
                    if reason:
                        process.terminate()
                        try:process.wait(timeout=5)
                        except subprocess.TimeoutExpired:process.kill();process.wait()
                        break
                    time.sleep(.25)
            except BaseException:
                process.kill();process.wait();raise
    elapsed=time.monotonic()-started;peak=max(peak,size());output=(directory/'tlc.log').read_text()
    result=classify_output(process.returncode,output)
    if elapsed>timeout:reason=reason or 'elapsed_seconds'
    if peak>max_bytes:reason='raw_bytes'
    if reason:result.update(status='incomplete_resources',reason=reason)
    elif 'OutOfMemoryError' in output or 'Java heap space' in output:
        result.update(status='incomplete_resources',reason='heap_memory')
    # Ostatni rzeczywiście wydrukowany pomiar, bez udawania finalnej wielkości kolejki.
    progress=re.findall(r'([\d,]+) states generated[^\n]*?([\d,]+) distinct states found[^\n]*?([\d,]+) states left',output)
    result['last_observed_counts']=dict(zip(('generated','distinct','queue'),(int(x.replace(',','')) for x in progress[-1]))) if progress else None
    result['counts_final']=result.get('queue_remaining') is not None and result['status']!='incomplete_resources'
    result.update(elapsed_seconds=elapsed,peak_observed_raw_bytes=peak,budget=dict(seconds=timeout,raw_bytes=max_bytes,heap_mib=512),
                  command=command,toolchain=info,module_sha256=hashlib.sha256(module.encode()).hexdigest(),config_sha256=hashlib.sha256(config.encode()).hexdigest(),
                  representation='reviewed_v07_profile',ctl='not_performed',export_complete=False,
                  monitors=['S1','S2','S3','S8','S10','S15','release_index','monotone_bounds'])
    if result['status']=='passed':
        from .tla_impact_graph import parse_dump
        try:
            rows=parse_dump((directory/'visited.dump').read_text(),model_values={'NoValue':None})
            if len(rows)!=result['distinct_states']:raise ValueError('Liczba stanów dump niezgodna z TLC')
            graph=export_graph(rows,model,complete=True)
            result.update(status='interior_complete',export_complete=True,vertices=len(graph['vertices']),
                          labelled_edges=len(graph['edges']),exit_sources=graph['exits'],
                          ctl={k:len(v) for k,v in graph['ctl'].items()})
        except (OSError,ValueError,TypeError) as error:
            result.update(status='tool_error',reason='Niekompletny eksport: '+str(error))
    (directory/'result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    return result
