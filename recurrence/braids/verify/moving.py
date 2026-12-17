"""Moving-slab balance for exact free transport in a speed interval.
Weight A(u)=u/(sigma^2+u^2) is a smooth version of the cutoff.
The spatial multiplier r^-2 has been factored out, as for r^2*rho.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
u,h=leggauss(270)
w=u[None,:]
h=h[None,:]
t=(.48+.49*u)[:,None]
weights=.49*h.T*h
sigma=.078
smooth=(1-w*w)**3
def wave(x,t):
    return (1+.86*np.cos(18*(x-w*t)+.13))*smooth
def slab(t,l):
    x=2.+.26*t+.11*t**2
    speed=.26+.22*t
    z=w-speed
    a=z/(sigma**2+z*z)
    da=(sigma**2-z*z)/(sigma**2+z*z)**2
    mass=smooth*(l+.86*(np.sin(18*(x+l-w*t)+.13)-np.sin(18*(x-w*t)+.13))/18)
    return x,z,a,da,mass

for l in (.044,.011,.00275):
    x,z,a,da,mass = slab(t,l)
    gap=wave(x+l,t)-wave(x,t)
    diff=np.sum(weights*z*a*gap)
    bad=np.sum(weights*w*a*gap)
    end=0
    for sign,time in ((1,.97),(-1,-.01)):
        _,_,A,_,m=slab(time,l)
        end+=sign*np.sum(h*A*m)
    source=-.22*np.sum(weights*da*mass)
    err=abs(end+diff-source)
    print(f"width={l:.5g} integral={diff:.6g} balance_ok={err<3e-10} missing_motion={abs(end+bad-source):.5g}")
    assert err<3e-10 and abs(end+bad-source)>.002*l
# Exact plane wave with continuous velocity distribution. Spatial density
# error becomes localized in time. Along a chosen line the sup stays fixed.
tt=np.linspace(-1.,1.,201)
for nu in (32,64,128):
    signal=np.sum((smooth*h)*np.cos(nu*tt[:,None]*(.25-w)),axis=1)
    print(f"frequency={nu} trace_sup={abs(signal).max():.6g} integral={abs(signal.sum())*.01:.5g}")
    assert abs(signal).max()>.9 and abs(signal.sum())*.01<6/nu
print("PASS moving-face balance. Omitting the face velocity breaks the signed primitive test.")
