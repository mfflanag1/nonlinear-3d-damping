"""A transmitting family resolved in (a,turning strip) coordinates.

At fixed a, evaluate the manufactured law as a function of xi. Test its
density by direct radial speed integration over the full allowed cutoff,
then probe the phase derivative cancellation at a remote point of each
orbit. For that last, purely kinematic, comparison use Kepler continuation.
"""
import numpy as np
from scipy.special import roots_legendre,beta,betainc
from math import pi

rho=3/(4*pi)
x,w=roots_legendre(112)
x,w=(x+1.)/2.,w/2.
u,v=roots_legendre(64)
u,v=(u+1.)/2.,v/2.


def law(e,a,xi):
    # integrate the differentiated target from -2 to xi
    # using y=xi-(xi+2)*u^2; energy weight left out
    z=np.maximum(xi+2.,0.)
    y=xi[...,None]-z[...,None]*u**2
    root=np.sqrt(a*a-e*e*y)
    s=1.+a-root
    ds=e*e/(2*root)
    t=np.clip(y+2.,0.,1.)
    b=betainc(8,8,t)
    db=(t*(1-t))**7/beta(8,8)
    deriv=np.sqrt(s)*db+.5*ds/np.sqrt(s)*b
    stop=betainc(10,10,np.clip(2.*(1.-xi),0.,1.))
    return rho/(pi*pi*e)*np.sqrt(z)*stop*(deriv@v)


def check(e):
    a0=.08
    N=np.log(a0/(4*e))
    error=bad=0.
    grad=wrong=0.
    for a in np.geomspace(4.1*e,.079,11):
        for s in 1.+np.linspace(-1,1,7)*e**2:
            extent=(2*a*(s-1.)-(s-1.)**2)/e**2
            assert -.5<extent<.5
            umax=e*np.sqrt((extent+2.)/s)
            wr=umax*x
            xi=extent-s*(wr/e)**2
            density=4*pi*umax*(w@law(e,a,xi))
            error=max(error,abs(density/rho-1.))
            # use the same cap but incorrectly reverse the kinetic
            # sign in the angular ceiling
            wrongxi=extent+s*(wr/e)**2
            bad=max(bad,abs(4*pi*umax*(w@law(e,a,wrongxi))/rho-1.))
        # sample the velocity derivative at r=1+a along a trajectory
        # crossing the middle of the manufactured interval.
        eta=np.array([-1.65,-1.56,-1.4,-1.2,-.85])
        r=1.+a
        ell=1+2*a+e*e*eta
        vp=np.sqrt(ell)/r
        wr=np.sqrt(2*(1+a-(1.5-1./r))-vp**2)
        def f(b,c):
            return law(e,b,c)/(N*b)
        h=1.e-5
        da=(f(a*(1+h),eta)-f(a*(1-h),eta))/(2*h*a)
        dz=(f(a,eta+h)-f(a,eta-h))/(2*h)
        # physical gradient of (l-2E+1)/e^2
        dv1=(da-2*dz/e**2)*wr
        dv2=(da+2*(r*r-1)*dz/e**2)*vp
        grad=max(grad,max(np.hypot(dv1,dv2))*N*e**3)
        wrong=max(wrong,max(abs((da+2*r*r*dz/e**2)*vp))*N*e**3)
    print(f"eps {e:.1e} density error {error:.2e}, bad strip {bad:.2e}, "
          f"N eps^3 |dv| {grad:.5f}, omit energy derivative {wrong:.3f}")
    assert error<2.e-5 and bad>.015 and .01<grad<2.
    return grad,wrong


if __name__=="__main__":
    data=np.array([check(e) for e in (.003,.001,.0003,.0001)])
    assert data[-1,1] > 20*data[0,1]
    assert data[:,0].max() < 1.2*data[:,0].min()
    print("PASS transmitting endpoint density and gradient cancellation")
