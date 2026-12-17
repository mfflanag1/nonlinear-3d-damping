"""Falsifying checks of the shell trace and the gradient exponents.

First test the coarea lower bounds in finite exterior intervals of
Plummer potentials over grazing, circular and heading-in trajectories.
Then integrate a genuine shell with near-circular turning inequalities
on its entire support to compute norms up to a fixed phase factor.
"""
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre

def local_segments():
    ratios, control = [], []
    t,weight=roots_legendre(96)
    # Work in a window strictly inside the integration region of the proof.
    for b in [.1,.6,1.25]:
        M = (1+b*b)**(-1.5)
        Lam = 1+3*b*b/(4*np.pi*(.25+b*b)**2.5)
        for dl in np.r_[-.25,-.04,-.001,0.,.02,.24]:
            ell = M+dl
            if ell<=0: continue
            for w in [1.e-6,1.e-4,.01,.08]:
                # Exact speed derived from energy conservation

                v = w+abs(dl)/np.sqrt(Lam)
                # numerical integral of |w|, over both sides
                # find maximum where r*M(r)=l, split at turning radii
                peak = brentq(lambda r:r**4/(r*r+b*b)**1.5-ell,.03,4.)
                left, right = .5,2.
                def speed2(r):
                    x,y=np.sqrt(r*r+b*b),np.sqrt(1+b*b)
                    return w*w+(r-1)*(r+1)*(ell/(r*r)-2/(x*y*(x+y)))
                if speed2(left)<0: left=brentq(speed2,left,peak)
                if speed2(right)<0: right=brentq(speed2,peak,right)
                grid=left+(right-left)*(.5+.5*np.sin(t*np.pi/2))
                act=(right-left)*np.pi/4*np.dot(weight,np.cos(t*np.pi/2)*np.sqrt(np.maximum(0.,speed2(grid))))
                ratios.append(act*np.sqrt(Lam)/v**2)
                control.append(act/w**2)
    print(f"weighted coarea ratio {min(ratios):.3f} .. {max(ratios):.3f}, "
          f"discard angular detuning up to {max(control):.2e}")
    assert min(ratios)>.04 and max(ratios)<7.
    assert max(control)>1.e8


def gradient():
    # q(E,l)=d^-2 * P((E-1)/d) * P((E^2-l)/d^2)
    # with P a compact polynomial on the sampled side of the join.
    # Use E, u=(E-s)/d, y=w sqrt(s)/d and the Cartesian gradient.
    t,ww=roots_legendre(45)
    theta=np.pi*np.arange(31)/31
    energy,rad,phi=np.meshgrid(t,(t+1.)*.5,theta,indexing="ij")
    vol=ww[:,None,None]*ww[None,:,None]*rad*np.pi/31
    nice, bad=[], []
    for d in [.06,.02,.007,.002]:
        E=1+d*energy
        s=E-d*rad*np.cos(phi)
        w=d*rad*np.sin(phi)/np.sqrt(s)
        vp=np.sqrt(2*E-s-w*w)
        A=(1-energy**2)**5
        Ap=-10*energy*(1-energy**2)**4
        B=(1-rad**2)**5
        Bp=-5*(1-rad**2)**4
        qE=d**-3*Ap*B+2*E*d**-4*A*Bp
        ql=-d**-4*A*Bp
        density=qE**2*w*w+(qE+2*s*ql)**2*vp**2
        wrong=qE**2*w*w+(qE+s*ql)**2*vp**2
        rightnorm=np.sqrt((vol*density).sum()*d**3)
        wrongnorm=np.sqrt((vol*wrong).sum()*d**3)
        nice.append(rightnorm*d**1.5)
        bad.append(wrongnorm*d**1.5)
        print(f"d={d:.3f} normalized L2 {nice[-1]:.5f}, half angular term {bad[-1]:.3f}")
    assert max(nice)<1.02*min(nice)
    assert bad[-1]>20*bad[0]


if __name__=="__main__":
    local_segments()
    gradient()
    print("PASS orbit segment and near-circle phase gradient")
