"""Test the spectral distance estimate at defective dissipative matrices and opposite-sign controls."""
import numpy as np
from numpy.linalg import eigvalsh,svd

n=6
I=np.eye(n)
U=np.triu(np.ones((n,n)),1)
bounds=[]
controls=[]
for b in (1.e-1,1.e-2,1.e-3):
    T=-1j*b*(I+2*U)
    assert eigvalsh((T.conj().T-T)/(2j))[0] > -1e-13
    def test(G):
        vals=[]
        for x in np.linspace(-5*b,5*b,101):
            sv=svd(G-x*I,compute_uv=False)
            vals.append(abs(x+1j*b)/sv[-1])
        return max(vals)
    # Same diagonal, but superdiagonal now independent of pole height.
    bad=-1j*b*I+.12*np.diag(np.ones(n-1),1)
    bounds.append(test(T))
    controls.append(test(bad))
    print('height %.1e   ratio %.7f   indefinite %.4e'%(b,bounds[-1],controls[-1]))
assert max(bounds)<2*2**n and np.ptp(bounds)<1e-8
assert controls[-1]>1e8

# Numerically integrate the subtracted circular response at complex height
# using a change centered on the near pole, testing both detuning signs.
from scipy.integrate import quad_vec
for a in (-1.,1.):
    errs=[]
    for e in (.05,.025,.0125,.00625):
        k=a*e+1j*e**3
        # t=u^2. Integrate the raw expression before any Taylor subtractions.
        raw=quad_vec(lambda u:2*u**4/(u*u+k),0,1,epsabs=5e-13,epsrel=5e-13,
                     points=[np.sqrt(e)])[0]
        rem=(raw-2/3+2*k+2*k*k)/k**1.5
        errs.append(abs(rem-np.pi))
        assert abs(rem+np.pi)>5.
        print('sign %2d   eps %.5f   coefficient %.7f%+.7fi'%(a,e,rem.real,rem.imag))
    assert errs[-1]<5e-4 and errs[-1]<.07*errs[0]
print('PASS dissipative Jordan control and two-sided fractional coefficient')
