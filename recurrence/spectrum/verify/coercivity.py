"""Energy-shell subtraction and its translation exception in the chosen units."""
from orbits import Star,pi
from scipy.special import roots_legendre,beta
from scipy.linalg import eigvalsh
from scipy.optimize import brentq
import numpy as np


def gl(n):
    t,w=roots_legendre(n)
    return (t+1)*.5,w*.5


def project(k):
    S=Star(k)
    N=k+1.5
    amplitude=(3/(4*pi))/(4*pi*np.sqrt(2)*beta(1.5,k+1))
    radii=np.array([.23,.45,.9,1.8,3.6,7.2])[:,None]
    def value(r):
        return (1.+(r/radii)**2)**(-.5)
    x,w=gl(210)
    r=x/(1-x)
    D=-r*value(r)**3/radii**2
    G=(D*(w*r*r/(1-x)**2))@D.T
    E,dE=gl(240)
    raw=np.zeros_like(G)
    sub=np.zeros_like(G)
    for e,de in zip(E,dE):
        outer=brentq(lambda r:S.W(r)-e,0.,S.R)
        r=outer*(1-x*x)
        shell=w*(2*outer*x)*r*r*np.sqrt(2*np.maximum(0.,e-S.W(r)))
        mu=4*pi*4*pi*de*k*amplitude*(1.-e)**(k-1)*shell
        f=value(r)
        raw+=(f*mu)@f.T
        h=f-(f@shell/sum(shell))[:,None]
        sub+=(h*mu)@h.T
    # Check the phase normalization against the stellar density Hessian.
    x,w=gl(520)
    r=S.R*x
    f=value(r)
    mass=3*N*np.maximum(1.-S.W(r),0.)**(N-1)*r*r*w*S.R
    direct=(f*mass)@f.T
    err=np.max(abs(raw-direct))/np.max(abs(direct))
    a,b=eigvalsh(sub,G)[-1],eigvalsh(raw,G)[-1]
    H=S.W(r,1)
    deriv=3*np.maximum(1.-S.W(r),0.)**N-2*H/r
    def test(l):
        l2=l*(l+1)
        energy=S.R*(w@(r*r*deriv**2+l2*H**2))+(4+l2)*S.M**2/(3*S.R**3)
        return mass@H**2/energy
    t,u=test(1),test(2)
    print(f"k {k:.2f}, radial projected {a:.6f}, raw {b:.6f}, "
          f"translation {t:.9f}, quadrupole trial {u:.6f}, "
          f"normalization error {err:.2e}")
    assert 0.<a<1.<b and abs(t-1)<1.e-7 and u<.85 and err<1.e-4


if __name__=="__main__":
    for k in (1.15,1.5,2.25,3.1):
        project(k)
    print("PASS finite-dimensional coercivity checks and the translation exception")
