"""Dual norm on vacuum layers via quadrature in the original two actions."""
import numpy as np
from scipy.integrate import quad
from math import atan

# t=e+j^m. Use m=2. No replacement by a coarea density in this test.
# The normalized local phase factor is the square root of the depth
# weight times the transverse action width. Test the scale at detuning h.
def run(k):
    def peak(eps):
        d=eps**3
        h=eps**2
        def transverse(j):
            # Resolve the narrow Lorentzian squared by an arctangent.
            lo=atan((j**2-h)/d)
            hi=atan((j**2+h)/d)
            def e_axis(a):
                e=max(0.,h-j**2+d*np.tan(a))
                return (e+d)**(k-1)*np.cos(a)**2
            return quad(e_axis,lo,hi,epsabs=1.e-21,epsrel=3.e-7,limit=160)[0]
        mass=quad(transverse,0,np.sqrt(2*h),points=[np.sqrt(h)],
                  epsabs=1.e-21,epsrel=3.e-6,limit=120)[0]
        local=np.sqrt(np.sqrt(h)*h**(k-1))
        return np.sqrt(mass)*np.array([local,eps])/d
    data=np.array([peak(2.**(-m)) for m in [5,6,7,8]])
    rates=np.log2(data[-2]/data[-1])
    print('k %.2f local/delta %.6f global/delta %.6f slopes %.5f %.5f'%
          (k,*data[-1],*rates))
    assert abs(rates[0]-(2*k-4))<.04 and abs(rates[1]-(k-2.5))<.04
    assert rates[1]<-.2
    return data[-1]
border=run(2.)
above=run(2.25)
assert border[0]>.8 and above[0]<.09
print('PASS second shift, borderline stays finite and global phase estimate loses')
