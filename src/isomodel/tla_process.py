"""E3.5: pełna relacja krokowa YAML → TLA+, bez wykonawcy E2.

Reuse: parser i kompilator wyrażeń E3.4. Graf, zakres i historia są dynamiczne.
Próby nie są pełną eksploracją; bounds oznaczają granicę, nie odmowę akcji.
"""
from copy import deepcopy
import re

from .tla_impact import (Compiler as ImpactCompiler, ITEM_FIELDS, QUESTION_FIELDS,
                         QUESTION_PROSE, RELEASE_PROSE, HELPER, EVIDENCE,
                         value_literal, _set, _validate_world)
from .tla_projection import ProjectionError

CANONICAL_IDS = tuple(f'T{i:02}' for i in range(15)) + tuple(f'P{i:02}' for i in range(6)) + tuple(f'W{i:02}' for i in range(1, 8))


def validate_schema(model):
    schemas = {
        'item_variables': dict(state='item_states', version='int', rejections='0..MAX_REJECTIONS', suspect='bool', depends_on='item_id_set', predecessor='optional_item_id'),
        'question_variables': dict(state='question_states', blocking='bool', age='int', kind='enum', about='optional_item_id', about_version='optional_int', requested_transition='optional_transition_id', resolution='enum', consumed='bool'),
        'release_variables': dict(number='positive_int', state='release_states', scope='item_id_set', snapshot='item_snapshot', acceptance='acceptance_record'),
        'release_control_variables': dict(releases='map[positive_int, release_variables]', current_release='positive_int', next_release_required='bool'),
    }
    for section, fields in schemas.items():
        if set(model[section]) != set(fields): raise ProjectionError('Nieobsługiwany schemat '+section)
        for name, typ in fields.items():
            var=model[section][name]
            if var.get('type') != typ or set(var)-{'type','initial','values','description'}:
                raise ProjectionError('Nieobsługiwana deklaracja '+section+'.'+name)
            if typ=='bool' and 'initial' in var and type(var['initial']) is not bool:
                raise ProjectionError('Niepoprawna inicjalizacja bool')
    qvars=model['question_variables']
    for name,initial in dict(state='none',kind='general',about='none',about_version='none',requested_transition='none').items():
        if qvars[name].get('initial')!=initial: raise ProjectionError('Nieobsługiwana inicjalizacja question.'+name)
    if any('initial' in qvars[k] for k in ('age','blocking')): raise ProjectionError('Age/blocking wymagają danych zgłoszenia')
    if set(qvars['kind']['values'])!={'general','change'} or set(qvars['resolution']['values'])!={'none','approved','rejected','answered'}:
        raise ProjectionError('Nieobsługiwana dziedzina pytań')
    if any(model['release_variables'][k]['initial']!='none' for k in ('snapshot','acceptance')):
        raise ProjectionError('Nieobsługiwana inicjalizacja migawki/protokołu')
    for value in model['item_types'].values():
        if type(value['requires_approval']) is not bool or not isinstance(value['depends_on'],list) or not set(value['depends_on'])<=model['item_types'].keys():
            raise ProjectionError('Niepoprawna deklaracja typu produktu')


def initial_world(model):
    """Inicjalizacja z deklaracji danych; nie wywołuje E2."""
    validate_schema(model)
    items = {}
    for ident, definition in model['test_instance']['items'].items():
        record = deepcopy(definition) | {'id': ident}
        for key, variable in model['item_variables'].items():
            if 'initial' not in variable:
                raise ProjectionError('Brak inicjalizacji produktu')
            value = variable['initial']
            if value == 'test_instance.items[e.id].depends_on':
                value = definition['depends_on']
            record[key] = deepcopy(value)
        items[ident] = record
    release = {}
    for key, var in model['release_variables'].items():
        value = var.get('initial')
        if value == 'test_instance.release_scope': value = model['test_instance']['release_scope']
        elif value == 'none': value = None
        elif isinstance(value, str) and value not in model['release_states']:
            raise ProjectionError('Nieobsługiwana inicjalizacja wydania')
        release[key] = deepcopy(value)
    controls = model['release_control_variables']
    if (controls['releases']['initial'] != '{1: initial release_variables}' or
            controls['current_release']['initial'] != 1 or release['number'] != 1):
        raise ProjectionError('Nieobsługiwana inicjalizacja historii')
    result = dict(items=items, questions={}, releases={1: release}, current_release=1,
                  next_release_required=controls['next_release_required']['initial'])
    _validate_world(model, result)
    return result


