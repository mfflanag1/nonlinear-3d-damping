"""A finite-star probe of (6.5)-(6.6) at nonzero J^2/R.
Standard-library scalar RK4, with no enclosure or spectral interpretation.
"""
from bisect import bisect_right
from math import cos, pi, sin, sqrt
from sys import argv


class Profile:
    def __init__(self, p, step):
        def slope(r, y, mass):
            return -mass/r**2, r**2*max(0., y)**p

        r = step
        y = 1 - r*r/6 + p*r**4/120
        m = r**3/3 - p*r**5/30
        self.rad = [r]
        self.data = [(y, m, *slope(r, y, m))]
        while y > 0.:
            h = step*max(1., r)
            a, b = slope(r, y, m)
            c, d = slope(r+h/2, y+a*h/2, m+b*h/2)
            e, f = slope(r+h/2, y+c*h/2, m+d*h/2)
            g, k = slope(r+h, y+e*h, m+f*h)
            y += h*(a+2*c+2*e+g)/6
            m += h*(b+2*d+2*f+k)/6
            r += h
            self.rad.append(r)
            self.data.append((y, m, *slope(r, y, m)))
            if len(self.rad) > 50000:
                raise ValueError("profile step count")
        lo, hi = self.rad[-2:]
        for _ in range(48):
            x = (lo+hi)/2
            if self.sample(x)[0] > 0.:
                lo = x
            else:
                hi = x
        self.radius = (lo+hi)/2
        self.mass = self.sample(self.radius)[1]

    def sample(self, r):
        i = min(len(self.rad)-2, bisect_right(self.rad, r)-1)
        if i < 0 or r > self.rad[-1]:
            raise ValueError("radial range")
        h = self.rad[i+1]-self.rad[i]
        x = (r-self.rad[i])/h
        y0, m0, dy0, dm0 = self.data[i]
        y1, m1, dy1, dm1 = self.data[i+1]
        w = x*x*(3-2*x)
        p, q = h*x*(1-x)**2, h*x*x*(x-1)
        return (y0+w*(y1-y0)+p*dy0+q*dy1,
                m0+w*(m1-m0)+p*dm0+q*dm1)


def scaled_defect(star, j, binding, steps):
    # Solve directly for the apsidal angle in the actual Binet equation.
    def excess(u):
        r = j*j/u
        y = star.sample(r)[0]
        return j*j*(y+star.mass/star.radius-binding)-u*u/2

    def force(u):
        return star.sample(j*j/u)[1]-u

    lo, hi = star.mass, 2*star.mass
    if not (excess(lo) > 0 > excess(hi)):
        raise ValueError("pericenter bracket")
    for _ in range(56):
        u = (lo+hi)/2
        if excess(u) > 0.:
            lo = u
        else:
            hi = u
    vel, h = 0., pi/steps
    for i in range(steps+2):
        a = force(u)
        b = force(u+h*vel/2)
        c = force(u+h*vel/2+h*h*a/4)
        d = force(u+h*vel+h*h*b/2)
        un = u+h*vel+h*h*(a+b+c)/6
        vn = vel+h*(a+2*b+2*c+d)/6
        if i > 0 and vn >= 0.:
            tau = (i-vel/(vn-vel))/steps
            return j**4*(1-tau)
        u, vel = un, vn
    raise ValueError("apsidal return")


def prediction(lam, b):
    # d_b(t) = m0^5 (t-b)^5/t^4 on this entire test orbit.
    m = sqrt(3.)
    amplitude = sqrt(m*m-2*lam)
    total, derivative = 0., 0.
    for i in range(512):
        angle = (i+.5)*2*pi/512
        t = m+amplitude*cos(angle)
        if t <= b:
            raise ValueError("positive margin")
        value = m**5*(t-b)**5/t**4*sin(angle)**2
        tdot = -2*lam*cos(angle)/amplitude
        total += value
        derivative += value*(5*(tdot-2*b)/(t-b)-4*tdot/t)
    return total/512, derivative/512


def probe(p, lam, b, size):
    star = Profile(p, .002/size)
    j = sqrt(b*star.radius)
    binding = lam/j**2
    if binding <= star.mass/star.radius:
        raise ValueError("unoccupied orbit")
    step = .003/size

    def test(x):
        # The control instead fixes lambda by changing energy with J.
        a = lam/(j*x)**2 if "--fixed-lambda" in argv else binding
        return scaled_defect(star, j*x, a, size*1024)

    return test(1.), (test(1.+step)-test(1.-step))/(2*step)


if __name__ == "__main__":
    print("finite-star scaled angular defect and fixed-energy logarithmic derivative")
    b = .3
    for lam in (.85, 1.30):
        first, second = prediction(lam, b)
        print(f" lambda={lam:.2f} b={b:.2f} limit {first:.6f} {second:.6f}")
        for p in (4.99, 4.999):
            base = probe(p, lam, b, 1)
            fine = probe(p, lam, b, 2)
            print(f" p={p:.3f}  scaled {fine[0]:.6f} {fine[1]:.6f}  "
                  f"relative errors {fine[0]/first-1:.5f} {fine[1]/second-1:.5f}")
            if max(abs(a/bb-1) for a, bb in zip(base, fine)) > .002:
                raise ValueError("orbit refinement")
            if p > 4.995 and abs(fine[0]/first-1) > .025:
                raise ValueError("finite-star defect")
            if p > 4.995 and abs(fine[1]/second-1) > .025:
                raise ValueError("finite-star fixed-energy derivative")
