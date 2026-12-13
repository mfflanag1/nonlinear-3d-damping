"""Compare circular period slopes with independently integrated turning periods."""
import numpy as np
from scipy.optimize import brentq
from star import Star
for k in (1.05,1.5,2.4,3.25):
    s=Star(k)
    n=k+1.5
    radii=np.geomspace(.001/s.rc,.9999,1200)
    t=n*s.mass(radii)/radii/(-1-s.U(radii))
    a=4*np.pi*radii**3*s.rho(radii)/s.mass(radii)
    sm=t<=8
    B=1+t/5+.03*t**2+t**3/250+t**4/5000
    assert np.min(3/a[sm]-B[sm])>-3e-6 and (a*t*t)[~sm].max()<27
    print("k %.2f  max(a t^2) above 8 = %.6f"%(k,(a*t*t)[~sm].max()))
    for r in (.1,.35,.8):
        m=s.mass(r)
        a=4*np.pi*r**3*s.rho(r)/m
        q=m/r/(-1-s.U(r))
        ell=m*r
        psi=lambda x:s.U(x)+ell/(2*x*x)
        E=psi(r)
        b=-n*a*q
        A=(1+a)*m/r**3
        T0=2*np.pi/np.sqrt(A)
        num=4*(3-a)*(6+a)-(3*a*a+11*a+48)*b+(5-3*(1+a)*(n-1)/(n*a))*b*b
        pref=np.pi*m**2/(12*r**8*A**3.5)
        pred=num*pref
        wrong=pred-pref*5*(b-2*a-6)**2
        def slope(d):
            lower=brentq(lambda x:psi(x)-(E+d),r/4,r,xtol=1e-15)
            upper=brentq(lambda x:psi(x)-(E+d),r,2*r,xtol=1e-15)
            return (s.period(lower**2,upper**2,72)-T0)/d
        h=.002*m/r
        rich=2*slope(h/2)-slope(h)
        print(" r %.2f Ec % .6f slope %.6g predicted %.6g rel %.2g control %.5g"%
              (r,E,rich,pred,abs(rich/pred-1),wrong))
        assert abs(rich/pred-1)<.01 and rich>0 and abs(wrong/pred-1)>.1
print("PASS period slopes on 12 circular orbits including energies above the cutoff.")
