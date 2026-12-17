"""T07b  diagnostic for the T07(d) field-only C_N identity discrepancy (kept for the record)."""
import numpy as np
rng = np.random.default_rng(16)
npart = 20000
Xp = rng.normal(size=(npart, 3)) * 0.5; Vp = rng.normal(size=(npart, 3)) * 0.3
wfun = lambda r: 1.0 / r * np.exp(-r * r) * (1 - np.exp(-(r / 0.05) ** 4))
r0 = np.linalg.norm(Xp, axis=1); rdot = np.sum(Xp * Vp, axis=1) / r0
C_direct = np.mean(wfun(r0) * rdot)
for h in (1e-2, 5e-3, 1e-3):
    rp = np.linalg.norm(Xp + h * Vp, axis=1); rm = np.linalg.norm(Xp - h * Vp, axis=1)
    # exact per-particle version of -int w dM/dt dr with central differences: (1/2h) int_{rm}^{rp} w dr
    from scipy.integrate import quad
    exact = np.mean([quad(wfun, a, b)[0] for a, b in zip(rm[:2000], rp[:2000])]) / (2 * h)
    sub = np.mean(wfun(r0[:2000]) * rdot[:2000])
    for ng in (40001, 100001, 400001):
        rg = np.linspace(1e-4, 4, ng)
        Mp = np.searchsorted(np.sort(rp), rg) / npart; Mm = np.searchsorted(np.sort(rm), rg) / npart
        Cf = np.trapezoid(wfun(rg) * (-(Mp - Mm) / (2 * h)), rg)
        print(f'h={h} ng={ng}: C_field={Cf:.6e}  C_direct={C_direct:.6e}  rel={abs(Cf - C_direct) / abs(C_direct):.2e}')
    print(f'   subsample: exact box average {exact:.6e} vs point value {sub:.6e}')
