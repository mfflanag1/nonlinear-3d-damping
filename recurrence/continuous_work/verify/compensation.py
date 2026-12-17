"""Invert a fractional integral and independently integrate over physical velocity."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre
from star import Star

b, gam = .23, .72
mu, wm = roots_legendre(15)

def B(t):
    # A smooth collar. The cutoff = 1 for t <= b/2.
    d = np.maximum(2*t/b-1,0.)
    return t**(gam-2)*np.exp(-np.exp(-1./np.maximum(d,1.e-5))/(1.-d))

def make(star):
    r = np.linspace(1.e-6,2.5,16001)
    u, mass, rho = star.values(r)
    u += 1.-star.e0
    # u_a=m/(2r^3); second derivative in squared radius by Poisson
    ua = mass/(2*r**3)
    uaa = rho/(4*r**2)-3*mass/(4*r**5)
    Dall = CubicSpline(u,np.stack((r*r,1/ua,-uaa/ua**3),axis=1))
    n = star.n
    # For u close to zero use the central inverse polynomial.
    # u(a)=a/6 - n a^2/120 + n(8 n-5) a^3/15120
    c2 = 36*6*n/120
    c3 = (2*(n/120)**2/(1/6)**5 - n*(8*n-5)/15120/(1/6)**4)
    def inv(t):
        val = Dall(t)
        assert np.max(t)<u[-1]
        for i,p in enumerate((6*t+c2*t*t+c3*t**3, 6+2*c2*t+3*c3*t*t, 2*c2+6*c3*t)):
            val[...,i]=np.where(t<5.e-5,p,val[...,i])
        return val
    return inv

def build(inv,n):
    x,w = roots_legendre(n)
    x=(1+x)/2
    w=w*.5
    def tail(t): # integral against inverse square root via t+y^2
        L=np.arcsinh(np.sqrt((b-t)/t))[...,None]
        y=np.sqrt(t)[...,None]*np.sinh(L*x)
        u=t[...,None]+y*y
        return u, 2*w*L*np.sqrt(u)
    def A(t):
        u, kernel = tail(t)
        D=inv(u)
        z,f=tail(u)
        m=f*B(z)
        h=z-u[...,None]
        J2=.75*m.sum(axis=-1)
        J1=-1.5*(h*m).sum(axis=-1)
        J=(h*h*m).sum(axis=-1)
        dd=D[...,2]*J+2*D[...,1]*J1+D[...,0]*J2
        return -8/(3*np.pi)*(kernel*dd).sum(axis=-1)
    def residual(u):
        a = inv(np.array(u))[0]
        speed = np.sqrt(2*(b-u))*x
        t = u+.5*speed**2
        ell = a*speed[:,None]**2*(1-mu**2)
        iso = A(t)
        anis = B(t)[:,None]*ell
        vol = 2*np.pi*speed[:,None]**2*np.sqrt(2*(b-u))*w[:,None]*wm
        base = (vol*np.abs(anis)).sum()
        good = (vol*(iso[:,None]+anis)).sum()/base
        bad = (vol*(iso[:,None]+.91*anis)).sum()/base
        return abs(good), abs(bad)
    return A,residual

print('physical-velocity mass cancellation relative to angular term')
for k in (1.02, 1.5, 2.8, 3.47):
    inv = make(Star(k))
    errors=[]
    for n in (54,112):
        A, residual = build(inv,n)
        err, bad = np.array([residual(u) for u in (.0008,.005,.035,.11,.145)]).T
        errors.append(err.max())
    t=10.**np.array([-9.,-8.,-7.,-6.])
    slopes=np.diff(A(t))/np.diff(t)
    exponent=np.log10(slopes[1]/slopes[0])
    print(f'k={k:.2f} coarse={errors[0]:.3e} fine={errors[1]:.3e} wrong={bad.min():.4f} exponent={exponent:.5f}')
    assert errors[1]<5.e-5 and errors[1]<errors[0] and bad.min()>.08
    assert abs(exponent-(gam-1))<.03 and np.max(slopes)<0
print('PASS 20 direct density integrals, 9 percent coefficient control and central cusp')
