"""Floating diagnostic only. Multiprecision orbit construction, double linear algebra."""

import numpy as np
from diagnostic import Grid, B, gauss
from profile_arb import ctx, check
import sys


def run(key, N, D, K, m):
    o = Grid(key, N, D, m)
    R = float(o.R)
    z = np.linspace(0, 1, K + 1) ** 1.5 * R
    dg = np.diff(z**3) / 3
    e = np.sqrt(dg) * np.sqrt(3 / R**3)
    rho = np.array([float(o.S.y(B(x)).mid() ** o.S.p) for x in (z[1:] + z[:-1]) / 2])
    t = rho * np.sqrt(dg)
    T = t / np.linalg.norm(t)
    points = (z[1:] + z[:-1]) / 2
    raw = np.column_stack(
        [e, T] + [np.sin(np.pi * (j + 0.25) * points / R) for j in range(D - 2)]
    )
    Q = np.linalg.qr(raw)[0]
    ce = e @ Q
    ct = T @ Q
    pole = float(o.pole)
    pc = float(o.circ0[1])
    orth = np.sqrt(t @ t / ((e @ t) * np.sqrt(3 * R**3)))
    # Independent continuous-profile quadrature for the actual pairing zero.
    nr2 = sum(
        w * (x * o.R) ** 2 * o.S.y(x * o.R).mid() ** (2 * o.S.p) * o.R
        for x, w in gauss(128)
    )
    zero = float((nr2 / (3 * o.R**3 * o.pole**2)).sqrt())
    check(abs(zero - orth) < 0.0005, "zero discrepancy")
    top = int(24 / float(o.w0)) + 4
    n = np.r_[np.arange(top), np.arange(1, top + 1)]
    j = np.r_[np.ones(top), -np.ones(top)]

    def field(r):
        return np.clip((r[:, None] ** 3 - z[:-1] ** 3) / 3, 0, dg) / (
            r[:, None] ** 2 * np.sqrt(dg)
        )

    M = len(n)
    shape = (N + 2, N + 4, M)
    V = np.empty(shape + (K,))
    nu = np.empty(shape)
    wt = np.zeros(shape)
    for p, row in enumerate(o.grid):
        for q, (ur, up, weight, orbit) in enumerate(row):
            nu[p, q] = n * float(ur) + j * float(up)
            wt[p, q] = float(weight) * 0.5
            if isinstance(orbit, tuple):
                r, th, ph, w = [np.array(list(map(float, u))) for u in orbit]
                trig = np.cos(ph[None, :] * j[:, None] - th[None, :] * n[:, None])
                V[p, q] = (trig * w) @ field(r)
            else:
                a = float(orbit)
                V[p, q] = 0
                if a > 0:
                    V[p, q, 0] = field(np.array([a]))[0]
    knots = np.array([float(x) for x in o.surface[0][:2]])
    surf = np.array([[float(a), float(b)] for a, b in o.surface])
    cir = np.array([[float(a), float(b)] for a, b in o.circs])
    start = 0.12 if key == 150 else 0.086
    tests = [(0.0, "static")]
    for i in range(M):
        for h, side in [
            (np.min(surf @ np.array([n[i], j[i]])), "lo"),
            (np.max(cir @ np.array([n[i], j[i]])), "hi"),
        ]:
            if 0 < h <= 24:
                tests.append((float(h), f"{side}({n[i]},{int(j[i])})"))
    tests.extend(
        (float(h), "grid")
        for h in np.r_[
            np.linspace(start, 0.625, 321),
            np.linspace(0.625, 3, 153),
            np.linspace(3, 24, 169),
        ]
    )
    for f, label in [
        (orth, "orth"),
        (zero, "continuous"),
        (pole, "pole"),
        (pc, "circle"),
        (float(o.w1), "onset"),
        (1 / np.sqrt(3), "center"),
    ]:
        tests.extend(
            (f * (1 + eps), label)
            for eps in [0.0, -1e-6, 1e-6, -1e-3, 1e-3, 0.03, 0.1, 0.2]
        )
    print(
        "FP parameters",
        key,
        N,
        D,
        K,
        m,
        ctx.prec,
        "critical",
        pole,
        orth,
        zero,
        pc,
        flush=True,
    )
    allF = V[1:-1, 1:-1].reshape(-1, K).copy()
    allG = allF @ Q
    w0 = wt[1:-1, 1:-1].ravel()
    freq = nu[1:-1, 1:-1].ravel()
    vec = allF @ e
    quad = (allG.T * w0) @ allG
    static = allF.T @ (w0 * vec)
    print(
        "static t quotient",
        ct @ quad @ ct,
        "moment norm",
        np.linalg.norm(static),
        flush=True,
    )
    check(abs(ct @ quad @ ct - 1) < 0.01, "translation")
    print(
        "omega marker raw_rows energy_t energy_center least_full signed_t signed_center scalar_test projected_moment",
        flush=True,
    )
    minres = 1e10
    tc = ec = worst = -1e10
    prev = np.arange(N)[:, None, None]
    modes = np.arange(M)[None, None, :]
    rnorm = np.sqrt(3 * R**3)
    for om, tag in sorted(tests):
        a = nu[1:-1]
        mask = (a[:, 1:, :] >= om) & (a[:, :-1, :] < om)
        i, b, k = np.nonzero(mask)
        ab = a[i, b, k]
        cd = a[i, b + 1, k]
        c = ((om - ab) / (cd - ab))[:, None]
        roots = (1 - c) * V[i + 1, b, k] + c * V[i + 1, b + 1, k]
        rows = roots @ Q
        # enforce the analytic dipole trace relation in the smooth trial space
        tt = ct - ce * (ct @ ce)
        leak = rows @ (ct * np.linalg.norm(t) - ce * om**2 * rnorm)
        rows -= np.outer(leak, tt / (tt @ ct * np.linalg.norm(t)))
        # choose anchored coefficients only on the two adjacent angular cells
        ind = []
        rid = []
        for off in (0, 1):
            b0 = b + off
            valid = (b0 >= 1) & (b0 <= N + 2)
            ind.append((i[valid] * (N + 2) + b0[valid] - 1) * M + k[valid])
            rid.append(np.nonzero(valid)[0])
        ind = np.concatenate(ind)
        rid = np.concatenate(rid)
        # The n=0 circular trace is compulsory in the interior circular band
        if pc < om < cir[0, 1]:
            rc = np.interp(om, cir[::-1, 1], np.linspace(float(o.C), 0, len(cir)))
            if rc > 0:
                rows = np.vstack([rows, field(np.array([rc])) @ Q])
        W = w0 * (om**2 / ((freq - om) * (freq + om)))
        check(np.all(np.isfinite(W)), "sample hit a pole")
        # static plus signed Green vector, then field-energy projections
        mixed = (
            static
            + allF.T @ (W * vec)
            - roots.T @ np.bincount(rid, W[ind] * vec[ind], minlength=len(roots))
        )
        tnorm = np.linalg.norm(mixed - (mixed @ T) * T)
        enorm = np.linalg.norm(mixed - (mixed @ e) * e)
        # full test vectors on the left, anchored trials on the right
        H = quad + (allG.T * W) @ allG
        H -= (allG[ind].T * W[ind]) @ rows[rid]
        A = allG[ind] - rows[rid]
        L = H - (rows[rid].T * W[ind]) @ A
        L = (L + L.T) / 2
        col = []
        for axis in (ct, ce):
            # take a small number of the best resolved row combinations
            X = rows - np.outer(rows @ axis, axis)
            if len(X):
                _, sv, Y = np.linalg.svd(X, full_matrices=False)
                Y = Y[: min(6, np.count_nonzero(sv > 1e-8))]
                Y = np.vstack([axis, Y])
            else:
                Y = axis[None, :]
            P = np.linalg.qr(Y.T, mode="complete")[0][:, len(Y) :]
            col.append(np.linalg.eigvalsh(P.T @ L @ P)[-1])
        res = np.linalg.svd((np.eye(D) - H) @ P, compute_uv=False)[-1]
        tcfull = roots - np.outer(roots @ T, T)
        if len(tcfull):
            v1, sv1, U = np.linalg.svd(tcfull, full_matrices=False)
            Y = U[: min(10, np.count_nonzero(sv1 > 1e-8))]
            mnorm = np.linalg.norm(mixed - (mixed @ T) * T - (mixed @ Y.T) @ Y)
        else:
            mnorm = tnorm
        fac = om**2 / pole**2
        scalar = col[0] + tnorm**2 * fac * max(0, fac - 1)
        check(np.all(np.isfinite([*col, res, tnorm, enorm, scalar])), "finite scan")
        print(
            f"{om:.15g}",
            tag,
            len(rows),
            *(f"{v:.11g}" for v in (*col, res, tnorm, enorm, scalar, mnorm)),
            flush=True,
        )
        if om > 0:
            minres = min(res, minres)
            tc = max(tc, col[0])
            ec = max(ec, col[1])
            worst = max(worst, scalar)
    print("SUMMARY", key, len(tests), tc, ec, minres, worst, flush=True)


if __name__ == "__main__":
    run(*map(int, sys.argv[1:]))
