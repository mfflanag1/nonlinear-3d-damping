"""Local consistency and optional comparison with the pinned project tree."""
import hashlib,sys,re,os,subprocess,tempfile,shutil
from pathlib import Path
D=Path(__file__).resolve().parents[1]
R=D/'repairs'
C=R/'context'
if not __debug__:raise RuntimeError("checks must be enabled")
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):
    rows=p.read_text().splitlines()
    files={r[66:]:r[:64] for r in rows}
    assert len(files)==len(rows) and all(re.fullmatch('[a-f0-9]{64}',s) for s in files.values())
    assert all('..' not in Path(p).parts and not Path(p).is_absolute() for p in files)
    return files
roots=load(D/'notes/INPUT.sha256')
audit=load(D/'audits/REPORTS.sha256')
assert len(roots)==2876 and len(audit)==18
assert len(set(audit)-set(roots))==1
assert all(v==roots.get(path,v) for path,v in audit.items())
prior=load(R/'ORIGINALS.sha256')
context=load(C/'SOURCES.sha256')
for name,h in list(prior.items())+list(context.items()):assert roots['recurrence/'+name]==h
if len(sys.argv)>1:
    assert sys.argv[1:]==['--repository']
    for name,h in list(roots.items())+list(audit.items()):
        assert sha(D.parents[1]/name)==h,name
    print('PASS repository matches all 2876 recorded inputs and 18 report pins')
    raise SystemExit()
record=(D/'verify/CORPUS.log').read_text().splitlines()
assert record[0].split()[-1]==sha(D/'notes/INPUT.sha256')
assert record[-2]=='total 72 failed 0 []' and record[-1]=='PASS start/end original and copy pins'
cases=[r.split()[1] for r in record[2:-2] if r.startswith('PASS ')]
assert len(cases)==len(set(cases))==72
group=(D/'audits/COVERAGE.md').read_text()
assert all(name in group for name in [k.removeprefix('recurrence/') for k in audit])
out=(D/'audits/TRANSCRIPT.log').read_text()
assert sum(s.startswith('===== run-') for s in out.splitlines())==72
assert all('===== run-'+('xviii' if name=='.' else name)+'.log =====' in out for name in cases)
print('PASS inventory consistency, 72 transcript headers and 18 report entries (historical runs)')
with tempfile.TemporaryDirectory(dir=os.environ['TMPDIR']) as tmp:
    work=Path(tmp)
    edited=[]
    for k in context:
        if not (C/k).is_file():continue
        (work/k).parent.mkdir(exist_ok=True,parents=True)
        shutil.copyfile(C/k,work/k)
        edited.append(k)
    assert len(edited)==7 and len(context)==11
    args=['patch','-f','-s','-F','0','-p1','-i',str(C/'notes.patch')]
    subprocess.run(args[:1]+['-R']+args[1:],cwd=work,check=True)
    for name in edited:assert sha(work/name)==context[name],name
    assert set(context.values())=={context[name] for name in edited}
    subprocess.run(args,cwd=work,check=True)
    for name in edited:assert sha(work/name)==sha(C/name),name
    print('PASS both patch directions, seven earlier texts and four matched source aliases')
