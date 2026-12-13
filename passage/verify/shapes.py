"""Optimize a common rotation directly on real symmetric traceless
matrices. The prediction uses just two complex radial inner products."""
import numpy as np
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation
rng=np.random.default_rng(27182)
S=np.diag([1.,-1.,0])/np.sqrt(2)
T=np.array([[0.,1.,0.],[1.,0.,0.],[0.,0.,0.]])/np.sqrt(2)
def real(u):
    return (u.real[:,None,None]*S-u.imag[:,None,None]*T)/np.sqrt(2)
def best(u,v):
    A,B=real(u),real(v)
    def score(p):
        R=Rotation.from_rotvec(p).as_matrix()
        return -np.sum(A*(R@B@R.T))
    pts=rng.normal(size=(12,3))*1.4
    vals=[-minimize(score,p,method="BFGS",tol=1.e-9).fun for p in pts]
    return max(vals)
def random():
    a=rng.normal(size=(2,6))
    x=a[0]+1j*a[1]
    return x/np.linalg.norm(x)
err=[]; loss=[]
for j in range(14):
    u,v=random(),random()
    a,b=abs(u@v.conj())/2,abs(u@v)/2
    optimum=best(u,v)
    err.append(abs(optimum-max(a,b)))
    loss.append(optimum-a)
print("14 pairs maximum discrepancy %.2g missing reflected term %.4g"%(max(err),max(loss)))
assert max(err)<1.e-7 and max(loss)>.05
# Degenerate cases include real radial profiles and circular polarization.
for q in (0.,.27,.79,1.):
    a,b=np.sqrt((1+q)/2),np.sqrt((1-q)/2)
    u=np.array([a,1j*b,0,0])
    v=np.array([0,0,a,1j*b])
    assert abs(best(u+v,-u+v))<1.e-9
    errs=[]
    for phi,psi in rng.uniform(-np.pi,np.pi,size=(5,2)):
        observed=2-2*best(np.exp(1j*phi)*u+v,np.exp(1j*psi)*u+v)
        expected=2-2*max(abs(np.cos((phi-psi)/2)),q*abs(np.cos((phi+psi)/2)))
        errs.append(abs(observed-expected))
    assert max(errs)<1.e-7
    print("q %.2f half turn %.9f maximum squared error %.2g"%(q,np.sqrt(2-2*best(u+v,-u+v)),max(errs)))
# Negative control: the first two radial amplitudes are identical.
assert abs(best(2*u,-2*u)-2)<1.e-8
print("PASS common three-dimensional rotations and the full limiting distance function.")
