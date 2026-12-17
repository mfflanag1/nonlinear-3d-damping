"""Adjoint of a freely observed smooth ball on stellar frequency charts.
Take the angle integral analytically on the two legs and the time and radius
integrals by quadrature. Test oblique Fourier windows for nonintegral lags.
"""
import numpy as np
from scipy.special import roots_legendre
from scipy.interpolate import PchipInterpolator
from orbits import Orbit

def sample(k,d,n):
    ob=Orbit(k)
    ell=.24*d*d
    ee=ob.u0+np.linspace(.25,.72,401)
    f=np.array([ob.freq(e,ell) for e in ee])
    assert np.diff(f).max()<0
    x=f[-1]+(f[0]-f[-1])*np.arange(n)/n
    e=PchipInterpolator(f[::-1],ee[::-1])(x)
    t,wt=roots_legendre(24)
    r=(1.18+.19*t)*d
    th0=np.array([ob.phase(e0,ell,x0,r) for e0,x0 in zip(ee,f)])
    th=PchipInterpolator(f[::-1],th0[::-1],axis=0)(x)
    taper=np.maximum(0.,1-((e-ob.u0-.493)/.215)**2)**6
    xi=2*np.pi*np.fft.fftfreq(n,(f[0]-f[-1])/n)
    return x,th,taper,xi,wt*(1.-t*t)**4

def test(k,n):
    d=.012
    h=16.
    x,th,cut,xi,wr=sample(k,d,n)
    nodes,w=roots_legendre(240)
    out=[]
    # Each test is a smooth radial average of ball indicators. It obeys no
    # synthetic x carrier. The tilt comes entirely from free propagation.
    for j in [73,-115]:
        ball=(np.sin(j*th)@wr)*(2./j)*cut
        for side,lag in [(1,1.36),(-1,2.73),(1,4.19)]:
            center=side*(lag+.5)*h
            width=.16*h
            f0=x[n//2]
            times=center+width*nodes
            ttest=w*(1-nodes**2)**6*np.exp(-1j*j*f0*width*nodes)
            coeff=ball*(np.exp(1j*j*np.outer(x,times))@ttest)
            powers=abs(np.fft.fft(coeff))**2
            assert powers.sum()>1.e-5
            def retained(tag):
                return np.sum(powers[abs(xi/j-tag)<.75*h])/powers.sum()
            good=retained(center)
            reverse=retained(-center)
            zero=retained(0.)
            other=retained(center+side*2*h)
            narrow=abs(xi/j-center)<.03*h
            assert good>.9999 and max(reverse,zero,other)<2.e-5
            assert powers[narrow].sum()<.93*powers.sum()
            out.append([good,reverse,zero,other,powers[narrow].sum()/powers.sum()])
            if n==8192:
                print(f"k {k:.2f} j {j:+4d} lag {side*lag:+.2f} fraction {good:.9f}",
                      f"reverse {reverse:.2e} zero {zero:.2e} wrong lag {other:.2e}",
                      f"too narrow {out[-1][-1]:.4f}")
    return np.array(out)

for k in (1.25,2.65):
    a=test(k,4096)
    b=test(k,8192)
    assert abs(a-b).max()<1.e-6
print("PASS stellar adjoint delay cones with both angular signs, refinement and four controls")
