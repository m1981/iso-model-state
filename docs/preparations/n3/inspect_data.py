"""Read-only inspection of the fixed N3 fixture; no readiness or approval engine."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
DATA = Path(__file__).with_name('case-data.yaml')


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(',', ':')).encode()).hexdigest()


def materialize(data):
    states = {}
    for case in data['cases']:
        state = deepcopy(states[case['parent']] if case['parent'] else data['base'])
        for patch in case['patches']:
            parts = patch['path'].strip('/').split('/')
            node = state
            for part in parts[:-1]:
                node = node[part]
            node[parts[-1]] = deepcopy(patch['value'])
        states[case['id']] = state
    return states


def inspect():
    data = yaml.safe_load(DATA.read_text())
    states = materialize(data)
    records = data['records']
    material_errors = []
    for key, value in data['materials'].items():
        actual = hashlib.sha256(value['content'].encode('utf-8')).hexdigest()
        if actual != value['sha256']:
            material_errors.append(key)
    # Measurements, not verdicts: reviewers decide scope and semantic sufficiency.
    facts = {}
    for key, state in states.items():
        manifest = state['releases'][state['current_release']]['manifest']
        facts[key] = {
            'state_sha256': digest(state),
            'duplicate_product_ids': sorted({pid for pid in state['product_ids']
                                            if state['product_ids'].count(pid) > 1}),
            'undefined_active_current_revisions': sorted(set(state['current'].values())
                                                        - set(state['revision_ids'])),
            'known_runs': state['run_ids'],
            'known_fails': [rid for rid in state['run_ids']
                            if any(r['outcome'] == 'fail' for r in records['runs'][rid]['results'])],
            'unlinked_runs': sorted(set(state['run_ids']) - set(state['releases'][state['current_release']]['evidence'])),
            'ledger_generation': state['ledger']['generation'],
            'inspection_generation': state['ledger']['inspection_generation'],
            'task_done': sum(records['tasks'][tid]['state'] == 'done' for tid in state['task_ids']),
            'task_total': len(state['task_ids']),
            'baseline_task_total': len(state['progress']['baseline_tasks']),
            'added_task_total': len(state['progress']['added_tasks']),
            'current_release_state': state['releases'][state['current_release']]['state'],
            'current_material_manifest': manifest,
        }
    baseline = states['N3-01']
    count_keys = ('product_ids', 'revision_ids', 'task_ids', 'run_ids',
                  'decision_ids', 'operation_ids', 'finding_ids')
    base_counts = {k: len(baseline[k]) for k in count_keys}
    release = baseline['releases']['REL-CSV-1']
    repeated_memberships = {
        'run_ids_vs_release_evidence': len(set(baseline['run_ids']) & set(release['evidence'])),
        'task_ids_vs_progress_baseline': len(set(baseline['task_ids']) & set(baseline['progress']['baseline_tasks'])),
        'scope_vs_manifest_product_ids': len(set(release['scope']) &
            {records['revisions'][rid]['product_id'] for rid in release['manifest']}),
    }
    base_counts.update(links=len(baseline['links']), releases=len(baseline['releases']),
                       progress_records=1, ledger_records=1)
    return {
        'data_sha256': hashlib.sha256(DATA.read_bytes()).hexdigest(),
        'profile_section_sha256': data['profile_section_sha256'],
        'case_count': len(states), 'source_material_count': len(data['materials']),
        'material_digest_errors': material_errors,
        'baseline_logical_record_counts': base_counts,
        'baseline_logical_record_total': sum(base_counts.values()),
        'repeated_memberships_in_three_declared_pairs': repeated_memberships,
        'repeated_memberships_total': sum(repeated_memberships.values()),
        'repetition_measure_limit': 'Membership repetition only in these three pairs; not all semantic duplication or redundant records.',
        'checkspec_views_not_additional_records': len(baseline['checks']),
        'variant_set_assignments': sum(len(c['patches']) for c in data['cases']),
        'variant_assignments_per_case': {c['id']:len(c['patches']) for c in data['cases']},
        'accepted_release_sha256_before_open': digest(states['N3-11a']['releases']['REL-CSV-1']),
        'accepted_release_sha256_after_open': digest(states['N3-11b']['releases']['REL-CSV-1']),
        'base_code_process_version': records['revisions']['CODE-CSV@1']['process_version'],
        'draft_code_process_version': records['revisions']['CODE-CSV@draft1']['process_version'],
        'changed_code_process_version': records['revisions']['CODE-CSV@2']['process_version'],
        'draft_code_material_sha256': records['revisions']['CODE-CSV@draft1']['material']['sha256'],
        'authorization_trace': states['N3-10e']['authorization_trace'],
        'base_code_material_sha256': records['revisions']['CODE-CSV@1']['material']['sha256'],
        'changed_code_material_sha256': records['revisions']['CODE-CSV@2']['material']['sha256'],
        'cases': facts,
        'limitations': 'Facts about synthetic records; no rule evaluator, actual CSV tests, API or concurrency proof.',
    }


if __name__ == '__main__':
    print(json.dumps(inspect(), ensure_ascii=False, indent=2))
