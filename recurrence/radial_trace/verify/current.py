"""Direct enclosed-shell work compared with the passage formula and radial current."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from star import Star

def integrate(X,v,B,u):
    # Locate changes in the indicator on a time mesh, without quadratic roots.
    def dist(t):
        return np.linalg.norm(X+t*v)-np.hypot(B,u*t)
    cap=4*np.linalg.norm(X)/(u-np.linalg.norm(v))+2*B
    grid=np.linspace(-cap,cap,2001)
    values=np.linalg.norm(X[None,:]+grid[:,None]*v,axis=1)-np.hypot(B,u*grid)
    edges=[brentq(dist,grid[j],grid[j+1],xtol=1e-14)
           for j in np.where(values[1:]*values[:-1]<0)[0]]
    def integrand(t):
        if dist(t)>0:
            return 0.
        return -(u*u*t)/np.hypot(B,u*t)**3
    borders=[-np.inf]+sorted(edges+[0.])+[np.inf]
    return sum(quad(integrand,l,r,epsabs=2.e-12,epsrel=2.e-12)[0]
               for l,r in zip(borders[:-1],borders[1:]))
def roots(X,v,B,u):
    a=u*u-v@v
    b=X@v
    disc=b*b+a*(X@X-B*B)
    if disc<=0:
        return 0.
    u1=(b-np.sqrt(disc))/a
    u2=(b+np.sqrt(disc))/a
    return 1/np.hypot(B,u*u1)-1/np.hypot(B,u*u2)
rng=np.random.default_rng(14)
for k in (1.1,1.5,2.9):
    star=Star(k)
    u=np.sqrt(2*(star.e0/3-(star.e0-1)))
    err, parity, gap, wrong, current, count=0.,0.,0.,0.,0.,0
    for i in range(42):
        X=rng.normal(size=3)
        X*=rng.uniform(.3,2)/np.linalg.norm(X)
        v=rng.normal(size=3)
        v*=rng.uniform(.2,1.38)/np.linalg.norm(v)
        for B in (0.,.19,.7):
            w=integrate(X,v,B,u)
            r=roots(X,v,B,u)
            C=2*(X@v)/(u*(X@X))
            err=max(err,abs(w-r))
            parity=max(parity,abs(w+roots(X,-v,B,u)))
            if B==0:
                wrong=max(wrong,abs(w+C))
                current=max(current,abs(w-C))
            else:
                gap=max(gap,abs(w-C))
            count+=1
    print(f"k={k:.1f} samples={count} root err={err:.3e} current err={current:.3e} "
          f"reversal err={parity:.3e} wrong sign={wrong:.3g} false extension to B>0={gap:.3g}")
    assert max(err,parity,current)<1e-9 and wrong>1 and gap>.2

# Why small impact must depend on the gap. A double root at a radius larger
# than the cutoff means that uniform derivative bounds would be invalid.
u=1.
v=.999
B=.1
t=B*v/np.sqrt(1-v*v)
R=np.hypot(B,t)
x=R-t*v
assert R>1 and abs(x*x-(1-v*v)*B*B)<1e-14
print(f"coalescing root control B=.1 v=.999 R={R:.5f}")
print("PASS direct shell work, oddness, diameter current and velocity-gap controls")
