"""Couple the inner band edge to an actual regular center, with bridge.

Use the same physical velocity cutoff as the analytic proof at the inner
join. On the harmonic interval the bridge is below the working precision.
Bound that small omitted density directly. Continue independently from
the center and the harmonic side to the normalization sphere.
"""
import numpy as np
from scipy.optimize import root
from scipy.integrate import solve_ivp
from band import Band, rho
from shoot import outputs,bridge,d,Si,D


def inner_end(band,tau):
    def rhs(t,x):
        s=1.+t*d
        W=.5*s-x[0]*d*d
        den=band.density(s,2*s*x[0]*32**2)+bridge(np.sqrt(s),W,tau)
        return [-x[1]/(2*s**1.5),2*np.pi*np.sqrt(s)*(den-rho)]
    q=solve_ivp(rhs,(-5.,-8.),[0.,0.],rtol=1.e-9,atol=2.e-12,
                max_step=.04,method="DOP853")
    assert q.success
    s=1.-8*d
    assert band.density(s,2*s*q.y[0,-1]*32**2)==0.
    return np.array([s*.5-q.y[0,-1]*d*d,s**1.5+q.y[1,-1]*d])


def continuation(y0,left,right,tau):
    def rhs(r,u):
        W,M=u
        return M/r**2,4*np.pi*r*r*bridge(r,W,tau)
    sol=solve_ivp(rhs,(left,right),y0,rtol=2.e-12,atol=2.e-14,
                  method="DOP853",max_step=.025)
    assert sol.success
    return sol.y[:,-1]


def main():
    band=Band(d)
    ri=np.sqrt(1.-8*d)
    tau=.002
    residual=bridge(np.sqrt(1-5*d),.5*(1.-5*d),tau)
    # Harmonic inner velocity domain increases inwards. Thus the
    # preceding residual is the largest one in the harmonic interval.
    assert residual<5.e-14
    target=inner_end(band,tau)
    half=continuation(target,ri,.5,tau)
    assert target[1]-half[1]>1.e-5
    print(f"unlifted harmonic bridge <= {residual:.2e}, matched mass "
          f"{half[1]:.8f}, outer part of bridge {target[1]-half[1]:.4e}")
    for k in (1.15,1.5,2.65):
        mref=outputs(k,[0.,1.],0.)[1]
        mu=mref/half[1]
        C=half[0]-outputs(k,[0.,mu],0.)[0]
        ans=root(lambda z:outputs(k,z,tau)-half,[C,mu],tol=1.e-11)
        fresh=continuation(outputs(k,ans.x,tau),.5,ri,tau)
        err=np.linalg.norm(fresh-target)
        badfit=root(lambda z:outputs(k,z,tau)-target,[C,mu],tol=1.e-11)
        wrong=continuation(outputs(k,badfit.x,tau),.5,ri,tau)
        bad=np.linalg.norm(wrong-target)
        print(f"k {k:.2f} D={D:.0f} C {ans.x[0]:.7f} mu {ans.x[1]:.8f}, "
              f"true match {err:.3e}, wrong matching radius {bad:.2e}")
        assert err<2.e-8 and bad>1.e-3
    print("PASS coupled inner collar, bridge and center boundary data")


if __name__=="__main__":
    main()