class ProcessCompiler(ImpactCompiler):
    def __init__(self, model):
        self.model = model
        self.seed = initial_world(model)
        self.transitions = [(k,t) for k in ('item','question','release') for t in model[k+'_transitions']]
        self.ids = [t['id'] for _,t in self.transitions]
        if len(self.ids) != 28 or len(set(self.ids)) != 28:
            raise ProjectionError('Wymagane pełne 28 różnych przejść')
        if set(model['item_variables']) != set(ITEM_FIELDS)-{'id','type'} or set(model['question_variables']) != set(QUESTION_FIELDS)-{'id'}:
            raise ProjectionError('Nieobsługiwany schemat produktu lub pytania')
        if model.get('helper_effects') != {'invalidate_release(e)': HELPER}:
            raise ProjectionError('Nieobsługiwana semantyka helper')
        renamed = dict(zip(CANONICAL_IDS, self.ids))
        pattern = re.compile(r'\b('+'|'.join(CANONICAL_IDS)+r')\b')
        for section, prose in [('question_semantics', QUESTION_PROSE), ('release_semantics', RELEASE_PROSE)]:
            if set(model[section]) != set(prose) | ({'change_operations','authorized_change'} if section=='question_semantics' else set()):
                raise ProjectionError('Nieznane pola '+section)
            for field, expected in prose.items():
                if model[section][field] != pattern.sub(lambda m: renamed[m[0]], expected):
                    raise ProjectionError('Nieobsługiwana semantyka '+section+'.'+field)
        for kind,t in self.transitions:
            if set(t)-{'id','name','from','to','actor','guard','effects','evidence','description','iso','arguments','target','interpretation'}:
                raise ProjectionError('Nieobsługiwane metadane przejścia')
            if t.get('target') not in (None,'new_release') or (t.get('target') and kind != 'release'):
                raise ProjectionError('Nieobsługiwany target')
            actors = t['actor'] if isinstance(t['actor'],list) else [t['actor']]
            if not actors or any(a not in model['actors'] for a in actors): raise ProjectionError('Nieznany aktor')
            if not t['from'] or not set(t['from']) <= set(model[kind+'_states'])|{'none'} or t['to'] not in set(model[kind+'_states'])|{'='}:
                raise ProjectionError('Nieznany stan')
            if t.get('evidence') not in EVIDENCE | {None,'wpis agenta: element, stara i nowa zależność oraz odwołanie do przeglądu'}:
                raise ProjectionError('Nieobsługiwany dowód')
            for field,arg in t.get('arguments',{}).items():
                if set(arg)-{'bind','type','default'} or arg.get('type') not in ('item','optional_item_id'):
                    raise ProjectionError('Nieobsługiwany argument')
                if not re.fullmatch(r'[a-z_]+',field) or not re.fullmatch(r'[a-z_]+',arg.get('bind','')):
                    raise ProjectionError('Niepoprawna nazwa argumentu')
                if 'default' in arg and not(arg['type']=='optional_item_id' and arg['default']=='none'):
                    raise ProjectionError('Nieobsługiwana wartość domyślna')
        self.current_transition = None
        self.locals = {}

    def dependent_ids(self, world, ident):
        return f'Dependents({world}, {ident})'

    def expression(self, text, world, kind, transition, *, bound=None, new='{}', expected=None):
        bindings = {name:(value_literal(name),'str') for name in self.model['item_types']}
        bindings['tests_ok'] = ('c.tests','bool')
        bindings.update(self.locals)
        t = next((t for _,t in self.transitions if t['id']==transition), {})
        for field,arg in t.get('arguments',{}).items():
            bindings[arg['bind']] = (f'{world}.items[c.{field}]','item') if arg['type']=='item' else (f'c.{field}','str')
        if kind=='release':
            for field,typ in {'state':'str','number':'int','scope':'set','snapshot':'any','acceptance':'any'}.items():
                bindings[field] = (f'{world}.releases[{world}.current_release].{field}',typ)
        return super().expression(text,world,kind,transition,bound=bindings | (bound or {}),new=new,expected=expected)

    def extra_call(self, name, args, world):
        if name in ('dependency_types_ok','acyclic_dependencies') and [t for _,t in args]==['item','set']:
            helper = 'TypesOK' if name=='dependency_types_ok' else 'AcyclicAfter'
            return f'{helper}({world}, ({args[0][0]}).id, {args[1][0]})','bool'
        if name=='snapshot' and [t for _,t in args]==['set']:
            return f'Snapshot({world}, {args[0][0]})','any'
        return super().extra_call(name,args,world)

    def record_expression(self,node,visit,bindings):
        values = [(key,visit(value,bindings)[0]) for key,value in node[1]]
        return '['+', '.join(key+' |-> '+value for key,value in values)+']','any'

    def effect(self,text,world,records,kind,tid,new='{}'):
        expr=lambda source,typ=None:self.expression(source,world,kind,tid,new=new,expected=typ)
        match=re.fullmatch(r'forall d in (dependents|pre_dependents)\(e\): d\.([a-z_]+) := (.+)',text)
        if match and kind=='item':
            field=match[2]
            if field not in ('version','rejections','suspect'): raise ProjectionError('Nieobsługiwany skutek zależnych')
            source='w' if match[1]=='pre_dependents' else world
            return f'[{world} EXCEPT !.items = [z \\in DOMAIN {world}.items |-> IF z \\in Dependents({source}, c.item) THEN [{world}.items[z] EXCEPT !.{field} = {expr(match[3],ITEM_FIELDS[field])}] ELSE {world}.items[z]]]',records
        if text=='record DEC with user quote' and kind=='question':
            w,r=super().effect(text,world,records,kind,tid,new)
            return w,r.replace('"SIM_DEC"','c.decision').replace('"SIM_QUOTE"','c.quote')
        match=re.fullmatch(r'releases\[(.+)\] := (.+)',text)
        if match and kind=='release':
            index=expr(match[1],'int');record=expr(match[2])
            return f'[{world} EXCEPT !.releases = (@ @@ ({index} :> NormalizeRelease({record})))]',records
        match=re.fullmatch(r'([a-z_.]+)\s*:=\s*(.+)',text)
        if match:
            target,source=match.groups()
            if kind=='item' and target in ('predecessor','depends_on'):
                return f'[{world} EXCEPT !.items[c.item].{target} = {expr(source,ITEM_FIELDS[target])}]',records
            if kind=='release' and target in ('current_release','next_release_required'):
                return f'[{world} EXCEPT !.{target} = {expr(source,"int" if target=="current_release" else "bool")}]',records
            if kind=='release' and target.startswith('release.'):
                field=target.split('.')[1]
                if field not in ('scope','snapshot','acceptance','state'): raise ProjectionError('Nieznane pole wydania')
                value=f'[number |-> {world}.releases[{world}.current_release].number, quote |-> c.quote]' if source=='record acceptance with release.number and user quote' else expr(source)
                return f'[{world} EXCEPT !.releases[{world}.current_release].{field} = {value}]',records
        return super().effect(text,world,records,kind,tid,new)

    def action(self,index,kind,t):
        """From/guard/actor/effects z danych; żadnego dispatch po Txx/Wxx."""
        self.locals={}
        tid=t['id'];is_new=t.get('target')=='new_release'
        subject=f'w.items[c.item]' if kind=='item' else 'Question(w,c)' if kind=='question' else 'w.releases[w.current_release]'
        actors=t['actor'] if isinstance(t['actor'],list) else [t['actor']]
        valid=[]
        if kind=='item': valid.append('c.item \\in DOMAIN w.items')
        for field,arg in t.get('arguments',{}).items():
            valid.append(f'(c.{field} \\in DOMAIN w.items'+(f' \\/ c.{field} = "none"' if arg['type']=='optional_item_id' else '')+')')
        if kind=='question' and 'none' not in t['from']: valid.append('c.question \\in DOMAIN w.questions')
        if 'authorized_change(' in t['guard'] or any(e.startswith('q.') for e in t['effects']): valid.append('c.question \\in DOMAIN w.questions')
        if any(e.startswith('create question(') for e in t['effects']): valid.append('c.question \\notin DOMAIN w.questions')
        guard=self.expression(t['guard'],'w',kind,tid,expected='bool')
        # q nowego P00 nie istnieje jeszcze w mapie: guard czyta rekord wstępny.
        if kind=='question': guard=guard.replace('w.questions[c.question]','Question(w,c)')
        reason=f'IF c.actor \\notin {_set(actors)} THEN "actor" ELSE '
        if not is_new: reason+='IF w.next_release_required THEN "pending_release" ELSE '
        if valid: reason+='IF ~('+ ' /\\ '.join(valid)+') THEN "input" ELSE '
        reason+=f'IF {subject}.state \\notin {_set(t["from"])} THEN "state" ELSE IF ~({guard}) THEN "guard" ELSE IF ~c.evidence THEN "evidence" ELSE ""'
        defs=[f'BaseReason{index}(w,c) == {reason}']
        initial='w'
        if kind=='question': initial='[w EXCEPT !.questions = (@ @@ (c.question :> Question(w,c)))]'
        if t['to']!='=' and not is_new:
            path='.items[c.item]' if kind=='item' else '.questions[c.question]' if kind=='question' else '.releases[w.current_release]'
            initial=f'[{initial} EXCEPT !{path}.state = {value_literal(t["to"])}]'
        lets=[f's0 == {initial}','r0 == <<>>','error0 == ""'];step=0
        for effect in t['effects']:
            match=re.fullmatch(r'(for each finding: )?([A-Za-z_][A-Za-z_0-9]*) raise \(blocking = (true|false)\)',effect)
            if match and kind=='release':
                other=self.ids.index(match[2]);otherkind,otherdef=self.transitions[other]
                if otherkind!='question' or otherdef['from']!=[self.model['question_variables']['state']['initial']]: raise ProjectionError('Zgłoszenie wymaga reguły tworzenia')
                helper=f'Raise{index}_{step}'
                blocking=match[3].upper()
                cmd=f'[c EXCEPT !.operation = {other}, !.question = ids[k], !.item = "none", !.kind = "general", !.about = "none", !.requested_transition = "none", !.blocking = {blocking}, !.evidence = {"FALSE" if required_evidence(otherdef) else "TRUE"}]'
                defs.extend([f'RECURSIVE {helper}(_,_,_,_)',f'{helper}(w,c,ids,k) == IF k > Len(ids) THEN [world |-> w, records |-> <<>>, code |-> ""] ELSE LET nc == {cmd} reason == Reason{other}(w,nc) IN IF reason # "" THEN [world |-> w, records |-> <<>>, code |-> reason] ELSE LET one == Result{other}(w,nc) tail == {helper}(one.world,c,ids,k+1) IN [world |-> tail.world, records |-> one.records \\o tail.records, code |-> tail.code]'])
                ids='c.findings' if match[1] else '<<c.question>>'
                call=f'{helper}(s{step},c,{ids},1)'
                lets.append(f'nested{step} == {call}')
                w,r,code=f'nested{step}.world',f'r{step} \\o nested{step}.records',f'nested{step}.code'
            elif re.fullmatch(r'n\s*:=.*',effect) and kind=='release':
                value=self.expression(effect.split(':=',1)[1].strip(),f's{step}',kind,tid,expected='int')
                lets.append('local_n == '+value);self.locals['n']=('local_n','int')
                continue
            else:
                w,r=self.effect(effect,f's{step}',f'r{step}',kind,tid)
                code=f'error{step}'
            old=step;step+=1
            lets.extend([f's{step} == IF error{old} = "" THEN {w} ELSE s{old}',f'r{step} == IF error{old} = "" THEN {r} ELSE r{old}',f'error{step} == IF error{old} = "" THEN {code} ELSE error{old}'])
        lets.append(f'newSuspect == {{s{step}.items[z] : z \\in {{i \\in DOMAIN w.items: s{step}.items[i].suspect /\\ ~w.items[i].suspect}}}}')
        for observer in self.model['post_step_effects']:
            if set(observer)-{'id','guard','effects','description'}: raise ProjectionError('Nieznane metadane obserwatora')
            condition=self.expression(observer['guard'],f's{step}',kind,tid,new='newSuspect',expected='bool')
            lets.append(f'observer{step} == {condition}');condition=f'observer{step}'
            for effect in observer['effects']:
                w,r=self.effect(effect,f's{step}',f'r{step}','observer',tid,new='newSuspect')
                old=step;step+=1
                lets.extend([f's{step} == IF {condition} /\\ error{old} = "" THEN {w} ELSE s{old}',f'r{step} == {r}',f'error{step} == error{old}'])
        defs.extend([f'Eval{index}(w,c) == LET '+'\n    '.join(lets)+f'\n IN [world |-> s{step}, records |-> r{step}, code |-> error{step}]',
                     f'Reason{index}(w,c) == IF BaseReason{index}(w,c) # "" THEN BaseReason{index}(w,c) ELSE Eval{index}(w,c).code',
                     f'Result{index}(w,c) == LET out == Eval{index}(w,c) IN [world |-> out.world, records |-> out.records]'])
        return '\n'.join(defs)


