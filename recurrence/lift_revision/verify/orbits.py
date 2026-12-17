"""Fixed-frequency twist checked by timed Cartesian crossings.
Use stellar units U(0)=0, e0=1, Delta U=(1-U)_+^(k+3/2).
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import roots_legendre


pi = np.pi
vgauss, wgauss = roots_legendre(64)


class Star:
    def __init__(self, k):
        n = k+1.5
        r0 = 1.e-6
        sol = solve_ivp(lambda r, z: (z[1], max(1-z[0], 0.)**n-2*z[1]/r),
                        (r0, 12.), (r0**2/6, r0/3), method="DOP853",
                        atol=2.e-16, rtol=3.e-14, max_step=.03, dense_output=True)
        assert sol.success
        r = np.linspace(0., 12., 40001)
        self.U = CubicSpline(r, np.r_[0., sol.sol(r[1:])[0]],
                             bc_type=((1, 0.), (1, sol.y[1, -1])))

    def W(self, x):
        return x*self.U(np.sqrt(x))

    def W1(self, x):
        r = np.sqrt(x)
        return self.U(r)+r*self.U(r, 1)/2

    def orbit(self, s, b):
        a, c = s-b, s+b
        e = (self.W(c)-self.W(a))/(2*b)
        j = e*a-self.W(a)
        assert 0 < e < 1 and 0 < j
        def xof(t):
            return s-b*np.cos(t)
        def val(t):
            x = xof(t)
            return b*np.sin(t)/np.sqrt(2*(e*x-j-self.W(x)))
        def integral(t):
            return (t/2)*(val(t*(vgauss+1)/2) @ wgauss)
        u = 2*pi/integral(pi)
        def angle(x):
            return u*.5*integral(np.arccos((s-x)/b))
        return u, e, j, angle

    def fly(self, a, j, end):
        def system(t, z):
            x, v = z[:2], z[2:]
            r = np.linalg.norm(x)
            return np.r_[v, -self.U(r, 1)*x/r]
        def peri(t, z):
            return np.dot(z[:2], z[2:])
        peri.direction = 1
        tr = solve_ivp(system, (0., end), (np.sqrt(a), 0., 0., np.sqrt(2*j/a)),
                       method="DOP853", atol=1.e-14, rtol=1.e-13, events=peri,
                       max_step=.085, dense_output=True)
        assert tr.success and len(tr.t_events[0]) >= 2
        return tr.t_events[0][1], tr.sol


def check(k):
    g = Star(k)
    mixed, wrong, jac, period, speed = [], [], [], [], []
    for s, d in ((.62, .08), (1.2, .44), (2.7, .96), (3.5, .998)):
        b = s*d
        a, c = s-b, s+b
        u, e, j, _ = g.orbit(s, b)
        x = s+.37*b
        h = b*.00015
        H = e*x-j-g.W(x)
        def uc(a, c):
            return np.array(g.orbit((a+c)/2, (c-a)/2)[:3])
        ua, ea, ja = (uc(a+h, c)-uc(a-h, c))/(2*h)
        ud, ed, jd = (uc(a, c+h)-uc(a, c-h))/(2*h)
        assert ua < 0 and ud < 0
        ea1, ed1 = (e-g.W1(a))/(2*b), (g.W1(c)-e)/(2*b)
        jac.append(abs(abs(ea*jd-ed*ja)/(2*b*ea1*ed1)-1))
        da, dc = -2*ud/(ua+ud), 2*ua/(ua+ud)
        speed.extend([-da, dc])
        Hb = da*(ea1*x-c*ea1)+dc*(ed1*x-a*ed1)
        assert Hb > 0
        target = -u*Hb/(4*np.sqrt(2)*H**1.5)
        def extract(bb):
            ss = brentq(lambda y: g.orbit(y, bb)[0]-u, s-2*h, s+2*h,
                        xtol=1.e-12)
            T, tr = g.fly(ss-bb, g.orbit(ss, bb)[2], 2.2*pi/u)
            period.append(abs(T*u/(2*pi)-1))
            def arrival(X):
                def distance(t):
                    y = tr(t)[:2]
                    return y@y-X
                return u*brentq(distance, 0., T/2, xtol=1.e-14)
            return (arrival(x+h)-arrival(x-h))/(2*h)
        observed = (extract(b+h)-extract(b-h))/(2*h)
        mixed.append(abs(observed/target-1))
        wrong.append(abs(observed/(target*2)-1))
    print(f"k={k:.2f} T err={max(period):.2e} Jacobian={max(jac):.2e}"
          f" min speed={min(speed):.4f} mixed={max(mixed):.2e}"
          f" doubled control={min(wrong):.4f}")
    assert max(period) < 2.e-8 and max(jac) < 2.e-6
    assert min(speed) > .2 and max(mixed) < .004 and min(wrong) > .49


if __name__ == "__main__":
    for k in (1.02, 1.5, 2.35, 3.47):
        check(k)
