"""Frequency support in nonlinear products and the action derivative
of the adjoint transport inverse. All spectral arrays use exp(-i n s)."""
import numpy as np
rng=np.random.default_rng(26820)
N=1024
n=np.fft.fftfreq(N)*N
def test(a,b):
    width=4
    u=(rng.normal(size=N)+1j*rng.normal(size=N))*(abs(n-a)<=2*width)
    v=(rng.normal(size=N)+1j*rng.normal(size=N))*(abs(n-b)<5*width)
    # Force the 3.5-width edge of the interaction.
    u[int(a-8)%N]+=4
    v[int(b+12)%N]+=5
    phi=(rng.normal(size=N)+1j*rng.normal(size=N))*(abs(n-a-b)<=width)
    phi[int(a+b+4)%N]+=4
    def product(f):
        return np.vdot(np.fft.fft(phi),np.fft.fft(u)*np.fft.fft(f))/N
    full=product(v)
    keep=product(v*(abs(n-b)<=4*width))
    short=product(v*(abs(n-b)<3*width))
    reverse=product(v*(abs(n+b)<=4*width))
    print("centers %d %d full error %.2g short %.4g reversed %.4g"%
          (a,b,abs(full-keep),abs(full-short),abs(full-reverse)))
    assert abs(full-keep)<2e-11 and min(abs(full-short),abs(full-reverse))>1
for a,b in [(91,73),(95,-65),(-86,66),(-143,-40),(0,46)]:
    test(a,b)
from numpy.polynomial.legendre import leggauss
z,w=leggauss(240)
for d in [1e-3,1.e-5,1.e-7]:
    D=d**(1/12)
    freq=2.5*D+.3*D*z
    den=.25+1j*freq/d
    v=np.exp(8j*z)*(1-z*z)
    vp=np.exp(8j*z)*(8j*(1-z*z)-2*z)
    f=np.exp(8j*z)*(2-z**2)
    fp=np.exp(8j*z)*(8j*(2-z*z)-2*z)
    direct=w@(np.conj(f)*vp/den)
    adjoint=fp/den.conj()+f*(.3j*D/d)/den.conj()**2
    err=abs(direct+w@(adjoint.conj()*v))/abs(direct)
    lost=abs(direct+w@(np.conj(fp)*v/den))/abs(direct)
    print("delta %.0e moving symbol error %.2e frozen relative error %.3g"%(d,err,lost))
    assert err<1.e-11 and lost>.005
print("PASS exact product bands and differentiated far multiplier with three controls")