def required_evidence(t):
    required=set()
    desc=t.get('evidence')
    if desc=='DEC z cytatem użytkownika': required|={'decision','quote'}
    elif desc=='commit lub tag na polecenie użytkownika': required|={'reference','quote'}
    elif desc: required|={'decision','reference'}
    if 'record DEC with user quote' in t['effects']: required|={'decision','quote'}
    if any('record acceptance' in e for e in t['effects']): required.add('quote')
    return required


def normalize_command(model,world,event,inputs=None):
    """Adapter jawnych danych. Nie ocenia guardów ani nie wylicza następników."""
    transitions=[(k,t) for k in ('item','question','release') for t in model[k+'_transitions']]
    if not isinstance(event,dict): raise ProjectionError('Niepoprawne zdarzenie')
    matches=[(i,k,t) for i,(k,t) in enumerate(transitions) if t['id']==event.get('transition')]
    if len(matches)!=1: raise ProjectionError('Nieznane przejście')
    index,kind,t=matches[0]
    inp={} if inputs is None else inputs;local=event.get('inputs',{})
    for data in (inp,local):
        if not isinstance(data,dict) or set(data)-{'checks_ok','tests_ok','unambiguous_answer','resolution'}: raise ProjectionError('Niepoprawne dane wejściowe')
    inp=inp|local
    allowed={'transition','actor','item','question','attributes','evidence','inputs'}|set(t.get('arguments',{}))
    if any(e.startswith('for each finding: ') for e in t['effects']): allowed.add('findings')
    if set(event)-allowed: raise ProjectionError('Nieznane pola zdarzenia')
    uses_question='authorized_change(' in t['guard'] or any(e.startswith('q.') for e in t['effects'])
    creates_question=any(e.startswith('create question(') for e in t['effects'])
    raises_question=any(re.fullmatch(r'[A-Za-z_][A-Za-z_0-9]* raise \(blocking = (true|false)\)',e) for e in t['effects'])
    if kind!='question' and 'attributes' in event: raise ProjectionError('Atrybuty poza pytaniem')
    if kind=='question' and 'item' in event: raise ProjectionError('Element w przejściu pytania')
    if kind=='release' and 'item' in event and 'item' not in t.get('arguments',{}): raise ProjectionError('Element poza argumentami wydania')
    if kind!='question' and 'question' in event and not (uses_question or creates_question or raises_question): raise ProjectionError('Pytanie poza operacją pytania')
    if kind=='question' or uses_question or creates_question or raises_question:
        if not isinstance(event.get('question'),str) or not event['question'].strip(): raise ProjectionError('Brak ID pytania')
    if uses_question and event['question'] not in world['questions']: raise ProjectionError('Brak istniejącej zgody')
    if (creates_question or raises_question) and event['question'] in world['questions']: raise ProjectionError('Wymagane nowe ID pytania')
    if kind=='question' and event['question'] in world['questions'] and 'attributes' in event: raise ProjectionError('Atrybuty istniejącego pytania')
    if any(e.startswith('for each finding: ') for e in t['effects']) and 'findings' not in event: raise ProjectionError('Brak listy uwag')
    evidence=event.get('evidence');required=required_evidence(t)
    evidence_ok=not required and evidence is None
    if isinstance(evidence,dict):
        evidence_ok=evidence.get('simulation') is True and not(set(evidence)-{'simulation','decision','reference','quote'}) and all(isinstance(evidence.get(f),str) and evidence[f].strip() for f in required)
    command=dict(operation=index,actor=event.get('actor') if isinstance(event.get('actor'),str) else '__invalid_actor__',item=event.get('item','none'),question=event.get('question','none'),checks=True,tests=inp.get('tests_ok',True),unambiguous=inp.get('unambiguous_answer',True),resolution=inp.get('resolution','answered'),evidence=bool(evidence_ok),decision=(evidence or {}).get('decision','') if isinstance(evidence,dict) else '',quote=(evidence or {}).get('quote','') if isinstance(evidence,dict) else '',kind='general',blocking=False,about='none',requested_transition='none',findings=event.get('findings',[]))
    for _,definition in transitions:
        for field,arg in definition.get('arguments',{}).items(): command.setdefault(field,arg.get('default','none'))
    for field,arg in t.get('arguments',{}).items():
        if field not in event and 'default' not in arg: raise ProjectionError('Brak argumentu '+field)
        command[field]=event.get(field,arg.get('default'))
        value=command[field]
        if not isinstance(value,str) or (value not in world['items'] and not(arg['type']=='optional_item_id' and value=='none')): raise ProjectionError('Niepoprawny argument '+field)
    if kind=='item':
        if command['item'] not in world['items']: raise ProjectionError('Nieznany element')
        if 'checks_ok(' in t['guard']:
            checks=inp.get('checks_ok',{})
            if not isinstance(checks,dict) or command['item'] not in checks: raise ProjectionError('Brak checks_ok')
            command['checks']=checks[command['item']]
    if 'tests_ok' in t['guard'] and 'tests_ok' not in inp: raise ProjectionError('Brak tests_ok')
    if 'unambiguous_answer' in t['guard'] and 'unambiguous_answer' not in inp: raise ProjectionError('Brak unambiguous_answer')
    if any(type(command[f]) is not bool for f in ('checks','tests','unambiguous')): raise ProjectionError('Wejścia logiczne wymagają bool')
    attributes=event.get('attributes',{})
    if not isinstance(attributes,dict) or set(attributes)-{'kind','blocking','about','requested_transition'}: raise ProjectionError('Nieznane atrybuty pytania')
    if attributes:
        if kind!='question': raise ProjectionError('Atrybuty poza zgłoszeniem')
        command.update(attributes)
    if kind=='question' and command['question'] not in world['questions']:
        if 'none' not in t['from'] or 'blocking' not in attributes: raise ProjectionError('Brak wcześniejszego pytania lub blocking')
        if type(command['blocking']) is not bool: raise ProjectionError('blocking wymaga bool')
        if command['kind']=='change':
            if command['about'] not in world['items'] or world['items'][command['about']]['state']=='none' or command['requested_transition'] not in model['question_semantics']['change_operations'] or not command['blocking']: raise ProjectionError('Niepoprawny wniosek zmiany')
        elif command['kind']!='general' or 'about' in attributes or 'requested_transition' in attributes: raise ProjectionError('Niepoprawny rodzaj/powiązanie pytania')
    if 'answer_resolution(' in ' '.join(t['effects']):
        q=world['questions'].get(command['question'])
        if q and q['kind']=='general' and command['resolution'] is None: command['resolution']='answered'
        if q and ((q['kind']=='general' and command['resolution']!='answered') or (q['kind']=='change' and command['resolution'] not in ('approved','rejected'))): raise ProjectionError('Niepoprawne rozstrzygnięcie')
    for field in ('item','question'):
        if not isinstance(command[field],str) or not command[field].strip(): raise ProjectionError('Niepoprawne ID/rola')
    findings=command['findings']
    if not isinstance(findings,list) or any(not isinstance(q,str) or not q.strip() for q in findings) or len(set(findings))!=len(findings) or any(q in world['questions'] for q in findings): raise ProjectionError('Niepoprawne uwagi')
    value_literal(command)
    return command


