"""Exploratory physical-orbit checks in units y(0)=1, no interval bounds."""
from math import sin, pi, sqrt, fsum, log2


def star(k, step):
    p = k + 1.5
    def rhs(r, y, v):
        return v, -2*v/r-max(0., y)**p

    h = step
    values = [(1., 0.), (1.-h*h/6+p*h**4/120, -h/3+p*h**3/30)]
    while values[-1][0] > 0.:
        r = h*(len(values)-1)
        y, v = values[-1]
        a, b = rhs(r, y, v)
        c, d = rhs(r+h/2, y+h*a/2, v+h*b/2)
        e, f = rhs(r+h/2, y+h*c/2, v+h*d/2)
        g, j = rhs(r+h, y+h*e, v+h*f)
        values.append((y+h*(a+2*c+2*e+g)/6, v+h*(b+2*d+2*f+j)/6))
        if r > 300:
            raise RuntimeError("failed to bracket first zero")

    def profile(r):
        i = min(int(r/h), len(values)-2)
        t = (r-i*h)/h
        y0, v0 = values[i]
        y1, v1 = values[i+1]
        return ((1-t)**2*((1+2*t)*y0+t*h*v0)
                + t*t*((3-2*t)*y1-(1-t)*h*v1))

    def root(fun, lo, hi):
        sign = 1 if fun(lo) > 0 else -1
        assert sign * fun(hi) < 0
        for _ in range(60):
            m = (lo+hi)/2
            if sign * fun(m) >= 0:
                lo = m
            else:
                hi = m
        return (lo+hi)/2

    R = root(profile, (len(values)-2)*h, (len(values)-1)*h)

    def frequency(e, ell, count=1536):
        # Physical time integral in r (not the paper's s=r^2 formula).
        def velocity(r):
            return 2*r*r*(profile(r)-e)-ell
        a = root(velocity, 0, 1) if ell else 0.
        b = root(velocity, 1, R) if ell+e else R
        def dt(i):
            phi = (i+.5)*pi/count
            r = a+(b-a)*sin(phi/2)**2
            return .5*(b-a)*sin(phi)*r/sqrt(velocity(r))
        period = 2*pi*fsum(dt(i) for i in range(count))/count
        return (2*pi/period)**2

    base = frequency(0., 0.)
    # One-sided finite differences, two independent resolutions.
    def slope(which, h):
        pair = (h,0.) if which == 0 else (0.,h)
        return (frequency(*pair)/base - 1)/h
    A0 = 2*slope(0, 1e-6) - slope(0, 2e-6)
    B0 = 2*slope(1, 2e-4) - slope(1, 4e-4)
    step_in = .001*R
    power = p*log2(profile(R-2*step_in)/profile(R-step_in))
    return R, base, A0, B0, power


def main():
    for k in (2., 2.5, 3., 3.25):
        out = star(k, .0025)
        R, X, A, B, p = out
        coarse = star(k, .005)
        print("k %.2f radius %.4f Omega0^2 %.5g slopes/X %.3g %.3g edge %.3f" %
              (k, R, X, A, B, p), flush=True)
        assert abs(p-k-1.5) < .015 and abs(p-k) > 1.4
        assert A > 0 and B > 0
        assert all(abs(1-c/f) < .005 for c,f in zip(coarse, out))
        # Holding y constant beyond the surface or interchanging energy
        # and binding energy would contradict the measured slopes.
        assert min(abs(A+a)/A for a in (A,coarse[2])) > 1.9
    print("PASS two mesh sizes, lost 3/2 and reversed binding sign rejected")
    print("Local samples only. No period or spectral validation.")


if __name__ == '__main__':
    main()
