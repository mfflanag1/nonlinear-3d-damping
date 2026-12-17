"""Dynamical and numerical checks of the drift estimates.
All dynamics here use prescribed central potentials. No long-time force
decay or frequency-density hypothesis is certified by these controls.
"""
from fractions import Fraction as Q
from math import pi
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import roots_legendre
from scattering import star

def differentiation(k):
    U,f=star(k)
    n,w=roots_legendre(140)
    def V(x):
        return np.exp(-1.3*x*x)
    def experiment(a,c):
        ell=2*(U(c)-U(a))/(a**-2-c**-2)
        E=U(a)+ell/(2*a*a)
        r0=(a+c)/2
        def action(e,s):
            def speed(x):
                return 2*(e-U(x)-s*V(x))-ell/x**2
            lo=brentq(speed,.01,r0,xtol=1e-14)
            hi=brentq(speed,r0,2.,xtol=1e-14)
            x=(lo+hi)/2+(hi-lo)/2*np.sin(n*pi/2)
            return w@(np.sqrt(speed(x))*np.cos(n*pi/2))*(hi-lo)/4
        # Completely separate time-domain orbit average.
        def eq(t,y):
            r,b,u=y
            return b,ell/r**3-f(r)*r,V(r)
        def peri(t,y):
            return y[1]
        peri.direction=1
        tr=solve_ivp(eq,(0,12),[a,0.,0.],events=peri,method="DOP853",
                     rtol=2e-12,atol=1e-14,max_step=.03)
        P=tr.t_events[0][1]
        mean=tr.y_events[0][1,2]/P
        I=action(E,0.)
        def inverse(s):
            return brentq(lambda e: action(e,s)-I,E-.0002,E+.0002,xtol=2e-14)
        h=1e-5
        fixed=(inverse(h)-inverse(-h))/(2*h)
        material=(action(E+h*V(a),h)-action(E-h*V(a),-h))/(2*h)
        expected=(V(a)-mean)*P/(2*pi)
        assert max(abs(mean-fixed),abs(expected-material))<1.e-7
        assert abs(V(a)-fixed)>.02 and abs(material-V(a)*P/(2*pi))>.1
        print(f"k={k:.2f} turns {a:.2f},{c:.2f} dE|I {fixed:.6f} "
              f"orbit mean {mean:.6f} dI|z {material:.6f} "
              f"omission {V(a)*P/(2*pi)-material:.6f}")
    experiment(.18,1.28)
    experiment(.62,.81)

def ledger():
    for alpha in [Q(1),Q(1,2),Q(1,20)]:
        beta=2*alpha/(3-2*alpha)
        gamma=beta/4
        assert gamma==alpha/2-beta*(1-alpha)/2
        p0=1-alpha/(18-6*alpha)
        assert (1-p0)/gamma==(2*p0-1)/(3+beta)
        p=(p0+1)/2
        a=((1-p)/gamma+(2*p-1)/(3+beta))/2
        assert max(1-p-a*gamma, (3+beta)*a+1-2*p,
                   1-p+(a/2+Q(1,2)-p)/3)<0
    def upgraded(p):
        return (4*p-2)/5-2*(1-p)
    assert upgraded(Q(6,7))==0 and upgraded(Q(5,6))<0
    # Time-frequency sampling multiplicity is controlled only with 1/n.
    for j in [100,1000,10000]:
        n=np.arange((j+2)//3,j+1)
        assert (1/n).sum()<1.2 and len(n)>j/2
    print("ordinary endpoint 11/12 upgraded 6/7; 5/6 fails, omitted 1/n unbounded")

def central():
    # Reference uniform mass inside a unit radius, replaced inside R
    # by mass accumulating as r^5/R^2. Central lower bound then fails.
    # Direct outer and inner radial field distances determine the powers.
    x,w=roots_legendre(80)
    r=(x+1)/2
    radii=2.**(-np.arange(2.,10.))
    diff=np.array([np.sqrt((w/2)@((R*r-R*r**3)**2*(R*r)**2)*R)
                   for R in radii])
    q=np.polyfit(np.log(diff),np.log(radii),1)[0]
    assert abs(q-.4)<1.e-11 and abs(q-.5)>.09
    print(f"small-core R vs field-distance slope {q:.5f}, "
          f"discarded label L2 exponent {3*q:.5f}, square-root scaling rejected")

for k in (1.05,1.5,2.7,3.46):
    differentiation(k)
ledger()
central()
