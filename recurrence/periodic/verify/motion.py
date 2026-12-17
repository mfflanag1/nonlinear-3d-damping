"""Compute the moving field from a compensated source by radial mass quadrature.

Test one noncircular interior orbit and one exterior orbit. The profile is a
uniform spherical background with a regular concentration compensated by
an underdensity, and a thin fixed outer extension. This tests the physical
force and accelerating change of frame without an angular lift calculation.
"""
from math import pi
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre, beta
import numpy as np

q,w = roots_legendre(32)
q,w = .5*(1.+q),.5*w
r0 = .82
eta = .03
e1 = np.array([1.,0.,0.])


def excess(r):
    a = r/r0
    # negative part proportional to (1-a^2)^3 ensures positivity
    k = beta(1.5,4.)/beta(1.5,15.)
    return .75*(k*(1.-a*a)**14-(1.-a*a)**3)


def dF(x):
    r = np.linalg.norm(x)
    m = min(r,r0)
    M = 3*m**3*np.dot(w*q*q,excess(m*q))
    return -x*(M/r**3)


def bg(x):
    return -x/max(1.,(np.linalg.norm(x)/1.13)**3)


def orbit(x,v,moving,correction=True):
    def rhs(t,z):
        a,b=z[:3],z[3:]
        c = eta*np.sin(t)*e1 if moving else 0.*e1
        F = bg(a)+dF(a-c)
        if moving and not correction:
            # translating all of the interior background instead
            F = bg(a-c)+dF(a-c)
        return np.r_[b,F]
    initial = np.r_[x,v+(eta*e1 if moving and np.linalg.norm(x)<1 else 0.)]
    sol = solve_ivp(rhs,(0.,12.),initial,t_eval=np.linspace(0.,12.,300),
                    method="DOP853",rtol=4.e-12,atol=5.e-14)
    assert sol.success
    return sol.y[:3].T


def main():
    print(f"excess mass {3*r0**3*np.dot(w*q*q,excess(r0*q)):.2e}")
    for name,x,v in [("inside",[.22,0.,0.],[0.,.37,.05]),
                     ("outside",[1.025,0.,0.],[0.,1.025,0.])]:
        x,v = np.array(x),np.array(v)
        a = orbit(x,v,False)
        b = orbit(x,v,True)
        bad = orbit(x,v,True,False)
        goal = a.copy()
        if name=="inside":
            goal[:,0] += eta*np.sin(np.linspace(0.,12.,300))
        good = np.max(np.linalg.norm(b-goal,axis=1))
        wrong = np.max(np.linalg.norm(bad-goal,axis=1))
        print(f"{name} maximum trajectory error {good:.2e}, "
              f"move harmonic background {wrong:.2e}")
        assert good<2.e-8 and wrong>.005
    print("PASS force from mass integrals and the translating primary")


if __name__=="__main__":
    main()
