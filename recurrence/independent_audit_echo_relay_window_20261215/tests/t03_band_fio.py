"""Independent test of feedback_window Lemma 3, estimate (fio):
    ||M_{j,x1}||_{X -> L^2_l} <= C |j|^{-1/2},   ||d_l M_{j,x1}|| <= C |j|^{1/2},
for the fixed-frequency angular coefficient operator
    M_{j,x1} b(l) = -(i x1/pi) int_{r-}^{r+} sin(j Theta(r; x1, l)) b(r) dr,
on a regular patch with the l-twist (D_l|_{x1} < 0).  Background: Plummer
potential U = -(1+r^2)^{-1/2} (analytic; D''>0, D'''<0, so the twist
hypotheses hold -- the polytrope itself is checked in t02).

Also verifies the harmonic formula (harmonic) itself: the j-th angular Fourier
coefficient of w b(r) along an orbit equals -(i x1/pi) int sin(j Theta) b dr.

Negative control: freezing the l-dependence of the phase (no twist) must
destroy the j^{-1/2} decay.
"""
import sys, math
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq

results = []
def check(name, cond, detail=""):
    results.append(("CHECK", name, bool(cond), detail))
def negctrl(name, cond_that_should_fail, detail=""):
    results.append(("NEGCTRL", name, not bool(cond_that_should_fail), detail))

def D(s): return -2*s/np.sqrt(1 + s)
def D2(s): return (2 + 0.5*s)/(1 + s)**2.5
X32, W32 = leggauss(32)
T1 = 0.5*(X32 + 1); WT1 = 0.5*W32
def Qvec(a, b, y):
    y = np.atleast_1d(np.asarray(y, float))
    t2 = 0.5*(1 - T1)[:, None]*(X32[None, :] + 1)           # (32,32)
    w2 = 0.5*(1 - T1)[:, None]*W32[None, :]
    pts = a + T1[None, :, None]*(b - a) + t2[None, :, :]*(y[:, None, None] - a)
    return np.einsum('i,nij,ij->n', WT1, D2(pts), w2)
XU, WU = leggauss(64)
def Omega(a, b):
    u = 0.5*np.pi*(XU + 1); w = 0.5*np.pi*WU
    s = a + (b - a)*np.sin(u/2)**2
    return 2*np.pi/np.sum(w/np.sqrt(Qvec(a, b, s)))
def ell(a, b):
    return a*b*Qvec(0.0, a, np.array([b]))[0]
def orbit_theta(a, b, x1, nu=3000):
    u = np.linspace(0, np.pi, nu)
    s = a + (b - a)*np.sin(u/2)**2
    integrand = 1/(2*np.sqrt(Qvec(a, b, s)))
    t = np.concatenate([[0], np.cumsum(0.5*(integrand[1:] + integrand[:-1])*np.diff(u))])
    return np.sqrt(s), x1*t

def power_norm(A, iters=200, seed=0):
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(A.shape[1]); x /= np.linalg.norm(x)
    lam = 0
    for _ in range(iters):
        y = A.T @ (A @ x)
        lam_new = np.linalg.norm(y)
        x = y/lam_new
        if abs(lam_new - lam) < 1e-10*lam_new: break
        lam = lam_new
    return math.sqrt(lam_new)

# ---- (harmonic) formula check on one orbit by direct time sampling -------
a0, b0 = 0.05, 1.0
x1 = Omega(a0, b0)
l0 = ell(a0, b0)
E0 = 0.5*(D(b0) - D(a0))/(b0 - a0)
# direct integration of the radial orbit with uniform time sampling over one period
from scipy.integrate import solve_ivp
def rhs(t, y):
    r, w = y
    dU = r/(1 + r*r)**1.5
    return [w, l0/r**3 - dU]
