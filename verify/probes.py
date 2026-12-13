"""Two central probes for a sign-changing projected input on Lane-Emden stars.

The input combination cancels one measurement on a coarse energy mesh.
Evaluate it anew with a refined grid and an independent second observation.
Only the pairing in Theorem 10 is sampled.
"""
import numpy as np
from scipy.special import roots_legendre
from star import Star


def bump(x,a,b):
    u=(2*x-a-b)/(b-a)
    win=np.zeros_like(u)
    active=abs(u)<1
    win[active]=np.exp(1-1/(1-u[active]**2))
    return win


def pair(g,n):
    # Squared-apocenter substitution removes the outer singularity
    # in T and in H. The edge action for j=0 has e=Y(rapo).
    x,w=roots_legendre(n)
    rapo=(.60+.40*x)*g.R
    dr=.40*g.R*w
    e,mass=g.ym(rapo)
    dE=mass/rapo**2*dr
    a,ww=roots_legendre(96)
    s=(rapo[:,None]*np.sin(np.pi*(1+a)/4))**2
    Q=2*(g.ym(np.sqrt(s.ravel()))[0].reshape(s.shape)-e[:,None])/(rapo[:,None]**2-s)
    Q0=2*(1-e)/rapo**2
    T=np.pi/2*(Q**(-.5)@ww)
    H=np.pi/2*(((Q**(-.5)-Q0[:,None]**(-.5))/s)@ww)
    assert min(H)>0 and min(T)>0
    # Integrate every radial trace separately in physical radius, with
    # a square-root variable at the upper limit of each partial crossing.
    y,v=roots_legendre(108)
    moments=[]
    for lo,hi in [(.004,.009),(.027,.034),(.20,.315),(.425,.59)]:
        root_lo=np.sqrt(np.maximum(0.,rapo-g.R*hi))[:,None]
        root_hi=np.sqrt(np.maximum(0.,rapo-g.R*lo))[:,None]
        width=root_hi-root_lo
        p=root_lo+width*(1+y)/2
        r=rapo[:,None]-p**2
        vel=np.sqrt(np.maximum(1.e-24,2*(g.ym(r.ravel())[0].reshape(r.shape)-e[:,None])))
        moments.append(2*((width*p*bump(r/g.R,lo,hi)/vel)@v)/T)
    weight=dE*g.k*e**(g.k-1)*T**3/H**2
    # Drop the common positive factor 2*pi*sum b_lm/m^2.
    return (np.array(moments[:2])*weight)@np.array(moments[2:]).T


for k in (1.25,1.5,2.5):
    g=Star(k)
    A=pair(g,256)
    B=pair(g,512)
    assert np.all(B>0)
    d=np.array([1.,-A[0,0]/A[0,1]])
    normalized=B@d/B[:,0]
    print('k, pairing on fine mesh, cancelling scalar',k,B,d[1])
    print('relative measurements of cancelling input',normalized)
    assert abs(normalized[0])<2.e-5
    assert abs(normalized[1])>.0001
    assert abs(normalized[1])>100*abs(normalized[0])
print('PASS two separated central probes on an input cancelling the first.')
