"""Causal testing in physical detuning. Compare both orientations and cutoffs."""
import numpy as np
from scipy.integrate import simpson
from numpy.polynomial.legendre import leggauss
q,w=leggauss(180)
u=1.5+.5*q
# Smooth compact profile, directly integrated against detuning.
psi=np.exp(1-1/(1-q*q))
weights=.5*w*psi
expected=weights@np.exp(-u)

def test(width):
    a=np.linspace(-width,width,1+int(width*64))
    t=abs(a)/width
    # C-infinity plateau cutoff
    def flat(z):
        return np.exp(-1./np.maximum(z,1.e-10))
    cutoff=flat(1-t)/(flat(1-t)+flat(t-.5))
    beta=(np.exp(1j*np.outer(a,u))@weights)/(2*np.pi)
    def pairing(v):
        return simpson(cutoff*beta*v,x=a)
    h=1/(1+1j*a)
    discrepancy=abs(pairing(h)-expected)
    reflected=max(abs(pairing(h.conj()*np.exp(2j*x*a))) for x in np.linspace(0,7,26))
    # A history on the resonant detuning scale defeats affine cancellation.
    control=abs(pairing(np.exp(-1.5j*a)))
    wrong=abs(simpson(cutoff*beta.conj()*h.conj(),x=a))
    affine=max(abs(pairing((1.+.15*a)*np.exp(1j*x*a))) for x in (0,.4,2.1))
    print('width %3d  causal error %.4e  reflected %.4e  affine %.4e  past %.5f'%
          (width,discrepancy,reflected,affine,control))
    if width==160:
        assert max(discrepancy,reflected,affine)<1.e-7
        assert wrong>.10 and control>.98
        # Force with exactly quadratic small prefactor, uniformly bounded C^2
        # in j. It attains the order of the leakage estimate.
        ratios=[]
        for delta in [.05,.017,.006]:
            def g(j):
                return np.exp(.5j*j)+delta**2*np.cos(1.5*j/delta)
            ratios.append(abs(pairing(g(delta*a)))/delta**2)
        print('quadratic ratios',' '.join('%.5f'%v for v in ratios))
        assert max(abs(np.array(ratios)-.5))<.003
    return discrepancy+reflected
errors=[test(A) for A in [12,32,80,160]]
assert errors[0]>1.e-5 and errors[-1]<errors[0]*1.e-4
print('PASS causal, reflected and linear histories, sharp quadratic leakage control')
