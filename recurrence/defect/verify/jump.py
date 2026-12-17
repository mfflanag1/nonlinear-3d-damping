"""Two integrations by parts for outgoing primitives that do not join.
A smooth compact quadrature interval is long enough for both Gaussian tails.
"""
import numpy as np
from scipy.integrate import quad
from scipy.special import erf
def integral(f,a,b):
    return quad(f,a,b,complex_func=True,epsabs=2.e-13,epsrel=2.e-13)[0]
s0=.62
m,sigma=2,1.17
width=.23
def b(s):
    return np.exp(-(s-width)**2)
def left(s):
    return np.sqrt(np.pi)/2*(1+erf(s-width))
def right(s):
    return left(s)-np.sqrt(np.pi)
def A(s):
    phase=(width-s0)*left(s)-.5*b(s)
    return np.exp(1j*m*sigma*phase-.047*s*s)
def rem(s):
    return -.094*s*A(s)
def aprime(s):
    return rem(s)+1j*m*sigma*(s-s0)*b(s)*A(s)
def seg(F,a,b):
    return integral(lambda s:-F(s)*rem(s)+.5j*m*sigma*F(s)**2*
                    (A(s)+(s-s0)*aprime(s)),a,b)
goal=integral(lambda s:A(s)*b(s),-12.,12.)
base=seg(left,-12.,0.)+seg(right,0.,12.)
first=A(0.)*(left(0.)-right(0.))
second=.5j*m*sigma*s0*A(0.)*(left(0.)**2-right(0.)**2)
print('direct %.9f %+.9fi'%(goal.real,goal.imag))
for name,x in [('both terms',base+first+second),('jump missing',base+second),
               ('quadratic omitted',base+first),('quadratic sign',base+first-second)]:
    print('%-17s difference %.4e'%(name,abs(goal-x)))
    if name=='both terms':
        assert abs(goal-x)<1.e-11
    else:
        assert abs(goal-x)>.05
print('PASS both boundary terms required, reversed sign fails')
