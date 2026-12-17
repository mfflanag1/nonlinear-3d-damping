"""Compute the two dual operator costs on an aligned high character.
Measure the actual test and its derivative on the rescaled frequency line.
"""
from numpy.polynomial.legendre import leggauss
import numpy as np
from fractions import Fraction as F
# Derivative by polynomial interpolation on a different grid.
u,w=leggauss(160)
P=np.polynomial.Polynomial([1.,0.,-1.])**4
P=P/(P.integ()(1)-P.integ()(-1))
def cost(m,h):
    # units delta=1. Modulation offset from center is m times action.
    samples=np.linspace(-1,1,27)
    phi=np.polynomial.Legendre.fit(h*samples,P(samples)/h,10,domain=[-h,h])
    adv=np.sqrt(h*(w@abs((.25+1j*m*h*u)*phi(h*u))**2))
    div=np.sqrt(h*(w@abs(phi.deriv()(h*u))**2))
    return adv,div
vals=[]
for m in (16,64,256,1024,4096,16384):
    a,b=cost(m,m**(-.5))
    aa,bb=cost(m,1.)
    tiny=cost(m,1/m)
    vals.append([a,b,aa,tiny[1]])
    print('harmonic %5d  free %.6f  div %.6f  fixed %.6f  narrow %.6f'%
          (m,a/m**.75,b/m**.75,aa/m**.75,tiny[1]/m**.75))
slopes=np.log(np.array(vals[-1])/vals[-2])/np.log(4.)
assert max(abs(slopes-[.75,.75,1.,1.5]))<.001
# Check every choice in the manuscript against the strict half-power.
N=F(11,20)
beta=F(1,32)
tau=F(1,128)
gains=dict(trace=1-F(3,4)*N, tail=N, smear=F(9,5)-F(11,10),
           vacuum=F(11,20), side=F(7,10), average=(1+tau)/2,
           source=F(1,2)+beta/2-tau)
print('powers '+' '.join(f'{k}={v}' for k,v in gains.items()))
assert min(gains.values())>F(1,2)
assert 1-N<F(1,2) and F(1,2)-tau<F(1,2)
print('PASS balanced trace costs and exact margins, fixed and overly narrow tubes fail')
