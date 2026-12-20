"""Serial, offline, path-independent replay. No mathematical proof is certified."""
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

SHOT = '23B'
DIAGNOSTICS = {'exact': (19, 'conserved C'), 'separatrix': (22, 'branch sum'),
               'star': (26, 'static solve 48/2')}
CONTRACT = 'verify/inputs/angle_time/notes/CONTRACT.md'
TEX = 'main setup launch outer early beats split selection consequences'.split()
INPUT_DIGEST = '794d9e6467e04a1d5d72926d8911b4b7926b8869b9ae61030c2fc35f4028e931'
PACKAGE = 'PACKAGE.sha256'
PINS = 'verify/INPUTS.sha256'
RECEIPT = 'milestone.json'
DYNAMIC = {'STATUS.md', 'HANDOFF.md', 'paper/main.pdf', 'verify/AUDIT.md',
           'verify/build.log', 'verify/replay.py', 'verify/reproduce.sh', PINS}
DYNAMIC.update('paper/'+f+'.tex' for f in TEX)
DYNAMIC.update('diagnostics/'+f+'.'+ext for f in DIAGNOSTICS for ext in ('py','log'))


def check(ok, why):
    if not ok:
        raise SystemExit('FAIL | '+why)


def digest(f):
    return sha256(Path(f).read_bytes()).hexdigest()


def table(name):
    result={}
    for row in Path(name).read_text(encoding='utf-8').splitlines():
        m=re.fullmatch(r'([a-f0-9]{64})  ([a-zA-Z0-9_.-]+(?:/[a-zA-Z0-9_.-]+)*)',row)
        check(m is not None and all(t not in ('.','..') for t in m[2].split('/'))
              and m[2] not in result, 'malformed or duplicate entry in '+name)
        result[m[2]]=m[1]
    check(list(result)==sorted(result), 'manifest order '+name)
    return result


def inventory(with_inputs):
    check(digest(PINS)==INPUT_DIGEST, 'pinned input inventory')
    ext=table(PINS)
    check(CONTRACT in ext and all(k.startswith('verify/inputs/') for k in ext), 'input membership')
    local=table(PACKAGE)
    files=set(local)
    check(files==DYNAMIC|set(ext)|{RECEIPT}, 'manifest membership')
    expected=files|{PACKAGE}
    dirs={p.as_posix() for k in expected for p in Path(k).parents}-{'.'}
    found=set()
    for p in Path('.').rglob('*'):
        name=p.as_posix()
        check(not p.is_symlink(),'symlink '+name)
        if p.is_dir():
            check(name in dirs,'unexpected directory '+name)
        else:
            check(p.is_file() and name in expected,'unlisted file '+name)
            found.add(name)
    check(found==expected,'missing '+repr(expected-found))
    for k,h in local.items():
        check(digest(k)==h,'package bytes '+k)
    for k,h in ext.items():
        check(local[k]==h and (not with_inputs or digest(k)==h),'input bytes '+k)
    contract=Path(CONTRACT).read_bytes().splitlines()[2]
    for k in ('STATUS.md','HANDOFF.md','paper/main.tex'):
        check(Path(k).read_bytes().splitlines().count(contract)==1,'verbatim contract line 3 in '+k)
    status=Path('STATUS.md').read_text(encoding='utf-8')
    check('Rung 7 OPEN' in status and re.findall(r'^\| ([1-7])\. ',status,re.M)==list('1234567'),
          'Rung 7 and seven separate clauses')
    guide=Path('HANDOFF.md').read_text(encoding='utf-8')
    tex=Path('paper/main.tex').read_text(encoding='utf-8').split('Rung 7 OPEN.')[-1]
    check('Rung 7 OPEN' in guide and re.findall(r'^([1-7])\. ',guide,re.M)==list('1234567'),
          'guide assessment')
    check(len(re.findall(r'^\\item ',tex,re.M))==7,'paper assessment')
    r=json.loads(Path(RECEIPT).read_bytes())
    check(r['review']=={'status':'pending'} and r['unfiled'] is True
          and r['base_revision']==0 and r['patch']['main_manuscript_path']=='paper/main.pdf'
          and r['patch']['id']==r['lane_id']=='astrophysics-nonlinear-3d-damping','receipt status')
    check(r['evidence']==[{'path':k,'sha256':local[k]} for k in sorted(DYNAMIC)],
          'relative receipt evidence')
    print(f'PASS {SHOT} | {len(local)} closed files, {len(ext)} pinned inputs, '
          f'{len(DYNAMIC)} receipt hashes, contract and clauses', flush=True)


