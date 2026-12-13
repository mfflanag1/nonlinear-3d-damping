"""Hamiltonian label controls on an auxiliary torus with indefinite
Hessian. Integrate Hamilton's equations after a nonlinear canonical
shear. Contrast with a volume-preserving shift depending on the angle.
Use the induced integral on the transported curve as a second check."""
import numpy as np
from scipy.integrate import solve_ivp
D=np.array([[.2,.3,-.1],[.3,-.4,.3],[-.1,.3,.2]])
assert np.min(np.linalg.eigvalsh(D))<0<np.max(np.linalg.eigvalsh(D))
w=np.array([2.,-1.,1.])
p=np.array([.23,.48,.05])
x=np.array([.22,.16,.42])
B=np.array([1.,1.,2.])
C=np.array([1.,2.,0.])
def shear(q,good):
    # C has zero frequency on the resonant orbit. Replace its
    # gradient direction by B to keep volume and change circulation.
    v=C if good else B
    J=.08*np.cos(B@q)*np.outer(B,B)-.045*np.sin(C@q)*np.outer(v,C)
    disp=.08*np.sin(B@q)*B+.045*np.cos(C@q)*v
    return disp,J
def H(a):
    return 1.4+w@(a-p)+(a-p)@D@(a-p)/2
for good in (True,False):
    def rhs(s,Z):
        q,a=Z[:3],Z[3:6]
        d,J=shear(q,good)
        grad=w+D@(a-d-p)
        return np.r_[grad,J.T@grad,a@grad-H(a-d)]
    y0=np.r_[x,p+shear(x,good)[0],0.]
    sol=solve_ivp(rhs,(0,2*np.pi),y0,rtol=1e-12,atol=1e-14,method='DOP853')
    assert sol.success
    y=sol.y[:,-1]
    err=np.linalg.norm(y[:6]-y0[:6]-np.r_[2*np.pi*w,np.zeros(3)])
    A=2*np.pi*(p@w-H(p))
    act=y[-1]-A
    tran=2*np.pi*np.mean([shear(x+t*w,good)[0]@w for t in np.arange(256)*2*np.pi/256])
    print("canonical %d winding residual %.2g action defect %.2g circulation change %.2g"%(good,err,act,tran))
    if good:
        assert max(abs(err),abs(act),abs(tran))<1e-9
    else:
        assert err>.01 and abs(act)>.03 and abs(tran)>.05
print("PASS canonical action and winding preserved, volume alone fails both checks.")
