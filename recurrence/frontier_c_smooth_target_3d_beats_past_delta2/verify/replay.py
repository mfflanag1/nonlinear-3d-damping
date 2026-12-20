"""Read-only evidence verification. All scratch files are package-local."""
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = 'frontier_c_smooth_target_3d_beats_past_delta2'
SOURCES = 'main'.split()
TESTS = ['exact', 'numerical']
INPUTS = set("""../angle_time/notes/CONTRACT.md
../frontier_c_3d_nonrigid_beating/paper/main.tex
../frontier_c_alltime_negative_witness/HANDOFF.md
../frontier_c_alltime_negative_witness/STATUS.md
../frontier_c_alltime_negative_witness/paper/main.tex
../frontier_c_arbitrary_order_beats_and_dipole/HANDOFF.md
../frontier_c_arbitrary_order_beats_and_dipole/STATUS.md
../frontier_c_arbitrary_order_beats_and_dipole/paper/beats.tex
../frontier_c_arbitrary_order_beats_and_dipole/paper/cosine.tex
../frontier_c_arbitrary_order_beats_and_dipole/paper/dipole.tex
../frontier_c_arbitrary_order_beats_and_dipole/paper/lift.tex
../frontier_c_arbitrary_order_beats_and_dipole/paper/main.tex
../frontier_c_arbitrary_order_beats_and_dipole/paper/plateau.tex
../frontier_c_high_order_beats_and_offplane_poisson/HANDOFF.md
../frontier_c_high_order_beats_and_offplane_poisson/STATUS.md
../frontier_c_high_order_beats_and_offplane_poisson/paper/beats.tex
../frontier_c_high_order_beats_and_offplane_poisson/paper/lift.tex
../frontier_c_high_order_beats_and_offplane_poisson/paper/main.tex
../frontier_c_high_order_beats_and_offplane_poisson/paper/poisson.tex
../frontier_c_high_order_beats_and_offplane_poisson/paper/range.tex
../frontier_c_superpolynomial_3d_beats/HANDOFF.md
../frontier_c_superpolynomial_3d_beats/STATUS.md
../frontier_c_superpolynomial_3d_beats/paper/boundary.tex
../frontier_c_superpolynomial_3d_beats/paper/escape.tex
../frontier_c_superpolynomial_3d_beats/paper/graph.tex
../frontier_c_superpolynomial_3d_beats/paper/limits.tex
../frontier_c_superpolynomial_3d_beats/paper/main.tex
../frontier_c_superpolynomial_3d_beats/paper/physical.tex
../frontier_c_superpolynomial_3d_beats/paper/preparation.tex
../frontier_c_whole_star_c1_beating_and_kam/HANDOFF.md
../frontier_c_whole_star_c1_beating_and_kam/STATUS.md
../frontier_c_whole_star_c1_beating_and_kam/paper/extension.tex
../frontier_c_whole_star_c1_beating_and_kam/paper/gradient.tex
../frontier_c_whole_star_c1_beating_and_kam/paper/kato.tex
../frontier_c_whole_star_c1_beating_and_kam/paper/main.tex
../frontier_c_whole_star_c1_beating_and_kam/paper/refined.tex
../frontier_c_whole_star_c1_beating_and_kam/paper/resonance.tex
../general_k_analytic_stability_v2/paper/explicit.tex
../general_k_analytic_stability_v2/paper/geometry.tex
../general_k_analytic_stability_v2/paper/limits.tex
../general_k_analytic_stability_v2/paper/main.tex
../general_k_analytic_stability_v2/paper/thresholds.tex""".splitlines())
TARGETS = set('''HANDOFF.md STATUS.md paper/main.pdf milestone.json
verify/AUDIT.md verify/INPUTS.sha256 verify/build.sh verify/build.log
verify/reproduce.sh verify/replay.py'''.split())
TARGETS.update(f'paper/{stem}.tex' for stem in SOURCES)
TARGETS.update(f'verify/{stem}.{ext}' for stem in TESTS for ext in ['py','log'])


def check(ok, reason):
    if not ok:
        raise SystemExit('FAIL ' + str(reason))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_file(name, required, verify_bytes=True):
    stamps = {}
    for line in (ROOT/name).read_text(encoding='utf-8').splitlines():
        row = re.fullmatch(r'([a-f0-9]{64})  ([A-Za-z0-9_./-]+)', line)
        check(row and row[2] not in stamps, name+' format')
        stamps[row[2]] = row[1]
    check(set(stamps) == required, name+' membership '+str(required ^ stamps.keys()))
    if verify_bytes:
        for key, val in stamps.items():
            check(not (ROOT/key).is_symlink() and digest(ROOT/key)==val, 'SHA256 '+key)
    return stamps


