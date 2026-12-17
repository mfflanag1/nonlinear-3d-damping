"""Floating radial response, separate from the interval witness. No spectral exclusion."""
import numpy as np
from scipy.integrate import solve_ivp, cumulative_simpson, simpson
from scipy.optimize import brentq
from scipy.special import beta, gammainc, gamma
from scipy.linalg import eigh
from numpy.polynomial.legendre import leggauss


def star(k):
    n = k+1.5
    def ode(r, z):
        return z[1], -max(z[0],0)**n-2*z[1]/r
    def edge(r,z):
        return z[0]
    edge.terminal = True
    sol = solve_ivp(ode, [1e-7,100], [1-1.e-14/6,-1e-7/3], rtol=5e-14,
                    atol=2e-15, dense_output=True, method='DOP853',
                    events=edge, max_step=.045)
    R = sol.t_events[0][0]
    def state(y):
        return sol.sol(np.sqrt(y).ravel()).reshape((2,)+np.shape(y))
    def A(y):
        return 2*y*state(y)[0]
    def dA(y):
        z=state(y)
        return 2*z[0]+np.sqrt(y)*z[1]
    c = brentq(dA,0,R**2)
    return R,c,A,dA,state


def orbits(a,b,A,dA,N):
    t = np.linspace(0,np.pi,N+1)
    p = np.sin(.5*t)**2
    y = a[:,None]+(b-a)[:,None]*p
    aa,bb=A(a),A(b)
    d = (bb-aa)/(b-a)
    C = np.empty_like(y)
    C[:,0] = (dA(a)-d)/(b-a)
    C[:,-1] = (d-dA(b))/(b-a)
    s=p[1:-1]
    C[:,1:-1] = (A(y[:,1:-1])-(aa[:,None]*(1-s)+bb[:,None]*s))/(
        (b-a)[:,None]**2*(s*(1-s)))
    assert C.min()>0
    dt = 1/np.sqrt(C)
    T = simpson(dt,x=t,axis=1)
    phase=np.pi*cumulative_simpson(dt,x=t,axis=1,initial=0)/T[:,None]
    return t,y,d,C,dt,T,phase


def response(k,I,N,harmonics=10):
    R,c,A,dA,state=star(k)
    l,u=leggauss(I)
    l,u=(l+1)/2,u/2
    a=c*l**1.5
    bm=np.array([brentq(lambda y:A(y)-A(ai),c,R**2+1e-9) for ai in a])
    b=a[:,None]+(bm-a)[:,None]*(1-(1-l[None,:])**2)
    jac=(u*1.5*c*l**.5*(bm-a))[:,None]*(2*(1-l)*u)[None,:]
    a=np.broadcast_to(a[:,None],b.shape)
    keep=(b-a>0.015)
    a,b,jac=[x[keep] for x in (a,b,jac)]
    # Subtract each basis value at R, then extend by zero. Only
    # nonconstant radial Fourier modes enter, so the shift drops out.
    rates=np.geomspace(.026,3.2,12)
    H=rates[:,None]+rates[None,:]
    gram=2*rates[:,None]*rates[None,:]*gamma(2.5)*gammainc(2.5,H*R**2)/H**2.5
    T0=orbits(np.array([0.]),np.array([R**2]),A,dA,N)[5][0]
    forms=[np.zeros_like(gram) for _ in range(3)]
    mass=0
    maxT=0
    for start in range(0,len(a),480):
        part=slice(start,start+480)
        t,y,d,C,dt,T,phase=orbits(a[part],b[part],A,dA,N)
        maxT=max(maxT,T.max())
        if not T.max()<T0: raise ArithmeticError("sampled period exceeds proposed edge")
        weights=jac[part]*C[:,0]*C[:,-1]*(b[part]-a[part])/2
        weights*=T*k*(d/2)**(k-1)/(4*np.sqrt(2)*beta(1.5,k+1))
        mass+=weights.sum()
        prob=dt/T[:,None]*np.tile([2.,4.],N//2+1)[:N+1]*np.pi/(3*N)
        prob[:,[0,-1]]/=2
        h=np.exp(-y[:,:,None]*rates)
        h-=np.einsum("ij,ijk->ik",prob,h)[:,None,:]
        # Exact static variance before angular quadrature. Add only the
        # frequency-dependent excess for the first few harmonics.
        hf=h.reshape((-1,len(rates)))
        static=hf.T@(hf*(weights[:,None]*prob).ravel()[:,None])
        for L in forms:
            L+=static
        for j in range(1,harmonics+1):
            F=np.einsum('bn,bnj->bj',np.cos(phase*j)*prob,h)
            for L,rel in zip(forms[1:],[.99,1.]):
                r2=(rel*T/T0/j)**2
                L+=F.T@(F*(2*weights*r2/(1-r2))[:,None])
    check=(k+1.5)*R**3*np.sum(l**2*u*state((R*l)**2)[0]**(k+.5))
    assert abs(mass/check-1)<.0003
    top=lambda L:eigh(L,gram,eigvals_only=True)[-1]
    vals=np.array([top(L) for L in forms])
    assert np.all(np.diff(vals)>0) and vals[0]<1
    print(f"k={k:.8f} I={I:2d} N={N:3d} T0={T0:.6f} sampled_max/T0={maxT/T0:.9f} "
          f"mass_ratio={mass/check:.7f} static={vals[0]:.7f} .99={vals[1]:.7f} edge={vals[2]:.8f}")
    return vals[-1]


def packets():
    R,c,A,dA,_=star(1.5)
    b=.62*R**2
    base=orbits(np.array([0.]),np.array([b]),A,dA,512)[5][0]
    print("k=1.5 free orbit samples. Offsets ell 0,1,2 from 2pi/T*, pi/T*, 0.")
    print("J, frequency offsets, compact-observation scale (unspecified constant)")
    for a in [1.e-2,1.e-4,1.e-6,1.e-8]:
        t,y,d,C,_,T,_=orbits(np.array([a]),np.array([b]),A,dA,512)
        # Subtract constant-C part analytically to resolve the radial boundary layer.
        Delta=np.pi+np.sqrt(a*b)*simpson((np.sqrt(C[0,0]/C[0])-1)/y[0],x=t)
        J=np.sqrt(a*b*C[0,0])
        offsets=np.array([2*np.pi*(1/T[0]-1/base), Delta/T[0]-np.pi/base,
                          (2*Delta-2*np.pi)/T[0]])
        scale=J*(1+abs(np.log(J)))**(1/3)
        print(f"{J:.7e}",*(f"{x:.6e}" for x in offsets),f"{scale:.6e}")
        assert Delta>np.pi
    assert np.max(np.abs(offsets))<.001 and scale<.001


if __name__=='__main__':
    print("FP only. Assumed edge T(e0,0), finite basis and quadrature, no embedded or nonradial test.")
    for I,N in [(36,96),(64,160)]:
        ks=[1.01,1.24,1.24253548,1.245,1.5,2.,2.5]
        values=[response(k,I,N) for k in ks]
        assert min(values[:2])>1>max(values[3:])
        print("FAIL expected: k=1.5 edge-form value > 1")
        print("FAIL expected: k=1.01 has sampled value <= 1")
    packets()

