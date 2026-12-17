"""Resolve a frequency slice across nonzero angular momenta, not a diameter proxy."""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"square"/"twist"/"verify"))
from stellar import Star

s=0.043
pi=np.pi
nodes,w=leggauss(76)
z,weights=(1+nodes)/2,w/2
y,wy=leggauss(12)
def run(k):
    star=Star(k,1.e-6)
    R=star.R
    M=star.profile(R)[1]
    H=M/R
    def p(r,E):
        return 2*r*r*(star.profile(r)[0]+H+E)
    def measure(E,L):
        ri=brentq(lambda r:p(r,E)-L,star.rmin,s,xtol=3.e-15)
        def crossing(rmax):
            # Direct passage in r; the variable is square-root distance to pericenter.
            r=ri+(rmax-ri)*z*z
            return 4*(rmax-ri)*(weights@(r*z/np.sqrt(p(r,E)-L)))
        # Integrate the entire outer arc instead of subtracting a Kepler inner arc.
        a=-M/(2*E)
        b=np.sqrt(a*a+L/(2*E))
        th=np.arccos((a-R)/b)
        outer=2*(a*(pi-th)+b*np.sin(th))/np.sqrt(-2*E)
        return crossing(R)+outer,crossing(s)
    def freq(E,L):
        return pi/measure(E,L)[0]
    # Observe a fixed sub-band extending through 90% of the limiting allowed L.
    Lmax=.9*p(s,0)
    values=[]
    for eps in (0.016,0.002,0.00025):
        target=(2*eps*H)**1.5/(2*M)
        norm=0.
        wrong=0.
        for a,wj in zip(y,wy):
            L=(a+1)*Lmax/2
            E=brentq(lambda e:freq(e,L)-target,-1.3*eps*H,-.7*eps*H,xtol=1.e-16)
            T,inside=measure(E,L)
            step=abs(E)*8.e-5
            Jac=(freq(E-step,L)-freq(E+step,L))/(2*step)
            assert Jac>0 and abs(pi/T/target-1)<1.e-8
            weight=wj*(Lmax/2)*T*(inside/T)**2/Jac
            norm+=weight
            wrong+=weight*T
        values.append((target,norm/s**4,wrong/s**4))
    (u,a,b),(v,c,d)=values[-2:]
    power=np.log(a/c)/np.log(u/v)
    control=np.log(b/d)/np.log(u/v)
    spread=np.ptp([h/t**(2/3) for t,h,_ in values])/ (c/v**(2/3))
    print('k %.2f normalized %.6f  spread %.5f  power %.6f  extra T %.6f'%
          (k,c/v**(2/3),spread,power,control))
    assert abs(power-2/3)<.003 and control<-.31 and spread<.04
for k in (1.05,2.,3.28):
    run(k)
print('PASS fixed-frequency angular integral and failing period-weight control')
