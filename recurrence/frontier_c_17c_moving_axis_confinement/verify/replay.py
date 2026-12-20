"""Local serial replay. All generated files stay within this directory."""
from pathlib import Path
from hashlib import sha256
import json
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
INPUTS = set('''../angle_time/notes/CONTRACT.md
../frontier_c_k2_surface_kernel_test/STATUS.md
../frontier_c_nonradial_3d_echo_and_modulation/STATUS.md
../frontier_c_nonradial_3d_echo_and_modulation/HANDOFF.md
../frontier_c_nonradial_3d_echo_and_modulation/paper/main.tex
../frontier_c_nonradial_3d_echo_and_modulation/paper/jeans.tex
../frontier_c_nonradial_3d_echo_and_modulation/paper/moving.tex
../frontier_c_nonradial_3d_echo_and_modulation/paper/general.tex
../frontier_c_nonradial_3d_echo_and_modulation/paper/strongerr.tex
../general_k_analytic_stability_v2/STATUS.md
../general_k_analytic_stability_v2/paper/main.tex
../general_k_analytic_stability_v2/paper/geometry.tex
../general_k_analytic_stability_v2/paper/explicit.tex
../general_k_analytic_stability_v2/paper/limits.tex
../general_k_analytic_stability_v2/paper/thresholds.tex
../radial_range/paper/main.tex
../radial_range/notes/inputs/forward-xii.tex
../radial_range/notes/inputs/forward-xiii.tex
../track_b_alltime/STATUS.md
../track_b_alltime/paper/main.tex
../track_b_slow_drift_v2/STATUS.md
../track_b_slow_drift_v2/paper/main.tex
../track_b_positive/STATUS.md'''.splitlines())
INCLUDES = ['particle','barrier','shape','competitor']
TESTS = {'exact':12,'numerical':8}
ARTIFACTS = set('''STATUS.md HANDOFF.md paper/main.tex paper/main.pdf milestone.json
verify/INPUTS.sha256 verify/AUDIT.md verify/build.log verify/build.sh
verify/replay.py verify/reproduce.sh'''.split())
ARTIFACTS.update('paper/'+stem+'.tex' for stem in INCLUDES)
ARTIFACTS.update('verify/'+stem+'.'+suffix for stem in TESTS for suffix in ['py','log'])


def check(condition, message):
    if not condition:
        raise SystemExit('FAIL '+message)


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def manifest(name,required,verify):
    out={}
    for line in (ROOT/name).read_text(encoding='utf-8').splitlines():
        row=re.fullmatch(r'([0-9a-f]{64})  ([A-Za-z0-9_./-]+)',line)
        check(row and row[2] not in out,'manifest format or duplicate '+name)
        out[row[2]]=row[1]
    check(set(out)==required,'wrong pins '+str(set(out)^required))
    if verify:
        for key,h in out.items():
            p=ROOT/key
            check(p.is_file() and not p.is_symlink() and digest(p)==h,'bytes '+key)
    return out


def inventory(inputs):
    found=set()
    for p in ROOT.rglob('*'):
        key=p.relative_to(ROOT).as_posix()
        check(not p.is_symlink(),'symlink '+key)
        if p.is_dir():
            check(key in ('paper','verify'),'directory '+key)
        else:
            check(p.is_file(),'type '+key)
            found.add(key)
    check(found==ARTIFACTS|{'PACKAGE.sha256'},'inventory '+str(found^(ARTIFACTS|{'PACKAGE.sha256'})))
    hashes=manifest('PACKAGE.sha256',ARTIFACTS,True)
    manifest('verify/INPUTS.sha256',INPUTS,inputs)
    receipt=json.loads((ROOT/'milestone.json').read_text(encoding='utf-8'))
    check(receipt['unfiled'] is True and receipt['review']['status']=='pending'
          and not receipt.get('add_to_publication_queue'), 'receipt scope')
    main=Path(receipt['patch']['main_manuscript_path'])
    check(main.is_absolute() and main.parts[-3:]==(ROOT.name,'paper','main.pdf'),'receipt manuscript')
    expected={str(main.parents[1]/k):v for k,v in hashes.items() if k!='milestone.json'}
    evidence=receipt['evidence']
    check(len(evidence)==len(expected) and {e['path']:e['sha256'] for e in evidence}==expected,
          'receipt evidence')
    source=(ROOT/'paper/main.tex').read_text(encoding='utf-8')
    check(re.findall(r'\\input\{([^}]+)\}',source)==INCLUDES,'TeX module order')
    if inputs:
        line=(ROOT/'../angle_time/notes/CONTRACT.md').read_text(encoding='utf-8').splitlines()[2]
        for key in ('STATUS.md','HANDOFF.md','paper/main.tex'):
            check(line in (ROOT/key).read_text(encoding='utf-8').splitlines(),'verbatim contract '+key)
    print('PASS',len(ARTIFACTS),'files and receipt,',len(INPUTS),
          'inputs verified with contract' if inputs else 'input entries recorded',flush=True)


