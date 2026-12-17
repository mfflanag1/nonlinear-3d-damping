"""A direct oscillatory integration test with a populated radial endpoint.
Here z>=0 and the smooth line factor has a decaying tail.
"""
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre

# H(0)=0, H'(0)=1, H''(0)=2, H'''(0)=-9
def direct(t):
    f=lambda z:z*(1.+2*z)*np.exp(-z)
    c=quad(f,0.,65.,weight="cos",wvar=t,epsabs=1.e-12,epsrel=1.e-12)[0]
    s=quad(f,0.,65.,weight="sin",wvar=t,epsabs=1.e-12,epsrel=1.e-12)[0]
    d=1.+1j*t
    assert abs((c-1j*s)-(1./d**2+4./d**3))<2.e-12
    return c-1j*s

def test_radial():
    # Frequencies scale linearly in a. The a^3 factor tests the marginal
    # integral of the fourth coefficient in the low-speed region.
    z,w=roots_legendre(160)
    a=(1+z)*.5
    for q in (.36,.81):
        rem,wrong=[],[]
        for S in (24.,48.,96.,192.):
            data=S**4*.5*(w@(a**3*np.array([direct(S*q*u) for u in a])))
            second=(S**2-1)*.5/(1j*q)**2
            third=2*(S-1)/(1j*q)**3
            fourth=-9*np.log(S)/(1j*q)**4
            rem.append(abs((data-second-third-fourth)*q**4))
            wrong.append(abs((data-second-third)*q**4))
        print(f"q={q:.2f} scaled errors",np.round(rem,4),"without fourth term",np.round(wrong,4))
        assert max(rem)<25 and abs(rem[-1]-rem[-2])<.4
        assert wrong[-1]-wrong[0]>13
test_radial()
print("PASS endpoint powers, with a logarithmic defect when the last term is lost")
