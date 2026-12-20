"""Offline package replay. Called from the root by reproduce.sh."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path.cwd()
PACKAGE = {
    'HANDOFF.md', 'STATUS.md', 'milestone.json', 'paper/main.pdf', 'paper/main.tex',
    'verify/AUDIT.md', 'verify/INPUTS.sha256', 'verify/reproduce.sh',
    'verify/build.sh', 'verify/replay.py', 'verify/exact.py', 'verify/numeric.py',
    'verify/exact.log', 'verify/numeric.log'
}
EVIDENCE = {'HANDOFF.md', 'STATUS.md', 'paper/main.pdf', 'paper/main.tex',
            'verify/AUDIT.md', 'verify/INPUTS.sha256', 'verify/exact.log',
            'verify/numeric.log', 'verify/replay.py', 'verify/build.sh',
            'verify/reproduce.sh', 'verify/exact.py', 'verify/numeric.py'}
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
            need(name in {'paper', 'verify'}, 'unexpected directory ' + name)
        else:
            actual.add(name)
    need(actual == PACKAGE | {'PACKAGE.sha256'}, 'filesystem membership')
    for name, digest in local.items():
        need(digest == sha(name), 'package bytes ' + name)
    print(f'Checked {len(local)} package hashes and closed inventory.', flush=True)
    external = parse('verify/INPUTS.sha256')
    need(CONTRACT in external and len(external) == 19, 'input inventory')
    for name in external:
        need(re.fullmatch(r'\.\./[a-z0-9_]+/(STATUS\.md|HANDOFF\.md|paper/main\.tex|notes/CONTRACT\.md)', name),
             'bad input path ' + name)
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
    need(base.is_absolute() and base.parts[-3:] == ('frontier_c_alltime_negative_witness','paper','main.pdf'),
         'original evidence root')
    # Portable replay checks the bytes relative to this copy, never the historical absolute files.
    evidence = {str(base.parents[1]/name): local[name] for name in EVIDENCE}
    need(len(receipt['evidence']) == len(evidence)
         and {row['path']: row['sha256'] for row in receipt['evidence']} == evidence,
         'receipt evidence')
    print('Checked pending receipt and all evidence hashes.', flush=True)


def run():
    for name in ('exact', 'numeric'):
        result = subprocess.run([sys.executable, '-I', '-B', '-W', 'error',
                                 'verify/' + name + '.py'], check=True, capture_output=True)
        need(not result.stderr and result.stdout == Path('verify/' + name + '.log').read_bytes(),
             name + ' diagnostic log')
        print('Reproduced ' + name + ' diagnostics and controls.', flush=True)
    with tempfile.TemporaryDirectory(prefix='.replay.', dir=ROOT) as work:
        sub = Path(work)
        subprocess.run(['sh', 'verify/build.sh', work], check=True)
        need((sub/'main.pdf').read_bytes() == Path('paper/main.pdf').read_bytes(),
             'rebuilt PDF differs')
        aux = (sub/'main.aux').read_text(encoding='utf-8')
        identifiers = re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{(\d+)\}.*?\{(thm|section|equation)\.', aux)
        titles = [x[0] for x in identifiers if x[3] == 'thm']
        need(titles == 'main strip angular spec res stable block budget strain work sweep cover line visit clusters'.split(),
             'result identifiers')
        need(len({row[0] for row in identifiers}) == len(identifiers), 'duplicate labels')
        for i, row in enumerate((x for x in identifiers if x[3] == 'thm'), 1):
            need(int(row[1]) == i, 'result order')
        eq = sum(x[3]=='equation' for x in identifiers)
        sections = sum(x[3]=='section' for x in identifiers)
        need(eq == 43 and sections == 13, 'equation and section counts')
        content = (sub/'text.txt').read_text(encoding='utf-8')
        pages = [s for s in content.split('\f') if s.strip()]
        need(len(pages) == 26 and all(len(p) > 650 and '??' not in p for p in pages),
             'page count, empty page or unresolved reference')
        need('Rung 7 remains open.' in content and 'The seven checks' in content,
             'contract decision')
        subprocess.run(['pdftoppm', '-scale-to', '480', '-gray', str(sub/'main.pdf'),
                        str(sub/'render')], check=True)
        rendered = sorted(sub.glob('render-*.pgm'))
        need(len(rendered) == len(pages), 'render count')
        for page in rendered:
            data = page.read_bytes()
            need(data.startswith(b'P5') and sum(b < 200 for b in data[50:]) > 400,
                 'blank or broken page ' + page.name)
        print(f'Byte-identical PDF. Rendered {len(pages)} pages. Checked {len(titles)} results, {eq} labeled equations.')
        print('Mechanical checks passed. Independent mathematical review pending.')


if __name__ == '__main__':
    need(sys.argv[1:] in ([], ['--with-inputs']), 'usage: sh verify/reproduce.sh [--with-inputs]')
    inventory()
    run()
