"""Offline package replay. Called from the root by reproduce.sh."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path.cwd()
TESTS = 'beats range poisson'.split()
SOURCES = 'main beats lift range poisson'.split()
INPUTS = {
    '../angle_time/notes/CONTRACT.md',
    '../frontier_c_alltime_negative_witness/HANDOFF.md',
    '../frontier_c_alltime_negative_witness/STATUS.md',
    '../frontier_c_alltime_negative_witness/paper/main.tex',
    '../frontier_c_arbitrary_order_beats_and_dipole/HANDOFF.md',
    '../frontier_c_arbitrary_order_beats_and_dipole/STATUS.md',
    '../frontier_c_arbitrary_order_beats_and_dipole/paper/beats.tex',
    '../frontier_c_arbitrary_order_beats_and_dipole/paper/lift.tex',
    '../frontier_c_arbitrary_order_beats_and_dipole/paper/main.tex',
    '../frontier_c_arbitrary_order_beats_and_dipole/paper/plateau.tex',
    '../frontier_c_arbitrary_order_beats_and_dipole/verify/INPUTS.sha256',
    '../general_k_analytic_stability_v2/paper/geometry.tex',
    '../general_k_analytic_stability_v2/paper/main.tex',
    '../general_k_analytic_stability_v2/paper/thresholds.tex'
}
PACKAGE = {
    'HANDOFF.md', 'STATUS.md', 'milestone.json', 'paper/main.pdf',
    'verify/AUDIT.md', 'verify/INPUTS.sha256', 'verify/reproduce.sh',
    'verify/build.sh', 'verify/replay.py'
}
PACKAGE.update(f'paper/{name}.tex' for name in SOURCES)
PACKAGE.update(f'diagnostics/{name}.{ext}' for name in TESTS for ext in ('log','py'))
EVIDENCE = PACKAGE - {"milestone.json"}
CONTRACT = '../angle_time/notes/CONTRACT.md'


def need(result, why):
    if not result:
        raise SystemExit('FAILED ' + why)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def parse(path):
    table = {}
    for line in Path(path).read_text(encoding='utf-8').splitlines():
        m = re.fullmatch(r'([0-9a-f]{64})  ([-a-zA-Z_0-9./]+)', line)
        need(m and m[2] not in table, 'malformed or duplicate hash row in ' + path)
        table[m[2]] = m[1]
    return table


def inventory():
    need(not Path('PACKAGE.sha256').is_symlink(), 'symlink manifest')
    local = parse('PACKAGE.sha256')
    need(set(local) == PACKAGE, 'manifest membership')
    actual = set()
    for path in ROOT.rglob('*'):
        need(not path.is_symlink(), 'symlink ' + str(path))
        name = path.relative_to(ROOT).as_posix()
        if path.is_dir():
            need(name in {'paper', 'verify', 'diagnostics'}, 'unexpected directory ' + name)
        else:
            actual.add(name)
    need(actual == PACKAGE | {'PACKAGE.sha256'}, 'filesystem membership')
    for name, digest in local.items():
        need(digest == sha(name), 'package bytes ' + name)
    print(f'Checked {len(local)} package hashes and closed inventory.', flush=True)
    external = parse('verify/INPUTS.sha256')
    need(set(external) == INPUTS, 'input inventory')
    if sys.argv[1:]:
        for name, digest in external.items():
            need(sha(name) == digest, 'read-only input ' + name)
        line = Path(CONTRACT).read_text(encoding='utf-8').splitlines()[2]
        paper = Path('paper/main.tex').read_text(encoding='utf-8').splitlines()
        need(line in paper and line in Path('STATUS.md').read_text(encoding='utf-8').splitlines(),
             'verbatim line 3 in both sources')
        print(f'Checked {len(external)} read-only inputs and the full contract line.', flush=True)
    receipt = json.loads(Path('milestone.json').read_text(encoding='utf-8'))
    need(receipt.get('unfiled') is True and receipt['review'] == {'status': 'pending'}
         and not receipt.get('add_to_publication_queue') and receipt['base_revision'] == 0
         and receipt['lane_id'] == 'astrophysics-nonlinear-3d-damping', 'pending local receipt')
    base = Path(receipt['patch']['main_manuscript_path'])
    need(base.is_absolute() and base.parts[-3:] == ('frontier_c_high_order_beats_and_offplane_poisson','paper','main.pdf'),
         'original evidence root')
    # Portable replay checks the bytes relative to this copy, never the historical absolute files.
    evidence = {str(base.parents[1]/name): local[name] for name in EVIDENCE}
    need(len(receipt['evidence']) == len(evidence)
         and {row['path']: row['sha256'] for row in receipt['evidence']} == evidence,
         'receipt evidence')
    print('Checked pending receipt and all evidence hashes.', flush=True)


def run():
    for name in TESTS:
        result = subprocess.run([sys.executable, '-I', '-B', '-W', 'error',
                                 'diagnostics/' + name + '.py'], check=True, capture_output=True)
        need(not result.stderr and result.stdout == Path('diagnostics/' + name + '.log').read_bytes(),
             name + ' diagnostic log')
        print('Reproduced ' + name + ' diagnostics and controls.', flush=True)
    with tempfile.TemporaryDirectory(prefix='.replay.', dir=ROOT) as work:
        sub = Path(work)
        subprocess.run(['sh', 'verify/build.sh', work], check=True)
        need((sub/'main.pdf').read_bytes() == Path('paper/main.pdf').read_bytes(),
             'rebuilt PDF differs')
        aux = (sub/'main.aux').read_text(encoding='utf-8')
        identifiers = re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{(\d+)\}.*?\{(theorem|section|equation)\.', aux)
        titles = [row[0] for row in identifiers if row[3] == 'theorem']
        need(len({row[0] for row in identifiers}) == len(identifiers), 'duplicate labels')
        need(titles == 'main beat:choice beat:stability beat:weak beat:inverse beat:graphest range:main range:sum po:loss po:tail po:response po:elliptic po:contrast'.split(), 'result labels')
        eq = sum(row[3] == 'equation' for row in identifiers)
        need(eq == 44, 'equation count')
        content = (sub/'text.txt').read_text(encoding='utf-8')
        pages = [s for s in content.split('\f') if s.strip()]
        need(len(pages) == 25 and all(len(p) > 900 and '??' not in p for p in pages),
             'page count, empty page or unresolved reference')
        need('Rung 7 remains open.' in ' '.join(content.split()) and 'The seven checks' in content,
             'contract decision')
        subprocess.run(['pdftoppm', '-scale-to', '480', '-gray', str(sub/'main.pdf'),
                        str(sub/'render')], check=True)
        rendered = sorted(sub.glob('render-*.pgm'))
        need(len(rendered) == len(pages), 'render count')
        for page in rendered:
            data = page.read_bytes()
            need(data.startswith(b'P5') and sum(b < 200 for b in data[50:]) > 950,
                 'blank or broken page ' + page.name)
        print(f'Byte-identical PDF. Rendered {len(pages)} pages. Checked {len(titles)} results, {eq} labeled equations.')
    print('Mechanical checks passed. Independent mathematical review pending.')


if __name__ == '__main__':
    need(sys.argv[1:] in ([], ['--with-inputs']), 'usage: sh verify/reproduce.sh [--with-inputs]')
    inventory()
    run()
