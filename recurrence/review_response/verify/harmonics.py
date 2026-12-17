"""Great-circle transform of a Gaussian in time times a zonal harmonic.
Direct space and speed quadratures vs the Legendre/Plancherel prediction."""
import numpy as np
from scipy.special import eval_legendre, comb
from scipy.integrate import simpson

for l in [1,2,6,17,36]:
    u=np.arange(4*l+4)*2*np.pi/(4*l+4)
    c,w=np.polynomial.legendre.leggauss(2*l+3)
    # z-coordinate of geodesic for axis cosine c, phase zero at top
    f=eval_legendre(l,np.sqrt(1-c**2)[:,None]*np.cos(u))*np.sqrt(2*l+1)
    F=np.fft.fft(f,axis=-1)/len(u)
    m=np.rint(np.fft.fftfreq(len(u))*len(u)).astype(int)
    obs=(w/2)@abs(F)**2
    dd=lambda a:comb(2*a,a)*.25**a
    pred=np.array([dd((l+n)//2)*dd((l-n)//2) if abs(n)<=l and (l+n)%2==0 else 0 for n in m])
    # Gaussian time envelope exp(-s^2/2). Integrate measured speed spectrum.
    p=np.linspace(-9,9,3001)
    spec=(2*np.pi*np.exp(-(p[:,None]*m)**2))@(m*m*obs)
    measured=simpson(spec,x=p)
    expected=2*np.pi*np.sqrt(np.pi)*sum(abs(m)*pred)
    wrong=2*np.pi*np.sqrt(np.pi)*sum(m*m*pred)
    err=abs(measured/expected-1)
    print("degree %d coefficient err %.2e norm^2 err %.2e missing speed Jacobian ratio %.3f"%
          (l,max(abs(obs-pred)),err,wrong/measured))
    assert max(abs(obs-pred))<2.e-12 and err<1.e-10
    if l>=2:
        assert wrong/measured>1.5
print("PASS even and odd degrees, probability measure and temporal normalization")
