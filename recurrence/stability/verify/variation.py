"""Compare re-sorted Newton energies with the independent coarea and field Hessians."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'casimirs'/'verify'))
from primary import Primary,np,CubicSpline,simpson,pi,roots_legendre
for k in (1.5,2.,2.6):
    S=Primary(k,nr=1250,nv=168,ns=620)
    r=S.r
    V=S.V
    def h(r): return r*r*np.exp(-r*r/6)
    def cumulative(g):
        return CubicSpline(r,g).antiderivative()(r)
    def coarea(t):
        a,w=roots_legendre(160)
        z=(1+a)/2
        R=np.sqrt(np.maximum(CubicSpline(V,r*r)(t),0))
        x=R[:,None]*(1-z*z)
        W=w*z*x*x*np.sqrt(np.maximum(t[:,None]-CubicSpline(r,V)(x),0.))
        return (W*h(x)).sum(axis=1)/W.sum(axis=1)
    ts=np.linspace(0,1.,701)
    P=CubicSpline(ts,np.r_[0.,coarea(ts[1:])])
    vmax=np.sqrt(2*np.maximum(1-V,0))[:,None]
    v=vmax*S.z
    E=V[:,None]+v*v/2
    px=k*S.amp*np.maximum(1-E,0)**(k-1)
    dh=-px*(h(r)[:,None]-P(np.minimum(E,1.)))
    source=4*pi*r*r*(4*pi*vmax*v*v*S.w*dh).sum(axis=1)
    m=cumulative(source)
    first=-.5*simpson(h(r)*source,x=r)
    second=.5*simpson((m[1:]/r[1:])**2,x=r[1:])
    assert first>second>0 and abs(m[-1])<5.e-6
    def measure(x):
        # Define the phase input with the perturbed potential, then recover the
        # actual field from its density. These two potentials are distinct.
        A=V+x*h(r)
        ell=S.pull(A)
        from scipy.optimize import brentq
        b=brentq(lambda t:ell(t)-1.,.97,S.ts[-1])
        vs=np.sqrt(2*np.maximum(0,b-A))[:,None]
        v=vs*S.z
        f=S.law(ell(np.minimum(A[:,None]+v*v/2,b)),[])
        mass=cumulative(4*pi*r*r*(4*pi*vs*v*v*S.w*f).sum(axis=1))
        return mass,S.step(A,[],True)[1]
    m0,H0=measure(0)
    results=[]
    for x in (6.e-4,2.e-4):
        mp,Hp=measure(x)
        mm,Hm=measure(-x)
        coef=(Hp+Hm-2*H0)/(2*x*x)
        force=.5*simpson(((mp-mm)[1:]/(2*x*r[1:]))**2,x=r[1:])
        results.append((abs(coef/(first-second)-1),abs(force/second-1),abs(coef/first-1)))
    err,Ferr,wrong=results[-1]
    print('k %.2f  energy %.3e  force %.3e  dropping self-energy %.3f'%
          (k,err,Ferr,wrong))
    assert err<.003 and Ferr<.002 and wrong>.05
print('PASS actual Newton second variation, force slope and failure without field feedback')