def prelude(model):
    compiler=ProcessCompiler(model)
    none=dict(id='none',type='none',state='none',version=0,rejections=0,suspect=False,depends_on=[],predecessor='none')
    qinitial={k:v['initial'] for k,v in model['question_variables'].items() if 'initial' in v and k not in {'kind','about','about_version','requested_transition'}}
    snapshot='['+', '.join(k+' |-> w.items[i].'+k for k in sorted(set(ITEM_FIELDS)-{'id'}))+']'
    definitions=['---- MODULE Process ----','EXTENDS Integers, Sequences, FiniteSets, TLC',
        'InitialWorld == '+value_literal(compiler.seed),
        'Types == '+value_literal({k:{'requires_approval':v['requires_approval'],'depends_on':v['depends_on']} for k,v in model['item_types'].items()}),
        'ChangeOperations == '+_set(model['question_semantics']['change_operations']),
        'NoneItem == '+value_literal(none),
        'Lookup(w,id) == IF id = "none" THEN NoneItem ELSE w.items[id]',
        'NextAge(w) == IF DOMAIN w.questions = {} THEN 1 ELSE 1 + (CHOOSE n \\in {w.questions[q].age : q \\in DOMAIN w.questions}: \\A q \\in DOMAIN w.questions: w.questions[q].age <= n)',
        'Question(w,c) == IF c.question \\in DOMAIN w.questions THEN w.questions[c.question] ELSE '+value_literal(qinitial)+' @@ [id |-> c.question, blocking |-> c.blocking, age |-> NextAge(w), kind |-> c.kind, about |-> c.about, about_version |-> IF c.kind = "change" THEN w.items[c.about].version ELSE "none", requested_transition |-> c.requested_transition]',
        'SelectQuestion(w,state,newest) == LET qs == {w.questions[z] : z \\in {i \\in DOMAIN w.questions: w.questions[i].state = state}} IN IF qs = {} THEN "__null__" ELSE CHOOSE q \\in qs: \\A p \\in qs: (q.blocking \\/ ~p.blocking) /\\ ((q.blocking = p.blocking) => (IF newest THEN q.age >= p.age ELSE q.age <= p.age))',
        'RECURSIVE Reach(_,_,_)',
        'Reach(w,id,n) == IF n = 0 THEN {} ELSE LET prev == Reach(w,id,n-1) IN prev \\cup {i \\in DOMAIN w.items: id \\in w.items[i].depends_on \\/ \\E d \\in w.items[i].depends_on: d \\in prev}',
        'Dependents(w,id) == Reach(w,id,Cardinality(DOMAIN w.items)) \\ {id}',
        'TypesOK(w,id,ids) == /\\ ids \\subseteq DOMAIN w.items /\\ {w.items[i].type : i \\in ids} = Types[w.items[id].type].depends_on',
        'AcyclicAfter(w,id,ids) == LET candidate == [w EXCEPT !.items[id].depends_on = ids] IN \\A i \\in DOMAIN w.items: i \\notin Reach(candidate,i,Cardinality(DOMAIN w.items))',
        'Snapshot(w,scope) == [i \\in scope |-> '+snapshot+']',
        'NormalizeRelease(r) == [r EXCEPT !.snapshot = IF @ = "none" THEN "__null__" ELSE @, !.acceptance = IF @ = "none" THEN "__null__" ELSE @]',
        'Invalidate(w,id) == LET r == w.releases[w.current_release] IN IF id \\notin r.scope THEN w ELSE IF r.state \\in {"ready", "reviewed"} THEN [w EXCEPT !.releases[w.current_release].state = "in_preparation"] ELSE IF r.state = "accepted" THEN [w EXCEPT !.next_release_required = TRUE] ELSE w']
    # Zgłoszenia z W03/W05 wywołują regułę pytania, więc definicje pytań poprzedzają wydania.
    order=sorted(range(28),key=lambda i: {'question':0,'item':1,'release':2}[compiler.transitions[i][0]])
    definitions.extend(compiler.action(i,*compiler.transitions[i]) for i in order)
    definitions.extend(['RawReason(w,c) == CASE '+'\n [] '.join(f'c.operation = {i} -> Reason{i}(w,c)' for i in range(28))+'\n [] OTHER -> "input"',
                        'RawEnabled(w,c) == RawReason(w,c) = ""',
                        'RawResult(w,c) == CASE '+'\n [] '.join(f'c.operation = {i} -> Result{i}(w,c)' for i in range(28)),
                        'Bounds == '+value_literal(model['test_instance']['bounds']),
                        'Boundary(w) == IF \\E i \\in DOMAIN w.items: w.items[i].version > Bounds.max_version THEN "max_version" ELSE IF Cardinality(DOMAIN w.releases) > Bounds.max_releases THEN "max_releases" ELSE IF Cardinality(DOMAIN w.questions) > Bounds.max_questions THEN "max_questions" ELSE ""'])
    return '\n'.join(definitions)


