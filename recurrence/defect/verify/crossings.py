"""Actual central passages for four polytropes. Direct time integration of
the singular kernel is compared to a logarithm and a stronger singularity.
"""
import numpy as np
from scipy.integrate import quad
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'square'/'twist'/'verify'))
from stellar import Star
for k in (1.03,1.5,2.,3.4):
    E=-.34
    s=Star(k,1.e-7)
    rc,jc=s.circle(E)
    v0=np.sqrt(2*(E+1))
    def calc(f):
        j=f*jc
        ri,ro=s.turns(E,rc,j*j)
        # radius = peri*cosh(u) removes the inner square root.
        def func(u,p):
            r=ri*np.cosh(u)
            v=np.sqrt(2*(E+s.profile(r)[0])-(j/r)**2)
            return ri*np.sinh(u)/(r**p*v)
        return [2*quad(func,0.,np.arccosh(.7/ri),args=(p,),epsrel=2.e-8)[0]
                for p in (1.,2.)]
    a=np.array([calc(f) for f in [1.e-3,1.e-4,1.e-5,1.e-6]])
    slope=(a[-1,0]-a[-2,0])/np.log(10)
    print('k %.2f  log slope %.8f expected %.8f  square ratio %.6f'%(
        k,slope,2/v0,a[-1,1]/a[-2,1]))
    assert abs(slope-2/v0)<3.e-5 and a[-1,1]/a[-2,1]>9.99
print('PASS physical crossings have a logarithmic first kernel and a power-law square')
