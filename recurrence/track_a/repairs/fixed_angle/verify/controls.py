"""Input integrity and floating controls. No endpoint is generated here."""
if not __debug__:
    raise RuntimeError("checks must be enabled")
import json
from pathlib import Path
import numpy as np
from maps import Trial, Map, alpha, T
from contextlib import redirect_stdout
from io import StringIO

# The first table defines the whole affine family with this one modification.
def read(name):
    s=json.loads((Path(__file__).resolve().parent/name/'population.json').read_text())
    assert all(len(x[2])==2 for x in s['modes'])
    for tag in ('initial','modes'):
        assert len(set(tuple(x[:2]) for x in s[tag]))==len(s[tag])
    return s['initial']

a,b=read('data'),read('second')
assert a==[[1,0,"-0.38325316793149","0.76585158927798"],
           [2,2,"-0.09353614486348","0.02326540902778"],
           [3,0,"-0.00211646877789","0.00006613965037"],
           [4,2,"0.00038958918374","-0.00000126872668"],
           [5,0,"0.00000000000000","0.00000000000000"],
           [5,4,"-0.00009230513986","-0.00000042074282"],
           [6,2,"-0.00011460213620","0.00000003538046"],
           [6,6,"0.00020205620781","-0.00000041630391"]]
a[-1][2]="-0.00010000000000"
assert a==b
print("PASS exact input tables and distinct modes")

with redirect_stdout(StringIO()):
    c=Trial(10)
flow=c.integrate(c.seed)
end=flow.y[:,-1].reshape(c.seed.shape)
phase=np.exp(-2j*c.m[:,None]*alpha)
reverse=c.integrate(phase*end.conj())
miss=np.linalg.norm(reverse.y[:,-1]- (phase*c.seed).ravel())/np.linalg.norm(c.seed)
wrong=np.linalg.norm(reverse.y[:,-1]-c.seed.ravel())/np.linalg.norm(c.seed)
assert miss<3.e-11 and wrong>1.e-2
print(f"reflected population error {miss:.3e} unreflected target {wrong:.3e}")
p,z=.43,.368
def pair(p,z,jet=False):
    return Map(c,flow).apply(p,z,jet=jet)[:,0]
u=pair(p,z,True)
d=1.e-5
df=np.column_stack([(pair(p+d,z)-pair(p-d,z))/(2*d),
                    (pair(p,z+d)-pair(p,z-d))/(2*d)])
err=np.max(abs(u[2:].reshape(2,2)-df))
wrong=np.max(abs(u[2:].reshape(2,2)-df.T))
print(f"tangent error {err:.3e} transposed {wrong:.3e}")
assert err<1.e-7 and wrong>.1
# H0 M H0 = M^-1, with a compensating lift in pair().
back=pair(-u[0],u[1])
rev=max(abs(back[0]+p),abs(back[1]-z))
assert rev<1.e-9
print(f"paired reversibility {rev:.3e}")
print("PASS reversibility and variational flow with failing controls")