def render_probes(model,cases):
    if not cases: raise ProjectionError('Wymagane przypadki')
    commands=[];expected=[];reasons=[];boundaries=[]
    for case in cases:
        _validate_world(model,case['before'])
        commands.append(normalize_command(model,case['before'],case['event'],case.get('inputs',{})))
        result=case['expected']
        boundaries.append(result.get('code') if result.get('outcome')=='boundary' else 'unchecked')
        if 'outcome' in result:
            reasons.append('' if result['outcome'] in ('accepted','boundary') else ('state' if result['code']=='from' else result['code']))
            expected.append(dict(world=result['after'],records=result['records']))
        else:
            reasons.append('');expected.append(result)
    definitions=[prelude(model),'Before == '+value_literal([c['before'] for c in cases]),
        'Commands == '+value_literal(commands),'ExpectedReason == '+value_literal(reasons),'ExpectedResult == '+value_literal(expected),'ExpectedBoundary == '+value_literal(boundaries),
        'VARIABLES case_id, phase, world, records',
        f'Init == \\E i \\in 1..{len(cases)}: /\\ case_id = i /\\ phase = 0 /\\ world = Before[i] /\\ records = <<>>',
        'Next == /\\ phase = 0 /\\ RawEnabled(world,Commands[case_id])',
        "        /\\ LET result == RawResult(world,Commands[case_id]) IN /\\ world' = result.world /\\ records' = result.records",
        "        /\\ phase' = 1 /\\ UNCHANGED case_id",
        'Availability == (phase = 0) => (RawReason(world,Commands[case_id]) = ExpectedReason[case_id])',
        'Successor == (phase = 1) => ([world |-> world, records |-> records] = ExpectedResult[case_id])',
        'BoundaryMatches == (phase = 1 /\\ ExpectedBoundary[case_id] # "unchecked") => (Boundary(world) = ExpectedBoundary[case_id])','====','']
    return '\n'.join(definitions),'INIT Init\nNEXT Next\nINVARIANT Availability\nINVARIANT Successor\nINVARIANT BoundaryMatches\nCHECK_DEADLOCK FALSE\n'


