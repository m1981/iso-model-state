"""Read-only, bounded inventory check for N1; not a product traceability engine."""
from collections import Counter
import json
from pathlib import Path
import subprocess
import sys

import yaml

ROOT = Path(__file__).resolve().parents[3]
AUTHORITY = {'binding', 'disputed', 'operational', 'scoped', 'record', 'external_source',
             'informative', 'evidence', 'implementation', 'verification', 'configuration'}
STATUS = {'maintained', 'pending_decision', 'mixed', 'snapshot', 'historical',
          'superseded', 'deferred', 'working'}


def assess(groups, actual, existing):
    errors = []
    counts = Counter()
    ids = Counter()
    for group in groups:
        ids[group['id']] += 1
        for key in ('purpose', 'basis', 'owner'):
            if not isinstance(group.get(key), str) or not group[key].strip():
                errors.append(f"{group['id']}: missing {key}")
        if group.get('authority') not in AUTHORITY or group.get('status') not in STATUS:
            errors.append(f"{group['id']}: invalid classification")
        if not isinstance(group.get('files'), list) or not group['files']:
            errors.append(f"{group['id']}: empty or invalid file list")
            continue
        for name in group['files']:
            path = Path(name)
            if path.is_absolute() or '..' in path.parts:
                errors.append(f'unsafe path: {name}')
            counts[name] += 1
            if name not in existing:
                errors.append(f'missing file: {name}')
        if group.get('successor') and group['successor'] not in existing:
            errors.append(f"missing successor: {group['successor']}")
    errors += [f'duplicate group: {k}' for k, n in ids.items() if n > 1]
    errors += [f'multiple assignments: {k}' for k, n in counts.items() if n > 1]
    errors += [f'unclassified file: {k}' for k in sorted(actual - counts.keys())]
    errors += [f'outside inventory: {k}' for k in sorted(counts.keys() - actual)]
    return errors


def self_test():
    base = dict(id='one', purpose='Example', basis='Fixture', owner='A',
                authority='informative', status='maintained', files=['one.md'])
    assert not assess([base], {'one.md'}, {'one.md'})
    assert 'unclassified file: new.md' in assess([base], {'one.md', 'new.md'}, {'one.md', 'new.md'})
    assert 'missing file: one.md' in assess([base], {'one.md'}, set())
    assert 'multiple assignments: one.md' in assess([base, dict(base, id='two')], {'one.md'}, {'one.md'})
    assert 'duplicate group: one' in assess([base, base], {'one.md'}, {'one.md'})
    assert 'one: invalid classification' in assess([dict(base, authority='approved_by_agent')], {'one.md'}, {'one.md'})
    assert 'missing successor: absent.md' in assess([dict(base, successor='absent.md')], {'one.md'}, {'one.md'})
    assert 'outside inventory: one.md' in assess([base], set(), {'one.md'})
    return 8


def main():
    try:
        def git(*args):
            return subprocess.check_output(['git', '-C', str(ROOT), *args]).decode().split('\0')[:-1]
        tracked = set(git('ls-files', '--cached', '-z'))
        untracked = set(git('ls-files', '--others', '--exclude-standard', '-z'))
        actual = tracked | untracked
        data = yaml.safe_load((ROOT / 'docs/registers/artifacts.yaml').read_text())
        if data['version'] != 1:
            raise ValueError('unsupported catalog version')
        existing = {p for p in actual if (ROOT / p).is_file() and not (ROOT / p).is_symlink()}
        errors = assess(data['groups'], actual, existing)
        print(json.dumps(dict(
            tracked=len(tracked), untracked=sorted(untracked), total=len(actual),
            classified=sum(len(g['files']) for g in data['groups']), groups=len(data['groups']),
            errors=errors, self_checks=self_test(),
            authority_decisions_pending=[g['id'] for g in data['groups'] if g['authority'] == 'disputed'],
            limitation='Checks inventory and metadata, not truth, evidence freshness or user acceptance.'
        ), ensure_ascii=False, indent=2))
        return 1 if errors else 0
    except (OSError, ValueError, KeyError, TypeError, yaml.YAMLError, subprocess.CalledProcessError) as exc:
        print(json.dumps(dict(error=str(exc)), ensure_ascii=False))
        return 2


if __name__ == '__main__':
    sys.exit(main())
