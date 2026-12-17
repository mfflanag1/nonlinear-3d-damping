"""Multiprecision Galerkin diagnostic only. Midpoints and all truncations are deliberate."""

from profile_arb import Profile, B, pi, check, ctx, one
from flint import arb_mat as Mat
import sys
from bisect import bisect_right


def gauss(n):
    for i in reversed(range(n)):
        x, w = B.legendre_p_root(n, i, weight=True)
        yield ((1 + x) / 2).mid(), (w / 2).mid()


def dot(x, y):
    return sum(a * b for a, b in zip(x, y)).mid()


def orth(x, rows):
    for v in rows:
        a = dot(x, v)
        x = [(t - a * h).mid() for t, h in zip(x, v)]
    return x


def whitening(s, d):
    # potentials (r/R)^2, (r^2/(4+r^2))^j for 1<=j<d, and V_0
    R = s.R.mid()
    gram = Mat(d + 1, d + 1)
    for t, w in gauss(144):
        r = R * t
        v = r * r / (4 + r * r)
        h = r * r * (s.A(r).mid() + s.y(r).mid() ** s.p)
        z = Mat([[2 * t * t] + [2 * j * v**j * (1 - v) for j in range(1, d)] + [h]])
        gram += z.transpose() * z * (w * R)
    L = Mat(d + 1, d + 1)
    for i in range(d + 1):
        for j in range(i + 1):
            x = gram[i, j] - sum(L[i, k] * L[j, k] for k in range(j))
            L[i, j] = (x.sqrt() if j == i else x / L[j, j]).mid()
    T = L.inv().transpose().mid()
    check(
        max(
            t.abs_upper()
            for t in (
                T.transpose() * gram * T
                - Mat([[int(i == j) for i in range(d + 1)] for j in range(d + 1)])
            ).entries()
        )
        < B("1e-18"),
        "orthogonality",
    )
    return T, L


