"""Check the sign and density factor in the action of the chart Hamiltonian.
Finite increments of a pullback, plus a numerical area comparison in the original
radial volume. The chart density is deliberately far from constant.
"""
import numpy as np
from scipy.integrate import solve_ivp
def D(s,u,h):return (.32+.4*s+.1*h*u)
def beta(u):return np.exp(-u**2)
def bp(u):return -2*u*beta(u)
def G(s,u,h):return (1.2+.7*s+.2*s*s+.9*h*u)
def gr(s):return .7+.4*s
def chi(s):return np.exp(-3*(s-.35)**2)
def cp(s):return -6*(s-.35)*chi(s)
def test(h,bad=False):
    a=h**1.1
    def flow(x):
        def rhs(t,x):
            s,u=x
            den=1. if bad else D(s,u,h)
            return a*np.array([chi(s)*bp(u),-cp(s)*beta(u)])/den
        return solve_ivp(rhs,(0.,1.),x,method='DOP853',rtol=3.e-14,atol=3.e-15).y[:,-1]
    x=np.array([.22,-.7])
    y=flow(x)
    dx=1.e-5
    J=np.array([(flow(x+dx*v)-flow(x-dx*v))/(2*dx) for v in np.eye(2)]).T
    ratio=D(*y,h)/D(*x,h)*np.linalg.det(J)
    mass=(G(*y,h)-G(*x,h))*D(*x,h)
    expected=a*chi(x[0])*gr(x[0])*bp(x[1])
    return abs(ratio-1),abs(mass/expected-1)
for h in [.02,.005,.00125,.0003125]:
    ok,e=test(h)
    bad,ee=test(h,True)
    print('h %.6g area %.3g first variation error %.4g omitted Jacobian %.4g %.4g'%(h,ok,e,bad,ee))
    assert ok<1.e-8 and e<5*h and bad>1.e-6 and ee>.4
print('PASS weighted area and signed strip mass, the unweighted chart fails both')
