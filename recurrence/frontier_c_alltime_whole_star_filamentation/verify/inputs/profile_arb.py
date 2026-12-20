"""Interval solution of Lane--Emden, plus the one-change curvature test."""

from bisect import bisect_right
from os import environ
from flint import arb as B, ctx

ctx.prec = int(environ.get("MODE_ARB_BITS", "160"))
if ctx.prec < 128:
    raise ValueError("at least 128 bits required")
pi = B.pi()
one = B(1)


def check(test, msg):
    if not test:
        raise ArithmeticError(msg)


def power(x, p):
    if p == 3:
        return x * x * x
    if p == B(7) / 2:
        return x * x * x * x.sqrt()
    return x**p


def horner(coef, h):
    ans = coef[-1]
    for x in coef[-2::-1]:
        ans = ans * h + x
    return ans


def jet(r, w, v, p, N):
    # w = r*y, v=w', w''=-r*y**p
    a = [w, v]
    y = [w / r]
    f = [power(y[0], p)]
    for i in range(N - 1):
        if i:
            y.append((a[i] - y[-1]) / r)
            f.append(
                sum(((p + 1) * j - i) * y[j] * f[i - j] for j in range(1, i + 1))
                / (i * y[0])
            )
        a.append(-(r * f[i] + (f[i - 1] if i else 0)) / ((i + 1) * (i + 2)))
    return a


