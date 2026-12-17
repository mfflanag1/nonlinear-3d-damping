"""Surface contact refinement. Integrate the unscaled two-dimensional
test in (frequency, turn ratio), including an exterior collar b >= -y.
An interior quadratic fold and an endpoint quadratic fold have different
powers in the action measure. The second control flattens that measure."""
import numpy as np
from numpy.polynomial.legendre import leggauss
z,w=leggauss(64)
def norms(k,center,r,core):
    y=r if core else .001*r
    x=.72*r
    t0=-y if core else r/2
    offsets=y*2**np.arange(13)
    v=np.r_[0.,x,x+offsets,x-offsets]
    knots=np.unique(np.r_[t0,v[(v>t0)&(v<r)],r])
    dt=np.diff(knots)[:,None]*.5
    t=(knots[:-1,None]+dt*(z+1)).ravel()[:,None]
    wt=(dt*w).ravel()[:,None]
    # t=b+(a-center)^2. Split the inner quadrature at the vacuum.
    cut=np.sqrt(np.maximum(t,0.))
    hi=np.sqrt(np.maximum(t+y,0.))
    tot=np.zeros(3)
    for sign in ([1,-1] if center else [1]):
        for l,h in [(np.zeros_like(t),cut),(cut,hi)]:
            off=l+.5*(z+1)*(h-l)
            a=center+sign*off
            assert a.min()>=0 and a.max()<=1
            jac=a*(1-a*a)
            b=t-off**2
            pr=(np.maximum(b,0)+y)**(k-1)
            pole=(off**2-1-x+1j*y)/((t-x+1j*y)**2*(x-1j*y))
            dm=.5*(h-l)*w*wt*abs(pole)**2
            tot+=np.array([np.sum(dm*pr*jac),np.sum(dm*pr**2*jac),np.sum(dm*pr)])
    return y**1.5*np.sqrt(tot)
for k,center in [(1.36,0.),(1.86,.5)]:
    tau=.5 if center else 1.
    pred=[(k+tau-3)/2,k-2+tau/2,(k+.5-3)/2]
    for core in [True,False]:
        p=norms(k,center,1.e-5,core)
        q=norms(k,center,1.e-9,core)
        slope=np.log(q/p)/np.log(1.e-4)
        print("k %.2f tau %.1f core %d observed "%(k,tau,core)+" ".join("%.5f"%v for v in slope))
        assert max(abs(slope-pred))<1e-4
        if not center:
            assert slope[2]<slope[0]-.24
print("PASS weighted shell and core at two low indices, flattened endpoint loses a quarter power")
