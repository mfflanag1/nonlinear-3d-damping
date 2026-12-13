"""Check two-branch density inversion and an angular tensor tracer.
Use exact polynomial velocity integrals, then direct trajectories in
a prescribed time-dependent central perturbation of the oscillator.
This is a diagnostic of the observable, not a VP existence test.
"""
import numpy as np
import sympy as s
from scipy.integrate import solve_ivp
l,u,v,z=s.symbols("l u v z",positive=True)
def forward(P,n):
    h=s.diff(l**n*P,l,n)/s.factorial(n-1)
    return s.cancel(s.integrate((z-l)**(n-1)*h,(l,0,z))/z**n)
# The angular factor kappa is included in h for this test.
P9=l+2*l**2-5*l**3
P8=-v*P9
A,B=forward(P8,8),forward(P9,9)
assert s.expand(v**8*A+v**9*B)==0
assert s.expand(u**8*A+u**9*B-u**8*(u-v)*P9.subs(l,z))==0
assert s.expand(v**9*B)!=0
print("PASS exact endpoint cancellation and single-power control.")

# Impose paired velocity reversal initially. Test transported cubics
# by integrating all 6 coordinates, with a small integrable error.
rng=np.random.default_rng(3120)
a=rng.normal(size=(64,6))
a=a/np.linalg.norm(a,axis=1)[:,None]
a=np.r_[a,a*np.array([1,1,1,-1,-1,-1])]
L0=np.cross(a[:,:3],a[:,3:])
weight=L0.prod(axis=1)*(a[:,:3]*a[:,3:]).sum(axis=1)
def move(t,y):
    p=y.reshape(-1,6)
    X=p[:,:3]
    r2=(X*X).sum(axis=1)
    accel=-X*(1+.0003*np.sin(2.13*t)/(1+t)**1.3/(1+r2))[:,None]
    return np.c_[p[:,3:],accel].ravel()
times=np.arange(81)*np.pi/4
out=solve_ivp(move,[0,times[-1]],a.ravel(),method="DOP853",t_eval=times,
              rtol=1.e-11,atol=1.e-13)
assert out.success
norms=[]
for p in out.y.T:
    X,V=np.split(p.reshape(-1,6),2,axis=1)
    L=np.cross(X,V)
    assert abs(L-L0).max()<1e-8
    moment=np.einsum("ni,nj,nk,n->ijk",L,L,L,weight*(X*V).sum(axis=1))
    norms.append(np.linalg.norm(moment))
ratios=np.array(norms)/norms[0]
print("min peak %.7f max trough %.7f"%(ratios[::2].min(),ratios[1::2].max()))
assert ratios[::2].min()>.99 and ratios[1::2].max()<.01

# At a non-axis-aligned position reverse only tangential velocity.
X=np.array([.31,-.4,.22])
V=a[:,3:]
W=2*(V@X)[:,None]*X/(X@X)-V
def contribution(V):
    return np.cross(X,V).prod(axis=1)*(V@X)
d=contribution(V)
assert abs(d+contribution(W)).max()<1e-14
assert abs(d+contribution(-V)).max()>1.e-4
print("PASS tensor oscillation, tangential reversal and wrong-reversal control.")
