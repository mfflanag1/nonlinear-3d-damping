"""Quadratic-form diagnostic. Assemble the radial problem from particle
quadrature and a vacuum boundary. No spectral gap is inferred from a mesh.
"""
import numpy as np
from numpy import pi
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh, solve
from scipy.optimize import brentq
from scipy.special import roots_legendre, eval_legendre, beta


def gauss(count, lo=0., hi=1.):
    x, w = roots_legendre(count)
    return lo+(hi-lo)*(x+1)/2, w*((hi-lo)/2)


def star(k):
    # Gauge U(0)=0, cutoff one. 4 pi rho = (1-U)^(k+3/2).
    r0, n = 1.e-6, k+1.5
    def surface(r, y):
        return y[0]-1
    surface.terminal = True
    sol = solve_ivp(lambda r, y: (y[1], max(0., 1-y[0])**n-2*y[1]/r),
                    (r0, 70.), (r0*r0/6, r0/3), method='DOP853',
                    dense_output=True, rtol=4.e-14, atol=1.e-16,
                    events=surface, max_step=.04)
    assert sol.status == 1
    R = sol.t[-1]
    r = np.linspace(0., R, 36001)
    U = CubicSpline(r, np.r_[0., sol.sol(r[1:])[0]], bc_type=((1, 0.), (1, sol.y[1,-1])))
    return U, R


def circular(U, R, E):
    return brentq(lambda x: U(x)+x*U(x,1)/2-E, 0., R, xtol=1.e-14)


def orbit(U, R, E, j, rc, angles):
    def turn(r):
        return 2*(E-U(r))*r*r-j*j
    left = brentq(turn, 0., rc, xtol=1.e-14)
    right = brentq(turn, rc, R, xtol=1.e-14)
    u, w = angles
    r = left+(right-left)*(1-np.cos(u))/2
    raw = (right-left)*np.sin(u)*w*r/np.sqrt(turn(r))
    return r, raw/raw.sum(), raw.sum()


def hats(grid, r, weights):
    i = np.searchsorted(grid, r)-1
    f = (r-grid[i])/(grid[i+1]-grid[i])
    return (np.bincount(i, (1-f)*weights, len(grid))+
            np.bincount(i+1, f*weights, len(grid)))[1:]


