"""Volume and angular quadrature of the signed witness. One control
drops the translation term on a monotone profile centered off the origin.
"""
from scipy.special import roots_legendre
import numpy as np
from scipy.integrate import cumulative_trapezoid,simpson

def step(x):
    a=np.clip(x,1.e-8,1-1.e-8)
    return 1/(1+np.exp(np.clip(1/a-1/(1-a),-100,100))) * (x>0)

def witness(d,y):
    eta=.006
    g=.2-(y-1)**2
    h=g*step((y-eta)/eta)*step((2-y)/.5)
    bump=step(2*(y-2))*step(2*(3-y))
    W=(1+d*y)**2
    return h-simpson(W*h,x=y)/simpson(W*bump,x=y)*bump

def run(d):
    y=np.linspace(-.1,3.1,40001)
    r=1+d*y
    psi=witness(d,y)
    P=cumulative_trapezoid(r*r*psi,y,initial=0)
    assert P.max()<1.e-10 and abs(P[-1])<2.e-11
    assert np.min(psi-.2+(y-1)**2)>-1.e-12
    phi=-d*P/r**3
    grad=np.gradient(phi,r,edge_order=2)
    base=-3*phi-r*grad
    assert np.max(abs(base-psi))<.003
    u,w=roots_legendre(250)
    # A prolate/oblate monotone Gaussian centered on the positive z axis.
    # The wrong-center control treats the density as monotone about zero.
    a=1+d
    mass=pair=weak=wrong=0.
    for c,v in zip(u,w):
        rho=np.exp(-((c*r-a)/(.25*d))**2-((1-c*c)*r*r)/(.5*d))
        mass+=v*simpson(rho*r*r,x=r)
        pair+=v*simpson(rho*r*r*(base+a*c*grad),x=r)
        radial=-2*((c*r-a)/(.25*d))**2-2*((1-c*c)*r*r)/(.5*d)
        weak+=v*simpson(rho*r*r*phi*radial,x=r)
        wrong+=v*simpson(rho*r*r*psi,x=r)
    scaled=np.sqrt(d*simpson(4*np.pi*r*r*np.gradient(psi,r)**2,x=r))
    print("d %.5f max P %.1e scaled grad %.5f translated %.6f wrong %.6f"%
          (d,P.max(),scaled,pair/mass,wrong/mass))
    assert abs(pair/weak-1)<.002 and pair<-.02*d*mass and wrong>.04*mass
    return scaled
norms=list(map(run,(.025,.0125,.00625,.003125)))
assert max(norms)<1.12*min(norms)
print("PASS primitive, divergence, translated source and scaling control.")
