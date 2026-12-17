#!/usr/bin/env python3
"""Independent test of Lemma 12 (repeat) and the rank step of Theorem 11 (auditor's own code).

Lemma 12: for positive H_1..H_m, H = mean, Z = tr H^5, Z' = mean_i tr H_i^5,
   | Z - m^-5 sum_{distinct} tr(H_i1...H_i5) | <= sum_r C_r m^-r Z'^{r/4} Z^{1-r/4}.
The proof's chain gives explicit constants C_r = sum of |Moebius| over set partitions with
5-r blocks: C = (10, 35, 50, 24). We test that sharp form, every intermediate inequality
(mixed), the three-letter bounds, and two failing controls:
  * indefinite (mean-zero) families: the bound fails by a factor growing with m;
  * the naive repetition bound C m^-1 Z (no Z') fails on a dominant family, which is exactly
    the family excluded by the ratio condition (55) of Theorem 13.
Rank step of Theorem 11: (h_k, G h_k) >= a, ||G|| <= 1, Bessel bound beta  =>
   #{lambda >= a/2} >= a K /(2 beta); control: ignoring overlaps (beta := 1) overstates rank.
"""
import sys
import itertools
import numpy as np

NP = NF = 0
rng = np.random.default_rng(20261215)
CR = {1: 10, 2: 35, 3: 50, 4: 24}


def check(name, ok, info=""):
    global NP, NF
    if ok:
        NP += 1
    else:
        NF += 1
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + info) if info else ""))
    sys.stdout.flush()


