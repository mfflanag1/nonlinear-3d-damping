"""Time and energy Jacobians up to escape. Surface energy is shifted to -M/R.
Compare direct spatial quadrature, two-period geometry and harmonic sums.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'square'/'twist'/'verify'))
from stellar import Star
a,w=leggauss(160)
for k in (1.03,1.5,2.,3.2):
    star=Star(k,1.e-6)
    M=star.profile(star.R)[1]
    h=M/star.R
    def orbitT(E):
        # E absolute. Evaluate in radius, including the whole exterior.
        turns=E+h
        if turns<=0:
            R=brentq(lambda r:star.profile(r)[0]+turns,star.rmin,star.R)
        else:
            R=M/(-E)
        # r = R (1 - z^2), split at surface
        split=np.sqrt(max(0,1-star.R/R))
        z=split+(1-split)*(a+1)/2
        r=R*(1-z*z)
        Ti=4*R*(1-split)/2*(w@(z/np.sqrt(2*(E+h+star.profile(r)[0]))))
        z=split*(a+1)/2
        Te=4*R*split/2*(w@np.sqrt((1-z*z)/(-2*E)))
        return Ti+Te
    def sample(x):
        E=-x*h
        q=1.e-4*abs(E)
        T=orbitT(E)
        deriv=(orbitT(E+q)-orbitT(E-q))/(2*q)
        nu=np.pi/T
        weight=T/(np.pi*deriv)
        return T,weight,nu
    ts=np.array([sample(x) for x in (.04,.004,.0004)])
    ratio=ts[-1,0]*(.0008*h)**1.5/(2*np.pi*M)
    slope=np.log(ts[-2,1]/ts[-1,1])/np.log(ts[-2,2]/ts[-1,2])
    wrong=np.log(ts[-2,1]*ts[-2,0]/(ts[-1,1]*ts[-1,0]))/np.log(ts[-2,2]/ts[-1,2])
    assert abs(ratio-1)<3.e-5 and abs(slope-2/3)<.002 and wrong<-.3
    # Cartesian time from a near diameter. Omission of the half-turn is visible.
    E=-.4
    T,Delta=star.orbit(E,.003)
    err=abs(T/orbitT(E-h)-1)
    assert err<.0002 and abs(np.cos(Delta)+1)<.0002
    print('k %.2f period ratio %.7f  Jacobian power %.6f  missing time %.6f  orbit error %.2e'%(
      k,ratio,slope,wrong,err))
n=np.arange(1,500001,dtype=float)
weighted=np.sum(n**(-1-2/3))
bad=np.sum(1/n)
print('500000 terms  weighted %.5f unweighted %.5f'%(weighted,bad))
assert weighted<2.5 and bad>12
print('PASS stellar periods, near-escape frequency weight and growing unweighted sum')
