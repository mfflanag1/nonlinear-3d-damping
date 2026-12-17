"""Numerical push-forward and time comparison for free fast readings.
Integrate a population of near-radial orbits at fixed angular momentum.
The test uses the actual temporal Fourier coefficient along each orbit.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre
from orbits import Star,pi

def reading(star,E,b,j):
    H,B,a,_=star.periods(E,j)
    # start at the inner turn and integrate until the observation becomes zero
    r0=np.sqrt(a)
    def rhs(t,z):
        x,y,u,w=z
        r=np.hypot(x,y)
        g=star.phi(r,1)/r
        return u,w,-x*g,-y*g
    sol=solve_ivp(rhs,(0.,3*b),[r0,0.,0.,j/r0],rtol=2.e-11,atol=2.e-13,
                  dense_output=True,method="DOP853")
    assert np.linalg.norm(sol.y[:2,-1])>b
    t,wt=roots_legendre(48)
    time=(t+1)*1.5*b
    r=np.linalg.norm(sol.sol(time)[:2],axis=0)
    psi=np.maximum(0.,1-(r/b)**2)**6
    slow=3*b*(wt@psi)/H
    fast=3*b*(wt@(psi*np.cos(2*pi*time/H)))/H
    return H,fast,slow

def check(k,b):
    star=Star(k)
    j=.25*b
    E=np.linspace(.18,.58,201)
    H,c,c0=np.array([reading(star,e,b,j) for e in E]).T
    h=np.sin(pi*(E-.18)/.40)**4
    freq=CubicSpline(E,2*pi/H)
    amp=CubicSpline(E,h*c*H)
    assert np.max(freq(E,1))<-.5
    # Compute the time signal by ordinary energy quadrature, w/o a frequency grid.
    y,w=roots_legendre(1250)
    e=.38+.2*y
    wt=w*.2
    expected=2*pi*np.sum(wt*amp(e)**2/abs(freq(e,1)))
    limit=((freq(.58)-freq(.18))/.4)
    wrong=2*pi*np.sum(wt*amp(e)**2)
    vals=[]
    for tmax in (30.,100.,200.):
        time=np.linspace(0.,tmax,401)
        F=(np.exp(1j*np.outer(time,freq(e)))@(wt*amp(e)))
        area=2*np.trapezoid(abs(F)**2,time)
        vals.append(area)
    print(f"k={k:.2f} b={b:.4f} twist={limit:.3f} time/spec={vals[-1]/expected:.7f} no Jacobian={wrong/expected:.5f}")
    assert abs(vals[-1]/expected-1)<2.e-4 and abs(wrong/expected-1)>.1
    # Static projection in the same position aperture does not decay.
    slow=np.trapezoid(h*c0*H,E)
    print(f"static at 100 / full fast={200*slow**2/expected:.4f} fast captured through 30={vals[0]/expected:.7f}")
    assert 400*slow**2>10*expected and vals[-1]<1.01*vals[0]
    assert abs(vals[-1]/vals[1]-1)<2.e-5
    return expected/b**2
for k in [1.2,2.6]:
    vals=[check(k,b) for b in (.05,.025)]
    assert abs(vals[1]/vals[0]-1)<.06
print("PASS fast phase integral, twist Jacobian and nondecaying zero-index control")