def render_traces(model, traces, invariants=None):
    """Sekwencje rzeczywistych następników od Init, bez wstrzykiwania stanów."""
    if not traces or any(not trace for trace in traces): raise ProjectionError('Wymagane niepuste ślady')
    commands=[];worlds=[];records=[]
    for trace in traces:
        commands.append([normalize_command(model,c['before'],c['event'],c.get('inputs',{})) for c in trace])
        worlds.append([c['expected']['after'] for c in trace])
        records.append([c['expected']['records'] for c in trace])
    module=[prelude(model),
            'Count(counts,key) == IF key \\in DOMAIN counts THEN counts[key] ELSE 0',
            'Commands == '+value_literal(commands),'ExpectedWorlds == '+value_literal(worlds),'ExpectedRecords == '+value_literal(records),
            'VARIABLES trace_id, step, world, records, verified, approved, reviewed, rejections, accepted_unchanged',
            f'Init == \\E i \\in 1..{len(traces)}: /\\ trace_id = i /\\ step = 0 /\\ world = InitialWorld /\\ records = <<>> /\\ verified = {{}} /\\ approved = {{}} /\\ reviewed = {{}} /\\ rejections = [k \\in {{}} |-> 0] /\\ accepted_unchanged = TRUE',
            'Next == /\\ step < Len(Commands[trace_id]) /\\ RawEnabled(world,Commands[trace_id][step+1])',
            " /\\ LET out == RawResult(world,Commands[trace_id][step+1]) IN /\\ world' = out.world /\\ records' = out.records",
            " /\\ step' = step+1 /\\ UNCHANGED trace_id",
            " /\\ LET c == Commands[trace_id][step+1] IN /\\ verified' = (IF c.operation = 1 THEN verified \\cup {<<c.item,world.items[c.item].version>>} ELSE verified)",
            "       /\\ approved' = (IF c.operation = 2 THEN approved \\cup {<<c.item,world.items[c.item].version>>} ELSE approved)",
            "       /\\ reviewed' = (IF c.operation = 22 THEN reviewed \\cup {world.current_release} ELSE reviewed)",
            "       /\\ rejections' = (IF c.operation = 3 THEN (<<c.item,world.items[c.item].version>> :> (1+Count(rejections,<<c.item,world.items[c.item].version>>))) @@ rejections ELSE rejections)",
            " /\\ accepted_unchanged' = (\\A n \\in DOMAIN world.releases: world.releases[n].state = \"accepted\" => (n \\in DOMAIN world'.releases /\\ world'.releases[n] = world.releases[n]))",
            'VerifiedHistory == \\A i \\in DOMAIN world.items: world.items[i].state \\in {"approved","baselined"} => <<i,world.items[i].version>> \\in verified',
            'ApprovedHistory == \\A i \\in DOMAIN world.items: (world.items[i].state = "baselined" /\\ Types[world.items[i].type].requires_approval) => <<i,world.items[i].version>> \\in approved',
            'ReviewedHistory == \\A n \\in DOMAIN world.releases: world.releases[n].state = "accepted" => n \\in reviewed',
            'RejectionBudget == \\A key \\in DOMAIN rejections: rejections[key] <= '+str(model['parameters']['MAX_REJECTIONS']),
            'AcceptedImmutable == accepted_unchanged',
            'Availability == (step < Len(Commands[trace_id])) => RawEnabled(world,Commands[trace_id][step+1])',
            'Successor == (step > 0) => (world = ExpectedWorlds[trace_id][step] /\\ records = ExpectedRecords[trace_id][step])','====','']
    names = invariants if invariants is not None else ('Availability','Successor','VerifiedHistory','ApprovedHistory','ReviewedHistory','RejectionBudget','AcceptedImmutable')
    return '\n'.join(module),'INIT Init\nNEXT Next\n'+''.join('INVARIANT '+name+'\n' for name in names)+'CHECK_DEADLOCK FALSE\n'


