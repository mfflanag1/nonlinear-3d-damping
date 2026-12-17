"""t03: winding / hole-removal step of folds Thm 14 ("Bounding the winding").

Chart: harmonic (q,p), i=|z|^2/2, theta=atan2(q,p) (area preserving, dq dp = dtheta di).
Launch graph i=j0(theta) with area label J (mean of j0 = J).

A. For closed curves inside the strip |i-j0|<=eta that make MANY full turns with back-tracking,
   check   oint (i-j0) dtheta = s * int (n - n0*1_launch) dz   (fixed global sign s)
   and the bound |oint (i-j0)dtheta| <= int_strip |n - n0*1_launch|; n-n0*1 = 0 off the strip.
   Negative control: without hole removal, int n dz misses the identity by |n0|*2*pi*J.
B. Lipschitz growth of winding: transport a non-circular launch oval by a twist flow
   (theta' = 1 + kappa*i) for time T; close subarcs by the action segment at the common angle;
   max |winding| over off-curve points must be <= Lip*T/(2*pi) + C0, and does grow ~ T
   (negative control against a T-independent bound).  Also check pointwise
   |d/dt arg(z_x - zeta)| <= Lip along trajectories.
"""
import numpy as np

rng = np.random.default_rng(3)
J = 0.5
ok_all = True