class Grid:
    def __init__(self, key, N, d, m=200, nmax=88):
        S = self.S = Profile(key)
        self.R = R = S.R.mid()
        self.d = d
        self.nmax = nmax
        self.T, self.L = whitening(S, d)
        self.m = m
        self.t = [B(2 * i + 1) / (2 * m) for i in range(m)]
        self.sine = [(x / 2).sin_pi().mid() ** 2 for x in self.t]
        self.J = 36
        self.cos = Mat(
            [[(x * j).cos_pi().mid() for x in self.t] for j in range(1, self.J + 1)]
        )
        self.sin = Mat(
            [[(x * j).sin_pi().mid() / j for x in self.t] for j in range(1, self.J + 1)]
        )
        self.edge = self.orbit(B(0), R)[0]
        self.mult = S.p / (
            2 * B(2).sqrt() * S.k.gamma() * B("1.5").gamma() / S.p.gamma()
        )
        self.rows = []
        for t, w in gauss(N):
            a = (S.C.mid() * t).mid()
            left = S.C.mid()
            right = R
            for j in range(82):
                b = (left + right) / 2
                if b * b * S.y(b).mid() > a * a * S.y(a).mid():
                    left = b
                else:
                    right = b
            cap = (left + right) / 2
            knots = [self.orbit(a, cap)]
            for v, z in gauss(N + 2):
                knots.append(
                    self.orbit(
                        a, (cap - (cap - a) * v).mid(), w * z * S.C.mid() * (cap - a)
                    )
                )
            knots.append(
                (
                    (S.A(a).mid() + S.y(a).mid() ** S.p).sqrt().mid(),
                    Mat(nmax, d + 1),
                    B(0),
                )
            )
            us = [p[0] for p in knots]
            check(all(u < v for u, v in zip(us, us[1:])), "frequency order")
            self.rows.append((us, knots))

    def orbit(self, a, b, area=None):
        s = self.S
        A = a * a
        U = b * b
        ya = s.y(a).mid()
        h = ((U * s.y(b).mid() - A * ya) / (U - A)).mid()
        dt = []
        pot = []
        vir = []
        for z in self.sine:
            q = (A + z * (U - A)).mid()
            r = q.sqrt().mid()
            y, v = [x.mid() for x in s.raw(r)]
            P = 2 * (q * (y - h) - A * (ya - h))
            dt.append(((q - A) * (U - q) / P).sqrt().mid())
            t = q / self.R**2
            pot.append([t] + [(q / (4 + q)) ** j for j in range(1, self.d)])
            vir.append(-y - v)
        mass = sum(dt)
        u = (2 * self.m / mass).mid()
        delay = (Mat([dt]) * self.cos.transpose() * self.sin * (2 / (pi * mass))).mid()
        ang = [(t + delay[0, i]).mid() for i, t in enumerate(self.t)]
        M = Mat(
            [
                [(a * j).cos_pi() * w / mass for a, w in zip(ang, dt)]
                for j in range(1, self.nmax + 1)
            ]
        ).mid()
        P = (M * Mat(pot)).mid()
        V = (M * Mat([[v] for v in vir])).mid()
        factor = self.R**2 / 2
        for n in [1, 2]:
            res = V[n - 1, 0] - (n * u) ** 2 * factor * P[n - 1, 0]
            if area is None and a == 0:
                check(abs(res) < B("1e-9"), "virial quadrature")
                print(
                    "virial orbital check n",
                    n,
                    "absolute error",
                    float(abs(res)),
                    flush=True,
                )
        G = Mat(
            [
                row + [((j * u) ** 2 * factor * row[0]).mid()]
                for j, row in enumerate(P.tolist(), 1)
            ]
        )
        if area is None:
            w = B(0)
        else:
            J = (
                2
                * a
                * b
                * (2 * h - s.y(b).mid() - s.raw(b)[1].mid())
                * (ya + s.raw(a)[1].mid() - 2 * h)
                / (U - A)
            )
            w = (area * self.mult * 2 * pi / u * h ** (s.k - 1) * J).mid()
            check(w > 0, "quadrature")
        return u, G, w

    def measure(self, om):
        dim = self.d + 1
        phi = []
        weights = []
        cons = []
        for us, knots in self.rows:
            for n in range(1, self.nmax + 1):
                z = (om / n).mid()
                j = bisect_right(us, z)
                anchor = None
                if 0 < j < len(us):
                    # Interpolate at fixed a. Impose the exact virial identity on this row.
                    d = ((z - us[j - 1]) / (us[j] - us[j - 1])).mid()
                    anchor = [
                        (
                            (1 - d) * knots[j - 1][1][n - 1, i]
                            + d * knots[j][1][n - 1, i]
                        ).mid()
                        for i in range(dim - 1)
                    ]
                    anchor.append((anchor[0] * om**2 * self.R**2 / 2).mid())
                    cons.append(anchor)
                for i in range(1, len(knots) - 1):
                    u, G, w = knots[i]
                    row = [G[n - 1, l] for l in range(dim)]
                    if anchor is not None and i in (j - 1, j):
                        row = [(x - y).mid() for x, y in zip(row, anchor)]
                    phi.append(row)
                    weights.append((w / (1 - (z / u) ** 2)).mid())
        # Weighted Gram matrix, with both signs of the paired response retained.
        A = Mat(phi)
        W = Mat([[x * w for x in row] for row, w in zip(phi, weights)])
        K = (self.T.transpose() * (A.transpose() * W) * self.T).mid()
        selected = []
        P = Mat([[int(i == j) for i in range(dim)] for j in range(dim)])
        if cons:
            traces = (Mat(cons) * self.T).mid().tolist()
            V = (
                (
                    Mat([[-(om**2) * self.R**2 / 2] + [B(0)] * (dim - 2) + [one]])
                    * self.L
                )
                .mid()
                .tolist()[0]
            )
            for _ in range(4):
                q = max(traces, key=lambda h: dot(h, h))
                l = dot(q, q).sqrt()
                if l < B("1e-12"):
                    break
                q = [(x / l).mid() for x in q]
                check(abs(dot(q, V)) < B("1e-15"), "discarded virial")
                selected.append(q)
                P = (P - Mat([q]).transpose() * Mat([q])).mid()
                traces = [orth(h, [q]) for h in traces]
        basis = []
        pool = P.tolist()
        for _ in range(dim - len(selected)):
            q = max(pool, key=lambda h: dot(h, h))
            l = dot(q, q).sqrt()
            check(l > B("1e-5"), "complement rank")
            q = [(x / l).mid() for x in q]
            basis.append(q)
            pool = [orth(h, [q]) for h in pool]
        Q = Mat(basis)
        E = (Q * K * Q.transpose()).mid().eig(algorithm="approx")
        check(
            all(x.is_finite() and abs(x.imag) < B("1e-12") for x in E),
            "symmetric eigenproblem",
        )
        ev = sorted(float(x.real) for x in E)
        return len(cons), len(selected), ev[0], ev[-1]


def scan(key, N, d):
    check(key in [150, 200] and N >= 6 and d >= 6 and ctx.prec >= 144, "settings")
    grid = Grid(key, N, d)
    a = grid.edge
    freqs = [(a * i, f"{i}w") for i in range(1, 90) if a * i <= 10]
    freqs += [(2 * i / B(3).sqrt(), f"{i}central") for i in range(1, 9)]
    freqs += [(B(i) / 16, "mesh") for i in range(1, 161) if B(i) / 16 > a]
    freqs += [
        (a * m, "near")
        for m in map(B, ["1.001", "1.01", "1.05", "1.99", "2.01", "2.99", "3.01"])
    ]
    print(
        "FP ONLY",
        key,
        ctx.prec,
        N,
        N + 2,
        d + 1,
        grid.nmax,
        len(freqs),
        "frequency label rows rank min max",
        flush=True,
    )
    bounds = []
    for om, tag in sorted(freqs):
        z = grid.measure(om)
        print(f"{float(om):.12f} {tag}", *z, flush=True)
        bounds.append(z[-1])
    print("scan max", key, max(bounds), flush=True)
    check(max(bounds) < 1 and min(bounds) > -1, "inspect diagnostic excursion")


if __name__ == "__main__":
    scan(*map(int, sys.argv[1:]))