def preservation_predicates(model):
    """Predykaty wartości z normalizowaną zewnętrzną strukturą świata.

    Nie ograniczają liczby wersji/pytań/wydań ani nie zakładają własności S.
    """
    ids=set(model['test_instance']['items'])
    item_types=_set(model['item_types']);states=_set(set(model['item_states'])|{'none'})
    fields=f'type : {item_types}, state : {states}, version : Int, rejections : 0..{model["parameters"]["MAX_REJECTIONS"]}, suspect : BOOLEAN, depends_on : SUBSET ItemIds, predecessor : ItemIds \\cup {{"none"}}'
    return '\n'.join([
        'ItemIds == '+_set(ids),
        'SnapshotItemType == ['+fields+']',
        'ItemRecordType == [id : ItemIds, '+fields+']',
        'QuestionRecordType == [id : STRING, state : '+_set(model['question_states'])+', blocking : BOOLEAN, age : Int, kind : '+_set(model['question_variables']['kind']['values'])+', about : ItemIds \\cup {"none"}, about_version : Int \\cup {"none"}, requested_transition : '+_set([t['id'] for k in ('item','question','release') for t in model[k+'_transitions']]+['none'])+', resolution : '+_set(model['question_variables']['resolution']['values'])+', consumed : BOOLEAN]',
        'SnapshotOK(s) == IF s = NoValue THEN TRUE ELSE \\E d \\in SUBSET ItemIds: s \\in [d -> SnapshotItemType]',
        'AcceptanceOK(a) == IF a = NoValue THEN TRUE ELSE a \\in [number : Nat \\ {0}, quote : STRING]',
        'ReleaseOK(r) == /\\ DOMAIN r = {"number","state","scope","snapshot","acceptance"} /\\ r.number \\in Nat \\ {0} /\\ r.state \\in '+_set(model['release_states'])+' /\\ r.scope \\subseteq ItemIds /\\ SnapshotOK(r.snapshot) /\\ AcceptanceOK(r.acceptance)',
        'WellFormed(w) == /\\ DOMAIN w = {"items","questions","releases","current_release","next_release_required"}',
        ' /\\ w.items \\in [ItemIds -> ItemRecordType] /\\ (\\A i \\in ItemIds: w.items[i].id = i)',
        ' /\\ DOMAIN w.questions \\subseteq STRING /\\ w.questions \\in [DOMAIN w.questions -> QuestionRecordType]',
        ' /\\ (\\A q \\in DOMAIN w.questions: w.questions[q].id = q /\\ w.questions[q].age > 0)',
        ' /\\ (\\A q,p \\in DOMAIN w.questions: (w.questions[q].age = w.questions[p].age) => q = p)',
        ' /\\ DOMAIN w.releases \\subseteq Nat \\ {0} /\\ (\\A n \\in DOMAIN w.releases: ReleaseOK(w.releases[n]))',
        ' /\\ w.current_release \\in DOMAIN w.releases /\\ w.next_release_required \\in BOOLEAN',
        'ReleaseIndex(w) == /\\ w.current_release \\in Nat \\ {0} /\\ w.current_release \\in DOMAIN w.releases /\\ DOMAIN w.releases \\subseteq 1..w.current_release /\\ \\A n \\in DOMAIN w.releases: w.releases[n].number = n',
        'PreserveAccepted(a,b) == \\A n \\in DOMAIN a.releases: a.releases[n].state = "accepted" => (IF n \\in DOMAIN b.releases THEN b.releases[n] = a.releases[n] ELSE FALSE)',
    ])