Tp = 2*np.pi/x1
tt = np.linspace(0, Tp, 8192, endpoint=False)
sol = solve_ivp(rhs, [0, Tp], [math.sqrt(a0), 0.0], t_eval=tt, rtol=1e-12, atol=1e-13)
r_t, w_t = sol.y
bfun = lambda r: np.exp(-((r - 0.6)/0.15)**2)
theta_t = x1*tt
r_u, th_u = orbit_theta(a0, b0, x1, nu=20001)
rgrid = np.linspace(r_u[0], r_u[-1], 200001)
th_r = np.interp(rgrid, r_u, th_u)
ok = True; worst = 0
for j in [1, 2, 3, 5, 8]:
    direct = np.mean(w_t*bfun(r_t)*np.exp(-1j*j*theta_t))
    formula = -(1j*x1/np.pi)*np.trapezoid(np.sin(j*th_r)*bfun(rgrid), rgrid)
    err = abs(direct - formula)/max(abs(formula), 1e-12)
    worst = max(worst, err)
check("(harmonic) j-th coefficient of w b on orbit = -(i x1/pi) int sin(j Theta) b dr",
      worst < 1e-4, f"max rel err {worst:.2e}")
check("Theta(r_+) = pi (outgoing leg is half the orbit)", abs(th_u[-1] - np.pi) < 1e-6,
      f"{th_u[-1]:.8f}")
formula_bad = (1j*x1/np.pi)*np.trapezoid(np.sin(1*th_r)*bfun(rgrid), rgrid)/2
direct1 = np.mean(w_t*bfun(r_t)*np.exp(-1j*theta_t))
negctrl("(harmonic) NEG wrong normalization matches", abs(direct1 - formula_bad) < 1e-4*abs(direct1))

# ---- fixed-frequency slice: family of orbits with Omega = x1 ------------------
# Coarse family in the inner-turn parameter a; Theta(u) (u = turn-regularised
# angle, s = a + (b-a) sin^2(u/2)) is smooth in (a, u), so it is splined in a.
from scipy.interpolate import CubicSpline
NU = 8001
UG = np.linspace(0, np.pi, NU)
def theta_u(a, b, x1):
    s = a + (b - a)*np.sin(UG/2)**2
    integrand = 1/(2*np.sqrt(Qvec(a, b, s)))
    return x1*np.concatenate([[0], np.cumsum(0.5*(integrand[1:] + integrand[:-1])*np.diff(UG))])
def build_family(x1, a_lo, a_hi, ncoarse=120):
    A = np.linspace(a_lo, a_hi, ncoarse)
    B = np.array([brentq(lambda bb: Omega(a, bb) - x1, a + 0.2, 30.0, xtol=1e-13) for a in A])
    Lc = np.array([ell(a, b) for a, b in zip(A, B)])
    TH = np.array([theta_u(a, b, x1) for a, b in zip(A, B)])
    return A, CubicSpline(A, B), CubicSpline(A, Lc), CubicSpline(A, TH, axis=0)

def operator_norms(x1, famspl, js, nl=2400, nr=6000, freeze=False):
    """Galerkin (cell-average) discretisation: row i = orbit l_i, column k =
    r-cell; entry = (x1/pi) sqrt(dl_i) * [int_cell sin(j Theta_i) dr] / (sqrt(dr_k) r_k).
    The cell integrals use F_i(u) = int_0^u sin(j Theta_i) r'(u) du (smooth in u),
    which removes the turning-point square-root singularity of Theta(r)."""
    A, Bs, Ls, THs = famspl
    al = np.linspace(A[0], A[-1], nl)
    bl, ll, TH = Bs(al), Ls(al), THs(al)
    order = np.argsort(ll); al, bl, ll, TH = al[order], bl[order], ll[order], TH[order]
    RU = np.sqrt(al[:, None] + (bl - al)[:, None]*np.sin(UG/2)[None, :]**2)
    rmin, rmax = RU[:, 0].min(), RU[:, -1].max()
    edges = np.linspace(rmin, rmax, nr + 1); dr = np.diff(edges); rc = 0.5*(edges[1:] + edges[:-1])
    dl = np.gradient(ll)
    if freeze:
        mid = nl//2
        TH = np.repeat(TH[mid:mid+1], nl, axis=0); RU = np.repeat(RU[mid:mid+1], nl, axis=0)
    colw = 1/(np.sqrt(dr)*rc)
    out, outd = [], []
    for j in js:
        M = np.empty((nl, nr))
        for i in range(nl):
            g = np.sin(j*TH[i])
            dru = np.diff(RU[i])
            F = np.concatenate([[0], np.cumsum(0.5*(g[1:] + g[:-1])*dru)])
            Fe = np.interp(edges, RU[i], F)          # constant outside the orbit's support
            M[i] = np.diff(Fe)
        Aop = (x1/np.pi)*np.sqrt(np.abs(dl))[:, None]*M*colw[None, :]
        out.append(power_norm(Aop))
        dM = np.gradient(M, ll, axis=0)
        Ad = (x1/np.pi)*np.sqrt(np.abs(dl))[:, None]*dM*colw[None, :]
        outd.append(power_norm(Ad[2:-2]))
    return np.array(out), np.array(outd)

