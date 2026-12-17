"""Direct force differences with a free frame parameter.

A unit ball plus an interior excess. The latter replaces the mass of a
slightly smaller uniform ball by a compact primary of radius 1/D. Work
directly with the two resulting forces, never use the split norm identity
to integrate the objective. The tested densities are piecewise constant.
"""
from math import pi
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import minimize_scalar

a,w=roots_legendre(32)
c,b=roots_legendre(48)
c=c[None,:]
s=np.sqrt(1.-c*c)


def test(D):
    d=.08/D
    r0=1.-4*d
    def direct(residual,co_move=False):
        y=residual-d
        # The full integration grid follows all derivative changes on
        # each spherical interface. Use inverse radius on the far tail.
        cuts=[0.,2.,.25,.5]+[2.**i/D for i in range(10) if 2.**i/D<1.]
        for R,H in ((1.,d if co_move else y),(r0,residual),(1./D,residual)):
            cuts.extend([R-abs(H),R,R+abs(H)])
        cuts=np.unique([x for x in cuts if x>=0.])
        def grid(u):
            return (u[:-1,None]+(a+1.)*.5*np.diff(u)[:,None]).ravel(),(
                w*.5*np.diff(u)[:,None]).ravel()
        r,dr=grid(cuts)
        t,dt=grid(np.array([0.,.5]))
        r,dr=np.r_[r,1./t][:,None],np.r_[dr,dt/t**2]
        def change(h,R):
            r1=np.sqrt((r*c-h)**2+(r*s)**2)
            A=np.maximum(r,R)**-3
            B=np.maximum(r1,R)**-3
            return np.array([r*s*(A-B),r*c*(A-B)+h*B])
        # Co-move control omits the stationary part of the rotation frame.
        # It translates every component by the same amount.
        err=change(residual if co_move else y,1.)+r0**3*(
            change(residual,1./D)-change(residual,r0))
        return (2*pi/d**2)*np.dot(dr*r[:,0]**2,(err**2).sum(0)@b)
    opt=minimize_scalar(lambda v:direct(d*v),bounds=(-.7,1.4),
                        method="bounded",options={"xatol":1.e-11})
    assert opt.success
    C=np.sqrt(opt.fun)
    # Independent diagnostic for the predicted order of the frame mismatch.
    strain=(r0**6*D**3-r0**3)*opt.x
    bad=direct(0.,True)
    unshifted=np.sqrt(direct(d))
    print(f"D={D} min gap/d {C:.7f}, normalized residual {strain:.7f}, "
          f"fixed frame {unshifted:.4f}, whole-star shift control {bad:.1g}")
    assert bad<1.e-9 and .9<strain<1.1
    assert unshifted>C*5.
    return abs(C-2*np.sqrt(pi))


if __name__=="__main__":
    errors=[test(D) for D in (6,12,24,48)]
    assert max(errors)<.035 and errors[-1]<.002 and errors[0]>8*errors[-1]
    print("PASS direct minimization and limiting frame coefficient")
