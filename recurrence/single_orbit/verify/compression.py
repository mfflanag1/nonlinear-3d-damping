"""Recover angle derivatives from neighboring exact numerical trajectories.
The time-dependent cylinder Hamiltonian is a local model, not a VP source.
"""
import numpy as np
from scipy.integrate import solve_ivp


def check(twist, t_end):
    x = 2*np.pi*(np.arange(29)+.37)/29
    def initial(y, j):
        return j+.074*np.sin(2*y+2.6*j)
    def rhs(t, a):
        theta, i = a[:2]
        c = .071*np.cos(1.27*t)
        u = .93+twist*(i-.9)
        force = c*(i*i*np.sin(theta)+.44*np.exp(-i)*np.cos(2*theta))
        out = [u+c*(2*i*np.cos(theta)+.22*np.exp(-i)*np.sin(2*theta)), force]
        if len(a) > 2:
            m = a[2]
            aa = c*(-i*i*np.cos(theta)+.88*np.exp(-i)*np.sin(2*theta))
            ab = c*(-2*i*np.sin(theta)+.44*np.exp(-i)*np.cos(2*theta))
            bb = twist+c*(2*np.cos(theta)-.22*np.exp(-i)*np.sin(2*theta))
            out.extend([-aa-2*ab*m-bb*m*m, ab+bb*m, ab-bb*m])
        return np.stack(out)
    def solve(a):
        shape = a.shape
        def func(t, z):
            return rhs(t, z.reshape(shape)).ravel()
        s = solve_ivp(func, [0., t_end], a.ravel(), method="DOP853",
                      rtol=2.e-13, atol=3.e-14, max_step=.04)
        assert s.success
        return s.y[:, -1].reshape(shape)
    j = .84+.10*np.sin(3*x)
    z0 = 1/(1+.074*2.6*np.cos(2*x+2.6*j))
    m0 = .148*np.cos(2*x+2.6*j)
    th, i, m, logz, bad = solve(np.stack([x, initial(x, j), m0,
                                         np.log(z0), np.log(z0)]))
    def orbit(y, k):
        return solve(np.stack([y, initial(y, k)]))
    def audit(h):
        dx = (orbit(x+h, j)-orbit(x-h, j))/(2*h)
        dj = (orbit(x, j+h)-orbit(x, j-h))/(2*h)
        det = dx[0]*dj[1]-dx[1]*dj[0]
        assert min(dx[0]) > .02 and min(det) > .3
        # Invert the full two-by-two derivative at fixed current angle.
        ref = np.log(dx[0]/det)
        err = max(np.max(abs(m-dx[1]/dx[0])), np.max(abs(ref-logz)))
        return err, np.max(abs(ref-bad)), np.min(dx[0]), np.max(dx[0])
    co = audit(4.e-3)[0]
    fi, fail, a, b = audit(1.e-5)
    print(f"twist {twist:+.2f} projection [{a:.3f},{b:.3f}]"
          f" errors {co:.2e} -> {fi:.2e} reversed sign {fail:.3e}")
    assert fi < 1.e-7 and fi < co/50 and fail > .25


for pars in ((-.86, 2.8), (1.2, 2.3), (-1.31, 2.5)):
    check(*pars)
