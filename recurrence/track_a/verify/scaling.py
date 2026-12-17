"""Adversarial input frequencies and pulses for Lemmas 5,6. Algebra checks, not VP data."""
from fractions import Fraction as Q
import numpy as np
from numpy.polynomial import Polynomial as P
from scipy.integrate import quad
if not __debug__: raise RuntimeError("assertions must be enabled")
def norm(x):return np.linalg.norm(x,axis=-1)
rng=np.random.default_rng(456)
xi=rng.normal(size=(1200,3));xi/=norm(xi)[:,None]
w=rng.normal(size=xi.shape);w/=norm(w)[:,None]
def K(x):return x/(norm(x)**2)[:,None]
def B(x):return x[:,0,None]*x[:,2,None]*K(x)
for power in [3,10,20,26]:
    p=w*2.**power
    r=xi-p
    norm1=norm(B(p)+B(r))
    norm2=norm(p)*norm(r)*norm(K(p)+K(r))
    fail1=norm(B(p)-B(r))
    fail2=norm(p)*norm(r)*norm(K(p)-K(r))
    err=np.max(abs(norm2-1))
    assert norm1.max()<3.1 and err<2e-7
    assert np.median(fail1)>.1*(2.**power) and np.min(fail2)>2.**power
    print(f'2^{power} odd-symbol max {norm1.max():.5f}, inversion err {err:.1e}, wrong signs {np.median(fail1):.2e} {np.median(fail2):.2e}')
# Moment conditions for the *one-sided* kernel (exact inverse Hilbert column).
coef=[-120,1200,-2700,1680]
assert [sum(Q(a,j+i+1) for i,a in enumerate(coef)) for j in range(4)]==[0,1,0,0]
# Partial intervals touching time zero, high bands and highly concentrated pulses.
# Normalize the fourth derivative budget and set b=N|U| so the oscillation bound holds.
# Evaluate the scaling powers by integrating |P'|^(7/3), |P|^(7/4).
x=P([0.,1.]);f=(1-x)**6*(1+5*x+12*x**2)
def maxabs(p):
    roots=[z.real for z in p.deriv().roots() if abs(z.imag)<1e-6 and 0<=z.real<=1]
    return max(abs(p(y)) for y in [0.,1.,*roots])
f=f/maxabs(f.deriv(4))
assert abs(f(0)-f(1))>1e-8 and maxabs(f.deriv(4))<1.000001
v=quad(lambda x:abs(f.deriv()(x))**(7/3),0,1,epsabs=1e-20)[0]
b=quad(lambda x:abs(f(x))**(7/4),0,1,epsabs=1e-20)[0]
ratios=[];wrong=[]
for N in 2.**np.arange(0,41,5):
    for width in (1.,.03125):
        h=width/N
        amp=N**2*h**4
        assert maxabs(f.deriv())*amp/h<1/N
        vcost=h*(amp/h)**(7/3)*v
        bcost=h*(amp*N)**(7/4)*b
        ratios.append(vcost/(N**(-7/12)*bcost))
        wrong.append(vcost/(N**(-5/6)*bcost))
assert np.ptp(ratios)<1e-10
assert max(wrong)/min(wrong)>900
print(f'one-sided pulse ratio {ratios[0]:.7f}, spread {np.ptp(ratios):.1e}, false exponent growth {max(wrong)/min(wrong):.0f}')
print('PASS high-high cancellations, exact moments and time pulse scaling')
