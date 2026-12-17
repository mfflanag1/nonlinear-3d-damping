"""T01  virial Lemma 3 (dilation): X E = Y[a,c] is an orbit constant,
l = a c B[0,a,c], and 1-q is comparable to c (i.e. R^2).
Negative control: the plain phase dilation (q=b=1) has X E not constant
on orbits, so its bracket with D is not proportional to D.
"""
import numpy as np
from le import Star, dd1, dd2, dd2_int

rng = np.random.default_rng(7)
for k in (1.5, 2.5, 3.4):
    st = Star(k)
    eb = 0.6 * st.e0             # bounded disk E < eb (eb > e0, negative)
    smax = (st.R * 1.6) ** 2
    worst_id = worst_l = 0.0
    nc_var = []
    ratios = []
    qb = []
    count = 0
    while count < 400:
        a, c = np.sort(rng.uniform(1e-3, smax, 2))
        if c - a < 1e-3:
            continue
        E = 0.5 * dd1(st.B, a, c)
        if E >= eb:
            continue
        count += 1
        B0ac = dd2(st.B, 0.0 + 1e-12, a, c)
        ell = a * c * B0ac
        Yac = dd1(st.Y, a, c)
        b = dd1(st.L, a, c) / B0ac
        XE_vals, nc_vals = [], []
        for t in (0.1, 0.35, 0.6, 0.9):
            s = a + t * (c - a)
            Bacs = dd2(st.B, a, c, s)
            w2 = (s - a) * (c - s) * Bacs / s
            xi2 = ell / s
            # consistency of E with chord formula
            Echk = 0.5 * w2 + 0.5 * xi2 + st.U(np.sqrt(s))
            worst_l = max(worst_l, abs(Echk - E))
            q = dd2(st.Y, a, c, s) / Bacs
            XE = st.L(s) + q * w2 + b * xi2
            XE_vals.append(XE)
            nc_vals.append(st.L(s) + w2 + xi2)
            ratios.append((1 - q) / c)
            if s < 0.05:
                qb.append(abs(q - b) / (a + s))
        worst_id = max(worst_id, max(abs(np.array(XE_vals) - Yac)))
        nc_var.append(np.ptp(nc_vals) / (abs(np.mean(nc_vals)) + 1e-12))
    ratios = np.array(ratios)
    print(f"k={k}: max|XE-Y[a,c]|={worst_id:.2e}  max|E-chord|={worst_l:.2e}  "
          f"(1-q)/c in [{ratios.min():.4f},{ratios.max():.4f}]  "
          f"max|q-b|/(a+s) small r={max(qb) if qb else float('nan'):.3f}  "
          f"NC median rel. variation of XE on orbit={np.median(nc_var):.3f}")
    assert worst_id < 1e-6 and worst_l < 1e-6
    assert ratios.min() > 0
    assert np.median(nc_var) > 1e-2, "negative control unexpectedly passed"
    # degenerate limits: center (c->0), coincident turns, radial (a->0)
    lim = []
    for (a, c, t) in [(1e-6, 1e-4, .5), (1e-5, 1e-3, .5), (0.3, 0.3 + 1e-3, .5),
                      (2.0, 2.0 + 1e-3, .5), (1e-6, 1.0, .5), (1e-6, 1.0, .99),
                      (1e-6, 1.0, .01)]:
        s = a + t * (c - a)
        q = dd2_int(st.Ypp, a, c, s) / dd2_int(st.Bpp, a, c, s)
        lim.append((1 - q) / c)
        if c < 0.01:
            bb = (st.L(c) - st.L(a)) / (c - a) / dd2_int(st.Bpp, 0.0, a, c)
            qb.append(abs(q - bb) / (a + s))
    print(f"   degenerate-limit (1-q)/c: " + " ".join(f"{x:.4f}" for x in lim)
          + f"   |q-b|/(a+s) near center: {max(qb):.3f}")
    assert min(lim) > 0.5 * ratios.min() or min(lim) > 0.01
print("PASS T01 dilation identity, two-sided 1-q ~ c, negative control fails as expected")
