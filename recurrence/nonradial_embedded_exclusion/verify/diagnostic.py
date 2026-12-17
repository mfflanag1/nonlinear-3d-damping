"""First-stage midpoint Galerkin falsifier, no interval claims."""

from profile_arb import B, ctx, pi, Profile, check, one
from flint import arb_mat as Mat
import sys


def gauss(n):
    return [
        ((1 + x).mid() / 2, w.mid() / 2)
        for x, w in (B.legendre_p_root(n, k, weight=True) for k in range(n - 1, -1, -1))
    ]


def dot(x, y):
    return sum(i * j for i, j in zip(x, y)).mid()


def unit(row):
    l = dot(row, row).sqrt()
    check(l > B("1e-25"), "null row")
    return [(x / l).mid() for x in row]


def project(x, q):
    a = dot(x, q)
    return [(v - a * w).mid() for v, w in zip(x, q)]


def eig(K, rows, dim):
    pool = [[B(int(i == j)) for i in range(dim)] for j in range(dim)]
    for v in rows:
        pool = [project(x, v) for x in pool]
    basis = []
    for i in range(dim - len(rows)):
        q = unit(max(pool, key=lambda row: dot(row, row)))
        basis.append(q)
        pool = [project(x, q) for x in pool]
    S = Mat(basis)
    ev = (S * K * S.transpose()).mid().eig(algorithm="approx")
    check(
        all(x.is_finite() and abs(x.imag) < B("1e-11") for x in ev),
        "complex or nonfinite",
    )
    return sorted(float(x.real) for x in ev)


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
        self.outer = m > 512
        self.focus = m == 320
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
            self.orbit(C * i / 120, self.cap(C * i / 120), only=True)[:2]
            for i in range(120)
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

    def fields(self, l, r):
        t = r * r / (4 + r * r)
        V = [r**l] + [
            (r / (4 + r * r)) ** l * t**i for i in range(self.d - 1 - int(l == 1))
        ]
        H = [l * V[0]] + [
            x * (l + 2 * i - 2 * (i + l) * t) for i, x in enumerate(V[1:])
        ]
        if l == 1:
            a = self.S.A(r).mid()
            V.append(r * a)
            H.append(r * (self.S.y(r).mid() ** self.S.p - 2 * a))
        return V, H

    def matrices(self, l, order_limit=None):
        gram = Mat(self.d, self.d)
        for t, w in gauss(122):
            v, h = [Mat([x]) for x in self.fields(l, t * self.R)]
            gram += (v.transpose() * v * (l * (l + 1)) + h.transpose() * h) * (
                w * self.R
            )
        v = Mat([self.fields(l, self.R)[0]])
        gram += v.transpose() * v * ((l + 1) * self.R)
        M = Mat(self.d, self.d)
        for i in range(self.d):
            for j in range(i + 1):
                x = gram[i, j] - sum(M[i, k] * M[j, k] for k in range(j))
                M[i, j] = (x.sqrt() if i == j else x / M[j, j]).mid()
        T = M.inv().transpose().mid()
        if l == 1:
            self.M = M.tolist()
            self.tw = T.tolist()[-1]
            self.rc = unit(M.tolist()[0])
            self.tc = unit(M.tolist()[-1])
        limit = (24 if l == 1 else 64) if self.outer else 10
        order = int(limit / float(self.w0)) + 4
        if order_limit is not None:
            order = order_limit
        self.modes = [
            (n, j, B(g))
            for j, g in (
                [(1, ".5"), (-1, ".5")]
                if l == 1
                else [(0, ".25"), (2, ".375"), (-2, ".375")]
            )
            for n in range(
                1 if not j else (2 if j == -2 else 1 if j < 0 else -1 if j == 2 else 0),
                order if self.outer else (20 if self.focus else 84),
            )
        ]
        samples = []
        for row in self.grid:
            S = []
            for u, v, w, p in row:
                nu = [(n * u + j * v).mid() for n, j, g in self.modes]
                if isinstance(p, tuple):
                    r, theta, phi, W = p
                    V = Mat([self.fields(l, t)[0] for t in r])
                    trig = Mat(
                        [
                            [
                                (w0 * (j * q - n * z).cos()).mid()
                                for w0, q, z in zip(W, phi, theta)
                            ]
                            for n, j, g in self.modes
                        ]
                    )
                    A = (trig * V).mid()
                else:
                    q = self.fields(l, p)[0]
                    A = Mat([q if n == 0 else [0] * self.d for n, j, g in self.modes])
                if l == 1:
                    for i, z in enumerate(nu):
                        A[i, self.d - 1] = z**2 * A[i, 0]
                S.append((nu, (A * T).mid().tolist(), w))
            samples.append(S)
        self.samples = samples
        self.roots = []
        for n, j, g in self.modes:
            if n == 0 or j > 0:
                seq = [n * u + j * v for u, v in self.circs]
                vals = (
                    [min(n * u + j * v for u, v in self.surface), max(seq)]
                    if n >= 0
                    else [B(0), max(seq)]
                )
            else:
                vals = [
                    min(n * u + j * v for u, v in self.surface),
                    max(n * u + j * v for u, v in self.circs),
                ]
            for val, marker in zip(vals, ["lo", "hi"]):
                if val > (10 if self.outer else 0) and val <= limit:
                    self.roots.append((val.mid(), f"{marker}({n},{j})"))

    def scanpoint(self, l, om, tag):
        cons = []
        Z = []
        tests = []
        W = []
        for z, (n, j, g) in enumerate(self.modes):
            if self.outer:
                if n >= 12 and not tag.endswith(f"({n},{j})"):
                    continue
            elif n >= max(12, int(float(om) / float(self.w0)) + 4):
                continue

            def edge(x, y):
                p = x[0][z]
                q = y[0][z]
                if (p < om and q >= om) or (p > om and q <= om):
                    d = ((om - p) / (q - p)).mid()
                    a = [(i + (k - i) * d).mid() for i, k in zip(x[1][z], y[1][z])]
                    if l == 1:
                        d0 = dot(a, self.M[-1]) - om**2 * dot(a, self.M[0])
                        a = [(b - d0 * k).mid() for b, k in zip(a, self.tw)]
                    cons.append(a)
                    return a

            for i, s in enumerate(self.samples[1:-1], 1):
                for k, o in enumerate(s[1:-1], 1):
                    nu = o[0][z]
                    if not nu > 0:
                        continue
                    row = o[1][z]
                    if self.focus:
                        tests.append(row)
                    near = None
                    for b in (
                        s[k - 1],
                        s[k + 1],
                        self.samples[i - 1][k],
                        self.samples[i + 1][k],
                    ):
                        a = edge(o, b)
                        if a is not None:
                            near = a
                    if near is not None:
                        row = [(v - h).mid() for v, h in zip(row, near)]
                    Z.append(row)
                    W.append((o[2] * g / (1 - (om / nu) ** 2)).mid())
        K = (
            Mat(Z).transpose() * Mat([[w * x for x in row] for w, row in zip(W, Z)])
        ).mid()
        if l == 1 and om == 0:
            print(
                "translation",
                dot(self.tc, (K * Mat([self.tc]).transpose()).transpose().tolist()[0]),
                flush=True,
            )
            check(
                abs(
                    dot(
                        self.tc,
                        (K * Mat([self.tc]).transpose()).transpose().tolist()[0],
                    )
                    - 1
                )
                < B(".08"),
                "translation normalization",
            )
        tops = []
        for basis in [self.tc, self.rc] if l == 1 else [None]:
            rows = [basis] if basis is not None else []
            trace = [project(x, basis) for x in cons] if rows else list(cons)
            for _ in range(4):
                if not trace:
                    break
                y = max(trace, key=lambda h: dot(h, h))
                if dot(y, y) < B("1e-22"):
                    break
                y = unit(y)
                rows.append(y)
                trace = [project(x, y) for x in trace]
            v = eig(K, rows, self.d)
            tops.extend([v[0], v[-1]])
        if self.focus:
            # Full tests against the one-sided trace subtraction.
            H = (
                Mat(tests).transpose()
                * Mat([[w * x for x in row] for w, row in zip(W, Z)])
            ).mid()
            for i in range(self.d):
                H[i, i] -= 1
            tops.append(eig((H.transpose() * H).mid(), rows, self.d)[0] ** 0.5)
        return [len(cons), *tops]

    def run(self, l):
        self.matrices(l)
        print(
            "degree",
            l,
            "frequency label trace_count extrema",
            "t-perp r-perp" if l == 1 else "quadrupole",
            flush=True,
        )
        v = self.w1 if l == 1 else B("1e-8")
        freqs = (
            self.roots
            + [(B(i) / 16, "grid") for i in range(1, 161) if B(i) / 16 >= v]
            + [(B(0), "static")]
        )
        if l == 1:
            freqs.extend(
                [(self.w1 * (1 + B(10) ** (-i)), "near-edge") for i in range(1, 9)]
            )
            freqs.extend(
                [(self.pole * q, "dipole-check") for q in map(B, [".97", "1", "1.03"])]
            )
        else:
            freqs.extend((B(10) ** (-i), "slow") for i in range(1, 11))
        if self.outer:
            freqs = self.roots
        maxima = [-1e9] * (2 if l == 1 else 1)
        for om, tag in sorted(freqs):
            ans = self.scanpoint(l, om, tag)
            print(l, f"{float(om):.13g}", tag, *ans, flush=True)
            for i, b in enumerate(ans[2::2]):
                maxima[i] = max(maxima[i], b)
        print("FP SUMMARY", self.S.key, l, len(freqs), maxima, flush=True)


if __name__ == "__main__":
    key, N, d = map(int, sys.argv[1:4])
    check(ctx.prec >= 144 and N >= 6 and d >= 8, "settings")
    print("FP only", key, N, d, ctx.prec, flush=True)
    G = Grid(key, N, d, 768 if len(sys.argv) > 4 else 192)
    for l in [1, 2]:
        G.run(l)
