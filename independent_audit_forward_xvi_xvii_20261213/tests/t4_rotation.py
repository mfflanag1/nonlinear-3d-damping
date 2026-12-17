"""T4. XVII eq. (23) and the distance D_q, by direct optimisation over SO(3).

Degree-two harmonics are realised as real symmetric traceless 3x3 matrices
with <A,B> = tr(AB)/2 and S.A = S A S^T; e1 = diag(1,-1,0), e2 = offdiag(1,2)
are orthonormal harmonics of order two.  Radial vectors are complex vectors
in C^d with the real inner product Re<u,v> and bilinear form [u,v] = sum u_i v_i.
Nothing from the manuscript's Wigner computation is used.

Controls that must fail: (i) the formula without the reflected term |[u,v]|;
(ii) the formula with the sum instead of the maximum.
"""
import sys
import numpy as np
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation

rng = np.random.default_rng(20261213)
fails = 0
E1 = np.diag([1.0, -1.0, 0.0])
E2 = np.array([[0.0, 1, 0], [1, 0, 0], [0, 0, 0]])


def check(name, ok, detail=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + ("  " + detail if detail else ""))
    if not ok:
        fails += 1


def C(u):
    """Re(u (x) Y), Y = (e1 + i e2)/sqrt2, as an array (d,3,3)."""
    return (u.real[:, None, None] * E1 - u.imag[:, None, None] * E2) / np.sqrt(2)


def ip(A, B):
    return 0.5 * np.einsum("dij,dji->", A, B)


def sup_rot(A, B, starts=60):
    def f(rv):
        S = Rotation.from_rotvec(rv).as_matrix()
        return -ip(A, np.einsum("ab,dbc,ec->dae", S, B, S))
    best = -np.inf
    for _ in range(starts):
        r = minimize(f, Rotation.random(random_state=rng).as_rotvec(), method="BFGS",
                     options=dict(gtol=1e-11))
        best = max(best, -r.fun)
    return best


def bil(u, v):
    return np.sum(u * v)


err = errc1 = errc2 = 0.0
ncase = 40
for case in range(ncase):
    d = int(rng.integers(1, 5))
    u = rng.normal(size=d) + 1j * rng.normal(size=d)
    v = rng.normal(size=d) + 1j * rng.normal(size=d)
    if case % 4 == 0:      # make the reflected term dominate
        v = np.conj(u) * np.exp(1j * rng.uniform(0, 6.28)) + 0.2 * v
    num = sup_rot(C(u), C(v))
    a, b = abs(bil(np.conj(u), v)), abs(bil(u, v))
    err = max(err, abs(num - 0.5 * max(a, b)))
    errc1 = max(errc1, abs(num - 0.5 * a))
    errc2 = max(errc2, abs(num - 0.5 * (a + b)))
check("(23) sup over SO(3) equals max(|[ubar,v]|,|[u,v]|)/2", err < 1e-7, f"max error {err:.2e} over {ncase} cases")
check("control: formula without the reflected term is rejected", errc1 > 1e-2, f"max error {errc1:.3f}")
check("control: sum instead of maximum is rejected", errc2 > 1e-2, f"max error {errc2:.3f}")

# norms and D_q for B(phi) = C_{v1}(phi) + C_{v2}(0)
derr = 0.0
dmin_sq = []
for q in (0.0, 0.3, 0.7, 1.0):
    a, b = np.sqrt((1 + q) / 2), np.sqrt((1 - q) / 2)
    v1 = np.array([a, 1j * b, 0, 0])
    v2 = np.array([0, 0, a, 1j * b])
    assert abs(bil(v1, v1) - q) < 1e-14 and abs(bil(v1, v2)) < 1e-14 and abs(np.vdot(v1, v2)) < 1e-14
    B = lambda phi: C(np.exp(1j * phi) * v1) + C(v2)
    nrm = np.sqrt(ip(B(0.3), B(0.3)))
    for phi, psi in ((0.0, np.pi), (0.4, 2.0), (1.0, -2.5), (2.2, 2.9), (0.0, 0.0)):
        s = sup_rot(B(phi), B(psi), starts=40)
        d2 = ip(B(phi), B(phi)) + ip(B(psi), B(psi)) - 2 * s
        pred = 2 - 2 * max(abs(np.cos((phi - psi) / 2)), q * abs(np.cos((phi + psi) / 2)))
        derr = max(derr, abs(d2 - pred))
        if (phi, psi) == (0.0, np.pi):
            dmin_sq.append(d2)
    print(f"q={q}: ||B|| = {nrm:.12f}")
check("D_q(phi,psi)^2 matches the rotation-orbit distance", derr < 1e-7, f"max error {derr:.2e}")
check("distance at phases 0 and pi is sqrt 2 for every q", max(abs(np.array(dmin_sq) - 2)) < 1e-7,
      "squared distances " + np.array2string(np.array(dmin_sq), precision=9))

# improper rotations act on quadrupole forces exactly as proper ones
S = Rotation.random(random_state=rng).as_matrix()
A = C(rng.normal(size=3) + 1j * rng.normal(size=3))
d_ref = np.abs(np.einsum("ab,dbc,ec->dae", -S, A, -S) - np.einsum("ab,dbc,ec->dae", S, A, S)).max()
check("reflections add nothing on degree two", d_ref == 0.0)
# rotation average of the inner product is zero (largest possible minimum distance)
avg = np.mean([ip(A, np.einsum("ab,dbc,ec->dae", R, A, R))
               for R in Rotation.random(20000, random_state=rng).as_matrix()])
check("rotation average of <A,SA> vanishes", abs(avg) < 0.02 * ip(A, A), f"{avg/ip(A,A):+.4f} of |A|^2")
print("FAILURES", fails)
sys.exit(1 if fails else 0)
