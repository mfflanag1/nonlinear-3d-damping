"""Controls for the edge slicing and the closed-half-plane estimate in Section 8."""
import cmath
from fractions import Fraction as Q
from math import pi, sqrt, log
import numpy as np
from scipy.integrate import quad

# Check the two regimes in the cutoff calculation. These powers are
# ordered as in the manuscript, followed by the small-j estimate.
a=Q(1,9)
powers=(Q(1,2)-a/2, Q(1,4)-2*a, Q(1,2)-3*a, a/4)
assert powers==(Q(4,9),Q(1,36),Q(1,6),Q(1,36))
assert Q(1,4)-3*a<0  # paying an extra inverse power of h breaks the argument

# In a local chart y=u^2+d, d>=0 and |u|<1, a cutoff (1-y)/2
# gives the line density sqrt(y)*(1-y), supported on [0,1].
# Integrate its Cauchy kernel over that chart in the reverse order.
def from_chart(z):
    def integral(u):
        # integral in d between 0 and 1-u^2, including both signs of u
        return (1-z)*(cmath.log(1-z)-cmath.log(u*u-z))-(1-u*u)
    points=[sqrt(max(0.,z.real))]
    def part(imag):
        return quad(lambda u: integral(u).imag if imag else integral(u).real,
                    0.,1.,points=points,epsabs=1e-12,epsrel=1e-12,limit=250)[0]
    return complex(part(False),part(True))

def ray(z):
    b=cmath.sqrt(-z)
    return (1-z)*2*(1-b*cmath.atan(1/b))-2/3

for x in (0.,.31,.87):
    errors=[abs(from_chart(complex(x,h))-ray(complex(x,h))) for h in (.1,.01,.001,.0001)]
    assert max(errors)<1e-9
    expected=pi*sqrt(x)*(1-x)
    if x:
        value=ray(complex(x,1e-8)).imag
        assert abs(value-expected)<1e-6 and abs(value+expected)>.5

# Continuity is not automatic. A straight edge with nonvanishing density
# gives a logarithm, and a tangency need not be Lipschitz.
hs=[10.**(-i) for i in (4,6,8,10)]
scaled=[abs(ray(1j*h)-4/3)/sqrt(h) for h in hs]
jump=[abs(cmath.log(1-1j*h)-cmath.log(-1j*h)) for h in hs]
assert max(scaled)<3.2 and min(scaled)>3.0 and abs(scaled[-1]-pi)<.0001
assert jump[-1]>2*jump[0] and scaled[-1]/sqrt(hs[-1])>1.e5
print('contact scaled differences',*(round(d,4) for d in scaled))
print('jump control',*(round(d,3) for d in jump))

# Include the p=0 term only for nonzero q. For |p|>4096 an upper tail
# bound is 2/4096 by comparison with the integral of 1/t^2.
p=np.arange(1,4097,dtype=float)
for H in (1,2,16,128,1024):
    for q in (0,1,max(0,H-1)):
        value=2*np.sum(1/(np.hypot(p,q)*np.hypot(p,H)))+(1/(q*H) if q else 0)
        assert value+2/4096<6*log(2*H)/H
print('PASS exponents, slice transform, boundary sign, jump control and frequency sum')
