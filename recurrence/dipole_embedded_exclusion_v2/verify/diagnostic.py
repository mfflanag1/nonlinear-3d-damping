"""First-stage midpoint Galerkin falsifier, no interval claims."""

from profile_arb import B, pi, Profile, check
from flint import arb_mat as Mat


def gauss(n):
    return [
        ((1 + x).mid() / 2, w.mid() / 2)
        for x, w in (B.legendre_p_root(n, k, weight=True) for k in range(n - 1, -1, -1))
    ]


class Grid:
    def __init__(self, key, N, d, m=192):
        self.S = s = Profile(key)
        self.R = R = s.R.mid()
        self.C = C = s.C.mid()
        self.pole = s.A(R).mid().sqrt()
        self.norm = (
            s.p * s.p.gamma() / (2 * B(2).sqrt() * s.k.gamma() * B("1.5").gamma())
        )
        self.d = d
        self.m = m
        self.t = [B(2 * i + 1) / (2 * m) for i in range(m)]
        self.z = [(x / 2).sin_pi().mid() ** 2 for x in self.t]
        self.kt = [(x * pi / 2).tan().mid() for x in self.t]
        self.co = Mat([[(x * j).cos_pi().mid() for x in self.t] for j in range(1, 33)])
        self.si = Mat(
            [[(x * j).sin_pi().mid() / j for x in self.t] for j in range(1, 33)]
        )
        self.circ0 = self.circle(C)
        self.w1 = (self.circ0[0] - self.circ0[1]).mid()
        self.grid = []
        for a0, wa in [(B(0), B(0))] + gauss(N):
            a = (C * a0).mid()
            b = self.cap(a)
            row = [self.orbit(a, b)]
            for t, w in gauss(N + 2):
                row.append(
                    self.orbit(
                        a,
                        (b - (b - a) * t).mid(),
                        wa * w * C * (b - a) if wa > 0 else None,
                    )
                )
            row.append(self.circle(a))
            self.grid.append(row)
        self.grid.append([self.circle(C)] * (N + 4))
        self.surface = [
            self.orbit(C * i / 240, self.cap(C * i / 240), only=True)[:2]
            for i in range(240)
        ] + [self.circ0[:2]]
        self.circs = [self.circle(C * i / 256)[:2] for i in range(257)]
        self.w0 = self.surface[0][0]
        print(
            "geometric markers",
            key,
            "w0,w1,sqrt AR",
            *[float(x) for x in (self.w0, self.w1, self.pole)],
            flush=True,
        )

    def cap(self, a):
        if a == 0:
            return self.R
        left, right = self.C, self.R
        ref = a * a * self.S.y(a).mid()
        for j in range(78):
            b = (left + right) / 2
            if b * b * self.S.y(b).mid() > ref:
                left = b
            else:
                right = b
        return (left + right) / 2

    def circle(self, r):
        S = self.S
        A = S.A(r).mid()
        return ((A + S.y(r).mid() ** S.p).sqrt().mid(), A.sqrt().mid(), B(0), r)

    def orbit(self, a, b, area=None, only=False):
        s = self.S
        ya = s.y(a).mid()
        h = ((b * b * s.y(b).mid() - a * a * ya) / (b * b - a * a)).mid()
        L = (a * (2 * (ya - h)).sqrt()).mid()
        g0 = (a * b / L).mid() if a > 0 else B(0)
        r = []
        w = []
        corr = []
        for z in self.z:
            t = (a * a + z * (b * b - a * a)).mid()
            r.append(t.sqrt().mid())
            y = s.y(r[-1]).mid()
            dt = (
                (((t - a * a) * (b * b - t)) / (2 * (t * (y - h) - a * a * (ya - h))))
                .sqrt()
                .mid()
            )
            w.append(dt)
            corr.append(((dt - g0) / t * L).mid())
        T = (sum(w) * pi / self.m).mid()
        delta = (pi + pi * sum(corr) / self.m).mid()
        u = (2 * pi / T).mid()
        v = (delta / T).mid()
        if only:
            return u, v
        D = (Mat([w, corr]) * self.co.transpose() * self.si * (B(2) / self.m)).mid()
        th = [(u / 2 * (T * x + D[0, i])).mid() for i, x in enumerate(self.t)]
        ph = [
            (
                ((b / a * t).atan() if a > 0 else pi / 2)
                + (delta - pi) / 2 * x
                + D[1, i] / 2
            ).mid()
            for i, (t, x) in enumerate(zip(self.kt, self.t))
        ]
        weight = B(0)
        if area is not None:
            J = (
                2
                * a
                * b
                * (2 * h - s.y(b).mid() - s.raw(b)[1].mid())
                * (ya + s.raw(a)[1].mid() - 2 * h)
                / (b * b - a * a)
            )
            weight = (area * self.norm * T * J * h ** (s.k - 1)).mid()
            check(weight > 0, "orbit weight")
        return (
            u,
            v,
            weight,
            (
                r,
                th,
                [(p - t * v / u).mid() for p, t in zip(ph, th)],
                [z / sum(w) for z in w],
            ),
        )
