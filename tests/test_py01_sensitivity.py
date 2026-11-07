"""Izolowane mutanty: produkcyjne źródła pozostają niezmienione."""
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize('mutation', ['endpoint_versions', 'receipt', 'approved_guidance'])
def test_checks_detect_removed_guard(tmp_path, mutation):
    package = tmp_path / 'src' / 'isowork'
    shutil.copytree(ROOT / 'src' / 'isowork', package, ignore=shutil.ignore_patterns('__pycache__'))
    if mutation == 'endpoint_versions':
        path = package / 'core.py'
        before = "state['artifacts'][test]['current'] == args['test_version']\n            and state['artifacts']['R']['current'] == args['requirement_version']"
        after = 'True'
        test = 'tests/test_py01_rules.py::test_stale_assessment_checks_each_endpoint'
        evidence = 'DID NOT RAISE'
        count = '2 failed'
    elif mutation == 'approved_guidance':
        path = package / 'core.py'
        before = "p['status'] in ('pending', 'approved')"
        after = "p['status'] in ('pending',)"
        test = ('tests/test_py01_rules.py::'
                'test_invalid_link_points_to_existing_proposal_without_duplicate_consent[approved-apply]')
        evidence = 'AssertionError'
        count = '1 failed'
    else:
        path = package / 'store.py'
        before = "connection.execute('INSERT INTO receipts VALUES (?, ?, ?)',\n                                   (command['command_id'], request_digest, canonical(response)))"
        after = 'pass  # mutant: brak trwałego potwierdzenia'
        test = 'tests/test_py01_store.py::test_command_persists_and_replay_precedes_stale_revision'
        evidence = 'stale_revision'
        count = '1 failed'
    source = path.read_text()
    assert source.count(before) == 1, 'Mutant musi zmieniać dokładnie wskazany mechanizm.'
    path.write_text(source.replace(before, after))
    env = dict(os.environ, PYTHONPATH=str(tmp_path / 'src'))
    result = subprocess.run([sys.executable, '-m', 'pytest', '-q', '-o',
                             f'pythonpath="{tmp_path / "src"}" "{ROOT / "src"}"', test],
                            cwd=ROOT, env=env, text=True, capture_output=True, timeout=30)
    assert result.returncode == 1, result.stdout + result.stderr
    assert evidence in result.stdout and count in result.stdout, result.stdout
    assert 'ERROR collecting' not in result.stdout
