#!/usr/bin/env python3
"""Odtworzenie E3.5 z kompaktowym zapisem logów i wyników TLC.

Nie odbiera E3. Pakiet choices podejmuje eksplorację ograniczoną zasobami;
pozostałe pakiety sprawdzają zadane konteksty i ślady.
"""
import argparse
import gzip
import hashlib
import json
import os
import signal
import shutil
from pathlib import Path
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]


def source_hashes():
    sources=[ROOT/'model/process.yaml',ROOT/'docs/WLASCIWOSCI.md',ROOT/'docs/E3-05-MAPOWANIE.md',ROOT/'docs/E3-05-WYROCZNIA.md',Path(__file__).resolve(),ROOT/'tests/test_tla_process.py',ROOT/'tests/fixtures/e3/process_oracle.py',ROOT/'tools/tla-toolchain.json']
    sources+=[ROOT/'tests/test_tla_choices.py',ROOT/'tests/fixtures/e3/choices_oracle.py']
    sources+=sorted((ROOT/'src/isomodel').glob('*.py'))
    sources+=sorted((ROOT/'tests/fixtures').glob('wit*/scenario.json'))
    sources+=sorted((ROOT/'tests/fixtures/e2').glob('reachability-*.json'))
    return {str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sources}


def stop_process_group(process):
    # Wyłącznie nowa grupa utworzona dla własnego subprocess, wraz z TLC.
    try: os.killpg(process.pid,signal.SIGTERM)
    except ProcessLookupError: pass
    try: process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        try: os.killpg(process.pid,signal.SIGKILL)
        except ProcessLookupError: pass
        process.wait()


def raw_size(directory):
    total=0
    for path in directory.rglob('*'):
        try:
            if path.is_file(): total+=path.stat().st_size
        except FileNotFoundError:
            pass  # TLC może usuwać własne pliki robocze pomiędzy odczytami.
    return total