def run(argv, cwd='.', env=None):
    r=subprocess.run(argv,cwd=cwd,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if r.returncode or r.stderr:
        sys.stderr.buffer.write(r.stderr+r.stdout[-2800:])
        raise SystemExit('FAIL | '+argv[0])
    return r.stdout


def build(folder):
    folder=Path(folder)
    folder.mkdir()
    home=folder.resolve()
    env=dict(PATH=os.environ['PATH'], TZ='UTC', LC_ALL='C', SOURCE_DATE_EPOCH='1797724800',
             FORCE_SOURCE_DATE='1', HOME=str(home),TMPDIR=str(home),TMP=str(home),TEMP=str(home),
             TEXMFHOME=str(home/'texhome'),TEXMFVAR=str(home/'texvar'),
             TEXMFCONFIG=str(home/'texconfig'),VARTEXFONTS=str(home/'fonts'),
             XDG_CACHE_HOME=str(home/'cache'))
    state=None
    for i in range(3):
        run(['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error',
             '-file-line-error','-output-directory=../'+str(folder),'main.tex'],cwd='paper',env=env)
        now={p.name:p.read_bytes() for p in folder.iterdir() if p.suffix in ('.aux','.toc','.out')}
        check('main.aux' in now,'missing labels file')
        check(i<2 or state==now,'unstable auxiliary files')
        state=now
    log=(folder/'main.log').read_text(encoding='utf-8',errors='replace')
    bad=[l for l in log.splitlines() if re.search(
        r'(?:^|\s)warning(?:\s|:|$)|overfull|underfull|undefined references|missing character|^!|multiply defined',l,re.I)]
    check(not bad,'final TeX log\n'+'\n'.join(bad))
    pdf=folder/'main.pdf'
    meta=run(['pdfinfo',str(pdf)],env=env).decode()
    n=int(re.search(r'^Pages:\s+(\d+)',meta,re.M)[1])
    txt=run(['pdftotext','-layout',str(pdf),'-'],env=env).decode()
    pages=[s.strip() for s in txt.split('\f') if s.strip()]
    check(len(pages)==n and '??' not in txt and 'Rung 7' in ' '.join(txt.split()),
          'text, references or contract statement')
    labels=re.findall(rb'^\\newlabel\{([^}]+)\}',state['main.aux'],re.M)
    check(len(labels)==len(set(labels))>0,'duplicate or missing labels')
    run(['pdftoppm','-scale-to','480','-gray',str(pdf),str(folder/'page')],env=env)
    rasters=sorted(folder.glob('page-*.pgm'))
    check(len(rasters)==n,'page count')
    for p in rasters:
        data=p.read_bytes()
        check(data.startswith(b'P5') and sum(b<200 for b in data[60:])>400,'empty page '+p.name)
        parts=data.split(b'\n',3)
        w,h=map(int,parts[1].split())
        pixels=parts[3]
        check(len(pixels)==w*h and min(pixels[:8*w]+pixels[-8*w:])>235 and
              all(min(pixels[i*w:i*w+8]+pixels[(i+1)*w-8:(i+1)*w])>235 for i in range(h)),
              'ink in margin '+p.name)
    fonts=run(['pdffonts',str(pdf)],env=env).decode().splitlines()[2:]
    check(fonts and all(row.split()[-5]=='yes' and 'Type 3' not in row for row in fonts),
          'missing embedding or bitmap text')
    version=run(['pdflatex','--version'],env=env).decode().splitlines()[0]
    return (f'{SHOT} | {version}\n'
            f'Fresh three-pass build. Final warnings 0. Bad boxes 0. '
            f'{n} pages rendered. {len(fonts)} fonts embedded. {len(labels)} unique labels.\n'
            f'SHA256 {digest(pdf)}  paper/main.pdf\n').encode()


def main():
    check(sys.argv[1:] in ([],['--with-inputs']),'usage')
    inventory(bool(sys.argv[1:]))
    for name in DIAGNOSTICS:
        out=run([sys.executable,'-I','-B','-W','error','diagnostics/'+name+'.py'])
        check(out==Path('diagnostics/'+name+'.log').read_bytes(),'diagnostic log '+name)
        last=out.decode().splitlines()[-1]
        check(last.startswith('PASS '+name) and 'failing controls' in last,'missing controls '+name)
        count,label=DIAGNOSTICS[name]
        check(out.count(b'| rejected ')==count and f'{count} failing controls' in last,
              'control count '+name)
        trial=subprocess.run([sys.executable,'-I','-B','-W','error','diagnostics/'+name+'.py',
                              '--negative'],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        check(trial.returncode==1 and ('RuntimeError: ('+repr(label)+',').encode() in trial.stderr,
              'bad variant did not fail at '+label)
        print(last+' | injected fault rejected',flush=True)
    with TemporaryDirectory(prefix='.replay-',dir='.') as tmp:
        base=Path(tmp).name
        for name in ('first','second'):
            dst=Path(base,name)
            report=build(dst)
            check((dst/'main.pdf').read_bytes()==Path('paper/main.pdf').read_bytes(),
                  'archived PDF differs at '+name)
            check(report==Path('verify/build.log').read_bytes(),'build record '+name)
            print('PASS fresh build '+name,flush=True)
        print(report.decode().rstrip())
    inventory(bool(sys.argv[1:]))
    print('PASS archived PDF equals both fresh builds. Independent proof review pending.')


if __name__=='__main__':
    main()
