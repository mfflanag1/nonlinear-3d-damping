"""Time-ordered correlation. Compare direct pairings and independently
restarted rectangles. The perturbation has instantaneous skew generators."""
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(25)
N=128
h=1/N
A=np.kron(np.diag([9.,-4.,17.]),np.array([[0.,-1.],[1.,0.]]))
C=np.diag(np.repeat([1.7,-.63,.8],2))
H=rng.normal(size=A.shape)
H=H-H.T
v=rng.normal(size=(4,6))
s=np.arange(N)*h
f=np.column_stack([np.cos(8*s),s*s,np.sin(4*s),np.cos(6*s)])@v
Cbad=C+A/7
def flows(pert):
    out=[np.eye(6)]
    for t in s[:-1]:
        out.append(expm(h*(A+pert*np.cos(3*t)*H))@out[-1])
    return np.array(out)
def pull(W,v):
    return np.einsum("nji,nj->ni",W,v)*h
def ordered(W,R):
    early=pull(W,f@R.T)
    late=pull(W,f)
    return np.triu(early@late.T,1).sum()+.5*(early*late).sum()
F,T=flows(0),flows(.8)
V=pull(F,f).sum(axis=0)
sym=.5*V@C@V
err=abs(ordered(F,C)-sym)
control=abs(ordered(F,Cbad)-.5*V@Cbad@V)
actual=ordered(T,C)-ordered(F,C)
def halves(W,lo,mid,hi,bad):
    a=pull(W[lo:mid],f[lo:mid]@C.T).sum(axis=0)
    b=pull(W[mid:hi],f[mid:hi]).sum(axis=0)
    # For a consistent restart both factors must use the same reference label.
    return (W[lo]@a)@(W[mid if bad else lo]@b)
def restart(bad):
    total=0.
    for q in range(7):
        r=2**q
        for i in range(0,N,2*r):
            total+=halves(T,i,i+r,i+2*r,bad)-halves(F,i,i+r,i+2*r,bad)
    return total
print("free symmetry %.3g  wrong adjoint %.3g  ordered correction %.6f  restart err %.3g  inconsistent %.3g" %
      (err,control,actual,abs(restart(False)-actual),abs(restart(True)-actual)))
assert err<1e-12 and control>.001
assert abs(actual)>.001 and abs(restart(False)-actual)<1e-12
assert abs(restart(True)-actual)>.001
print("PASS self-adjoint time triangle and comparison by seven restart levels")
