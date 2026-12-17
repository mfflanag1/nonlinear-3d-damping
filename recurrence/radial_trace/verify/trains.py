"""Temporal comb diagnostic. Finite samples of possible periods, not the continuum supremum."""
import numpy as np
from scipy.fft import rfft, irfft, rfftfreq
from scipy.signal import fftconvolve

rng=np.random.default_rng(107)
# Time in units of one reference period, with a fixed radial profile of unit norm.
period=128
P=1024
tsize=period*P
j=np.arange(P)
shifts=rng.integers(12,period-12,size=P)
signs=rng.choice([-1.,1.],size=P)
def burst(when,weights):
    y=np.zeros(tsize)
    for off,v in [(-1,.4),(0,1.),(1,.4)]:
        y[j*period+when+off]=weights*v
    return y/np.linalg.norm(y)
signals={'regular':burst(40,1.),'signs':burst(40,signs),'jitter':burst(shifts,1.),
         'constant':np.ones(tsize)/np.sqrt(tsize)}
# Pad with zeros for temporal projections. For the norm estimate, convolution
# acts on the longer periodic grid and is read in a single original block.
periods=[120,124,127,128,129,132,136]
def check(samples):
    a=np.zeros(4*tsize)
    a[tsize:2*tsize]=samples
    freq=2*np.pi*rfftfreq(a.size,1/period)
    spec=rfft(a)
    c=0.
    gamma=0.
    for step in periods:
        angles=freq*step/period
        bands=abs((angles+np.pi)%(2*np.pi)-np.pi)<=P**(-1/3)
        proj=irfft(bands*spec,n=a.size)
        gamma=max(gamma,np.linalg.norm(proj))
        # Evaluate all starts by direct sliding box sums on residue classes.
        for count in [P//4,P//2,P]:
            kernel=np.zeros((count-1)*step+1)
            kernel[::step]=1/count
            summed=fftconvolve(samples,kernel)
            W=np.convolve(summed**2,np.ones(5),mode="valid")
            c=max(c,np.sqrt(max(W))*count/np.sqrt(P))
            # The off-band part should obey the geometric multiplier bound.
            m=abs(angles[~bands])
            h=abs(np.sin(m*(count/2))/np.sin(m/2))
            assert h.max() <= np.pi*P**(1/3)
    alpha=np.sqrt(np.partition(samples**2,-3*P)[-3*P:].sum())
    return alpha,c,gamma
answers={}
for name,y in signals.items():
    a,z,g=check(y)
    answers[name]=(a,z,g)
    print(f"{name:8s} top samples={a:.4f} signed={z:.4f} Fourier={g:.4f}")
    assert z<g+np.pi*P**(-1/6)+1.e-10
r,s,jitter,c=(answers[key] for key in signals)
assert r[1]>.99 and s[1]<.15 and jitter[1]<.22 and s[0]>.99 and jitter[0]>.99
assert r[2]>.94 and max(s[2],jitter[2])<.4 and c[2]>.95 and c[0]<.17
print("PASS signed passage readings versus equal-energy sign, jitter and static controls")
