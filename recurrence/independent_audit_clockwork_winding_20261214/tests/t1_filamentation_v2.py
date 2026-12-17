"""T1 (rate): C^1 filamentation vs pulse amplitude at delay T = L/sqrt(eps).

Model: 1D anharmonic oscillator H = w^2/2 + r^2/2 + r^4/4 (energy-dependent
period, like stellar radial orbits).  We integrate the flow with its variational
matrix and measure
  (a) growth of ||D Phi_T|| (expect linear in T: shear),
  (b) ||D(p o Phi_{-T})||_inf with ||p||_{C^1} = eps, T = L/sqrt(eps):
      expect ~ L sqrt(eps) -> 0 at fixed L  (the rate paper's tradeoff),
  (c) Lemma 'der' recursion Z_{i+1} <= (1+C d_i)Z_i + C A_i,
      A_{i+1} <= A_i + C d_i Z_i with M*sum(d_i) -> 0 gives bounded growth and
      vanishing energy-derivative error.
Negative controls (must FAIL the vanishing claim):
  NC1 delay T = L/eps            -> derivative ~ L, does not vanish.
  NC2 isochronous oscillator      -> no linear growth (shows growth is shear).
  NC3 recursion with d_i = eps (not o(eps)) -> energy-derivative error ~ L^2,
      does not vanish: the 'o' in (small) is essential.
"""
import numpy as np
from scipy.integrate import solve_ivp

def flow_jac(z0, T, quartic=True):
    def rhs(t, y):
        r, w = y[0], y[1]
        J = y[2:].reshape(2, 2)
        dV = r + (r**3 if quartic else 0.0)
        d2V = 1.0 + (3*r*r if quartic else 0.0)
        A = np.array([[0.0, 1.0], [-d2V, 0.0]])
        return np.concatenate([[w, -dV], (A @ J).ravel()])
    y0 = np.concatenate([z0, np.eye(2).ravel()])
    s = solve_ivp(rhs, (0, T), y0, rtol=1e-10, atol=1e-12)
    return s.y[:2, -1], s.y[2:, -1].reshape(2, 2)

pts = [np.array([0.5 + 0.1*k, 0.0]) for k in range(6)]

def maxjac(T, quartic=True):
    return max(np.linalg.norm(flow_jac(z, T, quartic)[1], 2) for z in pts)

out = []
Ts = [20, 40, 80, 160]
g = [maxjac(T) for T in Ts]
slope = np.polyfit(np.log(Ts), np.log(g), 1)[0]
out.append(("T1a linear shear growth ||DPhi_T|| ~ T^1 (slope)", abs(slope - 1) < 0.15, slope))
gi = [maxjac(T, False) for T in Ts]
out.append(("NC2 isochronous: no growth (expected to FAIL linear growth)",
            abs(np.polyfit(np.log(Ts), np.log(gi), 1)[0] - 1) < 0.15, np.polyfit(np.log(Ts), np.log(gi), 1)[0]))

# (b) derivative of eps*p o Phi_{-T}; p has unit C^1 norm, so bound is eps*||DPhi||
L = 2.0
def deriv_err(eps, T):
    return eps * maxjac(T)
eps_list = [1e-2, 2.5e-3, 6.25e-4]
v = [deriv_err(e, L/np.sqrt(e)) for e in eps_list]
sl = np.polyfit(np.log(eps_list), np.log(v), 1)[0]
out.append(("T1b eps*||DPhi_{L/sqrt eps}|| -> 0, slope ~ 1/2", v[-1] < v[0] and abs(sl - 0.5) < 0.1, (v, sl)))
vn = [deriv_err(e, L/e) for e in eps_list[:2]]
out.append(("NC1 delay L/eps: derivative vanishes (expected to FAIL)", vn[-1] < 0.5*vn[0], vn))

# (c) Lemma der recursion
def recursion(eps, L, delta_of, C=1.0):
    T = L/np.sqrt(eps); M = 1 + T; N = int(T)
    Z, A, dE = 1.0, 1.0, 0.0  # v2: generic unit launch vector has O(1) energy variation (v1 used A0=0, which hides filamentation)
    worst = 0.0
    for i in range(N):
        d = delta_of(eps, i, T)
        dE += C*d*Z
        Z, A = (1 + C*d)*Z + C*A/M*0 + C*A, A + C*d*Z
        worst = max(worst, A + Z/M)
    return Z/M, dE
# o(eps) forcing: per-step C^1 field size eps*kappa(eps), kappa -> 0
okap = lambda e, i, T: e * e**0.25
res = [recursion(e, L, okap) for e in [1e-3, 1e-4, 1e-5]]
out.append(("T1c recursion: Z/M bounded and energy-derivative error -> 0",
            res[-1][1] < res[0][1] and all(r[0] < 50 for r in res), res))
nc = [recursion(e, L, lambda e, i, T: e) for e in [1e-3, 1e-4, 1e-5]]
out.append(("NC3 forcing eps (not o(eps)): error -> 0 (expected to FAIL)", nc[-1][1] < 0.5*nc[0][1], nc))

for name, ok, val in out:
    print(("PASS" if ok else "FAIL"), name, val)
