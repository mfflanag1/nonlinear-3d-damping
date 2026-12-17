"""Direct quadrature of the retarded multiplier with a resonance inside support.
Check the resonant imaginary phase by inverse transform of a Gaussian pulse.
"""
from scipy.integrate import quad
import numpy as np
def kernel(m,d,causal):
    # input and output on the frequency line with product exp(-u^2)*(1+.4u)
    # scale to the pole for the real part and integrate even parts on [0,10]
    integr=lambda f:quad(f,0.,10.,epsrel=2.e-11,epsabs=2.e-11,points=[d,10*d,100*d],limit=650)[0]
    real=integr(lambda u:2*d*np.exp(-u*u)/(d*d+u*u))
    imag=integr(lambda u:-.8*u*u*np.exp(-u*u)/(d*d+u*u))
    if causal:return (real+1j*imag)/m
    return (real-1j*imag)/m
def transform(m,d,causal):
    def f(v):return np.sqrt(np.pi)*np.exp(-v*v/4-d*v)/m
    A=quad(f,0,18)[0]
    B=quad(lambda v:-v*.2*f(v),0,18)[0]
    return A+1j*(B if causal else -B)
for d in (.081,.001,.00001):
    for m in (1,7,47):
        x=kernel(m,d,True)
        y=kernel(m,d,False)
        err=m*max(abs(x-transform(m,d,True)),abs(y-transform(m,d,False)))
        ctrl=m*abs(x-y)
        print('d %.5g m %d m*Re %.6f err %.3g switched %.4f'%(d,m,m*x.real,err,ctrl))
        assert err<1.e-8 and ctrl>1.
# A discontinuous product at the resonance invalidates this cancellation.
def jump(d):return .5*np.log(1+1/d**2)
assert jump(.00001)>4*jump(.081)
print('PASS both time directions and harmonic cost, switched phase and jump controls rejected')