def assemble(k, cells, order):
    U, R = star(k)
    grid = R*np.linspace(0., 1., cells+1)**1.45
    # Integrate the three terms L_radial, L_angular and local screening.
    a = np.zeros((3, cells+1, cells+1))
    i = np.arange(cells)
    h = np.diff(grid)
    n = k+1.5
    for x, w in zip(*gauss(8)):
        r = grid[:-1]+x*h
        P = n*np.maximum(0, 1-U(r))**(n-1)
        for u in (0, 1):
            for v in (0, 1):
                H = (x if u else 1-x)*(x if v else 1-x)
                a[:,i+u,i+v] += np.array([(-1)**(u+v)*r*r/h, H*h, H*h*P*r*r])*w
    grad, ang, loc = a[:,1:,1:]
    # Independent occupation quadrature for the nonlocal polarization.
    angles = gauss(96, 0., pi)
    egr, ew = gauss(order)
    fgr, fw = gauss(order)
    av, weight, jj, ee, ff = [], [], [], [], []
    for E, we in zip(egr, ew):
        rc = circular(U, R, E)
        jc = np.sqrt(rc**3*U(rc,1))
        for frac, wf in zip(fgr, fw):
            j = jc*frac
            r, pr, T = orbit(U, R, E, j, rc, angles)
            av.append(hats(grid, r, pr))
            weight.append(8*pi**2*j*T*jc*we*wf)
            jj.append(j)
            ee.append(E)
            ff.append(frac)
    T, nu, j, E, frac = map(np.array, (av, weight, jj, ee, ff))
    pd = k*(1-E)**(k-1)/(16*pi*pi*np.sqrt(2)*beta(1.5,k+1))
    pol = T.T@((pd*nu)[:,None]*T)
    mass = nu@pd
    req = np.ones(cells)@loc@np.ones(cells)
    masserr = abs(mass/req-1)
    assert masserr < .004 and abs(mass/(req*2)-1) > .49
    def cut(x):
        a = np.maximum(1.e-6, 1-x*x)
        return np.exp(1-1/a)
    radial = cut((frac-.88)/.11)
    a1 = radial*cut((E-.115)/.064)
    a2 = radial*cut((E-.51)/.106)
    b = a1/(nu@a1)-a2*((nu*j**2)@a1)/(((nu*j**2)@a2)*(nu@a1))
    spin = abs((nu*j**2)@b)
    assert spin < 1.e-12 and abs((nu*j**2)@np.abs(b)) > 1.e-3
    D = T.T@((nu*b)[:,None]*T)
    def problem(l):
        L = grad+l*(l+1)*ang
        L[-1,-1] += (l+1)*R
        B = (L-loc)/eval_legendre(l,0.)**2+pol
        roots, modes = eigh(D, B)
        return B, roots, modes
    B, roots, modes = problem(2)
    lm, lp = roots[0], roots[-1]
    assert lm < 0 < lp
    V = modes[:,[-1,0]]
    assert np.max(np.abs(V.T@B@V-np.eye(2))) < 1.e-9
    # Compare adjoint response with independently solved launch sources.
    actual = solve(B, T.T@((nu*b)[:,None]*(T@V)), assume_a="pos")
    rel = np.linalg.norm(actual-V*[lp,lm],axis=0)/np.linalg.norm(actual,axis=0)
    assert max(rel) < 1.e-8
    # Two independent smooth changes of the stream that do not change spin.
    a3 = radial*cut((E-.275)/.1)
    dirs = np.stack([b,(a3-a2*((nu*j**2)@a3)/((nu*j**2)@a2))/(nu@a3)])
    assert np.linalg.norm(dirs@(nu*j**2)) < 1.e-12
    jac = ((T@V)**2).T@(dirs*nu).T
    rows = []
    for d in dirs:
        H = T.T@((nu*d)[:,None]*T)
        h = 1.e-5
        fd = (eigh(D+h*H,B,eigvals_only=True)-eigh(D-h*H,B,eigvals_only=True))/(2*h)
        rows.append(fd[[-1,0]])
    fd = np.array(rows).T
    determinant=np.linalg.det(jac)
    assert abs(determinant) > 1.e-5
    assert abs(np.linalg.det(np.stack((jac[:,0],2*jac[:,0])))) < 1.e-15
    discrepancy = np.linalg.norm(fd-jac)/np.linalg.norm(jac)
    assert discrepancy < 2.e-6
    print(f"  fixed-plane controls det {determinant:+.3e} derivative error {discrepancy:.2e}")
    no_pol = eigh(D,B-pol,eigvals_only=True)
    assert abs(no_pol[-1]/lp-1)>1.e-5
    t = pi/(2*(lp-lm))
    alpha = lp*t
    ds = []
    for l in (2,4,6,8):
        vals = roots[1:-1] if l==2 else problem(l)[1]
        if l>2:
            assert lm < vals[0] and vals[-1] < lp
        for m in range(2,l+1,2):
            ds.append(abs(np.sin(m*(t*vals-alpha))).min())
    # Measured determinant test. Linear dependence is a negative control.
    r = grid[1:]
    J = r**3*U(r,1)
    Jp = r**3*(U(r,2)+3*U(r,1)/r)
    H = 3*Jp/r
    def independence(u,w):
        up, wp = np.gradient(u,r),np.gradient(w,r)
        def fun(v,vp):
            return J*vp**2+H*v**2-Jp*v*vp
        C = np.stack([(u*wp-w*up)**2,fun(u,up),fun(w,wp),J*H-Jp**2/4],axis=1)
        C = C[(r>.22)&(r<1.95)]
        C /= np.maximum(1.e-25,np.linalg.norm(C,axis=0))
        return np.linalg.svd(C,compute_uv=False)[-1]
    sv = independence(V[:,0],V[:,1])
    assert sv>1.e-4 and independence(V[:,0],V[:,0])<1.e-12
    print(f"k {k:.2f} cells {cells} actions {len(E)} normalization error {masserr:.2e}")
    print(f"  extremes {lp:+.6f} {lm:+.6f}  spin {spin:.2e}  rank statistic {sv:.4f}")
    print(f"  min remaining sine through 8 {min(ds):.2e}  missing-polarization bias {no_pol[-1]/lp-1:.3e}")
    return np.array([lp,lm])


if __name__=="__main__":
    for index in (1.5, 2.25):
        lo = assemble(index, 148, 36)
        hi = assemble(index, 224, 56)
        shift = max(abs(lo/hi-1))
        print(f"  relative two-grid change {shift:.3e}")
        assert shift < .12
    print("PASS stellar quadrature and falsifying controls")
