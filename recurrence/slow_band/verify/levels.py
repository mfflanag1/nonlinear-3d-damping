"""Test the height-dependent material frequency and its cancellation
by direct differentiation, using nonconstant velocity and a nonzero field."""
from osc import Model
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss

# Work at one fixed angular momentum in an interior action strip.
def run(k):
    m=Model(k,.006)
    a,c=.09,1.36
    E=m.Eder(a,c)[0]
    ell=2*a*E-m.B(a)
    nodes=np.linspace(E-.018,E+.018,43)
    def find_omega(e):
        def q(r2):
            return 2*r2*e-m.B(r2)-ell
        aa=brentq(q,0.,.4)
        cc=brentq(q,.4,4.)
        return 2*np.pi/m.period(aa,cc,True)[0]
    om=CubicSpline(nodes,[find_omega(e) for e in nodes])
    # The true transport derivative of E is w times the force
    # perturbation. A test with amplitude one stays on this patch.
    w=.235
    dforce=.00076
    freq=om(E)
    n=3
    theta=.82
    vtheta=.021
    x,b=leggauss(64)
    f=(m.e0-E)**k
    top=f+.00046
    P=k*(m.e0-E)**(k-1)
    def energy(y):
        return m.e0-y**(1/k)
    def trial(s):
        def angle(step):
            return theta+step*(freq+dforce*vtheta)
        def surface(step):
            return (m.e0-E-step*w*dforce)**k
        def height_integral(step,moving):
            bottom=surface(step)
            y=.5*(top+bottom+(top-bottom)*x)
            omega=om(energy(y)) if moving else np.full_like(y,om(E+step*w*dforce))
            return (top-bottom)*.5*(b@np.exp(1j*n*(angle(step)-(s+step)*omega)))
        def diff(moving):
            z=1.e-4
            return (height_integral(z,moving)-height_integral(-z,moving))/(2*z)
        y=.5*(top+f+(top-f)*x)
        q=np.exp(1j*n*(theta-s*om(energy(y))))
        edge=P*w*dforce*np.exp(1j*n*(theta-s*freq))
        core=.5*(top-f)*1j*n*(b@((freq-om(energy(y))+dforce*vtheta)*q))
        correct=diff(True)
        defect=abs(correct-edge-core)
        naive=abs(diff(False)-edge)
        assert defect<3.e-10 and abs(correct)>100*defect
        assert abs(correct-edge)>4*defect
        return defect,naive,abs(core)
    tests=[trial(z) for z in (3.,30.,300.)]
    assert tests[-1][1]>30*tests[0][1]
    print(f"k={k:.1f} max direct defect={max(z[0] for z in tests):.2g} frozen-energy control growth={tests[-1][1]/tests[0][1]:.2f}")
for k in (1.5,2.6,3.,3.3):
    run(k)
print("PASS finite differences of a moving height integral versus the material clock; frozen-energy and omitted-interior controls")
