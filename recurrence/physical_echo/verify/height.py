"""Test the height-dependent material frequency and its cancellation
by direct differentiation, using nonconstant velocity and a nonzero field."""
from osc import Model
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss

a1=a2=np.ones(1)
for j in range(6):
    a1,a2=np.r_[np.sqrt(.75)*a1,.5*a2],np.r_[.5*a1,-np.sqrt(.75)*a2]
def wave(th):
    return np.polynomial.polynomial.polyval(np.exp(1j*th),a1)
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
            return (top-bottom)*.5*(b@(np.exp(1j*n*(angle(step)-(s+step)*omega))*wave(n*omega)))
        def diff(moving):
            z=1.e-4
            return (height_integral(z,moving)-height_integral(-z,moving))/(2*z)
        y=.5*(top+f+(top-f)*x)
        q=np.exp(1j*n*(theta-s*om(energy(y))))*wave(n*om(energy(y)))
        edge=P*w*dforce*np.exp(1j*n*(theta-s*freq))*wave(n*freq)
        core=.5*(top-f)*1j*n*(b@((freq-om(energy(y))+dforce*vtheta)*q))
        correct=diff(True)
        defect=abs(correct-edge-core)
        naive=(diff(False)-edge)*np.exp(-1j*n*(theta-s*freq))
        assert defect<3.e-10 and abs(correct)>100*defect
        assert abs(correct-edge)>4*defect
        return defect,naive,abs(core)
    tests=[trial(z) for z in (3.,30.,300.)]
    # Remove the time-independent derivative of the polynomial from the control.
    slope=(tests[-1][1]-tests[0][1])/297
    target=-(top-f)*1j*n*w*dforce*om(E,1)*wave(n*freq)
    assert abs(slope-target)<abs(target)*1.e-5 and abs(slope)>1000*max(z[0] for z in tests)
    assert abs(tests[1][1]-tests[0][1]-27*target)<2e-10
    print(f"k={k:.1f} max direct defect={max(z[0] for z in tests):.2g} spurious slope in frozen control={abs(slope):.3g}")
for k in (1.5,2.6,3.,3.3):
    run(k)
print("PASS finite differences of a moving height integral with 64 delayed phases; frozen-energy and omitted-interior controls")