def render_s10(model, seeds, archives, *, invariants=None):
    """Skończony produkt kontekstów; nie eksploracja wszystkich stanów procesu.

    Krok odmówiony jest jawnym zakończeniem próby z legal=FALSE.
    Nie filtrujemy pre ani post przez sprawdzane własności.
    """
    if not seeds or len(archives)!=2: raise ProjectionError('Wymagane konteksty i dwie migawki')
    for seed in seeds: _validate_world(model,seed['before'])
    commands=[normalize_command(model,s['before'],s['event'],s.get('inputs',{})) for s in seeds]
    lines=[prelude(model),preservation_predicates(model),
        'Seeds == '+value_literal([s['before'] for s in seeds]),
        'Commands == '+value_literal(commands),'Archives == '+value_literal(archives),
        'ScenarioType == [seed : 1..'+str(len(seeds))+', current : {1,2}, state : '+_set(model['release_states'])+', pending : BOOLEAN, payload : {1,2}]',
        'Before(x) == LET w == Seeds[x.seed] old == w.releases[w.current_release]',
        ' r == [old EXCEPT !.number = x.current, !.state = x.state, !.snapshot = IF x.state = "accepted" THEN Snapshot(w,old.scope) ELSE "__null__", !.acceptance = IF x.state = "accepted" THEN [number |-> x.current, quote |-> IF x.payload = 1 THEN "CURRENT-1" ELSE "CURRENT-2"] ELSE "__null__"]',
        ' IN [w EXCEPT !.releases = IF x.current = 1 THEN (1 :> r) ELSE (1 :> Archives[x.payload]) @@ (2 :> r), !.current_release = x.current, !.next_release_required = x.pending]',
        'VARIABLES scenario, phase, world, legal, boundary',
        'Init == /\\ scenario \\in ScenarioType /\\ phase = 0 /\\ world = Before(scenario) /\\ legal = FALSE /\\ boundary = ""',
        "Next == /\\ phase = 0 /\\ legal' = RawEnabled(world,Commands[scenario.seed])",
        " /\\ world' = (IF legal' THEN RawResult(world,Commands[scenario.seed]).world ELSE world)",
        " /\\ phase' = 1 /\\ boundary' = (IF legal' THEN Boundary(world') ELSE \"\") /\\ UNCHANGED scenario",
        'InitialWellFormed == WellFormed(InitialWorld) /\\ ReleaseIndex(InitialWorld)',
        'WorldWellFormed == WellFormed(world)',
        'WorldReleaseIndex == ReleaseIndex(world)',
        'AcceptedImmutable == (phase = 1) => PreserveAccepted(Before(scenario),world)',
        '====','']
    names=invariants if invariants is not None else ('InitialWellFormed','WorldWellFormed','WorldReleaseIndex','AcceptedImmutable')
    module='\n'.join(lines).replace('EXTENDS Integers, Sequences, FiniteSets, TLC','EXTENDS Integers, Sequences, FiniteSets, TLC\nCONSTANTS NoValue, NoReference').replace('"__null__"','NoValue').replace('"none"','NoReference')
    return module,'CONSTANTS NoValue = NoValue NoReference = NoReference\nINIT Init\nNEXT Next\n'+''.join('INVARIANT '+n+'\n' for n in names)+'CHECK_DEADLOCK FALSE\n'
