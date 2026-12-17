"""Long iteration of the reduced kicked clock, using stellar period derivatives."""
import numpy as np
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre
from star import Star

st=Star(1.5)
x,w=roots_legendre(96)
angle=(x+1)*np.pi/2
def T(E,l):
    def g(s):
        if np.isscalar(s) and s==0.:
            return -l
        return 2*s*(E-st.values(np.sqrt(s))[0])-l
    a=brentq(g,0.,.25,xtol=1.e-14)
    b=brentq(g,.25,st.R**2,xtol=1.e-14)
    s=a+(b-a)*(1-np.cos(angle))*.5
    return .5*np.pi*(w@np.sqrt((s-a)*(b-s)/g(s)))
center=st.e0-.41
es=center+np.linspace(-.05,.05,31)
period=CubicSpline(es,[T(e,0.) for e in es])
step=2.e-4
jl=CubicSpline(es,[(-3*T(e,0)+4*T(e,step)-T(e,2*step))/(2*step) for e in es])
assert period(center,1)>0 and abs(jl(center))>.01
print(f"T={period(center):.6f} T_E={period(center,1):.6f} T_ell={jl(center):.6f}")
eps=.02
a0=.18*eps
def test(h):
    d=h*h
    count=int(.2/d**2)
    e=center+a0*d*d*np.arange(count+2)
    kappa=4*eps*(e-st.e0+1)
    lam=period(e[1:],1)
    j=jl(e[1:])
    z=.48
    # Independent physical (q,p) updates with secular drift and term of order h^4.
    q=-a0/kappa[0]+.22
    p=-h*z*j[0]/lam[0] + .008
    def norm(i,q,p):
        Q=q+a0/kappa[i]
        P=p+h*z*j[i]/lam[i]
        return np.sqrt((kappa[i]*Q**2+lam[i]*P**2-h*lam[i]*kappa[i]*Q*P)/eps)
    init=norm(0,q,p)
    deviations=[]
    localsizes=[]
    miss=[]
    for i in range(count):
        ip=p-h*(q*(kappa[i]+4*eps*h**3*p)+a0)
        iq=q+h*lam[i]*ip+h*h*j[i]*z+.3*h**4*np.cos(i*h)
        deviations.append(abs(norm(i+1,iq,ip)-init))
        localsizes.append(abs(norm(i+1,iq,ip)-norm(i,q,p)))
        miss.append(abs(iq-q-h*lam[i]*ip))
        assert abs(iq)<1 and abs(ip)<1
        q,p=iq,ip
    gain=(e[count]-e[0])+p*h**3
    print(f"h={h:.4f} n={count:6d} max drift={max(deviations):.4g} "
          f"step/h^4={max(localsizes)/h**4:.4g} dropped shift/h^4={max(miss)/h**4:.4g} gain={gain:.7f}")
    assert abs(gain-a0*.2)<.0005 and max(deviations)<.09 and max(localsizes)<2*h**4
    return max(miss)/h**4
costs=[test(h) for h in [.12,.06,.03]]
assert costs[2]>8*costs[0]
print("PASS reduced stellar clock for O(h^-4) steps and omitted angular term control")
