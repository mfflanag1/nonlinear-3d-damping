"""Near-diameter overlap of two stellar center passages.
Integrate radial area at one fixed squared angular momentum per radius.
The time lag is several periods. Isoperiodic transport is a control.
"""
import numpy as np
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
from numpy.polynomial.legendre import leggauss
from orb import Model
pi=np.pi
def run(k):
    M=Model(k,.008)
    x,w=leggauss(32)
    def pair(d):
        # Nonzero squared angular momentum, scaled to reach r=d.
        L=.092*d*d
        energies=M.e0-1+np.linspace(.14,.29,81)
        freq=[]
        angles=[]
        for E in energies:
            fun=lambda s:2*E*s-M.B(s)-L
            a=brentq(fun,0.,d*d,xtol=1.e-15)
            c=brentq(fun,.245,18.,xtol=1.e-13)
            T=M.period(a,c,True)[0]
            freq.append(2*pi/T)
            # Time from the inner turn to r=d, squared-radius quadrature.
            s=a+(d*d-a)*(.5*(x+1))**2
            delta=2*E-(M.B(s)-M.B(a))/(s-a)
            t=np.sqrt(d*d-a)*.5*(w@(1/np.sqrt(delta)))
            angles.append(t*freq[-1])
        z=np.linspace(min(energies),max(energies),190001)
        q=CubicSpline(energies,freq)(z)
        y=CubicSpline(energies,angles)(z)
        assert max(np.diff(q))<0
        lag=2*pi*3/q[len(q)//2]
        shift=abs((lag*q+pi)%(2*pi)-pi)
        overlap=np.trapezoid(np.maximum(2*y-shift,0.)/q,z)
        control=np.trapezoid(2*y/q,z)
        return overlap,control
    d=.048*2.**(-np.arange(5))
    okay,flat=np.array([pair(r) for r in d]).T
    slope=lambda a:np.polyfit(np.log(d),np.log(a),1)[0]
    print(f"k={k:.2f} exponents={slope(okay):.5f},{slope(flat):.5f} "
          f"smallest_ratio={flat[-1]/okay[-1]:.3g} normalized_range={min(okay/d**2):.6g}:{max(okay/d**2):.6g}")
    assert abs(slope(okay)-2)<.025 and abs(slope(flat)-1)<.035
    assert flat[-1]>50*okay[-1]
for k in (1.36,2.84):
    run(k)
print("PASS two-window central overlap on near diameters and failed common-period control")

