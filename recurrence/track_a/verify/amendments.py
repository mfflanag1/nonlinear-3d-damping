"""Reverse and reapply the amendments in scratch. Replay all successor proof checks."""
from pathlib import Path
import os, subprocess, hashlib, tempfile, shutil, sys
if not __debug__:
    raise RuntimeError("checks must be enabled")
D = Path(__file__).resolve().parents[1]
R = D/"repairs"
assert os.environ["PYTHONDONTWRITEBYTECODE"]=="1"
assert os.environ["OPENBLAS_NUM_THREADS"]=="1"
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(cwd,args,**kw):
    return subprocess.run(args,cwd=cwd,check=True,stdout=subprocess.PIPE,**kw).stdout
def patch_check(tmp):
    src={line[66:]:line[:64] for line in (R/"ORIGINALS.sha256").read_text().splitlines()}
    assert len(src)==67
    for k in src:
        assert not Path(k).is_absolute() and '..' not in Path(k).parts
        f=tmp/k
        f.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(R/k,f)
    alt=list((R/"base_logs").glob("*.log"))
    assert len(alt)==6
    for file in alt:shutil.copyfile(file,tmp/"fixed_angle"/"verify"/file.name)
    opts=["patch","-s","-f","-F","0","-p1","-i",str(R/"amendments.patch")]
    run(tmp,opts[:1]+["-R"]+opts[1:])
    for k,v in src.items():assert h(tmp/k)==v,k
    assert sum(h(tmp/k)!=h(R/k) for k in src if not k.endswith('.log'))==13
    run(tmp,opts)
    for k in src:
        if k.startswith('fixed_angle/verify/') and k.endswith('.log') and Path(k).name in {p.name for p in alt}: continue
        assert (R/k).read_bytes()==(tmp/k).read_bytes(),k
    for k in ('fixed_angle','radial_range'):
        assert (R/'chains/paper/main.tex').read_bytes()==(R/k/'notes/inputs/chains.tex').read_bytes()
    print('PASS 67 original pins after reverse patch, 13 amendments and both dependent copies')
def replay(name,script,log=None,**env):
    log=log or script
    packet=R/name
    out=run(packet,[sys.executable,'-B','-W','error',f'verify/{script}.py'],
            env=dict(os.environ,**env))
    assert out==(packet/'verify'/(log+'.log')).read_bytes(),(name,script,log)
    print('PASS',name,log)
with tempfile.TemporaryDirectory(dir=os.environ['TMPDIR']) as d:patch_check(Path(d))
if len(sys.argv)>1:
    assert sys.argv[1:]==['--sources']
    raise SystemExit()
for packet,names in [('chains','chains split profiles edge mixed quartic'),
                     ('radial_range','turns moments zero detune shot winding')]:
    for sc in names.split():replay(packet,sc)
fixed='fixed_angle'
for sc in ('certify','bridge','controls'):
    p=subprocess.run([sys.executable,'-B','-O',f'verify/{sc}.py'],cwd=R/fixed,capture_output=True)
    assert p.returncode and b'RuntimeError: checks must be enabled' in p.stderr,sc
print('PASS three -O negative controls')
replay(fixed,'controls')
for n in ('172','244'):
    replay(fixed,'certify','check-'+n,CERT_BITS=n,NEG='0')
    replay(fixed,'certify','check-neg-'+n,CERT_BITS=n,NEG='1')
    replay(fixed,'bridge','bridge-'+n,CERT_BITS=n,NEG='1')
for sc in ('precision','compare'):replay(fixed,sc,CERT_BITS='244',NEG='1')
print('PASS 21 byte-exact logs')
