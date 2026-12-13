"""Push a signed radial packet from initial Cartesian states to positive
delay D in a unit star's exterior field. Check Newton cross energy
by radial enclosed masses, and compare both choices of initial phase.
Only the linear-in-packet coefficient is tested.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
def calc(delay):
    x,q=roots_legendre(35)
    axis=(1.12+.065*x)[:,None]
    ecc=.028
    freq=axis**(-1.5)
    E=(2*np.pi/64)*(np.arange(64)[None,:]+.5)
    a=axis*np.ones_like(E)
    c=np.sqrt(1-ecc*ecc)
    speed=np.sqrt(1/a)/(1-ecc*np.cos(E))
    initial=np.stack([a*(np.cos(E)-ecc),a*c*np.sin(E),
                      -speed*np.sin(E),speed*c*np.cos(E)])
    def rhs(t,y):
        X,Y,U,V=y.reshape(4,-1)
        r3=(X*X+Y*Y)**1.5
        return np.r_[U,V,-X/r3,-Y/r3]
    path=solve_ivp(rhs,[0,delay],initial.ravel(),method='DOP853',
                   rtol=3.e-11,atol=1.e-13,t_eval=[delay])
    assert path.success
    X,Y,U,V=path.y[:,-1].reshape(initial.shape)
    R=np.hypot(X,Y)
    assert R.min()>1
    angle=E-ecc*np.sin(E)
    # At each fixed axis subtract numerical monopole quadrature error.
    dc=1-ecc*np.cos(E)
    P=q[:,None]*(1-x[:,None]**2)**3*dc
    P/=P.sum()
    def energy(phi,r):
        h=P*(np.cos(phi)-(np.cos(phi)*dc).mean(axis=1,keepdims=True))
        assert abs(h.sum())<5.e-14
        radii=r.ravel()
        order=np.argsort(radii)
        masses=np.cumsum(h.ravel()[order])
        # Direct integral of 2*4pi int M_core M_packet dr/r^2
        intervals=-np.diff(1/radii[order])
        return 8*np.pi*np.dot(masses[:-1],intervals)
    focus=energy(angle, np.hypot(initial[0],initial[1]))
    plus=energy(angle+freq*delay,R)
    minus=energy(angle-freq*delay,R)
    print("D %g reference %.7f plus %.7f minus %.7f rmin %.6f"%
          (delay,focus,plus,minus,R.min()))
    assert focus>.2 and abs(plus/focus-1)<3e-6 and abs(minus/focus)<.06
calc(86.)
calc(135.)
print("PASS forward focus, force cross energy and phase-sign control.")
