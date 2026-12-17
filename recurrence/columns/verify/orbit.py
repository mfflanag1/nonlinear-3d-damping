"""Doubled time displacement tested by discrete Fourier filtering the actual orbit."""
from orb import torus, Model
import numpy as np
p=q=np.ones(1)
for j in range(5):
    p,q=np.r_[np.sqrt(.75)*p,.5*q],np.r_[.5*p,-np.sqrt(.75)*q]
n=len(p)
assert abs(p@p-1)<1.e-13
def run(k):
    model=Model(k,.008)
    m=5
    E,om,oe,th,r,A,V=torus(model,.00025,1.24,8192)
    def filtered(a,delay,derivative=False):
        c=np.fft.fft(a)
        freq=np.fft.fftfreq(len(th),1./len(th))
        mask=np.abs(freq)==m
        mult=np.exp(-1j*om*delay*freq)
        if derivative:
            mult=1j*freq*mult
        return np.fft.ifft(c*mask*mult).real
    am=2*np.mean(A*np.sin(m*th))
    an=2*np.mean(A*np.sin(2*m*th))
    assert am>0 and an>0
    T=67.15
    a=1.37
    d=2*T-a
    err=control=0.
    scale=abs(oe*am**2/(2*om))
    for s in (2.22,47.1,T,76.,d-2.5):
        left=oe*filtered(V,s-a,True)
        right=sum(sig*filtered(A,s-d-2*h) for h,sig in enumerate(p))
        z=left*right
        # Reconstruct invariant and moving terms with real trigonometric functions.
        mean=sum(sig*np.cos(m*om*(d-a+2*h)) for h,sig in enumerate(p))
        def recon(ratio):
            moving=sum(sig*np.cos(2*m*(th-om*(s-T-ratio*h))) for h,sig in enumerate(p))
            return oe*am**2/(2*om)*(mean-moving)
        err=max(err,np.max(abs(z-recon(1.)))/scale)
        control=max(control,np.max(abs(z-recon(.5)))/scale)
    assert err<1.e-6 and control>.12
    print(f"k={k:.1f} Omega={om:.7f} Omega_E={oe:.7f} product relative defect={err:.2e} wrong spacing={control:.3f}")
for k in (1.5,2.6,3.,3.3):
    run(k)
print("PASS real orbit propagation vs invariant + doubled harmonic, half-spacing control")
