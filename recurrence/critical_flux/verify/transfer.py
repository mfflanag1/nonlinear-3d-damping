"""Instantaneous nonlinear transfer on a genuine stellar chart.
Two nonnegative laws with the same instantaneous force differ by a radial-speed
odd perturbation. Compare the difference of weak derivatives to the three
terms of the chain rule, without a finite difference in the large phase.
This is an instantaneous test on a single squared angular momentum slice.
"""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_ivp, trapezoid
from orbits import Orbit

def chart(k, ne, na, d):
    star=Orbit(k)
    ell=.56*d*d
    E=np.linspace(.29,.73,ne)+star.u0
    turns=np.array([star.turns(p,ell) for p in E])
    x=np.array([star.freq(p,ell) for p in E])
    xe=CubicSpline(E,x)(E,1)
    assert xe.max()<-.2
    # Independent radius and velocity by the time equations for r^2 and rw.
    th=np.arange(na)*2*np.pi/na
    def rhs(t,z):
        s,y=z.reshape(2,-1)
        r=np.sqrt(np.maximum(s,0.))
        return np.concatenate((2*y/x,(2*(E-star.pot(r))-r*star.slope(r))/x))
    init=np.concatenate((turns[:,0]**2,np.zeros(ne)))
    sol=solve_ivp(rhs,[0,2*np.pi],init,method="DOP853",rtol=1.2e-11,
                  atol=1.e-13,t_eval=np.append(th,2*np.pi))
    assert sol.success and abs(sol.y[:,-1]-init).max()<5.e-8
    s,y=sol.y[:,:-1].reshape(2,ne,na)
    r=np.sqrt(s)
    w=y/r
    # Inverse coordinate derivative from radial symplectic area.
    theta_w=-x[:,None]*CubicSpline(E,r,axis=0)(E,1)
    b=-.027*star.slope(r)
    # A difference of smooth ball readings scaled by d^-1.
    psi=np.exp(-s/(2*d**2))/d
    phat=np.fft.rfft(psi,axis=1)
    j=np.arange(phat.shape[1])
    khat=phat*np.expm1(1j*x[:,None]*(.94*d)*j)
    kehat=CubicSpline(E,khat,axis=0)(E,1)
    a=(E-E.mean())/.22
    H=(1-a*a)**5
    He=-10*a*(1-a*a)**4/.22
    def integrate(val):
        return trapezoid(np.mean(val,axis=1)*2*np.pi/x,E)
    values=[]
    for u in (-112.,-37.,37.,112.):
        # On a patch take the signed difference g = w H(E) cos(u Omega(E)).
        # Multiply by a small common constant when adding to a positive law.
        # Neither law changes mass density through this odd term.
        G=H*np.cos(u*x)
        Ge=He*np.cos(u*x)-u*xe*H*np.sin(u*x)
        g=w*G[:,None]
        gw=G[:,None]+w*w*Ge[:,None]
        phase=np.exp(1j*x[:,None]*u*j)
        def restore(mat): return np.fft.irfft(mat*phase,n=na,axis=1)
        K=restore(khat)
        Kt=restore(khat*(1j*j))
        Ke=restore(kehat)
        weak=-integrate(b*gw*K)
        shear=u*integrate(g*b*w*xe[:,None]*Kt)
        remainder=integrate(g*b*(w*Ke+theta_w*Kt))
        err=abs(weak-shear-remainder)/max(abs(weak),1.e-14)
        values.append([weak,shear,remainder,err])
    return np.array(values)

for k in (1.25,2.65):
    a=chart(k,961,512,.08)
    b=chart(k,1537,768,.08)
    for u,(weak,flux,rem,error) in zip((-112,-37,37,112),b):
        print(f"k {k:.2f} lag {u:+4d} weak {weak:+.7f} shear {flux:+.7f}",
              f"rest {rem:+.7f} relative error {error:.3e}")
    print(f"weak refinement max {abs(b[:,0]-a[:,0]).max():.3e}")
    assert abs(b[:,0]).min()>1.e-4
    assert abs(b[:,0]-a[:,0]).max()<1.e-6
    assert b[:,3].max()<2.e-4
    assert np.min(abs(b[:,1]/b[:,0]))>.5
    assert np.min(abs((b[:,0]+b[:,1]-b[:,2])/b[:,0]))>1.
print("PASS weak derivatives for both signs, refinement, omitted and reversed shear controls")