class Profile:
    def __init__(self, key):
        self.key = key
        self.k = B(key) / 100
        self.p = p = self.k + B(3) / 2
        r = one / 2**18
        self.first = r
        w = r * (1 - r * r / 6 + B(0, 1) * r**4)
        v = 1 - r * r / 2 + B(0, 1) * r**4
        self.mesh = []
        self.pieces = []
        N = 17
        while w / r > one / 2**18:
            h = one / 16
            while not (16 * h <= r and h * 32 * (1 + abs(v)) < w):
                h = h / 2
            hull = r.union(r + h)
            vt = v + B(0, 1)
            wt = w + B(0, h) * vt
            check(
                hull > 0 and wt > 0 and h * hull * power(wt / hull, p) < 1,
                "failed Taylor tube",
            )
            co = jet(r, w, v, p, N - 1)
            last = jet(hull, wt, vt, p, N)[-1]
            co.append(last)
            cv = [i * co[i] for i in range(1, N + 1)]
            self.mesh.append(float(r))
            self.pieces.append((r, co, cv))
            w, v = horner(co, h), horner(cv, h)
            r = r + h
            check(w > 0 and r < 12, (r, w, v))
        check(v < 0 and w > 0 and r - w / v < 12, "tail")
        check(w / r <= one / 2**18, "tail start")
        vlow = v - 12 * power(w / r, p) * (-w / v)
        self.R = (r - w / v).union(r - w / vlow)
        self.tail = (r, w, vlow.union(v))
        check(self.R.rad() < one / 10**8, (self.R, self.tail))
        self.C = self.bisect(lambda x: self.raw(x)[0] + self.raw(x)[1], B(1), B(5))
        print("profile", key, len(self.mesh), "R", self.R, "C", self.C, flush=True)

    def bisect(self, fn, a, b):
        check(fn(a) > 0 and fn(b) < 0, "bracket")
        for _ in range(39):
            m = (a + b) / 2
            d = fn(m)
            if d > 0:
                a = m
            elif d < 0:
                b = m
            else:
                break
        return a.union(b)

    def raw(self, x):
        # returns y, (ry)' at a POINT, or tight root box by monotonicity
        if not x.is_exact():
            # An outward-rounded hull meeting r=0 can extend to r<0.
            lo = max(x.lower(), B(0))
            check(x.upper() >= lo, "negative radius")
            a, b = self.raw(lo), self.raw(x.upper())
            return a[0].union(b[0]), a[1].union(b[1])
        if x <= self.first:
            return 1 - x * x / 6 + B(0, 1) * x**4, 1 - x * x / 2 + B(0, 1) * x**4
        if x >= self.tail[0]:
            r, w, v = self.tail
            check(x < 12, "outside tail")
            return (w + v * (x - r)) / x, v
        i = bisect_right(self.mesh, float(x)) - 1
        if self.pieces[i][0] > x:
            i -= 1
        r, a, b = self.pieces[i]
        end = self.pieces[i + 1][0] if i + 1 < len(self.mesh) else self.tail[0]
        check(r <= x and x <= end, "lookup")
        return horner(a, x - r) / x, horner(b, x - r)

    def y(self, x):
        return self.raw(x)[0]

    def A(self, x):
        if not x.is_exact():
            return self.A(max(x.lower(), B(0))).union(self.A(x.upper()))
        if x < one / 1024:
            return one / 3 + B(0, 1) * x * x
        y, v = self.raw(x)
        return (y - v) / x**2

    def centre(self, r):
        # Enclosures on [0,r] for y,A,rho,A',rho',A'',rho'' (z derivatives)
        p = self.p
        y = (1 - r * r / 6).union(one)
        rho = power(y, p)
        A = rho / 3
        dr = -p * rho * A / (2 * y)
        da = dr / 5
        ddr = p * (p - 1) * rho * A * A / (4 * y * y) - p * rho * da / (2 * y)
        return y, A, rho, da, dr, ddr / 7, ddr

    def shape(self, r):
        p = self.p
        y = self.y(r)
        A = self.A(r)
        rho = power(y, p)
        dr = -p * y ** (p - 1) * A / 2
        da = (rho - 3 * A) / (2 * r * r)
        ddr = p * (p - 1) * y ** (p - 2) * A * A / 4 - p * y ** (p - 1) * da / 2
        dda = (dr - 5 * da) / (2 * r * r)
        return y, A, rho, da, dr, dda, ddr

    def slopes(self, x):
        if x.upper() < one / 4:
            return self.centre(x.upper())
        return self.shape(x)

    def switch(self, x, deriv=False):
        # 4*z^2*y^2*(5H'^2-3HH'')/(A*rho), H=A+rho
        p = self.p
        y = self.y(x)
        A = self.A(x)
        # fractional powers evaluated on a strictly positive interval apart from the last slice
        if y > 0:
            rho = power(y, p)
        else:
            check(not deriv, "derivative outside")
            rho = B(0).union(power(y.upper(), p))
        t = rho / A
        u = x * x * A
        f = 24 - 13 * t + 3 * t * t
        g = (2 * p + 3) * t - 3 * (p - 1)
        if not deriv:
            return 20 * (t - 3) * y * y + p * u * (y * f + u * g)
        dy = -u
        dt = t * (3 - t - p * u / y)
        du = u * (t - 1)
        return (
            20 * dt * y * y
            + 40 * (t - 3) * y * dy
            + p * du * (y * f + u * g)
            + p * u * (dy * f + y * (6 * t - 13) * dt + du * g + u * (2 * p + 3) * dt)
        )

    def certify(self):
        check(self.y(B(0).union(one / 2**15)).contains(1), "centre not covered")
        C = self.C
        q = (1 + power(self.y(C), self.p) / self.A(C)).sqrt()
        check(
            q > 1 and q < B(4) / 3 and self.A(C) < one / 12, ("circular", q, self.A(C))
        )
        print(
            "circular Q",
            q,
            "A",
            self.A(C),
            "dipole edge (benchmarks)",
            self.A(C).sqrt() * (q - 1),
        )
        lo, hi = {101: ("4.2", "4.5"), 150: ("4.7", "5.1"), 200: ("5.55", "5.8")}[
            self.key
        ]
        lo, hi = B(lo).mid(), B(hi).mid()
        y, A, rho, da, dr, dda, ddr = self.centre(one / 4)
        check(5 * (da + dr) ** 2 > 3 * (A + rho) * (dda + ddr), "centre")

        def positive(x):
            if x.upper() < 2:
                y, A, rho, da, dr, dda, ddr = self.shape(x)
                return 5 * (da + dr) ** 2 > 3 * (A + rho) * (dda + ddr)
            return self.switch(x) > 0

        n = cover(one / 4, lo, positive)
        n += cover(lo, hi, lambda x: self.switch(x, True) < 0)
        n += cover(hi, self.R.upper(), lambda x: self.switch(x) < 0)
        check(C < lo, "centre within Schaaf region")
        R = self.R

        def right_vs_left(x, cap=None):
            y, A, rho, da, dr, _, _ = self.slopes(x)
            W = -2 * x * x * y
            d = x * x * A - 2 * y

            def G(z, boundary=False):
                e = B(0) if boundary else self.y(z)
                a = self.A(z)
                v1 = z * z * a - 2 * e - d
                v = -2 * z * z * e - W - d * (z * z - x * x)
                return (v1 * v1 - v * (a + power(e, self.p))) / v1**3

            if cap is None:
                return G(R, True) > -2 * (da + dr) / (3 * (A + rho) ** 2)
            return G(R, True) > G(cap)

        if self.key != 200:
            m = cover(B(0), C.upper(), right_vs_left)
        else:
            split = B("4.45").mid()
            a = B("4.23").mid()
            check(a < split and a * a * self.y(a) > lo * lo * self.y(lo), "inner cap")
            m = cover(B(0), split, right_vs_left)
            m += cover(split, C.upper(), lambda c: right_vs_left(c, a))
        print("curvature cells", n, "inverse comparison cells", m, flush=True)


def cover(a, b, test, depth=0):
    if test(a.union(b)):
        return 1
    check(depth < 40, ("cover failed", a, b))
    m = (a + b) / 2
    return cover(a, m, test, depth + 1) + cover(m, b, test, depth + 1)


if __name__ == "__main__":
    for key in [150, 200, 101]:
        Profile(key).certify()