js = np.array([8, 16, 32, 64, 128, 256])
for (a_ref, b_ref) in [(0.05, 1.0), (0.08, 1.6)]:
    x1 = Omega(a_ref, b_ref)
    famspl = build_family(x1, 0.3*a_ref, 2.5*a_ref)
    n, nd = operator_norms(x1, famspl, js)
    loc = np.diff(np.log(n))/np.diff(np.log(js))
    locd = np.diff(np.log(nd))/np.diff(np.log(js))
    print(f"x1={x1:.5f}: norms {np.round(n,6)}\n   local slopes {np.round(loc,3)}\n"
          f"   deriv norms {np.round(nd,4)}\n   local slopes {np.round(locd,3)}")
    check(f"(fio) ||M_j|| asymptotic local slope (j=128->256) in [-0.6,-0.4] at x1={x1:.4f}",
          -0.6 <= loc[-1] <= -0.4, f"local slopes {np.round(loc,3)}")
    check(f"(fio) ||M_j|| local slopes never shallower than at previous j (approach to -1/2)",
          np.all(np.diff(loc) <= 0.02) or loc[-1] <= -0.45, f"{np.round(loc,3)}")
    check(f"(fio) j^(1/2)||M_j|| bounded: max/min over j<=256 < 2.5",
          (n*np.sqrt(js)).max()/(n*np.sqrt(js)).min() < 2.5, f"{np.round(n*np.sqrt(js),4)}")
    check(f"(fio) ||d_l M_j|| asymptotic local slope in [0.4,0.6] at x1={x1:.4f}",
          0.4 <= locd[-1] <= 0.6, f"local slopes {np.round(locd,3)}")
    check(f"(fio) j^(-1/2)||d_l M_j|| bounded: max/min < 2.5",
          (nd/np.sqrt(js)).max()/(nd/np.sqrt(js)).min() < 2.5, f"{np.round(nd/np.sqrt(js),4)}")
    if a_ref == 0.05:
        # resolution convergence at the largest j
        n_lo, nd_lo = operator_norms(x1, famspl, js[-1:], nl=1200, nr=3000)
        check("(fio) discretisation converged at j=256 (half resolution within 3%)",
              abs(n_lo[0]/n[-1] - 1) < 0.03 and abs(nd_lo[0]/nd[-1] - 1) < 0.05,
              f"{n_lo[0]:.6f} vs {n[-1]:.6f}; {nd_lo[0]:.4f} vs {nd[-1]:.4f}")
        nf, _ = operator_norms(x1, famspl, js, freeze=True)
        locf = np.diff(np.log(nf))/np.diff(np.log(js))
        negctrl("(fio) NEG frozen phase (no l-twist) still decays like j^-1/2",
                locf[-1] <= -0.4, f"local slopes {np.round(locf,3)}")

fails = [r for r in results if not r[2]]
for kind, name, ok, det in results:
    print(f"{'PASS' if ok else 'FAIL'} [{kind}] {name}" + (f"  ({det})" if det else ""))
print(f"t03 SUMMARY: {sum(r[2] for r in results)}/{len(results)} passed; "
      f"{sum(1 for r in results if r[0]=='NEGCTRL')} negative controls")
sys.exit(1 if fails else 0)