def inventory(with_inputs):
    files = set()
    for p in ROOT.rglob('*'):
        key = p.relative_to(ROOT).as_posix()
        check(not p.is_symlink(), 'symlink '+key)
        if p.is_dir():
            check(key in ('paper','verify'), 'unexpected directory '+key)
        else:
            check(p.is_file(), 'file type '+key)
            files.add(key)
    check(files == TARGETS | {'PACKAGE.sha256'}, 'unexpected inventory '+str(files ^ (TARGETS|{'PACKAGE.sha256'})))
    stamps = verify_file('PACKAGE.sha256',TARGETS)
    verify_file('verify/INPUTS.sha256',INPUTS,with_inputs)
    receipt = json.loads((ROOT/'milestone.json').read_text(encoding='utf-8'))
    check(receipt['unfiled'] is True and receipt['base_revision']==0 and
          receipt['review']=={'status':'pending'} and
          receipt['lane_id']=='astrophysics-nonlinear-3d-damping' and
          not receipt.get('add_to_publication_queue'), 'local receipt scope')
    pdf = Path(receipt['patch']['main_manuscript_path'])
    check(pdf.is_absolute() and pdf.parts[-3:]==(NAME,'paper','main.pdf'), 'receipt source')
    proofs = {str(pdf.parents[1]/name):v for name,v in stamps.items() if name!='milestone.json'}
    ev = receipt['evidence']
    check(len(ev)==len(proofs) and {r['path']:r['sha256'] for r in ev}==proofs,'receipt evidence')
    main = (ROOT/'paper/main.tex').read_text(encoding='utf-8')
    included = []
    for stem in SOURCES:
        src=(ROOT/'paper'/f'{stem}.tex').read_text(encoding='utf-8')
        included.extend(re.findall(r'\\input\{([^}]+)\}',src))
    check(sorted(included)==sorted(set(SOURCES)-{'main'}),'TeX includes')
    if with_inputs:
        contract = (ROOT/'../angle_time/notes/CONTRACT.md').read_text(encoding='utf-8').splitlines()[2]
        for name in ['paper/main.tex','STATUS.md','HANDOFF.md']:
            check(contract in (ROOT/name).read_text(encoding='utf-8').splitlines(), 'verbatim contract '+name)
    print('PASS', len(stamps), 'local files and pending receipt.', len(INPUTS),
          'input pins.' if not with_inputs else 'read-only input hashes and verbatim contract.',flush=True)


def report(out):
    info = (out/'info').read_text(encoding='utf-8')
    count = int(re.search(r'Pages:\s+(\d+)',info)[1])
    pages = [x.strip() for x in (out/'text').read_text(encoding='utf-8').split('\f') if x.strip()]
    check(len(pages)==count and min(map(len,pages))>600,'extracted pages')
    content = ' '.join(' '.join(pages).split()).lower()
    check('rung 7 remains open.' in content and '??' not in content, 'decision or reference')
    scans = sorted(out.glob('page-*.pgm'))
    check(len(scans)==count, 'render count')
    for scan in scans:
        data = scan.read_bytes()
        check(data.startswith(b'P5') and sum(x<200 for x in data[50:])>700, 'page ink '+scan.name)
    aux = (out/'main.aux').read_text(encoding='utf-8')
    rows = re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{(\d+)\}.*?\{(theorem|equation)\.',aux)
    check(len(set(k for k,*_ in rows))==len(rows), 'label uniqueness')
    results = [(k,int(i),int(page)) for k,i,page,kind in rows if kind=='theorem']
    check([n for _,n,_ in results]==list(range(1,8)), 'numbered results')
    eqs = [i for _,i,_,kind in rows if kind=='equation']
    lines = ['pdfLaTeX, three passes. Stable auxiliary file. Zero final warnings, bad boxes or missing glyphs.',
             f'{count} pages extracted and rendered. {len(results)} numbered results, {len(eqs)} labeled equations.',
             'SHA256 '+digest(out/'main.pdf')]
    lines.extend(f'{i:2}  page {p:2}  {k}' for k,i,p in results)
    lines.append('Labeled equations '+' '.join(eqs))
    return ('\n'.join(lines)+'\n').encode('utf-8')


def replay():
    args = sys.argv[1:]
    check(args in ([],['--with-inputs']),'usage sh verify/reproduce.sh [--with-inputs]')
    inventory(bool(args))
    for stem in TESTS:
        p = subprocess.run([sys.executable,'-I','-B','-W','error',f'verify/{stem}.py'],
                           cwd=ROOT, capture_output=True,check=True)
        check(not p.stderr and p.stdout==(ROOT/f'verify/{stem}.log').read_bytes(),stem+' output')
        print('PASS',stem,'diagnostics and failing controls',flush=True)
    with tempfile.TemporaryDirectory(dir=ROOT,prefix='.test.') as temp:
        for sub in ('one','two'):
            out = Path(temp)/sub
            out.mkdir()
            subprocess.run(['sh','verify/build.sh',str(out)],cwd=ROOT,check=True)
            check(report(out)==(ROOT/'verify/build.log').read_bytes(), 'build report')
            check((out/'main.pdf').read_bytes()==(ROOT/'paper/main.pdf').read_bytes(), 'PDF bytes')
            print('PASS clean rebuild',sub,'matches PDF and report byte for byte',flush=True)
    inventory(bool(args))
    print('PASS serial offline replay. Mathematical review remains pending.')


if __name__=='__main__':
    replay()
