"""Physical time versus direct spectral formula. Independent radial
velocity and potential coefficients. Work at a fixed nonzero angular
momentum. The observation is the positive angular component n of a
smooth radial potential, without imposing resonance on either sign of W.
"""
from chart import chart
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import erf
pi=np.pi
def check(k):
    M,E,L,oe,om,oval,inverse,xx,rr=chart(k)
    phi=2*pi*(np.arange(512)+.17)/512
    n,m=3,2
    p=n+m
    e=np.linspace(E+.032,E-.032,241)
    x=om(e)
    dx=np.gradient(x)
    x0=om(E)
    chi=np.exp(-((e-E)/.011)**2)
    r,w=oval(e[:,None],phi[None,:])
    V=erf((r-.8)/.125)
    force=np.exp(-((r-.7)/.15)**2)
    v_n=np.mean(V*np.exp(-1j*n*phi),axis=1)
    a=lambda j: om(e,1)*np.mean(w*force*np.exp(1j*j*phi),axis=1)
    amp=lambda j:1j*n*pi*chi*v_n*a(j)
    q=np.linspace(-6,6,171)
    ds=q[1]-q[0]
    pulse=np.exp(-(q/.7)**2)*np.cos(p*x0*q)
    # Infinite-time spectral prediction from the primitive of the force
    # and the angular Fourier coefficient of the observation.
    prim=.15*np.sqrt(pi)/2*erf((rr-.7)/.15)
    a0=-1j*p*x0*oe*np.mean(prim*np.exp(1j*p*xx))
    v0=np.mean(erf((rr-.8)/.125)*np.exp(-1j*n*xx))
    pred=2*pi*pi*1j*m/n*v0*a0*(ds*np.sum(pulse*np.exp(-1j*p*x0*q)))
    def direct(T):
        t=np.linspace(-.36*T,.36*T,3001)
        dt=t[1]-t[0]
        # smooth cutoff, flat to high order near the selected output
        cut=np.exp(-(t/(.26*T))**10)
        mask=t[:,None]
        wave=np.exp(1j*n*mask*(x-x0)[None,:])
        def calc(j):
            d=ds*pulse[None,:]*np.exp(-1j*j*x[:,None]*q)
            arg=amp(j)*dx*np.exp(1j*(p-j)*T*x)
            y=wave@(arg*d.sum(axis=1))
            obs=(m/n+t/T)*y-wave@(arg*(d@q)/T)
            return dt*np.sum(cut*obs)
        return calc(p),calc(n-m)
    coarse,_=direct(270)
    main,wrong=direct(690)
    print(f"k={k:.2f} coeff={pred.real:.9g} ratios={abs(coarse/pred):.6f},"
          f"{abs(main/pred):.6f} opposite={abs(wrong/pred):.4g} "
          f"undilated={abs(main/pred*n/m):.5f}")
    assert abs(pred)>1.e-5 and abs(main/pred-1)<.018
    assert abs(wrong/pred)<.02 and abs(main/pred*n/m-1)>.35
for k in (1.21,2.15,3.2):
    check(k)
print("PASS direct transfer, opposite angular sign and omitted time dilation")
