"""Integrate the square of the line kernel on a set of explicit trajectory pairs.
For impact b, take relative speed one and crossing time in [1/4,3/4].
The lower dimensional slice gives a log even on a single velocity shell.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
u,w=leggauss(128)
tau=.5+u*.25
def norm(e,p):
    # integrate radius in log coordinates b=e(exp(v)-1); p=2 is Newton
    L=np.log1p(.4/e)
    v=.5*(u+1)*L
    b=e*np.expm1(v)
    radial=np.pi*b*(b+e)*L*w
    k=np.hypot(b,e)[:,None]
    if p==2:  # exact time integration at fixed impact
        line=(np.arctan(tau/k)+np.arctan((1-tau)/k))/k
    else:
        line=(tau/np.hypot(k,tau)+(1-tau)/np.hypot(k,1-tau))/k**2
    return radial@(line**2)@(w*.25)
for e in (1.e-2,1.e-3,1.e-4,1.e-5):
    slope=(norm(e/10,2)-norm(e,2))/np.log(10)
    control=norm(e/10,3)/norm(e,3)
    print('cut %.1e  log slope %.7f  limit %.7f  higher power growth %.6f'%(
        e,slope,np.pi**3,control))
    assert 28<slope<32 and control>85
assert abs(slope/np.pi**3-1)<.0002
# Two-time remainder sum, compared with the loss from not using closeness.
for n in (8,16,24):
    a=2.**(-n)
    R=a*2**np.arange(n+1)
    ratio=np.triu(R[:,None]/R[None,:])
    good=np.sum(ratio*(1+a*a/R))
    bad=np.sum(ratio*(1+1/R))
    print('dyadic shells %2d  with error %.4f  without smallness %.2f'%(n+1,good,bad))
    assert good<2*(n+1) and bad>1/a
print('PASS integrated pair kernel, logarithm and failure without the small acceleration error')
