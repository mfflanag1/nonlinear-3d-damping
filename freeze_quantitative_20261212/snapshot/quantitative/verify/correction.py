"""Finite-dimensional moving Fredholm example with a deliberately missing row."""
import numpy as np
from scipy.linalg import null_space
g=np.random.default_rng(4763)
n=63
q,_=np.linalg.qr(g.normal(size=(n,n)))
p=q[:,:6]; E=p@p.T
mat=lambda:g.normal(size=(n,n))/np.sqrt(n)
C,G,Z=mat(),mat(),mat()
# A+K has a true left null direction, while the extra column pairs with it.
def op(t):
    A=np.eye(n)+.06*C+t*.02*G
    D=-np.outer(p[:,0],p[:,0])+.06*p[:,1:]@p[:,1:].T@Z+.003*(np.eye(n)-E)@G+t*.05*Z
    M=(np.eye(n)+D)@A
    b=p[:,[0]]+t*p[:,[1]]
    return A,D,M,b
A,D,M,b=op(0.)
assert len(null_space(M.T).T)==1
L=np.c_[M,b]
assert np.linalg.svd(L,compute_uv=False)[-1]>.5
lift=np.linalg.lstsq(L,p,rcond=None)[0]
assert np.linalg.norm(L@lift-p)<1.e-12
target=g.normal(size=n)
for t in [0.,.02,.07]:
    A,D,M,b=op(t)
    H=np.c_[M,b]@lift@p.T
    F=np.eye(n)+(np.eye(n)-H)@D
    assert np.linalg.norm(F-np.eye(n),ord=2)<.25
    z=np.linalg.solve(F,target)
    ordinary=np.r_[np.linalg.solve(A,z),0.]
    correction=lift@(p.T@(D@z))
    pair=ordinary-correction
    good=np.linalg.norm(np.c_[M,b]@pair-target)
    bad=np.linalg.norm(np.c_[M,b]@(ordinary+correction)-target)
    assert good<1e-12 and bad>1.e-3
    print('parameter',t,'residual below 1e-12, wrong-sign control %.5g'%bad)
print('PASS singular model, finite rank correction and moving inverse.')
