"""Kontrole przygotowania rzeczywistych danych i zakazu nadpisania."""
import hashlib
import importlib.util
import json
from pathlib import Path

import pytest
from isowork.store import read_state

SPEC = importlib.util.spec_from_file_location('py02_bootstrap', Path(__file__).with_name('bootstrap.py'))
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def source(tmp_path):
    path = tmp_path / 'test_settings.py'
    path.write_text('def test_req_vcs_025_list_view_choice_is_stored():\n    assert True\n\n'
                    'def test_des_vcs_019_defaults_when_no_settings_file_exists():\n    assert True\n')
    return path


def test_seed_binds_real_source_and_contains_no_synthetic_result(tmp_path):
    tests = source(tmp_path)
    path = tmp_path / 'state.db'
    manifest = MODULE.seed(path, tests, 'a'*40, 'baseline.json')
    assert manifest['source_commit'] == 'a'*40
    assert manifest['test_file_sha256'] == hashlib.sha256(tests.read_bytes()).hexdigest()
    state = read_state(path)
    assert state['proposals'] == {} and state['revision'] == 0
    assert state['artifacts']['TA']['versions'][0]['content'].endswith(manifest['sources']['TA']['sha256'])
    assert state['artifacts']['TB']['versions'][0]['content'].endswith(manifest['sources']['TB']['sha256'])
    assert len(state['check_runs']) == 2
    assert all(run['result']=='pass' and run['evidence'].startswith('baseline.json#') for run in state['check_runs'])
    assert 'synthetic' not in json.dumps(state) and 'Eksport' not in json.dumps(state)


def test_seed_refuses_existing_path_without_touching_bytes(tmp_path):
    path = tmp_path / 'state.db'
    path.write_bytes(b'existing material')
    with pytest.raises(FileExistsError):
        MODULE.seed(path, source(tmp_path), 'a'*40, 'baseline.json')
    assert path.read_bytes() == b'existing material'
