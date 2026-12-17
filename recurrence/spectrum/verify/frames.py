"""Rotation optimization for a nonperiodically oriented quadrupole and an odd dipole.
Direct global orientation search in a small exactly enumerable Hilbert slice.
"""
import numpy as np
from scipy.spatial.transform import Rotation
from scipy.optimize import minimize

rng=np.random.default_rng(20261214)
def rot(A,r):
    Q=Rotation.from_rotvec(r).as_matrix()
    return Q@A@Q.T

def run(aligned):
    # Real traceless matrices are an isometric copy (after rescaling)
    # of normalized degree-two potential gradients. A vector gives degree one.
    a=np.array([[-2.,.5,1.5],[-1.,-.6,1.6],[-.6,-.4,1.],[-3.,1.,2.]])
    if aligned:
        a[:]=a[0]
    w=np.array([.1,.2,.4,.3])
    Q=Rotation.random(len(w),random_state=rng).as_matrix()
    data=[q@np.diag(e)@q.T for q,e in zip(Q,a)]
    dip=0. if aligned else .07
    def fun(x):
        A=[data[0]]+[rot(Y,r) for Y,r in zip(data[1:],x.reshape(-1,3))]
        V=np.einsum('n,nij->ij',w,A)
        return sum(u*np.linalg.norm(Y-V)**2 for u,Y in zip(w,A))+dip
    # Independent eigenvalue pairing gives the joint optimum for these profiles.
    analytic=np.sum(w[:,None]*(a-(w@a))**2)+dip
    fit=min(minimize(fun,rng.normal(size=9),method='BFGS',tol=1.e-9).fun for _ in range(6))
    wrong=fun(np.zeros(9))
    print(f"one orbit={aligned} numerical={fit:.8f} analytic={analytic:.8f} frozen frame={wrong:.7f}")
    assert abs(fit-analytic)<1.e-8 and wrong>fit+1
    if not aligned:
        assert analytic>.1 and fit>analytic-dip+.05
    else:
        assert fit<1.e-9
run(True)
run(False)
print("PASS independent rotations, changing shape and odd component of the error floor")
