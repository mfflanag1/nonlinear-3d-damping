"""Contour quadrature for the full free transform and the future envelope integral."""
from math import pi, sin, cos, exp, sqrt, log1p, expm1
from scipy.integrate import quad
import cmath
for p in (4,6,8):
    theta=pi/(2*(p-1))
    b=sin(theta);a=cos(theta)
    A=(p-1)*b;B=(p-1)*a
    C=2*sqrt(2*pi/(p*(p-1)))
    phase=(p-6)*theta/2
    # Choose a non-extremal phase where a sign error would be visible.
    errs=[]
    for n in (60,240,960):
        L=(2*pi*n+pi/3+phase)/B
        def integrand(u):
            z=a+u/sqrt(L)-1j*b
            return (z*z*cmath.exp(-L*(z**p+1j*p*z-A))).real
        # Direct shifted transform on x >= 0. The other half is conjugate.
        half=quad(integrand,-a*sqrt(L),0,epsabs=1.e-10)[0]+quad(integrand,0,12,epsabs=1.e-10)[0]
        value=2*half/C
        errs.append(abs(value-.5))
        if p!=6:assert abs(value-cos(B*L+phase))>.25
    assert errs[-1]<.0004 and errs[-1]<errs[0]/10
    print("p",p,"scaled signal %.8f, asymptotic .5"%value)
    results=[]
    for R in (100.,1000.,10000.):
        t=p*R**(p-1)
        # u=v/(R sin theta) resolves the effective width of the future kernel.
        def ratio(v):
            u=v/(b*R)
            y=log1p(u/t)/(p-1)
            return v*exp(u+(3-p/2)*y-A*R**p*expm1(p*y))
        scaled=quad(ratio,0,100,epsabs=1.e-11)[0]
        results.append(scaled)
    print('scaled future integral',' '.join('%.7f'%r for r in results))
    assert 1<results[2]<1.0011 and results[0]>results[1]>results[2]
print("PASS stationary phase, wrong-phase control and shrinking future integral.")
