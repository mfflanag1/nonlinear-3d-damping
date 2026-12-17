"""Nested force gradients and local time normalization in three frames.

Compute accelerations by differentiating a full scalar potential. Check
the cumulative moving-frame acceleration, then integrate one characteristic
entirely in the deepest quadratic ball with an independent ODE solver.
"""
from math import pi
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import betainc, beta


nu = np.array([1., np.sqrt(1.2), np.sqrt(.93), np.sqrt(1.12)])
# physical inner radii of three nested transitions
inner = np.array([.22,.054,.012])
eta = np.array([.032,.021,.0035])
g = nu[:-1]
p = np.eye(3)
q = np.roll(p,-1,axis=0)
b = np.array([.6,.74,.61])


def centers(t, k=0):
    phase = g*t+k*pi/2
    z = (eta*g**k)[:,None]*(np.cos(phase)[:,None]*p+(b*np.sin(phase))[:,None]*q)
    return np.cumsum(z, axis=0)


def potential(t,x,wrong=False):
    disp = x-centers(t)
    r2 = np.sum(disp**2,axis=1)
    cut = betainc(7,7,np.clip((3.-r2/inner**2)/2,0.,1.))
    coeff = nu[1:]**2-nu[:-1]**2
    if wrong:
        coeff /= nu[:-1]**2
    return .5*(x@x+(coeff*r2)@cut)


def grad(t,x,wrong=False):
    h = 1.e-4
    diff = []
    for unit in p:
        def f(j):
            return potential(t,x+j*h*unit,wrong)
        diff.append((-f(2)+8*f(1)-8*f(-1)+f(-2))/(12*h))
    return np.array(diff)


def rhs(t,z):
    # physical derivative of the same scalar potential for the ODE
    x,v = z[:3],z[3:]
    disp = x-centers(t)
    r2 = np.sum(disp**2,axis=1)
    a = np.clip((3.-r2/inner**2)/2,0.,1.)
    cut = betainc(7,7,a)
    dc = -(.5/inner**2)*(a*(1.-a))**6/beta(7,7)
    coeff = (nu[1:]**2-nu[:-1]**2)*(cut+r2*dc)
    return np.r_[v,-x-coeff@disp]


def main():
    err, wrong = 0.,0.
    for t in np.linspace(0.,23.,64):
        C, acc = centers(t),centers(t,2)
        for i in range(3):
            for direction in p:
                x = C[i]+.79*inner[i]*direction
                # next shell must be strictly away
                if i<2: assert np.linalg.norm(x-C[i+1])>np.sqrt(3)*inner[i+1]
                pred = acc[i]-nu[i+1]**2*(x-C[i])
                err = max(err,np.linalg.norm(-grad(t,x)-pred))
                wrong = max(wrong,np.linalg.norm(-grad(t,x,True)-pred))
    print(f"three frame acceleration error {err:.2e}, "
          f"omit time rescaling {wrong:.2e}")
    assert err<2.e-10 and wrong>.001
    x0, v0 = np.array([.002,.001,-.001]),np.array([-.001,.002,-.001])
    z0 = np.r_[centers(0.)[-1]+x0,centers(0.,1)[-1]+v0]
    times = np.linspace(0.,62.,901)
    sol = solve_ivp(rhs,[0.,62.],z0,method="DOP853",t_eval=times,
                    rtol=2.e-11,atol=3.e-14)
    assert sol.success
    loc = sol.y[:3].T-np.array([centers(t)[-1] for t in times])
    def check(freq):
        prediction = np.outer(np.cos(freq*times),x0)+np.outer(np.sin(freq*times),v0)/freq
        return np.max(np.linalg.norm(loc-prediction,axis=1))
    print(f"deep orbit max error {check(nu[-1]):.2e}, "
          f"use parent clock {check(nu[-2]):.2e}")
    assert check(nu[-1]) < 2.e-9 and check(nu[-2]) > .003
    print("PASS cumulative translations, frequency factors and particle flow")


if __name__ == "__main__":
    main()
