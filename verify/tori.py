"""Fixed-torus periods in two inverse label charts on T* T^3.

An action shear tends to an angular displacement with a corner. Ambient
C1 convergence fails. Integrate the Liouville form on two independently
parametrized images of the same loop. A momentum translation is symplectic
but has nonzero flux here, so it must fail the absolute period test.
This is an exact model of the limiting step, not a stellar dynamics solver.
"""
import numpy as np

eye = np.eye(3)
w = np.array([1., -2., 1.])
p0 = np.array([0.52, 0.36, -0.11])
q0 = np.array([0.17, 0.55, -0.09])
basis = np.array([[1., 0., 1.], [0., 1., -1.], [0., 0., 1.]])
flux = np.array([0.043, -0.073, 0.031])
omega = np.block([[0*eye, eye], [-eye, 0*eye]])


def chart(q, p, eta, side, shift=False):
    # Cotangent lift followed by two exact shears. Row vectors.
    a = eye if side == 0 else basis
    Q = q @ a.T
    P = p @ np.linalg.inv(a)
    d = P[0] - p0[0]
    Q = Q.copy()
    Q[..., 0] += (-1)**side * np.hypot(d, eta)
    P = P + .22 * np.cos(Q @ w)[..., None]*w
    if shift:
        P = P + flux
    return np.concatenate((Q, P), axis=-1)


def jac(y, eta, side, shift=False):
    def fn(z):
        return chart(z[:3], z[3:], eta, side, shift)
    h = 1.e-6
    return np.column_stack([(fn(y+h*v)-fn(y-h*v))/(2*h) for v in np.eye(6)])


def periods(eta, direction, shift=False):
    # Angles are lifted to R^3 along the path. Chord quadrature is
    # evaluated in physical coordinates only.
    t = np.linspace(0., 2*np.pi, 2049)[:, None]
    q = q0 + t*direction + .16*np.sin(t*2)*w
    zminus = chart(q, p0, eta, 0, shift)
    qplus = (q+2*eta*eye[0]) @ np.linalg.inv(basis).T
    zplus = chart(qplus, p0 @ basis, eta, 1)
    def chords(z):
        return np.sum(np.diff(z[:, :3], axis=0) *
                      (z[1:, 3:] + z[:-1, 3:])) / (4*np.pi)
    def integrate(z):
        # Check second-order convergence before Richardson extrapolation.
        fine, mid, coarse = (chords(z[::s]) for s in (1, 2, 4))
        if abs(fine-mid) > 1.e-9:
            assert 3.99 < (mid-coarse)/(fine-mid) < 4.01
        return (4*fine-mid)/3
    return integrate(zminus), integrate(zplus), np.max(abs(zminus-zplus))


for eta in (.02, .0002, .000002, 0.):
    rows = np.array([periods(eta, d) for d in eye])
    err = np.max(abs(rows[:, :2] - p0[:, None]))
    assert err < 1.e-9 and rows[:, 2].max() < 1.e-12
    bad = np.array([periods(eta, d, True)[0] for d in eye])
    assert np.min(abs(bad-p0)) > .03
    print("eta %.1e  period error %.2e  shifted discrepancy %.3f" %
          (eta, err, np.max(abs(bad-p0))))

# A separate symplectic test cannot detect this control.
for shift in (False, True):
    z = np.r_[q0, p0+.05*eye[0]]
    d = jac(z, .001, 0, shift)
    assert np.linalg.norm(d.T @ omega @ d - omega) < 2.e-8

# At the corner only differentiate in angle variables. A genuine jump in
# the limiting transverse difference quotients survives on smaller scales.
for h in (1.e-3, 1.e-5, 1.e-7):
    def along(u):
        return chart(q0, p0 + u*eye[0], 0., 0)
    jump = (along(h) + along(-h) - 2*along(0.)) / h
    assert abs(jump[0]-2.) < 1.e-7
    tangents = np.column_stack([(chart(q0+h*v, p0, 0., 0)
                                 - chart(q0-h*v, p0, 0., 0))/(2*h) for v in eye])
    assert np.linalg.svd(tangents, compute_uv=False)[-1] > .99
print("PASS fixed-loop periods and tangential rank. Symplectic flux control rejected.")
