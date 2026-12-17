"""Distinct rows with one frequency and exactly coincident inner turns.
Compare outgoing and incoming crossings of integrated full orbits with
a kernel obtained by independent travel-time quadrature in radius.
"""
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from orb import Model, torus


def experiment(k):
    model = Model(k, .008)
    a = .135
    n = 54
    freq = lambda c: 2*np.pi/model.period(a, c, True)[0]
    lam = n*freq(1.44)
    # Sample over the common crossing interval, avoiding both turns.
    r = np.linspace(.48, 1.04, 1025)
    r0 = r[len(r)//2]
    columns, shots = [], []
    coincident = []
    errors = []
    for j in (n-1, n, n+1):
        c = brentq(lambda z: j*freq(z)-lam, 1.16, 1.82)
        E, omega, _, theta, radius, _, _ = torus(model, a, c, 16384)
        ell = 2*E*a-model.B(a)
        assert E < model.e0 and c > max(r)**2 and abs(j*omega-lam) < 2e-9
        U = model.star.values(r)[0]
        w = np.sqrt(2*(E-U)-ell/r**2)
        tau = cumulative_simpson(1/w, x=r, initial=0)
        tau -= tau[len(r)//2]
        coincident.append(ell)
        t = theta/omega
        for part, sign in ((slice(0, 8193), 1), (slice(-1, 8191, -1), -1)):
            flight = CubicSpline(radius[part], t[part])
            # |dt/dr| gives the pushforward density independently of energy.
            observed = abs(flight(r, 1))*np.exp(1j*lam*(flight(r)-flight(r0)))
            formula = np.exp(sign*1j*lam*tau)/w
            errors.append(np.linalg.norm(observed-formula)/np.linalg.norm(observed))
            columns.append(formula)
            shots.append(observed)
    A, B = np.stack(columns, axis=1), np.stack(shots, axis=1)
    v = np.array([1+.7j, -.23j, -.72, .6+.4j, -.2, .93j])
    y = B@v
    recovered = np.linalg.lstsq(A, y, rcond=None)[0]
    rel = np.linalg.norm(recovered-v)/np.linalg.norm(v)
    one_leg = A[:, ::2]
    frozen = np.tile(A[:, 2:4], (1, 3))
    residual = lambda C: np.linalg.norm(y-C@np.linalg.lstsq(C, y, rcond=None)[0])/np.linalg.norm(y)
    print(f"k={k:.6f} frequency={lam:.5f} ell spread={np.ptp(coincident):.5f} "
          f"kernel err={max(errors):.2g} recovered={rel:.2g} cond={np.linalg.cond(A):.2f}")
    print(f"wrong: outgoing-only residual={residual(one_leg):.3f} frozen={residual(frozen):.3f}")
    assert max(errors) < 1.e-6 and rel < 2.e-5 and min(residual(one_leg), residual(frozen)) > .02
    assert np.linalg.matrix_rank(A) == 6 and np.linalg.matrix_rank(frozen) == 2
    # Keep exact frequency and vary inner turn. Two nearly equal rows.
    svals = []
    for shift in (.002, .0002, .00002):
        aa = a+shift
        cc = brentq(lambda z: 2*np.pi*n/model.period(aa, z, True)[0]-lam, 1.2, 1.7)
        E = model.Eder(aa, cc)[0]
        ell = 2*E*aa-model.B(aa)
        w = np.sqrt(2*(E-U)-ell/r**2)
        tau = cumulative_simpson(1/w, x=r, initial=0)
        tau -= tau[len(r)//2]
        near = np.column_stack([A[:, 2], np.exp(1j*lam*tau)/w])
        svals.append(1/np.linalg.cond(near))
    assert 70 < svals[0]/svals[2] < 130
    print("nearby pair relative minimum singular value", *(f"{z:.3g}" for z in svals))


for index in (np.sqrt(1.9), np.sqrt(5.3), np.sqrt(9.8)):
    experiment(index)
print("PASS full trajectory vs two-leg density, coincident pericenters, distinct rows, two controls")
