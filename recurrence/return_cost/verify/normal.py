"""Independent stellar geometry, quadratic identity and scale checks.
These local computations do not integrate a nonlinear solution for long times.
"""
from fractions import Fraction as F
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from scattering import star

def geometry(k):
    U,fr=star(k)
    R=.91
    def B(q):
        return 2*q*U(np.sqrt(q))
    aR=R*R
    # The renormalized apsidal integral at j=0.
    ys,weights=roots_legendre(130)
    s=aR*np.sin((ys+1)*np.pi/4)**2
    D=2*(U(R)-U(np.sqrt(s)))/(aR-s)
    D0=2*U(R)/aR
    G1=np.dot(weights,(D**(-.5)-D0**(-.5))/s)*np.pi/2
    # Real time integration from the large turn, for both orientations.
    def integrate(j):
        def fun(t,Y):
            x,y,u,v=Y
            f=fr(np.hypot(x,y))
            return u,v,-f*x,-f*y
        def outer(t,Y):
            x,y,u,v=Y
            return x*u+y*v
        outer.direction=-1
        tr=solve_ivp(fun,(0,13),[R,0.,0.,j/R],events=outer,
                     method="DOP853",max_step=.037,rtol=1e-12,atol=1e-14)
        assert tr.success and len(tr.t_events[0])>=3
        return tr.y_events[0][1:3,:2],tr.t_events[0][1]
    h=3.e-5
    plus,T=integrate(h)
    minus,_=integrate(-h)
    jac=(plus[1,1]-minus[1,1])/(2*h)
    assert abs(jac-2*R*G1)<2.e-5 and jac>.1
    assert abs(jac+R*G1)>.1 and plus[0,0]<0<plus[1,0]
    assert abs(B(aR)-D0*aR*aR)<1e-12
    print(f"k={k:.2f} two-period transverse derivative {jac:.5f} "
          f"vs radial-edge integral {2*R*G1:.5f}; one-period sign rejected")
    return 2*np.pi/T

def identity(w):
    # A model torus at a stellar frequency with a genuine resonant line.
    # Independently solve the mode equations and integrate the product
    # in physical angle coordinates by a trigonometric rule.
    modes=np.array([[1,2],[3,1],[-1,2],[0,1],[4,0]])
    freq=modes@np.array([w,w/2])
    assert freq[2]==0
    x=modes@np.array([.78,-.95])
    keep=(np.abs(freq)>.07*np.linalg.norm(modes,axis=1))&(np.linalg.norm(modes,axis=1)<3.9)
    d=np.zeros_like(freq)
    d[keep]=x[keep]/freq[keep]
    y0=np.arange(5)*.08+.2+.25j
    def v(t):
        return np.exp(1j*np.arange(1,6)*.3*t)*np.linspace(.25,.75,5)
    def rhs(t,y):
        return -1j*freq*(y+v(t))
    t1=3.8
    tr=solve_ivp(rhs,(0,t1),y0,method="DOP853",rtol=1.e-12,
                 atol=2.e-14,dense_output=True)
    y1=tr.y[:,-1]
    u=np.arange(13)*2*np.pi/13
    angles=np.stack(np.meshgrid(u,u),axis=0).reshape(2,-1)
    phase=np.exp(1j*modes@angles)
    def physical(y):
        return 2*(y@phase).real
    def correction(y):
        return .5*np.mean(physical(y)*physical(y*d))
    loss=correction(y0)-correction(y1)
    s,W=roots_legendre(96)
    def work(mask):
        return t1*.5*sum(a*np.mean(physical(tr.sol(t))*physical(1j*x*v(t)*mask))
                         for t,a in zip((s+1)*t1/2,W))
    exact=work(keep)
    bad=work(keep|(freq==0))
    assert abs(loss-exact)<5.e-10 and min(abs(loss+exact),abs(loss-bad))>.01
    print(f"torus integral {exact:.8f} vs quadratic drop {loss:.8f}; "
          f"wrong-sign error {abs(loss+exact):.4f}, included resonance {abs(loss-bad):.4f}")

def ledger():
    for iota in (0,1):
        m=F(1,13+3*iota)
        lam=(4+iota)*m
        cost=min(lam-m,1-2*m-2*lam)-(2+iota)*m
        assert cost==m
    m=F(1,9)
    lam=4*m
    cost=min(lam-m,1-F(4,3)*lam-F(2,3)*m,F(5,3)-2*m-2*lam)-2*m
    assert cost==m and 1-2*m==F(7,9)
    # Collar volume, linear tail and weighted Casimir error.
    s=F(2,7)
    assert min(2*s/2,(1-2*s)*F(2,3),1-F(5,2)*s)==s
    assert 1-F(7,2)*s<=0
    print("balanced costs 1/13, 1/16, 1/9, 2/7; extra full derivative fails")
for k in (1.04,1.5,2.61,3.45):
    w=geometry(k)
identity(w)
ledger()
