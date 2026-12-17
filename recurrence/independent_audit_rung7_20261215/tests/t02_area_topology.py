"""T02  virial Thm 13 step 'the disk condition gives a lower bound on the motion'
(and Thm 15 via the same step).

Model slice: E = |x|^2/2 on the plane (frequency one, D = d/dtheta). Equal-area
grid in (E, theta). Laws with exact stellar level areas are produced by
area-preserving maps (so superlevels are topological disks).
Checks:
 (a) orbit minima m(E) are nonincreasing (simple connectivity argument);
 (b) ||G - m|| <= ||f - m|| (rearrangement contraction against a decreasing
     comparator) and hence ||f-G|| <= 2||f-m|| <= C ||Df||;
 (c) G equals the stellar profile (same level areas).
Negative controls:
 NC1 annular superlevels (f a NON-monotone function of E): Df = 0 but f != G,
     so no inequality ||f-G|| <= C||Df|| can hold without the topology;
 NC2 m(E) of NC1 is not monotone (the monotonicity step detects the failure).
"""
import numpy as np

k = 1.5
Ne, Nt = 1200, 512
Emax = 4.0
E = (np.arange(Ne) + 0.5) * Emax / Ne
th = np.arange(Nt) * 2 * np.pi / Nt
EE, TT = np.meshgrid(E, th, indexing="ij")
X1 = np.sqrt(2 * EE) * np.cos(TT)
X2 = np.sqrt(2 * EE) * np.sin(TT)
cell = (Emax / Ne) * (2 * np.pi / Nt)          # dE dtheta = area element
phi = lambda e: np.clip(1 - e, 0, None) ** k
fstar = phi(EE)


def law(lam):
    # inverse of area-preserving map  (x1,x2)->(x1, x2+g(x1))->(x1+h(x2'), x2')
    g = lambda s: lam * np.sin(1.3 * s)
    h = lambda s: 0.7 * lam * np.cos(0.9 * s)
    y1 = X1 - h(X2)
    y2 = X2 - g(y1)
    return phi(0.5 * (y1**2 + y2**2))


def norm(u):
    return np.sqrt(np.sum(u**2) * cell)


def rearr(f):
    vals = np.sort(f.ravel())[::-1]
    return vals.reshape(Ne, Nt)                # row i (energy E_i) gets next Nt values


def dtheta(f):
    F = np.fft.rfft(f, axis=1)
    m = np.arange(F.shape[1])
    return np.fft.irfft(1j * m * F, n=Nt, axis=1)


ok = True
for lam in (0.1, 0.3, 0.6):
    f = law(lam)
    G = rearr(f)
    m = f.min(axis=1)
    mono_viol = np.max(np.diff(m))           # should be <= ~0 (nonincreasing)
    Mfull = np.repeat(m[:, None], Nt, axis=1)
    d_fG, d_fm, d_Gm = norm(f - G), norm(f - Mfull), norm(G - Mfull)
    Df = norm(dtheta(f))
    print(f"lam={lam}: max increase of m(E)={mono_viol:.2e}  ||G-m||={d_Gm:.4e} <= ||f-m||={d_fm:.4e}  "
          f"||f-G||={d_fG:.4e} <= 2||f-m||  ratio ||f-G||/||Df||={d_fG/Df:.3f}  "
          f"||G-f*||={norm(G-fstar):.2e}")
    ok &= mono_viol < 1e-3 and d_Gm <= d_fm * (1 + 1e-9) and d_fG <= 2 * d_fm + 1e-12
    ok &= d_fG / Df < 2 * np.sqrt(2 * np.pi)     # explicit constant: osc <= int|d_theta f|

# random contraction test with non-monotone f and monotone comparator
rng = np.random.default_rng(1)
worst = 0
for _ in range(50):
    f = rng.random((Ne, Nt)) * phi(EE)
    mm = np.sort(rng.random(Ne))[::-1]
    Mm = np.repeat(mm[:, None], Nt, axis=1)
    worst = max(worst, norm(rearr(f) - Mm) / norm(f - Mm))
print(f"random contraction: max ||G-m||/||f-m|| = {worst:.4f} (must be <= 1)")
ok &= worst <= 1 + 1e-12

# NC1/NC2 annular superlevel: f = psi(E), psi non-monotone, same histogram class
psi = lambda e: np.exp(-((e - 0.6) / 0.15) ** 2)
fnc = psi(EE)
Gnc = rearr(fnc)
mnc = fnc.min(axis=1)
Dnc = norm(dtheta(fnc))
print(f"NC1 annulus: ||Df||={Dnc:.2e}  ||f-G||={norm(fnc-Gnc):.3e}  -> ratio unbounded (expected failure)")
print(f"NC2 annulus: max increase of m(E)={np.max(np.diff(mnc)):.3e} (expected > 0)")
nc_fail = Dnc < 1e-10 and norm(fnc - Gnc) > 1e-2 and np.max(np.diff(mnc)) > 1e-2
print("PASS T02 area comparison and topology; negative controls fail as expected"
      if ok and nc_fail else "FAIL T02")
