"""t04: radial streaming energy K(t) = 1/2 int (int w g dv)^2 / (int g dv) dx  (folds Thm 11, Sec. 11).

Sanity proxy only (depth S): test-particle evolution in a FIXED non-isochronous potential
(Plummer DF in its own potential), launched as a radial velocity translate
g*(x, v - h(r) xhat).  Thm 11 is a self-consistent small-amplitude statement; this checks the
phase-mixing/twist mechanism, not the theorem.  Estimator: split-sample product of bin means
(unbiased for the squared mean), equal-mass radial bins.

Negative control: harmonic (isochronous) potential, where every orbit has the same radial
half-period pi: the translate returns exactly at t = pi, so K(pi) = K(0) (no strict maximum).
"""
import numpy as np

rng = np.random.default_rng(2026)
N = 400_000
AMP = 0.25
ok_all = True


def report(name, ok, detail=""):
    global ok_all
    ok_all &= bool(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")


def plummer_sample(n):
    # Aarseth, Henon & Wielen (1974) sampling, G=M=a=1
    X1 = rng.random(n)
    r = 1.0 / np.sqrt(X1 ** (-2.0 / 3.0) - 1.0)
    keep = r < 30
    r = r[keep]; n = len(r)
    u = rng.normal(size=(n, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
    x = r[:, None] * u
    q = np.empty(n); todo = np.arange(n)
    while len(todo):
        a = rng.random(len(todo)); b = rng.random(len(todo)) * 0.1
        acc = b < a ** 2 * (1 - a ** 2) ** 3.5
        q[todo[acc]] = a[acc]; todo = todo[~acc]
    vesc = np.sqrt(2.0) * (1 + r ** 2) ** (-0.25)
    vv = q * vesc
    u = rng.normal(size=(n, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
    return x, vv[:, None] * u


def shift(x, v):
    r = np.linalg.norm(x, axis=1)
    h = AMP * r * np.exp(-r ** 2 / 2)
    return v + (h / np.maximum(r, 1e-12))[:, None] * x


def K_est(x, v, nb=40):
    r = np.linalg.norm(x, axis=1)
    w = np.einsum("ij,ij->i", x, v) / np.maximum(r, 1e-12)
    edges = np.quantile(r, np.linspace(0, 1, nb + 1))
    idx = np.clip(np.searchsorted(edges, r, side="right") - 1, 0, nb - 1)
    half = rng.random(len(r)) < 0.5
    K = 0.0
    for b in range(nb):
        sel = idx == b
        a = sel & half; c = sel & ~half
        mean_a = w[a].mean(); mean_c = w[c].mean()
        K += 0.5 * (sel.sum() / len(r)) * mean_a * mean_c  # mass fraction * mean^2
    return K


def acc_plummer(x):
    r2 = np.einsum("ij,ij->i", x, x)
    return -x / (1 + r2)[:, None] ** 1.5


# ---- Plummer (non-isochronous) ----
x, v = plummer_sample(N)
v = shift(x, v)
K0 = K_est(x, v)
dt = 0.01
times = []; Ks = []
a = acc_plummer(x)
t = 0.0
check_times = set(np.round(np.arange(0.5, 30.01, 0.5), 2))
while t < 30.0 - 1e-9:
    v += 0.5 * dt * a; x += dt * v; a = acc_plummer(x); v += 0.5 * dt * a
    t += dt
    tr = round(t, 2)
    if tr in check_times:
        times.append(tr); Ks.append(K_est(x, v))
Ks = np.array(Ks)
# independent noise estimate: repeated split-sample estimates of K at the final state
reps = np.array([K_est(x, v) for _ in range(8)])
sig = reps.std()
print(f"   Plummer: K(0)={K0:.6e}; split-sample noise sigma ~ {sig:.1e}")
for tt, kk in zip(times[::6], Ks[::6]):
    print(f"   t={tt:5.1f}  K/K0={kk/K0:.4f}")
report("Plummer: K(t) < K(0) at all sampled 0.5<=t<=30", np.all(Ks < K0 - 3 * sig), f"max K/K0={Ks.max()/K0:.4f}")

# ---- harmonic (isochronous) negative control: exact flow x(t)=x0 cos t + v0 sin t ----
xh = rng.normal(size=(N, 3)); vh = rng.normal(size=(N, 3))
vh = shift(xh, vh)
Kh0 = K_est(xh, vh)
res = {}
for tt in (np.pi / 2, np.pi, 2 * np.pi):
    xt = xh * np.cos(tt) + vh * np.sin(tt); vt = -xh * np.sin(tt) + vh * np.cos(tt)
    res[tt] = K_est(xt, vt)
reps_h = np.array([K_est(xh, vh) for _ in range(8)]); sig_h = reps_h.std()
print(f"   harmonic: K(0)={Kh0:.6e}  K(pi/2)/K0={res[np.pi/2]/Kh0:.4f}  K(pi)/K0={res[np.pi]/Kh0:.4f}  K(2pi)/K0={res[2*np.pi]/Kh0:.4f}  sigma~{sig_h:.1e}")
report("harmonic control: exact return K(pi)=K(0) within noise (strict max FAILS without twist)",
       abs(res[np.pi] - Kh0) < 4 * sig_h + 1e-3 * Kh0 and res[np.pi / 2] < 0.9 * Kh0)
print("RESULT t04:", "ALL PASS" if ok_all else "SOME FAIL")