def report(name, ok, detail=""):
    global ok_all
    ok_all &= bool(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")


def j0(th):
    return J * (1 + 0.2 * np.cos(th) + 0.1 * np.sin(2 * th))


def to_plane(I, TH):
    rad = np.sqrt(2 * I)
    return rad * np.sin(TH) + 1j * rad * np.cos(TH)


def winding(curve, pts, chunk=2000):
    """winding numbers (counterclockwise) of closed polygon `curve` about points `pts`."""
    c = np.append(curve, curve[0])
    out = np.empty(len(pts))
    for k in range(0, len(pts), chunk):
        P = pts[k:k + chunk, None]
        d = c[None, :] - P
        ang = np.angle(d[:, 1:] / d[:, :-1])
        out[k:k + chunk] = ang.sum(axis=1) / (2 * np.pi)
    return out


# ---------------- A ----------------
eta = 0.02 * J
M = 40000
sgrid = np.linspace(0, 1, M, endpoint=False)
nth, ni = 600, 40
signs = []
for trial, (nturn, A, kw, mxi) in enumerate([(1, 0.0, 1, 3), (6, 0.5, 37, 11), (11, 0.9, 53, 17), (-4, 0.7, 29, 9)]):
    TH = 2 * np.pi * nturn * sgrid + A * np.sin(2 * np.pi * kw * sgrid)
    xi = 0.6 * np.sin(2 * np.pi * mxi * sgrid + 0.3) + 0.3 * np.cos(2 * np.pi * kw * sgrid) + 0.2 * np.cos(2 * np.pi * abs(nturn) * sgrid)
    I = j0(TH) + eta * xi
    z = to_plane(I, TH)
    # periodic trapezoid with analytic derivatives (spectrally accurate for the smooth curve)
    THp = 2 * np.pi * nturn + 2 * np.pi * kw * A * np.cos(2 * np.pi * kw * sgrid)
    xip = (0.6 * 2 * np.pi * mxi * np.cos(2 * np.pi * mxi * sgrid + 0.3) - 0.3 * 2 * np.pi * kw * np.sin(2 * np.pi * kw * sgrid)
           - 0.2 * 2 * np.pi * abs(nturn) * np.sin(2 * np.pi * abs(nturn) * sgrid))
    j0p = J * (-0.2 * np.sin(TH) + 0.2 * np.cos(2 * TH))
    Ip = j0p * THp + eta * xip
    lhs = np.mean((I - j0(TH)) * THp)
    rad = np.sqrt(2 * I)
    qp = Ip / rad * np.sin(TH) + rad * np.cos(TH) * THp
    oint_pdq = np.mean(rad * np.cos(TH) * qp)
    # strip integral in (theta,i) coordinates (area preserving): cell-centred grid over |i-j0|<=1.5 eta
    tg = (np.arange(nth) + 0.5) * 2 * np.pi / nth
    ug = (np.arange(ni) + 0.5) / ni * 3 - 1.5  # i = j0 + eta*u, u in [-1.5,1.5]
    TT, UU = np.meshgrid(tg, ug, indexing="ij")
    II = j0(TT) + eta * UU
    pts = to_plane(II, TT).ravel()
    n = np.rint(winding(z, pts)).reshape(TT.shape)
    n0 = np.rint(winding(z, np.array([0.0 + 0.0j]))[0])
    inside_launch = (UU < 0).astype(float)  # inside launch oval <=> i < j0(theta)
    dA = (2 * np.pi / nth) * (3 * eta / ni)
    integrand = n - n0 * inside_launch
    rhs = np.sum(integrand) * dA
    bound = np.sum(np.abs(integrand)) * dA
    # off-strip check: points well inside and well outside
    off_in = to_plane(j0(tg) - 5 * eta, tg); off_out = to_plane(j0(tg) + 5 * eta, tg)
    n_in = np.rint(winding(z, off_in)); n_out = np.rint(winding(z, off_out))
    off_ok = np.all(n_in - n0 == 0) and np.all(n_out == 0)
    area_signed = -oint_pdq  # = int n dz (Green), smooth curve
    rhs_exact = area_signed - n0 * 2 * np.pi * J
    s = np.sign(lhs * rhs_exact) if abs(rhs_exact) > 1e-12 else 0
    print(f'   curve {trial}: exact int(n - n0*1)dz = {rhs_exact:+.6e} ; grid value {rhs:+.6e}')
    signs.append(s)
    noremove = np.sum(n) * dA  # strip part only; hole part is n0 * (launch area) = n0*2*pi*J
    hole = n0 * 2 * np.pi * J
    print(f"   curve {trial}: turns={nturn:+d} n0={int(n0):+d} max|n|={int(np.max(np.abs(n)))} "
          f"lhs={lhs:+.6e} rhs={rhs:+.6e} bound={bound:.3e} off-strip zero={off_ok}")
    report(f"A{trial} identity |oint(i-j0)dth| = |int(n-n0 1)dz| (exact contour form)", abs(lhs + rhs_exact) < 1e-9 * max(abs(lhs), 1e-3), f'lhs={lhs:+.10e} -rhs={-rhs_exact:+.10e}')
    report(f"A{trial} bound |lhs| <= int_strip|n-n0 1| (grid, polygon M={M}) and n-n0 1 = 0 off strip", abs(lhs) <= bound * (1 + 5e-3) and off_ok and abs(rhs - rhs_exact) < 5e-3 * max(abs(rhs_exact), 1e-2), f'bound={bound:.4e} grid-vs-exact={abs(rhs-rhs_exact):.1e}')
    if n0 != 0:
        report(f"A{trial} negative control: without hole removal, int n dz differs from lhs by n0*2piJ", abs(abs(area_signed) - abs(lhs)) > 0.5 * abs(n0) * 2 * np.pi * J)
nz = [x for x in signs if x != 0]
report("A global sign consistent", len(set(nz)) == 1, f"sign={nz[0] if nz else 0:+.0f}  (orientation convention: theta increases clockwise)")

# ---------------- B ----------------
kappa = 6.0
th0 = np.linspace(0, 2 * np.pi, 4000, endpoint=False)
i0 = j0(th0)
Rmax = np.sqrt(2 * i0.max())
# vector field V(z) = u(|z|^2/2) * (p, -q) on z=q+ip ; Lipschitz constant on |z|<=Rmax:
# |DV| <= u + |z| * kappa*|z| = 1 + kappa*R^2/2 + kappa R^2
Lip = 1 + 1.5 * kappa * Rmax ** 2
maxw = {}
for T in (5.0, 10.0, 20.0, 40.0):
    thT = th0 + (1 + kappa * i0) * T
    zT = to_plane(i0, thT)
    # subarc from index 0 to index K, closed by the action segment at the common terminal angle
    worst = 0
    for K in (900, 2000, 3100, 3999):
        arc = zT[:K + 1]
        a_end = thT[K]
        # closing segment: from arc end, move in action at fixed angle to the action of a point at that angle on start's ray
        seg_i = np.linspace(i0[K], i0[0], 50)
        # rotate start angle to the same angle modulo 2pi for closure: use start's angle class
        seg = to_plane(seg_i, a_end)
        # then along the circle i=i0[0] back to the start (short arc, angle difference mod 2pi)
        dphi = ((thT[0] - a_end + np.pi) % (2 * np.pi)) - np.pi
        back = to_plane(np.full(50, i0[0]), a_end + np.linspace(0, dphi, 50))
        curve = np.concatenate([arc, seg[1:], back[1:-1]])
        g = np.linspace(-Rmax * 1.05, Rmax * 1.05, 121)
        GX, GY = np.meshgrid(g, g)
        pts = (GX + 1j * GY).ravel()
        dist = np.min(np.abs(pts[:, None] - curve[None, ::7]), axis=1)
        pts = pts[dist > 0.02]
        n = winding(curve, pts)
        worst = max(worst, int(np.max(np.abs(np.rint(n)))))
    maxw[T] = worst
    report(f"B winding at T={T:>4}: max|n|={worst} <= Lip*T/(2pi)+3 = {Lip*T/(2*np.pi)+3:.1f}", worst <= Lip * T / (2 * np.pi) + 3)
grow = maxw[40.0] >= 3 * max(maxw[5.0], 1) and maxw[40.0] >= 4
report("B negative control: winding is NOT bounded independently of T (grows with T)", grow, f"{maxw}")
# pointwise angular-speed bound
x_idx = rng.integers(0, len(th0), 200)
ts = np.linspace(0, 20, 2001)
zeta_i, zeta_th = 0.37, 1.1  # reference trajectory
ratios = []
for k in x_idx:
    zx = to_plane(i0[k], th0[k] + (1 + kappa * i0[k]) * ts)
    zz = to_plane(zeta_i, zeta_th + (1 + kappa * zeta_i) * ts)
    d = zx - zz
    dang = np.angle(d[1:] / d[:-1]) / (ts[1] - ts[0])
    ratios.append(np.max(np.abs(dang)))
report("B pointwise |d arg(z_x - zeta)/dt| <= Lip", max(ratios) <= Lip * 1.001, f"max={max(ratios):.3f} Lip={Lip:.3f}")
print("RESULT t03:", "ALL PASS" if ok_all else "SOME FAIL")
