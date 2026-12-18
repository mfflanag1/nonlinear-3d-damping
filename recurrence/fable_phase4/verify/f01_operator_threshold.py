"""F01: threshold of the non-autonomous response operator on L2 in time.

(N z)(t) = int_{s<t} z(s) h(s, t-s) ds,   h(s, tau) = int exp(-i b tau) G(s, b) db  (model twist Omega(b) = b).
Families G(s, .):
 (a) chirp/echo, bounded in C^beta uniformly in s:  G = <t0-s>^(-beta) exp(i b (t0-s)) chi(b)
 (b) extremal family of the weighted Cauchy-Schwarz bound, |G(s)|_{H^sigma} = 1 for every s
 (c) frozen (s-independent) Hardy-Littlewood function on the circle (integer times), C^beta but Fourier
     coefficients not summable for beta <= 1/2: the kernel is not integrable, the operator is still bounded
Kills H1 if (b) grows with T for sigma > 1/2.  Kills H2 if (a) does not grow for beta < 1/2.  Kills H3 if (c) grows.
"""
import numpy as np
from scipy.sparse.linalg import svds

dt = 0.25
b0, sb = 1.5, 0.15
def X(u):  # Fourier transform of chi(b) = exp(-(b-b0)^2/(2 sb^2))
    return sb*np.sqrt(2*np.pi)*np.exp(-0.5*(sb*u)**2)*np.exp(-1j*b0*u)
def top_sv(M):
    return float(svds(M, k=1, tol=1e-7, return_singular_vectors=False)[0])
def br(x): return np.sqrt(1+x*x)

Ts = [50, 100, 200, 400, 800]
betas = [0.2, 0.35, 0.5, 0.65, 0.8]
out = []
def fit(vals):  # log-log slope over the last three windows
    return float(np.polyfit(np.log(Ts[-3:]), np.log(vals[-3:]), 1)[0])

for beta in betas:
    ra, rb, rc, rl1 = [], [], [], []
    for T in Ts:
        n = int(T/dt); t = (np.arange(n)+0.5)*dt
        tt, ss = np.meshgrid(t, t, indexing="ij"); tau = tt-ss; caus = tau > 0
        # (a) echo focusing at t0
        t0 = T-30.0
        Ma = np.where(caus, br(t0-ss)**(-beta)*X(tau-(t0-ss)), 0)*dt
        ra.append(top_sv(Ma))
        # (b) extremal family for z = phi = const, sigma = beta
        w = np.where(caus, br(tau)**(-2*beta), 0.0)
        norm_s = np.sqrt((w**2*br(tau)**(2*beta)).sum(axis=0)*dt)  # H^sigma norm of G(s,.) before normalising
        norm_s[norm_s == 0] = 1.0
        Mb = (w/norm_s[None, :])*dt
        rb.append(top_sv(Mb))
        # (c) frozen Hardy-Littlewood function on the full circle b in [0, 2 pi): integer time steps,
        #     kernel h(n) = n^(-1/2-beta) exp(i n log n).  Not summable for beta <= 1/2, symbol bounded.
        nT = int(T); nn = np.arange(1, nT+1)
        coef = nn**(-0.5-beta)*np.exp(1j*nn*np.log(nn))
        ii, jj = np.meshgrid(np.arange(nT), np.arange(nT), indexing="ij"); d = ii-jj
        Mc = np.where(d > 0, coef[np.clip(d-1, 0, nT-1)], 0)
        rc.append(top_sv(Mc)); rl1.append(float(np.abs(coef).sum()))
    out.append((beta, ra, rb, rc, rl1))

lines = ["F01 operator threshold, dt=%g, windows T=%s" % (dt, Ts), ""]
lines.append("beta | family | norms for the windows | log-log slope (last three) | prediction")
for beta, ra, rb, rc, rl1 in out:
    p = max(0.5-beta, 0.0)
    lines.append("%.2f | (a) echo, C^beta-bounded      | %s | %+.3f | %.3f" % (beta, " ".join("%.3f" % v for v in ra), fit(ra), p))
    lines.append("%.2f | (b) extremal, H^beta-bounded  | %s | %+.3f | %.3f" % (beta, " ".join("%.3f" % v for v in rb), fit(rb), p))
    lines.append("%.2f | (c) frozen HL, operator norm  | %s | %+.3f | 0 (bounded symbol)" % (beta, " ".join("%.3f" % v for v in rc), fit(rc)))
    lines.append("%.2f | (c) frozen HL, L1 of kernel   | %s | %+.3f | %.3f" % (beta, " ".join("%.3f" % v for v in rl1), fit(rl1), p))
ok1 = all(fit(rb) < 0.08 for beta, ra, rb, rc, rl1 in out if beta > 0.55)
ok2 = all(fit(ra) > 0.5*(0.5-beta) for beta, ra, rb, rc, rl1 in out if beta < 0.45)
ok3 = all(fit(rc) < 0.08 for beta, ra, rb, rc, rl1 in out)
lines += ["", "H1 survives (no growth of (b) for sigma > 1/2): %s" % ok1,
          "H2 survives (growth of (a) for beta < 1/2): %s" % ok2,
          "H3 survives (frozen family bounded for every beta): %s" % ok3]
open("f01_operator_threshold.txt", "w").write("\n".join(lines)+"\n")
print("\n".join(lines))