def report(out):
    pages=int(re.search(r'Pages:\s+(\d+)',(out/'info').read_text(encoding='utf-8'))[1])
    texts=[s.strip() for s in (out/'text').read_text(encoding='utf-8').split('\f') if s.strip()]
    check(pages==len(texts) and min(map(len,texts))>750,'text on each page')
    all_text=' '.join(' '.join(texts).split())
    check('Rung 7 remains open.' in all_text and '??' not in all_text,'scope or references')
    scans=sorted(out.glob('page-*.pgm'))
    check(len(scans)==pages,'rendered page count')
    for image in scans:
        buf=image.read_bytes()
        check(buf.startswith(b'P5') and sum(pixel<200 for pixel in buf[60:])>900,'render '+image.name)
    aux=(out/'main.aux').read_text(encoding='utf-8')
    labels=re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{(\d+)\}.*?\{(theorem|equation)\.',aux)
    check(len({k for k,*_ in labels})==len(labels),'label uniqueness')
    results=[(int(i),int(p),k) for k,i,p,kind in labels if kind=='theorem']
    eqs=[i for k,i,p,kind in labels if kind=='equation']
    check([i for i,p,k in results]==list(range(1,13)),'numbered results')
    lines=['pdfLaTeX, three passes. Stable auxiliary file. Zero final warnings, bad boxes or missing glyphs.',
           f'{pages} pages extracted and rendered. {len(results)} numbered results and {len(eqs)} labeled equations.',
           'PDF SHA256 '+digest(out/'main.pdf')]
    lines.extend(f'{i:2}  page {p:2}  {k}' for i,p,k in results)
    lines.append('Labeled equations '+' '.join(eqs))
    return ('\n'.join(lines)+'\n').encode('utf-8')


def replay():
    args=sys.argv[1:]
    check(args in ([],['--with-inputs']),'usage sh verify/reproduce.sh [--with-inputs]')
    inventory(bool(args))
    for stem,n in TESTS.items():
        p=subprocess.run([sys.executable,'-I','-B','-W','error',f'verify/{stem}.py'],
                         cwd=ROOT,capture_output=True,check=True)
        check(not p.stderr and p.stdout==(ROOT/f'verify/{stem}.log').read_bytes(),stem+' log')
        check(p.stdout.count(b'control rejected')==n,stem+' paired controls')
        print('PASS',stem,n,'comparisons with failing controls',flush=True)
    with tempfile.TemporaryDirectory(dir=ROOT,prefix='.rebuild.') as tmp:
        for sub in ('one','two'):
            out=Path(tmp)/sub
            out.mkdir()
            subprocess.run(['sh','verify/build.sh',str(out)],cwd=ROOT,check=True)
            check(report(out)==(ROOT/'verify/build.log').read_bytes(),sub+' report')
            check((out/'main.pdf').read_bytes()==(ROOT/'paper/main.pdf').read_bytes(),sub+' PDF')
            print('PASS clean rebuild',sub,'matches PDF and report byte for byte',flush=True)
    inventory(bool(args))
    print('PASS serial offline replay. No mathematical result certified. Rung 7 remains open.')


if __name__=='__main__':
    replay()
