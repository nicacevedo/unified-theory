"""Read-only verification of the frozen rare-pulse paper. No packages installed here."""
import argparse
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EXP = ROOT / '04_Experiments'
TEX = ROOT / '06_Manuscripts' / 'rare-pulse-publication'


def git_blob(path):
    data = path.read_bytes()
    return hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full', action='store_true', help='also run numerical checks and regenerate figures')
    parser.add_argument('--build', action='store_true', help='also compile copied TeX (implies --full)')
    parser.add_argument('--offline-dir', type=Path, help='optional original external trace bytes, named by Git blob SHA')
    parser.add_argument('--out', type=Path, help='new output directory; default is a temporary directory')
    parser.add_argument('--timeout', type=int, default=600, help='per subprocess timeout in seconds')
    args = parser.parse_args()
    if not __debug__:
        parser.error('Assertions must be enabled; do not use python -O')
    if args.timeout <= 0:
        parser.error('Timeout must be positive')
    out = args.out.resolve() if args.out else Path(tempfile.mkdtemp(prefix='rare-pulse-review-'))
    if args.out:
        out.mkdir(parents=True, exist_ok=False)
    print('Output:', out, flush=True)
    report = {'baseline': '59f2919eb8e9f5b65879e6e4cf15bafbf2c0c21f', 'python': sys.version, 'checks': []}
    try:
        for line in (HERE / 'source-blobs.tsv').read_text().splitlines():
            sha, name = line.split('\t', 1)
            if git_blob(ROOT / name) != sha:
                raise RuntimeError('Frozen source mismatch: ' + name)
        report['source_pins'] = 'PASS'
        for package in ('numpy', 'scipy', 'matplotlib'):
            try:
                report[package] = importlib.metadata.version(package)
            except importlib.metadata.PackageNotFoundError:
                report[package] = None
        env = os.environ.copy()
        env.pop('PYTHONOPTIMIZE', None)
        env['MPLBACKEND'] = 'Agg'
        env['PYTHONHASHSEED'] = '0'
        env['PYTHONDONTWRITEBYTECODE'] = '1'

        def run(name, cmd, expected=None, cwd=ROOT):
            row = {'name': name, 'command': [str(c) for c in cmd]}
            report['checks'].append(row)
            try:
                proc = subprocess.run([str(c) for c in cmd], cwd=cwd, env=env, capture_output=True, timeout=args.timeout)
            except (OSError, subprocess.TimeoutExpired) as exc:
                row.update(status='ERROR', error=str(exc))
                print(name, 'ERROR', exc, flush=True)
                return False
            (out / (name + '.stdout.txt')).write_bytes(proc.stdout)
            (out / (name + '.stderr.txt')).write_bytes(proc.stderr)
            row['returncode'] = proc.returncode
            row['stdout_sha256'] = hashlib.sha256(proc.stdout).hexdigest()
            match = expected is None or proc.stdout == (HERE / 'expected' / expected).read_bytes()
            row['reference_match'] = match if expected else None
            row['status'] = 'FAIL' if proc.returncode else ('PASS' if match else 'DRIFT')
            print(name, row['status'], flush=True)
            return row['status'] == 'PASS'

        py = sys.executable
        run('certificate', [py, '-I', '-S', EXP / 'check_reduced_certificate.py'], 'certificate_results.txt')
        run('detection_effort', [py, '-I', '-S', EXP / 'estimate_pulse_detection_effort.py', EXP / 'check_reduced_certificate.py'], 'detection_effort_results.txt')
        if args.full or args.build:
            run('external_models', [py, EXP / 'validate_external_pulse_models.py'], 'external_models_results.txt')
            run('collision_comparator', [py, EXP / 'check_pulse_collision_comparator.py'], 'collision_comparator_results.txt')
            build = out / 'paper'
            build.mkdir()
            plotted = run('plot', [py, EXP / 'plot_rare_pulse_review.py', '--out', build], 'plot_results.txt')
            if args.build:
                if not plotted:
                    report['checks'].append({'name': 'latex', 'status': 'BLOCKED', 'reason': 'plot did not pass'})
                else:
                    for source in TEX.glob('*.tex'):
                        shutil.copy2(source, build / source.name)
                    cmd = ['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'rare_pulse_paper.tex']
                    if run('latex_pass1', cmd, cwd=build) and run('latex_pass2', cmd, cwd=build):
                        log = (build / 'rare_pulse_paper.log').read_text(errors='replace')
                        warnings = [line for line in log.splitlines() if 'Overfull' in line or 'undefined' in line.lower() or 'Rerun to get cross-references' in line]
                        report['checks'].append({'name': 'latex_log', 'status': 'DRIFT' if warnings else 'PASS', 'warnings': warnings})
        if args.offline_dir:
            run('external_traces', ['node', EXP / 'analyze_public_pulse_traces.js', '--offline-dir', args.offline_dir.resolve()])
        else:
            report['external_traces'] = 'NOT RUN (optional original inputs not supplied)'
    except (OSError, RuntimeError, ValueError) as exc:
        report['error'] = str(exc)
        print('Verification error:', exc, flush=True)
    finally:
        report['status'] = 'PASS' if 'error' not in report and all(c['status'] == 'PASS' for c in report['checks']) else 'REVIEW REQUIRED'
        (out / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
        print(report['status'], '- see', out / 'report.json', flush=True)
    return 0 if report['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
