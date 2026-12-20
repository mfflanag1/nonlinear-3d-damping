"""A closed inventory, independent diagnostics and two serial PDF builds."""
from hashlib import sha256
from pathlib import Path
import json
import re
import subprocess
import sys
import tempfile

ROOT = Path.cwd()
SOURCE = 'main extension refined kato resonance gradient'.split()
TESTS = 'beat_checks kato_checks radial_checks'.split()
ORIGIN = 'frontier_c_whole_star_c1_beating_and_kam'
CONTRACT = '../angle_time/notes/CONTRACT.md'
INPUTS = set('''../alltime_rigidity_sub_beta3_v3/STATUS.md
../angle_time/notes/CONTRACT.md
../frontier_c_alltime_negative_witness/HANDOFF.md
../frontier_c_alltime_negative_witness/STATUS.md
../frontier_c_alltime_negative_witness/paper/main.tex
../frontier_c_arbitrary_order_beats_and_dipole/HANDOFF.md
../frontier_c_arbitrary_order_beats_and_dipole/STATUS.md
../frontier_c_arbitrary_order_beats_and_dipole/paper/beats.tex
../frontier_c_arbitrary_order_beats_and_dipole/paper/lift.tex
../frontier_c_arbitrary_order_beats_and_dipole/paper/main.tex
../frontier_c_arbitrary_order_beats_and_dipole/paper/plateau.tex
../frontier_c_arbitrary_order_beats_and_dipole/verify/INPUTS.sha256
../frontier_c_high_order_beats_and_offplane_poisson/HANDOFF.md
../frontier_c_high_order_beats_and_offplane_poisson/STATUS.md
../frontier_c_high_order_beats_and_offplane_poisson/paper/beats.tex
../frontier_c_high_order_beats_and_offplane_poisson/paper/lift.tex
../frontier_c_high_order_beats_and_offplane_poisson/paper/main.tex
../frontier_c_high_order_beats_and_offplane_poisson/paper/poisson.tex
../frontier_c_high_order_beats_and_offplane_poisson/paper/range.tex
../frontier_c_high_order_beats_and_offplane_poisson/verify/INPUTS.sha256
../frontier_c_surface_trapped_c1_witness/HANDOFF.md
../frontier_c_surface_trapped_c1_witness/STATUS.md
../frontier_c_surface_trapped_c1_witness/paper/examples.tex
../frontier_c_surface_trapped_c1_witness/paper/geometry.tex
../frontier_c_surface_trapped_c1_witness/paper/main.tex
../frontier_c_surface_trapped_c1_witness/paper/result.tex
../general_k_analytic_stability_v2/paper/geometry.tex
../general_k_analytic_stability_v2/paper/main.tex
../general_k_analytic_stability_v2/paper/thresholds.tex'''.splitlines())
LOCAL = set('''HANDOFF.md STATUS.md milestone.json paper/main.pdf
verify/AUDIT.md verify/INPUTS.sha256 verify/build.log verify/build.sh
verify/reproduce.sh verify/replay.py'''.split())
LOCAL.update('paper/' + s + '.tex' for s in SOURCE)
LOCAL.update('verify/' + s + '.' + ext for s in TESTS for ext in ['py','log'])


def need(result, reason):
    if not result:
        raise SystemExit('FAILED ' + str(reason))


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def parse(name):
    hashes = {}
    for row in Path(name).read_text(encoding='utf-8').splitlines():
        match = re.fullmatch(r'([a-f0-9]{64})  ([a-zA-Z0-9./_-]+)', row)
        need(match and match[2] not in hashes, 'invalid or duplicate entry in ' + name)
        hashes[match[2]] = match[1]
    return hashes