def psd(n, kind):
    if kind == "wishart":
        X = rng.standard_normal((n, n))
        return X @ X.T / n
    if kind == "lowrank":
        X = rng.standard_normal((n, max(1, n // 6)))
        return X @ X.T
    if kind == "spiky":
        v = rng.standard_normal(n)
        return 10.0 * np.outer(v, v) / (v @ v) + 0.01 * np.eye(n)
    if kind == "heavy":
        Q, _ = np.linalg.qr(rng.standard_normal((n, n)))
        lam = rng.pareto(1.2, n)
        return (Q * lam) @ Q.T
    raise ValueError(kind)


def family(m, n, kind):
    if kind == "commuting":
        Q, _ = np.linalg.qr(rng.standard_normal((n, n)))
        return [(Q * rng.pareto(1.5, n)) @ Q.T for _ in range(m)]
    if kind == "rotated":   # same spectrum, random bases: strongly noncommuting
        lam = rng.pareto(1.5, n)
        out = []
        for _ in range(m):
            Q, _ = np.linalg.qr(rng.standard_normal((n, n)))
            out.append((Q * lam) @ Q.T)
        return out
    if kind == "dominant":
        Hs = [1e-3 * psd(n, "wishart") for _ in range(m)]
        Hs[0] = psd(n, "spiky")
        return Hs
    if kind == "mixed":
        return [psd(n, rng.choice(["wishart", "lowrank", "spiky", "heavy"])) for _ in range(m)]
    return [psd(n, kind) for _ in range(m)]


def all_traces(Hs):
    """T[a,b,c,d,e] = tr(H_a H_b H_c H_d H_e) for all index tuples (m^5 values)."""
    A = np.array(Hs)
    T2 = np.einsum("aij,bjk->abik", A, A)
    T4 = np.einsum("abij,cdjk->abcdik", T2, T2)
    return np.einsum("abcdij,eji->abcde", T4, A)


def distinct_mask(m):
    idx = np.indices((m,) * 5).reshape(5, -1).T
    ok = np.array([len(set(t)) == 5 for t in map(tuple, idx)])
    return ok.reshape((m,) * 5)


def tr_pow(X, p):
    w = np.clip(np.linalg.eigvalsh(0.5 * (X + X.T)), 0, None)
    return float(np.sum(w ** p))


def schatten(X, p):
    return tr_pow(X, p) ** (1.0 / p)


def lemma12_terms(Hs):
    m = len(Hs)
    H = sum(Hs) / m
    Z = tr_pow(H, 5)
    Zp = float(np.mean([tr_pow(Hi, 5) for Hi in Hs]))
    return H, Z, Zp


def main():
    print("Lemma 12 / Theorem 11 rank-step test; numpy", np.__version__)
    masks = {}
    worst = {}
    worst_term = 0.0
    kinds = ["wishart", "lowrank", "spiky", "heavy", "commuting", "rotated", "dominant", "mixed"]
    for m in (5, 6, 8, 10):
        masks[m] = distinct_mask(m)
        for kind in kinds:
            for trial in range(6 if m < 10 else 2):
                n = int(rng.choice([4, 8, 12]))
                Hs = family(m, n, kind)
                H, Z, Zp = lemma12_terms(Hs)
                T = all_traces(Hs)
                dist = np.real(T[masks[m]].sum()) / m ** 5
                lhs = abs(Z - dist)
                rhs = sum(CR[r] * m ** -r * Zp ** (r / 4) * Z ** (1 - r / 4) for r in range(1, 5))
                worst[(m, kind)] = max(worst.get((m, kind), 0.0), lhs / rhs)
                # (mixed): ||M_j||_{5/j} <= Z'^{(j-1)/4} Z^{(5-j)/20}
                for j in range(1, 6):
                    Mj = sum(np.linalg.matrix_power(Hi, j) for Hi in Hs) / m
                    lhs_m = schatten(Mj, 5.0 / j)
                    rhs_m = Zp ** ((j - 1) / 4) * Z ** ((5 - j) / 20)
                    worst_term = max(worst_term, lhs_m / rhs_m)
    wmax = max(worst.values())
    print("   worst |Z - distinct|/sum C_r m^-r Z'^{r/4} Z^{1-r/4} by (m, family):")
    for (m, kind), v in sorted(worst.items()):
        print("     m=%2d %-10s %.4f" % (m, kind, v))
    check("Lemma 12 (rep) with the explicit constants C_r=(10,35,50,24) from the proof", wmax <= 1 + 1e-9,
          "max ratio %.4f" % wmax)
    check("Lemma 12 (mixed) ||M_j||_{5/j} <= Z'^{(j-1)/4} Z^{(5-j)/20} with constant one", worst_term <= 1 + 1e-9,
          "max ratio %.6f" % worst_term)

    # three-letter and two-letter bounds used in the proof, on random positive matrices
    w1 = w2 = w3 = w4 = 0.0
    for _ in range(3000):
        n = int(rng.choice([3, 5, 8]))
        A = psd(n, rng.choice(["wishart", "lowrank", "heavy"]))
        B = psd(n, rng.choice(["wishart", "lowrank", "heavy"]))
        Hh = psd(n, rng.choice(["wishart", "lowrank", "heavy"]))
        w1 = max(w1, abs(np.trace(A @ Hh @ A @ Hh @ Hh)) / np.trace(A @ A @ Hh @ Hh @ Hh))
        w2 = max(w2, abs(np.trace(A @ A @ Hh @ A @ Hh)) / np.trace(A @ A @ A @ Hh @ Hh))
        w3 = max(w3, abs(np.trace(A @ A @ B @ A @ B)) / np.trace(A @ A @ A @ B @ B))
        # Hoelder 3/2,3 step: av_A tr(A M2 A H) <= (tr M2^{5/2})^{2/3} (tr M2 H^3)^{1/3}, here one A
        M2 = A @ A
        lhs = np.trace(A @ M2 @ A @ Hh)
        rhs = tr_pow(M2, 2.5) ** (2 / 3) * np.trace(M2 @ np.linalg.matrix_power(Hh, 3)) ** (1 / 3)
        w4 = max(w4, lhs / rhs)
    check("proof step: |tr(A H A H^2)| <= tr(A^2 H^3)", w1 <= 1 + 1e-9, "max %.6f" % w1)
    check("proof step: |tr(A^2 H A H)| <= tr(A^3 H^2)", w2 <= 1 + 1e-9, "max %.6f" % w2)
    check("proof step: |tr(A^2 B A B)| <= tr(A^3 B^2)", w3 <= 1 + 1e-9, "max %.6f" % w3)
    check("proof step: tr(A M_2 A H) <= (tr M_2^{5/2})^{2/3}(tr M_2 H^3)^{1/3} (single A)", w4 <= 1 + 1e-9,
          "max %.6f" % w4)
    # the averaged version of the last step (independent averaging of B in M_2 and of A)
    w5 = 0.0
    for _ in range(300):
        n, mm = 6, 7
        As = [psd(n, "heavy") for _ in range(mm)]
        Hh = psd(n, "wishart")
        M2 = sum(a @ a for a in As) / mm
        lhs = np.mean([np.trace(a @ M2 @ a @ Hh) for a in As])
        rhs = schatten(M2, 2.5) ** 2 * schatten(Hh, 5)
        w5 = max(w5, lhs / rhs)
    check("proof step (averaged): av_A tr(A M_2 A H) <= ||M_2||_{5/2}^2 ||H||_5", w5 <= 1 + 1e-9, "max %.6f" % w5)

    # Control 1 (v2). Run 1 used random mean-zero families: there only partitions without singleton blocks survive,
    # so the violation grows like m times a small constant and stayed below one for m <= 12 (test design, see
    # logs/rc_lemma12.run1_testdesign_fail.log; kept below as information). v2 uses the deterministic commuting
    # family H_i = eps_i X, eps = (2,-1,-1) repeated, sum eps = 0. By Newton's identities with p1 = 0,
    # 5 e5 = p5 - (5/6) p2 p3, so |Z - distinct| / (24 m^-4 Z') = |p5 - (5/6) p2 p3| / sum|eps|^5 = 30|1 - m/3|/34.
    print("   control: positivity is necessary. Mean-zero families (Z = 0, only the m^-4 Z' term remains on the right)")
    grow = []
    for m in (6, 8, 10, 12):
        msk = masks.get(m) if m in masks else distinct_mask(m)
        best = 0.0
        for _ in range(4):
            Ys = [psd(6, "heavy") for _ in range(m)]
            Yb = sum(Ys) / m
            Hs = [Y - Yb for Y in Ys]
            Zps = float(np.mean([np.sum(np.abs(np.linalg.eigvalsh(h)) ** 5) for h in Hs]))
            dist = abs(np.real(all_traces(Hs)[msk].sum())) / m ** 5
            best = max(best, dist / (CR[4] * m ** -4 * Zps))
        grow.append(best)
    print("     (info) random mean-zero families, m = 6, 8, 10, 12: max ratio %s" % np.array2string(np.array(grow), precision=3))
    X = psd(5, "wishart")
    det = []
    for m in (6, 9, 12, 15):
        eps = np.tile([2.0, -1.0, -1.0], m // 3)
        Hs = [e * X for e in eps]
        msk = distinct_mask(m)
        dist = np.real(all_traces(Hs)[msk].sum()) / m ** 5
        Zps = float(np.mean([np.sum(np.abs(np.linalg.eigvalsh(h)) ** 5) for h in Hs]))
        Zs = tr_pow(sum(Hs) / m, 5)
        rhs = sum(CR[r] * m ** -r * Zps ** (r / 4) * Zs ** (1 - r / 4) for r in range(1, 5))
        ratio = abs(Zs - dist) / rhs
        pred = 30 * abs(1 - m / 3) / 34
        det.append((m, ratio, pred))
        print("     deterministic eps=(2,-1,-1): m=%2d  |Z-dist|/RHS = %.6f  (closed form %.6f)" % (m, ratio, pred))
    check("control: for the indefinite family eps_i X Lemma 12 fails for m >= 9, growing linearly (closed form matched)",
          all(abs(r - q) < 1e-6 * q for _, r, q in det) and det[1][1] > 1 and det[-1][1] > 3 * det[0][1],
          ", ".join("m=%d:%.3f" % (m, r) for m, r, _ in det))

    # Control 2: the naive repetition cost C m^-1 Z (no Z') fails on a dominant family; there Z' ~ m^4 Z,
    # violating Z' <= m^{7/2} Z, the condition Theorem 13 imposes through (55).
    nv = []
    for m in (6, 8, 10, 12):
        msk = masks.get(m) if m in masks else distinct_mask(m)
        Hs = family(m, 6, "dominant")
        H, Z, Zp = lemma12_terms(Hs)
        T = all_traces(Hs)
        dist = np.real(T[msk].sum()) / m ** 5
        nv.append((m, abs(Z - dist) / (Z / m), Zp / Z,
                   abs(Z - dist) / sum(CR[r] * m ** -r * Zp ** (r / 4) * Z ** (1 - r / 4) for r in range(1, 5))))
        print("     dominant m=%2d: |Z-dist|/(Z/m)=%.3f  Z'/Z=%.3e  Lemma-12 ratio=%.4f" % nv[-1])
    slope = np.polyfit(np.log([v[0] for v in nv]), np.log([v[1] for v in nv]), 1)[0]
    check("control: naive repetition cost C Z/m (no Z') needs C >= m on dominant families (slope in m ~ 1)",
          slope > 0.9, "log-slope %.3f" % slope)
    check("dominant families still satisfy Lemma 12 through the Z' term", max(v[3] for v in nv) <= 1 + 1e-9,
          "max ratio %.4f" % max(v[3] for v in nv))
    check("Theorem 13 logic: dominant families violate Z' <= m^{7/2} Z, the condition (55) supplies",
          all(v[2] > v[0] ** 3.5 for v in nv), str([round(v[2] / v[0] ** 3.5, 2) for v in nv]))

    # Theorem 13 chooses m as a large ABSOLUTE integer with (1 - m^-1/2)^5 - sum_r C_r m^{-r/8} >= 1/2.
    # (v2: run 1 tested "distinct part of order Z" at m = 10, which is not a statement of the paper; kept as info.)
    m = 10
    msk = distinct_mask(m)
    fr = []
    for _ in range(20):
        Hs = family(m, 8, rng.choice(["wishart", "rotated", "commuting", "mixed"]))
        H, Z, Zp = lemma12_terms(Hs)
        dist = np.real(all_traces(Hs)[msk].sum()) / m ** 5
        if Zp <= m ** 3.5 * Z:
            fr.append(dist / Z)
    print("   (info) m=10 families with Z' <= m^{7/2} Z: distinct/Z in [%.4f, %.4f] (the lemma gives no positivity at m=10)"
          % (min(fr), max(fr)))
    k = 1
    while (1 - 2.0 ** (-k / 2)) ** 5 - sum(CR[r] * 2.0 ** (-k * r / 8) for r in range(1, 5)) < 0.5:
        k += 1
    check("Thm 13 choice of m: with the proof's explicit C_r the least dyadic m keeping half of Z(P) is finite",
          k < 200, "m0 = 2^%d; then b = m0^5 = 2^%d <= Q needs d <= 2^-%d (absolute, asymptotic only)" % (k, 5 * k, 50 * 5 * k))

    # Rank step of Theorem 11
    worst_rank = np.inf
    for _ in range(200):
        n = int(rng.integers(20, 60))
        R = int(rng.integers(1, n // 2))
        U, _ = np.linalg.qr(rng.standard_normal((n, n)))
        lam = np.concatenate([rng.uniform(0.3, 1.0, R), rng.uniform(0, 0.05, n - R)])
        G = (U * lam) @ U.T
        K = int(rng.integers(n, 3 * n))
        Hk = rng.standard_normal((K, n))
        Hk /= np.linalg.norm(Hk, axis=1, keepdims=True)
        a = float(np.min(np.einsum("ki,ij,kj->k", Hk, G, Hk)))
        beta = float(np.linalg.eigvalsh(Hk.T @ Hk).max())
        if a <= 0:
            continue
        cnt = int(np.sum(lam >= a / 2))
        worst_rank = min(worst_rank, cnt / (a * K / (2 * beta)))
    check("Thm 11 rank step: #{lambda >= a/2} >= a K/(2 beta) for frames with Bessel bound beta",
          worst_rank >= 1 - 1e-12, "min (count / bound) = %.3f" % worst_rank)
    n, K = 30, 200
    v = rng.standard_normal(n)
    v /= np.linalg.norm(v)
    G = np.outer(v, v)
    Hk = np.tile(v, (K, 1))
    a = 1.0
    beta_true = float(np.linalg.eigvalsh(Hk.T @ Hk).max())
    cnt = int(np.sum(np.linalg.eigvalsh(G) >= a / 2))
    check("control: K copies of one witness (beta=K) give rank 1; using beta=1 would claim rank >= K/2",
          cnt < a * K / 2 and cnt >= a * K / (2 * beta_true), "rank %d, naive claim %d, true bound %.2f"
          % (cnt, a * K / 2, a * K / (2 * beta_true)))

    print("SUMMARY: %d PASS, %d FAIL" % (NP, NF))
    sys.exit(1 if NF else 0)


if __name__ == "__main__":
    main()
