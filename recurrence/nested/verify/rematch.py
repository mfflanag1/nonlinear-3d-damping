"""Two angular inversions in an anisotropic law with a nonunit child clock.

The first test uses a nonlinear polynomial parent law admitting a closed
angular mean. The second uses actual velocity integration for an annular
density source in a nonquadratic radial frame. The profile scales are
deliberately finite, with no assumption of a tiny numerical frequency gap.
"""
import numpy as np
from math import pi
from scipy.special import roots_legendre, betainc, beta
from scipy.interpolate import CubicSpline

om = 1.073
z, w = roots_legendre(108)
z, w = (z+1)/2, w/2
h = np.sin(.5*pi*z)**2


def test_first():
    # q(E,l)=1+7l+18l^2. M weights l by 2/3 and l^2 by 8/15.
    # average at fixed speed in physical polar angles
    peak = bad = minimum = 0.
    for E in [.31,.58,.83]:
        for t in [.003,.014,.026,.031,.056,.11,.155,.17]:
            L = (t*(2*E-t)*(1-z*z))[:,None]
            P = L*h
            a = P/(E+np.sqrt(E*E-P))
            F = 1.-np.exp(-90.*np.maximum(0.,a-.006)**1.5)
            dF = (1.-F)*135.*np.sqrt(np.maximum(0.,a-.006))
            u = P/om**2
            Q = 1.+(14/3)*u+18*(8/15)*u**2
            Qp = ((14/3)+36*(8/15)*u)/om**2
            mixed = (F*(Q+2*P*Qp)+P*Q*dF/(E-a)) @ w
            target = (1.-np.exp(-90.*max(0.,t-.006)**1.5))
            parent = 1.+7*L[:,0]/om**2+18*(L[:,0]/om**2)**2
            peak = max(peak, abs(w@mixed-target*(w@parent)))
            bad = max(bad,abs(w@((F*Q+P*Q*dF/(E-a))@w)-target*(w@parent)))
            minimum = min(minimum,min(mixed))
    print(f"anisotropic angular reconstruction {peak:.2e}, "
          f"drop Q derivative {bad:.2e}, minimum {minimum:.2e}")
    assert peak < .003 and bad > .17 and minimum > -1.e-13


def Y(s):
    return .5*s*(1+(om*om-1)*betainc(7,7,np.clip((.061-s)/.036,0.,1.)))


def Yp(s):
    j = np.clip((.061-s)/.036,0.,1.)
    return .5*(1+(om*om-1)*(betainc(7,7,j)-s*(j*(1-j))**6/(.036*beta(7,7))))


def target(s):
    return np.exp(-((s-.042)/.012)**2)*np.cos(152*s)


def target_p(s):
    return (np.exp(-((s-.042)/.012)**2)*
            (-152*np.sin(152*s)-2*(s-.042)*np.cos(152*s)/.012**2))


def outer():
    # Test the nonharmonic inverse with a nonmonotone signed source.
    a, wE = roots_legendre(19)
    E = .365+.02*a
    wE = wE*(1-a*a)**6
    wE /= wE.sum()
    grid = np.linspace(0., .135, 2001)
    inverses = []
    for e in E:
        points = 2*grid*(e-Y(grid))
        assert min(np.diff(points))>0.
        inverses.append(CubicSpline(points,grid))
    good = bad = 0.
    for s in np.linspace(.008,.098,17):
        value = wrong = 0.
        for e, interp, b in zip(E,inverses,wE):
            speed = np.sqrt(2*(e-Y(s)))
            L = s*speed**2*(1-z*z)
            P = L[:,None]*h
            for exact in (True,False):
                r = interp(P) if exact else P/(e+np.sqrt(e*e-P))
                U = Y(r) if exact else .5*r
                Up = Yp(r) if exact else .5
                fac = 1./(4*pi*np.sqrt(2*(e-U)))
                val = fac*target(r)
                der = (fac*target_p(r)+val*Up/(2*(e-U)))/(2*(e-U-r*Up))
                density = 4*pi*speed*(w@((val+2*P*der)@w))
                if exact: value += b*density
                else: wrong += b*density
        good = max(good,abs(value-target(s)))
        bad = max(bad,abs(wrong-target(s)))
    print(f"velocity integral in actual Y {good:.2e}, harmonic ceiling {bad:.2e}")
    assert good < 2.e-6 and bad > .004


if __name__ == "__main__":
    test_first()
    outer()
    print("PASS anisotropic replacement and second angular inversion")