def inventory(external):
    paths = set()
    for p in ROOT.rglob('*'):
        name = p.relative_to(ROOT).as_posix()
        need(not p.is_symlink(), 'unexpected symlink ' + name)
        if p.is_dir():
            need(name in {'paper', 'verify'}, 'extra directory ' + name)
        else:
            need(p.is_file(), 'non-regular file ' + name)
            paths.add(name)
    need(paths == LOCAL | {'PACKAGE.sha256'}, paths ^ (LOCAL | {'PACKAGE.sha256'}))
    package = parse('PACKAGE.sha256')
    need(set(package) == LOCAL, 'manifest membership')
    for name, expected in package.items():
        need(digest(name) == expected, name)
    sources = parse('verify/INPUTS.sha256')
    need(set(sources) == INPUTS, 'predecessor inventory')
    if external:
        for name, expected in sources.items():
            need(digest(name) == expected, 'read-only input ' + name)
        line = Path(CONTRACT).read_text(encoding='utf-8').splitlines()[2]
        for name in ['paper/main.tex', 'STATUS.md']:
            need(line in Path(name).read_text(encoding='utf-8').splitlines(), 'contract in ' + name)
    receipt = json.loads(Path('milestone.json').read_text(encoding='utf-8'))
    need(receipt['lane_id'] == 'astrophysics-nonlinear-3d-damping' and
         receipt['base_revision'] == 0 and receipt.get('unfiled') is True and
         receipt['review'] == {'status': 'pending'} and
         not receipt.get('add_to_publication_queue'), 'receipt scope')
    pdf = Path(receipt['patch']['main_manuscript_path'])
    need(pdf.is_absolute() and pdf.parts[-3:] == (ORIGIN,'paper','main.pdf'), 'source location')
    want = {str(pdf.parents[1] / name): d for name,d in package.items() if name != 'milestone.json'}
    rows = receipt['evidence']
    need(len(rows) == len(want) and {x['path']:x['sha256'] for x in rows} == want, 'evidence hashes')
    print('PASS closed inventory of', len(package), 'hashes, pending local evidence',
          'and ' + str(len(sources)) + ' input hashes with verbatim contract' if external else '',
          flush=True)


def report(out):
    info = (out/'info').read_text(encoding='utf-8')
    pages = [page.strip() for page in (out/'text').read_text(encoding='utf-8').split('\f')
             if page.strip()]
    count = int(re.search(r'Pages:\s+(\d+)', info)[1])
    need(len(pages) == count and min(map(len,pages)) > 600, 'extracted pages')
    content = ' '.join(' '.join(pages).split())
    need('Rung 7 remains open.' in content and '??' not in content and
         'The seven checks' in content, 'decision or missing reference')
    images = sorted(out.glob('page-*.pgm'))
    need(len(images) == count, 'render count')
    for path in images:
        data = path.read_bytes()
        need(data.startswith(b'P5') and sum(b < 200 for b in data[50:]) > 700,
             'empty or unreadable page ' + path.name)
    aux = (out/'main.aux').read_text(encoding='utf-8')
    labels = re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{(\d+)\}.*?\{(theorem|section|equation)\.', aux)
    need(len({key for key, *_ in labels}) == len(labels), 'duplicate labels')
    results = [r for r in labels if r[3] == 'theorem']
    equations = [r for r in labels if r[3] == 'equation']
    need([int(r[1]) for r in results] == list(range(1,len(results)+1)), 'numbered results')
    lines = ['Three pdfLaTeX passes, stable auxiliary file, no final warnings or bad boxes.',
             f'{count} extracted and rendered pages, {len(results)} results, {len(equations)} labeled equations.',
             'SHA256 ' + digest(out/'main.pdf')]
    lines += [f'{n:>2}  page {p:>2}  {key}' for key,n,p,_ in results]
    lines += ['Labeled equations ' + ' '.join(r[1] for r in equations)]
    return ('\n'.join(lines) + '\n').encode('utf-8')


def replay():
    args = sys.argv[1:]
    need(args in ([],['--with-inputs']), 'usage sh verify/reproduce.sh [--with-inputs]')
    inventory(bool(args))
    for name in TESTS:
        run = subprocess.run([sys.executable,'-I','-B','-W','error',f'verify/{name}.py'],
                             capture_output=True,check=True)
        need(not run.stderr and run.stdout == Path(f'verify/{name}.log').read_bytes(),
             'diagnostic log ' + name)
        print('PASS', name, 'and failing controls',flush=True)
    with tempfile.TemporaryDirectory(prefix='.replay.', dir=ROOT) as work:
        for name in ('one','two'):
            out = Path(work)/name
            out.mkdir()
            subprocess.run(['sh','verify/build.sh',str(out)],check=True)
            need(report(out) == Path('verify/build.log').read_bytes(), 'build report')
            need((out/'main.pdf').read_bytes()==Path('paper/main.pdf').read_bytes(), 'PDF bytes')
            print('PASS rebuild',name,'PDF and build record byte-identical',flush=True)
    inventory(bool(args))
    print('PASS serial offline replay. No independent mathematical review claimed.')


if __name__ == '__main__':
    replay()
