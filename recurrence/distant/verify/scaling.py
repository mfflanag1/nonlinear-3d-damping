"""Reconstruct density, field, kinetic energy and the velocity-shift excess
by separate radial and velocity quadratures. Units have 4 pi rho(0)=1.
"""
import numpy as np
from scipy.integrate import cumulative_simpson,simpson
from scipy.special import beta
from star import Star,ww,zz

def direct(s,k,a,eps):
    R=s.R/a
    r=np.linspace(1.e-7,R,6001)
    y=np.maximum(0,s.e0-s.values(a*r)[0])
    vmax=a*np.sqrt(2*y)
    v=.5*vmax[:,None]*(1+zz)
    c=1/(16*np.pi**2*np.sqrt(2)*beta(1.5,k+1))
    h=a*c*np.maximum(0,y[:,None]-.5*(v/a)**2)**k
    wt=16*np.pi**2*h*(v*r[:,None])**2*ww*vmax[:,None]/2
    dm=np.sum(wt,axis=1)
    m=cumulative_simpson(dm,x=r,initial=0)
    kin=simpson(.5*np.sum(wt*(v**2+(eps*r[:,None])**2),axis=1),x=r)
    grav=-simpson(dm*m/r,x=r)
    label=simpson(np.sum(wt*(abs(s.e0)+(h/c/a)**(1/k)),axis=1),x=r)
    force=m/r**2
    pred=a**3*s.values(a*r)[1]/(a*r)**2
    assert np.linalg.norm(force-pred)<1.e-6*np.linalg.norm(pred)
    return m[-1],kin+grav,label,kin,grav

for k in (1.05,1.5,2.75):
    s=Star(k)
    m,H,L,K,W=direct(s,k,1,0)
    assert abs(2*K+W)<1.e-6 and abs(m-s.M)<1.e-6
    assert abs(L+3*H)<1.e-6
    shifted=direct(s,k,1,.046)[1]
    e=shifted-H
    a=(shifted/H)**(1/3)
    m2,H2,*_=direct(s,k,a,0)
    err=abs(H2-shifted)
    control=abs(direct(s,k,(shifted/H)**.5,0)[1]-shifted)
    assert abs(m2/m-a)<1.e-7 and err<1.e-7 and control>.3*e
    print(f"k={k:.2f} shift excess={e:.6f} core mass ratio={m2/m:.7f} energy error={err:.3g} square-root error={control:.4g}")
print("PASS physical scaling and label normalization. Square-root mass selection fails.")
