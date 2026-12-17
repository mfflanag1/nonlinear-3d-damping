"""Shoot from a regular polytropic center into a prescribed two-value match.

This is an independent check of the implicit function step. The target is
fixed, and the bridge is integrated in ellipsoidal velocity coordinates.
No part of the test assumes that the outer target is independent of the
bridge in the actual construction.
"""
from math import pi
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root
from scipy.special import roots_legendre

d = .012
Si = 1.-2.*d
u,w = roots_legendre(60)
u,w = (u+1.)/2.,w/2.
D = 128.
target = np.array([-.436,.896726])


def bridge(r,W,tau):
    cutoff = 1.-2.*W/Si
    if cutoff<=0.: return 0.
    return (tau*4*pi*(cutoff*Si)**1.5/(1-r*r/Si)
            * np.dot(u*u*w,np.exp(-1./(cutoff*(1-u*u)))))


def outputs(k,par,tau):
    C,mu = par
    def rhs(x,z):
        y,m = z
        return [m/(x*x), x*x*(
            3*mu**2*max(1.-y,0.)**(k+1.5)
            +4*pi*bridge(x/D,C+D*y,tau)/D**3)]
    eps=1.e-6
    sol=solve_ivp(rhs,(eps,D/2),[mu**2*eps**2/2,mu**2*eps**3],
                  rtol=2.e-11,atol=5.e-13,method="DOP853")
    assert sol.success and sol.y[0,-1]>1.
    return np.array([C+D*sol.y[0,-1],sol.y[1,-1]])


def jac(k,par,tau):
    cols=[]
    for e,h in zip(np.eye(2),[.01,.0005]):
        def g(sign):
            return outputs(k,par+sign*h*e,tau)
        cols.append((g(-2)-8*g(-1)+8*g(1)-g(2))/(12*h))
    return np.array(cols).T


def main():
    for k in [1.25,1.7,2.45]:
        M = outputs(k,[0.,1.],0.)[1]
        mu = M/target[1]
        C = target[0]-outputs(k,[0.,mu],0.)[0]
        par = np.array([C,mu])
        jac0 = jac(k,par,0.)
        deriv = -M/mu**2
        assert abs(np.linalg.det(jac0)-deriv)<2.e-5
        tau=.002
        miss = outputs(k,par,tau)-target
        fit = root(lambda q: outputs(k,q,tau)-target,par,tol=2.e-11)
        residual = np.linalg.norm(fit.fun)
        print(f"k {k:.2f} det {np.linalg.det(jac0):.6f} vs {deriv:.6f}, "
              f"positive bridge refit {residual:.2e}, fixed mass parameter error {miss[1]:.2e}")
        assert residual < 1.e-8 and abs(miss[1])>.001
        assert abs(np.linalg.det(jac(k,fit.x,tau))) > .15
    print("PASS center shooting including a positive connecting population")


if __name__=="__main__":
    main()
