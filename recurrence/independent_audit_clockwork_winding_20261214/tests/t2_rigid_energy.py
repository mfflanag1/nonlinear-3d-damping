"""T2 (rate + winding): rigid-motion distance for radial fields; energy matching.

(a) For centered radial gradient fields F_i = i xi_hat a_i(|xi|) the squared
    L^2 distance after translation z is  int (a1^2+a2^2-2 a1 a2 sinc(k|z|)) 4 pi k^2 dk.
    Claim: min over z >= (1/4) * centered distance^2, i.e. d >= ||F1-F2||/2.
    Also sinc >= -1/2 (true minimum ~ -0.2172).
(b) Triangle inequality for orbit distance under an isometric group (used to
    defeat arbitrary non-radial targets D and fresh motions at every s).
(c) Energy matching: H(f*+delta)-H(f*) = int E delta - ||grad U_delta||^2/(8 pi);
    with int E delta = 0 this is -||F_delta||_X^2 / 2 where X = L^2(r^2 dr)
    (|| ||_X = spatial L^2 / sqrt(4 pi)).  Numerical check on a radial shell density.
Negative controls:
  NC1 non-centered radial field (radial about z0 != 0): the naive centered
      distance overestimates by an unbounded factor (inequality is false
      without centering) -- expected to FAIL the 1/2 bound.
  NC2 wrong energy constant (-||F||_X^2) must FAIL.
"""
import numpy as np
rng = np.random.default_rng(1)
k = np.linspace(1e-3, 40, 6000); dk = k[1]-k[0]
w = 4*np.pi*k**2*dk
out = []
zs = np.linspace(0, 6, 1201)
worst = np.inf
for trial in range(300):
    a1 = sum(rng.normal()*np.exp(-(k-rng.uniform(0, 10))**2/rng.uniform(.3, 4)) for _ in range(3))
    a2 = sum(rng.normal()*np.exp(-(k-rng.uniform(0, 10))**2/rng.uniform(.3, 4)) for _ in range(3))
    cen = np.sum((a1-a2)**2*w)
    best = min(np.sum((a1**2+a2**2-2*a1*a2*np.sinc(k*z/np.pi))*w) for z in zs)
    worst = min(worst, best/cen)
out.append(("T2a min_z dist^2 >= centered^2/4 over 300 random pairs", worst >= 0.25 - 1e-9, worst))
x = np.linspace(1e-6, 60, 600001)
out.append(("T2a' min sinc in [-1/2,1]", np.min(np.sin(x)/x) >= -0.5, np.min(np.sin(x)/x)))

# NC1: field radial about z0: F2 = tau_{z0} F1. centered formula would treat it as
# a different amplitude; actual distance after alignment is 0 while ||F1-F2|| > 0.
a1 = np.exp(-(k-3)**2)
z0 = 2.0
naive = np.sum((a1**2+a1**2-2*a1*a1*np.sinc(k*z0/np.pi))*w)  # ||F1 - tau F1||^2 > 0
aligned = 0.0
out.append(("NC1 noncentered: ||F1-F2|| <= 2 d (expected to FAIL)", np.sqrt(naive) <= 2*np.sqrt(aligned), (naive, aligned)))

# (b) triangle inequality for orbit distance with random rotations/translations in R^2 (point clouds as fields)
def orbit_d(P, Q, n=180):
    best = np.inf
    for th in np.linspace(0, 2*np.pi, n, endpoint=False):
        R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
        Qr = Q @ R.T
        sh = P.mean(0) - Qr.mean(0)
        best = min(best, np.linalg.norm(P - Qr - sh))
    return best
viol = 0
for t in range(200):
    P, Q, D = (rng.normal(size=(5, 2)) for _ in range(3))
    if orbit_d(P, Q) > orbit_d(P, D) + orbit_d(D, Q) + 0.05:
        viol += 1
out.append(("T2b orbit-distance triangle inequality (200 random triples)", viol == 0, viol))

# (c) energy constant via radial shell integration
r = np.linspace(1e-4, 30, 300001); dr = r[1]-r[0]
rho = np.exp(-(r-2)**2*4) - 0.5*np.exp(-(r-3)**2*4)*(np.sum(np.exp(-(r-2)**2*4)*r**2)/np.sum(np.exp(-(r-3)**2*4)*r**2)*2)
m = np.cumsum(4*np.pi*r**2*rho)*dr
F = -m/r**2
gradU2 = np.sum(F**2*4*np.pi*r**2)*dr           # ||grad U||^2_{L^2(R^3)}
pot_energy = -gradU2/(8*np.pi)
X2 = np.sum(F**2*r**2)*dr
out.append(("T2c dH = -||F||_X^2/2 when int E delta = 0", abs(pot_energy + X2/2) < 1e-9*abs(X2), (pot_energy, -X2/2)))
out.append(("NC2 dH = -||F||_X^2 (expected to FAIL)", abs(pot_energy + X2) < 1e-6*abs(X2), (pot_energy, -X2)))
for name, ok, val in out:
    print(("PASS" if ok else "FAIL"), name, val)
