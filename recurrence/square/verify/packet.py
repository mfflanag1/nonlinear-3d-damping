"""Differentiate a collapsing band of spectral power from one coherent
wave. Plancherel and sharp time localization give independent controls."""
import numpy as np
N=2**17
t=np.arange(-N//2,N//2)*16/N
eta=2*np.pi*np.fft.fftfreq(N,16/N)
def measure(signal,delta):
    spec=np.fft.fft(signal)*16/N
    mass=abs(spec)**2/16
    assert abs(mass.sum()-abs(signal)@abs(signal)*16/N)<1.e-10
    return mass.sum(),np.sqrt(mass@(eta*delta-2)**2/mass.sum()),max(mass)/mass.sum()
out=[]
for n in [64,256,1024,4096]:
    d=1./n
    base=np.exp(-t*t+2j*n*t)
    v=measure(base*np.exp(1j*t*t*np.sqrt(n)),d)
    c=measure(base,d)
    wide=measure(base*np.exp(.3j*t*t*n),d)
    out.append([*v,c[2],wide[1]])
    print("delta 1/%d   mass %.7f  width %.6f  largest bin %.6f  coherent %.6f  broad width %.6f" %
          (n,*out[-1]))
o=np.array(out)
assert np.ptp(o[:,0])<1e-10 and o[-1,1]<o[0,1]/7
assert o[-1,2]<o[0,2]/7 and min(o[:,3])>.14 and min(o[:,4])>.29
print("PASS fixed power and collapsing physical width despite vanishing individual bins")
