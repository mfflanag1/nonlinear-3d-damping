"""Exploratory quadrupole Galerkin scan. No results here enter an enclosure."""

import sys
import numpy as np
from diagnostic import Grid
from profile_arb import check, ctx


def run(key, N, D, m):
    o = Grid(key, N, D, m)
    R = float(o.R)
    z = R * np.linspace(0, 1, D + 1) ** 1.35
    dg = np.diff(z**5) / 5

    def field(r):
        # Orthonormal step primitives of (r^3 psi)' / r^2
        return np.clip((r[:, None] ** 5 - z[:-1] ** 5) / 5, 0, dg) / (
            r[:, None] ** 3 * np.sqrt(dg)
        )

    top = int(64 / float(o.w0)) + 6
    n = np.r_[np.arange(1, top + 1), np.arange(-1, top + 1), np.arange(2, top + 1)]
    j = np.repeat([0, 2, -2], [top, top + 2, top - 1])
    gamma = np.where(j == 0, 0.25, 0.375)
    M = len(n)
    shape = (N, N + 4, M)
    V = np.zeros(shape + (D,))
    nu = np.zeros(shape)
    wt = np.zeros(shape)
    for p, row in enumerate(o.grid[1:-1]):
        for q, (ur, up, weight, orbit) in enumerate(row):
            nu[p, q] = n * float(ur) + j * float(up)
            wt[p, q] = float(weight) * gamma
            if isinstance(orbit, tuple):
                r, th, ph, w = [np.array(list(map(float, u))) for u in orbit]
                trig = np.cos(ph[None, :] * j[:, None] - th[None, :] * n[:, None])
                V[p, q] = (trig * w) @ field(r)
            else:
                V[p, q, n == 0] = field(np.array([float(orbit)]))
    cir = np.array(o.circs, dtype=float)
    surf = np.array(o.surface, dtype=float)
    tests = [(0.0, "static")]
    for pair in [(0, 2), (-1, 2), (2, -2), (1, 0), (1, 2), (3, -2), (2, 0)]:
        for side, f in [("circle", cir), ("surface", surf)]:
            for x in [min(f @ pair), max(f @ pair)]:
                if x > 1e-10:
                    tests.extend(
                        (x * (1 + d), f"{side}({pair[0]},{pair[1]})")
                        for d in [0, 1e-5, -1e-5]
                    )
    tests.extend(
        (x, "grid")
        for x in np.unique(
            np.r_[
                np.geomspace(0.00001, 0.01, 22),
                1 / 256,
                np.linspace(0.01, 0.55, 271),
                np.linspace(0.55, 2, 146),
                np.geomspace(2, 64, 61),
            ]
        )
    )
    F = V[:, 1:-1].reshape(-1, D).copy()
    freq = nu[:, 1:-1].ravel()
    w0 = wt[:, 1:-1].ravel()
    check(np.all(freq > 0), "positive reps")
    static = (F.T * w0) @ F
    print(
        "FP",
        key,
        ctx.prec,
        N,
        D,
        m,
        top,
        "static norm",
        np.linalg.eigvalsh(static)[-1],
        flush=True,
    )
    print(
        "omega marker traces projected_energy least_full_residual scalar_positive",
        flush=True,
    )
    worst = [(-1, 0)] * 3
    for om, tag in sorted(tests):
        # Detect crossings in both directions, including a turning slow branch.
        mask = (nu[:, 1:] >= om) != (nu[:, :-1] >= om)
        i, b, k = np.nonzero(mask)
        ab = nu[i, b, k]
        cd = nu[i, b + 1, k]
        c = ((om - ab) / (cd - ab))[:, None]
        rows = (1 - c) * V[i, b, k] + c * V[i, b + 1, k]
        ind, rid = [], []
        for off in (0, 1):
            q = b + off
            ok = (q >= 1) & (q <= N + 2)
            ind.append((i[ok] * (N + 2) + q[ok] - 1) * M + k[ok])
            rid.append(np.nonzero(ok)[0])
        ind, rid = np.concatenate(ind), np.concatenate(rid)
        if 2 * cir[-1, 1] < om < 2 * cir[0, 1]:
            rc = np.interp(om, 2 * cir[::-1, 1], np.linspace(float(o.C), 0, len(cir)))
            rows = np.vstack([rows, field(np.array([rc]))])
        # All test fields on the left, up to six independent trace constraints on the right.
        if len(rows):
            _, sv, Y = np.linalg.svd(rows, full_matrices=False)
            rank = min(6, np.count_nonzero(sv > 1e-8))
            P = np.linalg.qr(Y[:rank].T, mode="complete")[0][:, rank:]
        else:
            P = np.eye(D)
        W = w0 * om**2 / ((freq - om) * (freq + om))
        check(np.all(np.isfinite(W)), "node pole")
        H = static + (F.T * W) @ F - (F[ind].T * W[ind]) @ rows[rid]
        W = np.maximum(W, 0)
        A = static + (F.T * W) @ F - (F[ind].T * W[ind]) @ rows[rid]
        energy = np.linalg.eigvalsh(P.T @ ((H + H.T) * 0.5) @ P)[-1]
        scalar = np.linalg.eigvalsh(P.T @ ((A + A.T) * 0.5) @ P)[-1]
        res = np.linalg.svd((np.eye(D) - H) @ P, compute_uv=False)[-1]
        print(
            f"{om:.12g}",
            tag,
            len(rows),
            *(f"{v:.10g}" for v in (energy, res, scalar)),
            flush=True,
        )
        if om > 0:
            worst = [
                max(w, (float(v), float(om)))
                for w, v in zip(worst, (energy, -res, scalar))
            ]
    print(
        "SUMMARY",
        key,
        len(tests),
        "max energy, max negative residual, max scalar (value, frequency)",
        worst,
        flush=True,
    )


if __name__ == "__main__":
    run(*map(int, sys.argv[1:]))
