"""Run shipped review commands on a byte-checked, disposable copy of the forward corpus."""
import os,sys,hashlib,pathlib,tempfile,shutil,subprocess,concurrent.futures
P=pathlib.Path
here=P(__file__).resolve().parents[1]
rec=here.parent
base=rec.parent
work=rec/'work'/'track_a'
work.mkdir(exist_ok=True,parents=True)
assert rec.name=='recurrence' and here.name=='track_a'
workers=2
assert os.environ['PYTHONDONTWRITEBYTECODE']=='1' and os.environ['OPENBLAS_NUM_THREADS']=='1'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def inventory():
    common=[base/'tumbling',base/'passage',base/'independent_audit_forward_xvi_xvii_20261213',rec/'paper',rec/'verify']
    def allowed(p):
        return not p.name.startswith('.') and p.name not in ['__pycache__','work','scratch']
    def files(p):
        if not allowed(p) and 'independent_audit_forward_xvi_xvii_20261213' not in p.parts:return
        if p.is_symlink():raise ValueError('unexpected symlink '+str(p))
        if p.is_dir():
            for f in sorted(p.iterdir()):yield from files(f)
        elif p.is_file():yield p
    for p in common:yield from files(p)
    for p in sorted(rec.iterdir()):
        if p==here or p in common or p.name in ('work','fable_existence'):continue
        if p.name.startswith('independent_audit_'):
            if p.name=='independent_audit_center_20261213':
                yield from files(p)
                continue
            if (p/'REVIEW.md').is_file():
                for q in p.iterdir():
                    if q.is_file() and q.name in ('REVIEW.md','FILES.sha256'):yield q
            continue
        yield from files(p)
    for f in ('REVIEW.md','FILES.sha256'):
        yield base/'independent_audit_catchup_20261213'/f
def pin():
    return {str(f.relative_to(base)):h(f) for f in inventory()}
def stage(output):
    paths=pin()
    for name,digest in sorted(paths.items()):
        src=base/name
        dst=output/name
        dst.parent.mkdir(exist_ok=True,parents=True)
        shutil.copyfile(src,dst)
        assert h(dst)==digest
    return paths
def run(casedir):
    s=casedir/'recurrence'
    order=['chains','reversals','radial_range','fixed_angle','lift_revision','return_cost','periodic_revision','transmission','vacuum','square','review_response','virial','radial_trace','single_orbit']
    names=['.']+[f.parent.parent.name for f in s.glob('*/verify/reproduce.sh') if f.parent.parent.name!='area_adjoint' and f.parent.parent.name!='track_a']
    assert set(order)<=set(names)
    names=order+sorted(set(names)-set(order))
    if len(sys.argv)>1:
        assert set(sys.argv[1:])<=set(names)
        names=sys.argv[1:]
    print('payload tests',len(names),'workers',workers,flush=True)
    def execute(name):
        d=s/name
        tmp=pathlib.Path(tempfile.mkdtemp(prefix='run.',dir=casedir))
        log=casedir/('run-'+('xviii' if name=='.' else name)+'.log')
        # Each child inherits the low priority and one-thread environment.
        with log.open('w') as out:
            args=['sh','verify/reproduce.sh']+(['--exact'] if name=='counterrotation' else [])
            env=dict(os.environ,TMPDIR=str(tmp),PYTHON='/Users/maxf/miniforge3/bin/python3',
                     PATH='/Users/maxf/miniforge3/bin:'+os.environ['PATH'])
            r=subprocess.run(args,cwd=d,stdout=out,stderr=subprocess.STDOUT,env=env)
        lines=log.read_text(errors='replace').splitlines()
        status='PASS' if not r.returncode else 'FAIL'
        print(status,name,lines[-1][:105] if lines else '-',flush=True)
        return name,r.returncode
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        results=dict(pool.map(execute,names))
    failed=sorted(name for name,x in results.items() if x)
    print('total',len(results),'failed',len(failed),failed)
    return failed

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    output=P(tempfile.mkdtemp(prefix='corpus.',dir=work))
    print('disposable root',output,flush=True)
    original=stage(output)
    (output/'INPUT.sha256').write_text(''.join(v+'  '+k+'\n' for k,v in sorted(original.items())))
    print('staged',len(original),'pins',h(output/'INPUT.sha256'),flush=True)
    failed=run(output)
    assert original==pin()
    for name,digest in original.items():assert h(output/name)==digest,name
    print('PASS start/end original and copy pins')
    if failed:sys.exit(1)
