"""Chirped rotating quadrupole. Pointwise Fourier amplitudes vanish while
band energy persists. Observe via the orbital torque, with wrong-sense control."""
import numpy as np
from scipy.integrate import simpson

L=12
n=2**16
t=np.arange(-n//2,n//2)*(2*L/n)
ds=2*L/n
eta=np.fft.fftshift(np.fft.fftfreq(n,d=ds))*2*np.pi
def transform(f):
    return np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(f)))*n*ds
frequency_step=eta[1]-eta[0]
peak=[]
for N in [8,32,128,512]:
    # V(s,psi)=Re(v(s) exp(2i psi)), sign of tilt chosen to hide from p>0.
    delta=1/N**2
    z=np.exp(-t*t/2+1j*N*(.5*t*t+4*t))
    spectrum=transform(z)
    analytic=np.sqrt(2*np.pi/(1-1j*N))*np.exp(-.5*(eta+4*N)**2/(1-1j*N))
    err=np.max(abs(spectrum-analytic))
    assert err<5.e-11
    band=abs(eta)<=9*N
    power=(abs(spectrum)**2)[band].sum()*frequency_step/(2*np.pi)
    wrong=(abs(spectrum)**2)[band & (eta>=0)].sum()*frequency_step/(2*np.pi)
    # Direct torque integral sampled at negative p, over independent starting angles
    angles=np.arange(16)*2*np.pi/16
    p=-2*N
    torque=2*np.imag(z[:,None]*np.exp(2j*(angles[None,:]+p*t[:,None])))
    detected=np.mean(simpson(torque,x=t,axis=0)**2)
    measured=abs(spectrum[np.argmin(abs(eta-2*p))])**2
    assert abs(detected/(2*measured)-1)<.001
    assert abs(power-np.sqrt(np.pi))<1.e-7 and wrong<1.e-6
    peak.append(np.max(abs(spectrum)))
    print("N=%3d width %.5f peak %.4f band energy %.6f one-sense fraction %.3g"%
          (N,9*N*delta,peak[-1],power,wrong/power))
assert peak[-1]<.14*peak[0]
print("PASS uniform amplitude decay does not control band energy. Single orientation misses the chirp.")
