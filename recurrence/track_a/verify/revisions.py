"""Create checked successor copies only, with a patch against the original packet files."""
import difflib, hashlib, os, shutil, subprocess
from pathlib import Path
root=Path(__file__).resolve().parents[1]
orig=root.parent
dest=root/'repairs'
if not __debug__ or (dest/'amendments.patch').exists():
    raise RuntimeError('provenance generator requires an empty successor with assertions on')
srcpin={}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(rel):
    p=orig/rel
    srcpin[rel]=sha(p)
    return p.read_text()
def save(rel,data):
    out=dest/rel
    out.parent.mkdir(exist_ok=True,parents=True)
    out.write_text(data)
def substitute(s,a,b):
    assert s.count(a)==1,a
    return s.replace(a,b)
def guard(s):
    return substitute(s,'import '+('os' if '\nimport os\n' in s else 'json')+'\n',
        'if not __debug__:\n    raise RuntimeError("checks must be enabled")\nimport '+('os' if '\nimport os\n' in s else 'json')+'\n')
names=('chains','radial_range','fixed_angle')
for name in names:
    p=orig/name
    for row in (p/'PACKAGE.sha256').read_text().splitlines():
        code,q=row.split('  ',1)
        assert sha(p/q)==code,q
    for src in sorted((p/'verify').iterdir()):
        if src.suffix in ('.py','.sh','.log') and src.name!='reproduce.sh':
            save(str(src.relative_to(orig)),load(str(src.relative_to(orig))))
    for src in sorted((p/'notes/inputs').iterdir()):
        if src.is_file():save(str(src.relative_to(orig)),load(str(src.relative_to(orig))))
    for sub in ('STATUS.md','HANDOFF.md','paper/main.tex'):
        save(name+'/'+sub,load(name+'/'+sub))
for f in ['data/paths','second/paths','data/population','second/population']:
    rel='fixed_angle/verify/'+f+'.json'
    save(rel,load(rel))
patch=orig/'area_test/notes/chains-lemma6.patch'
subprocess.run(['patch','-f','-s','-F','0','-p1','-i',str(patch)],cwd=dest,check=True)
new=(dest/'chains/paper/main.tex').read_text()
assert "H\\\"older in $\\rho$" in new
for name in ('radial_range','fixed_angle'):
    rel=name+'/notes/inputs/chains.tex'
    assert load(rel)==load('chains/paper/main.tex')
    save(rel,new)
rel='fixed_angle/paper/main.tex'
s=load(rel)
s=substitute(s,r'10^{-14}+1.48\cdot10^{-15}/w',r'10^{-14}+(1.28+1.48/w)10^{-15}')
s=substitute(s,r'$23$. Include the conjugate waves.',r'$23$. The initial data include the zero row $(5,0)$ explicitly.'+'\nInclude the conjugate waves.')
s=substitute(s,r'X<2.83\cdot10^{-12}',r'X<2.84\cdot10^{-12}')
save(rel,s)
for script in ['bridge','certify','controls']:
    rel=f'fixed_angle/verify/{script}.py'
    s=load(rel)
    if script!='certify':
        s=guard(s)
    if script=='certify':
        assert 'if not __debug__:' in s
        s=substitute(s,"assert max(delta)<R('1e-32')","assert all(d<R('1e-32') for d in delta)")
        s=substitute(s,"    small=xbound(R('1e-12'))","    small=xbound(R('1e-12'))\n    assert small<R('2.84e-12')")
    if script!='controls':
        s=substitute(s,"+R('1.48e-15')/w","+R('1.28e-15')+R('1.48e-15')/w")
    save(rel,s)
for name in names:
    header=('# Successor copy for Track A\n\n'
            'The source packet and the independent report remain frozen. This copy includes the corrected shell proof of chains Lemma 6, using one-dimensional radial Hölder after integration on each spherical shell. The critical condition is p > 3. Use the [revision instructions](../README.md) in place of historical build paths and review status below.\n\n')
    if name=='fixed_angle':
        header+=('The two-population interval test concerns the fitted table. It does not rule out the perturbative branch of radial_range Theorem 6. The table requires the third population for zero spin. The revised verifier charges both velocity terms, checks both mismatch radii separately and rejects disabled assertions. The initial zero coefficient at degree five, order zero is explicit.\n\n')
    if name=='radial_range':
        header+=('Theorem 7 uses the proof of the Forward XIII shell estimate at radius aε and the stated inputs of XII and XIV. Its finite list of returns cannot be iterated at fixed amplitude by this theorem.\n\n')
    for sub in ('STATUS.md','HANDOFF.md'):
        rel=name+'/'+sub
        save(rel,header+'## Archived entry follows\n\n'+load(rel))
patchlines=[]
for rel in sorted(srcpin):
    src=orig/rel
    assert srcpin[rel]==sha(src)
    new=(dest/rel).read_text()
    old=src.read_text()
    if new!=old:
        patchlines.extend(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'a/'+rel,'b/'+rel))
(dest/'amendments.patch').write_text(''.join(patchlines))
(dest/'ORIGINALS.sha256').write_text(''.join(srcpin[k]+'  '+k+'\n' for k in sorted(srcpin)))
print('verified immutable original inputs',len(srcpin),'amendments',sum(v.startswith('--- a/') for v in patchlines))