def cleanup_raw(out, *, successful, keep_raw):
    if successful and not keep_raw:
        for name in ('probes','graph'):
            path=out/name
            if path.exists():shutil.rmtree(path)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True,help='Nowy katalog dowodów; istniejący nie jest nadpisywany.')
    parser.add_argument('--keep-raw',action='store_true',help='Zachowaj także odtwarzalne moduły, konfiguracje i dumpy; przy błędzie pozostają zawsze.')
    parser.add_argument('--package',choices=('process','s10','choices'),default='process',help='process: relacja; s10: 300 s/50 MiB; choices: testy i jedna eksploracja §11, 900 s/100 MiB.')
    args=parser.parse_args()
    out=args.output.resolve()
    if out.exists(): parser.error('Katalog wyjściowy już istnieje; wybierz nowy.')
    out.mkdir(parents=True)
    command=[sys.executable,'-m','pytest','tests/test_tla_process.py','-q','--basetemp',str(out/'probes'),'--junitxml',str(out/'pytest.xml')]
    if args.package=='s10': command+=['-k','s10_']
    if args.package=='choices': command[3]='tests/test_tla_choices.py'
    before_hashes=source_hashes()
    timeout=300 if args.package=='s10' else 900
    max_bytes=50*1024*1024 if args.package=='s10' else 100*1024*1024 if args.package=='choices' else None
    budget_reason=None
    peak_raw_bytes=0
    started=time.monotonic()
    with (out/'pytest.log').open('w') as log:
        with subprocess.Popen(command,cwd=ROOT,stdout=log,stderr=subprocess.STDOUT,start_new_session=True) as process:
            try:
                while process.poll() is None:
                    peak_raw_bytes=max(peak_raw_bytes,raw_size(out))
                    if time.monotonic()-started>timeout: budget_reason='elapsed_seconds'
                    if max_bytes and peak_raw_bytes>max_bytes: budget_reason='raw_bytes'
                    if budget_reason:
                        stop_process_group(process)
                        break
                    time.sleep(.25)
                code=3 if budget_reason else process.returncode
            except BaseException:
                stop_process_group(process)
                raise
    graph_result=None
    if args.package=='choices' and code==0:
        sys.path.insert(0,str(ROOT/'src'))
        from isomodel.loader import load_model
        from isomodel.tla_choices import run_graph
        remaining=timeout-(time.monotonic()-started)
        if remaining>0:
            graph_result=run_graph(load_model(ROOT/'model/process.yaml'),out/'graph',budget_root=out,timeout=min(300,remaining),max_bytes=max_bytes)
            if graph_result['status']=='incomplete_resources':code=3;budget_reason=graph_result['reason']
            elif graph_result['status']!='interior_complete':code=1
        else:code=3;budget_reason='elapsed_seconds'
    elapsed=time.monotonic()-started
    peak_raw_bytes=max(peak_raw_bytes,raw_size(out))
    if elapsed>timeout: budget_reason='elapsed_seconds'
    if max_bytes and peak_raw_bytes>max_bytes: budget_reason='raw_bytes'
    if budget_reason: code=3
    runs=[]
    for path in sorted((out/'probes').rglob('result.json')):
        result=json.loads(path.read_text())
        result['evidence_path']=str(path.relative_to(out))
        runs.append(result)
    if args.package in ('s10','choices') and len(runs)>8:
        code=3;budget_reason='tlc_runs'
    if graph_result is not None:
        peak_raw_bytes=max(peak_raw_bytes,graph_result['peak_observed_raw_bytes'])
        runs.append(graph_result|{'evidence_path':'graph/result.json'})
    after_hashes=source_hashes()
    if before_hashes!=after_hashes: code=2
    summary={}
    if (out/'pytest.xml').exists():
        suites=ET.parse(out/'pytest.xml').getroot().findall('testsuite')
        summary={key:sum(int(s.attrib.get(key,0)) for s in suites) for key in ('tests','failures','errors','skipped')}
    payload={}
    for path in sorted(out.rglob('*')):
        if path.is_file() and path.name in ('tlc.log','result.json','pytest.log','pytest.xml','s10-coverage.json'):
            payload[str(path.relative_to(out))]=path.read_text()
    archive=out/'evidence.json.gz'
    archive.write_bytes(gzip.compress(json.dumps(payload,ensure_ascii=False,sort_keys=True).encode(),mtime=0))
    limitations=['Wynik dotyczy zadeklarowanej dziedziny; nie odbiór E3.',
                 'Brak dowodu L2/L3/L5/F; odmowa i granica nie są zakończeniem.']
    if args.package=='choices':
        limitations+=['Monitory S1/S2/S3/S8/S10/S15 oraz numeracja/monotoniczność; pozostałe S otwarte.',
                      'Eksport Choose/Commit zachowuje etykiety; CTL tylko po potwierdzonym pełnym eksporcie.',
                      'W03 poza pojemnością ma reprezentanta i argument rodziny, nie wszystkie duże następniki.']
    else:
        limitations+=['Skończone wstrzyknięte konteksty i zadane ślady; nie eksploracja całego grafu.',
                      'CHECK_DEADLOCK FALSE obsługuje koniec próby/odmowę, nie dowodzi braku zakleszczeń.']
    report=dict(status='checks_passed_not_stage_acceptance' if code==0 else 'source_changed' if before_hashes!=after_hashes else 'incomplete_resources' if budget_reason else 'verification_failed',
                returncode=code,elapsed_seconds=elapsed,command=command,pytest=summary,
                package=args.package,budget_reason=budget_reason,graph=graph_result,
                peak_observed_raw_bytes=peak_raw_bytes,
                budget=dict(elapsed_seconds=timeout,raw_bytes=max_bytes,tlc_runs=8 if args.package in ('s10','choices') else None),
                tlc_runs=len(runs),status_counts={status:sum(r['status']==status for r in runs) for status in sorted({r['status'] for r in runs})},
                raw_retained=args.keep_raw or code!=0,
                limitations=limitations,
                sources_sha256=after_hashes,sources_before_sha256=before_hashes,
                archive_sha256=hashlib.sha256(archive.read_bytes()).hexdigest(),
                evidence_files_sha256={name:hashlib.sha256(value.encode()).hexdigest() for name,value in payload.items()})
    (out/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    cleanup_raw(out,successful=code==0,keep_raw=args.keep_raw)
    print(json.dumps({k:report[k] for k in ('status','pytest','tlc_runs','elapsed_seconds')},ensure_ascii=False))
    return code


if __name__=='__main__':
    raise SystemExit(main())
