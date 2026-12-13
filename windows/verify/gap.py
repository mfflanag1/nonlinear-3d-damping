"""Finite-rank radial response on an actual normalized star.
Recover a subcontinuum mode, then test both kinetic adjoint identities
on a mixed state. This is floating point evidence, not an exclusion
or existence certificate."""
import numpy as np
from star import Star,gauss
from scipy.special import gamma
from scipy.optimize import brentq

def run(k,N,nb,nH):
    s=Star(k)
    norm=s.rho(0.)*gamma(k+2.5)/((2*np.pi)**1.5*gamma(k+1)*(-1-s.U(0))**(k+1.5))
    # Coordinates a=y*b, b=apocenter squared. Resolve both edge corners.
    u,q=gauss(N)
    u,q=(u+1)/2,q/2
    omega0=2*np.pi/s.period(0,1,256)
    edges=np.linspace(0,1,nb+1)
    size=np.sqrt(np.diff(edges**3)/3)
    phi=(np.arange(180)+.5)*np.pi/180
    n=np.arange(1,nH+1)
    cs=[]
    ws=[]
    for j in range(N):
        y=u[j]**2
        def energy(b):
            return (s.U(np.sqrt(b))-y*s.U(np.sqrt(b*y)))/(1-y)
        end=brentq(lambda b:energy(b)+1,0,1)
        b=end*(1-u*u)
        a=y*b
        e,l=s.constants(a,b)
        assert (e< -1).all()
        slope=lambda t: 2*(e-s.U(np.sqrt(t)))-s.mass(np.sqrt(t))/np.sqrt(t)
        jac=-slope(a)*slope(b)/(2*(1-y))
        r2=a[:,None]+(b-a)[:,None]*np.sin(phi/2)**2
        U=s.U(np.sqrt(r2.ravel())).reshape(r2.shape)
        D=2*r2*(e[:,None]-U)-l[:,None]
        assert D.min()>0
        dt=np.pi/len(phi)/4*(b-a)[:,None]*np.sin(phi)/np.sqrt(D)
        T=2*dt.sum(axis=1)
        omega=2*np.pi/T
        theta=(dt.cumsum(axis=1)-.5*dt)*omega[:,None]
        p=k*norm*(-1-e)**(k-1)
        wt=4*np.pi**2*T*p*jac*2*end*u*q*2*u[j]*q[j]
        V=np.clip(edges[1:]-np.sqrt(r2[:,:,None]),0,1/nb)/size
        F=2*np.cos(n[None,:,None]*theta[:,None,:])*(dt/T[:,None])[:,None,:]
        C=(F@V)*np.sqrt(wt[:,None,None])
        cs.append(C.reshape(-1,nb))
        ws.append((omega[:,None]*n).ravel())
    c=np.vstack(cs)
    w=np.hstack(ws)
    assert w.min()>omega0*.9999
    def matrix(tau):
        return c.T@((2*w**2/(w**2-tau**2))[:,None]*c)
    def largest(tau):
        return np.linalg.eigvalsh(matrix(tau))[-1]
    hi=min(omega0,w.min())*.99999
    print("k %.2f N %d static %.6f near edge %.6f"%(k,N,largest(0),largest(hi)))
    assert largest(0)<1
    if k>1.4:
        assert largest(hi)<1
        return
    tau=brentq(lambda x:largest(x)-1,0,hi,xtol=3e-14)
    v=np.linalg.eigh(matrix(tau))[1][:,-1]
    # Variables h in orthonormal kinetic coordinates, potential = -C^T h.
    C=np.vstack([c,c])
    w=np.r_[w,-w]
    V=C@v
    h=-w/(w+tau)*V
    dt=lambda h:-1j*w*(h-C@(C.T@h))
    mode=np.linalg.norm(dt(h)-1j*tau*h)/np.linalg.norm(h)
    # Pairing uses coefficients at -n on the adjoint side.
    Q=V/(1j*(tau+w))
    R=-Q/(1j*(w+tau))
    S=-C.T@(-1j*w*R)
    alt=np.sin(4.3*w)*V
    state=h+.43*alt
    Y=-C.T@state
    err1=abs(Q@dt(state)-1j*tau*(Q@state))
    err2=abs(R@dt(state)-1j*tau*(R@state)-Q@state+S@Y)
    wrong=abs(R@dt(state)-1j*tau*(R@state)-Q@state-S@Y)
    wrongQ=V/(1j*(tau-w))
    other=abs(wrongQ@dt(state)-1j*tau*(wrongQ@state))
    print("frequency/edge %.7f mode %.1g adjoint %.1g %.1g controls %.4g %.4g"%
          (tau/omega0,mode,err1,err2,wrong,other))
    assert max(mode,err1,err2)<1e-8 and min(wrong,other)>1e-4
    return tau/omega0
a=run(1.05,16,28,8)
b=run(1.05,31,52,12)
assert abs(a-b)<.003
run(1.5,24,36,10)
print("PASS gap frequency refinement, adjoint and both sign controls.")
