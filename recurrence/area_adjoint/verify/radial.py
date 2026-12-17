"""Adapted from fixed_angle/verify/stellar.py, hash in notes/START.sha256.
Add passive observation rows to the polarized response. No observer data
enters the tuning, flow, or launch. The original test() comes from maps.
"""
import numpy as np
from numpy import pi
from scipy.special import lpmv, gammaln
from functools import lru_cache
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


def assemble(k, cells, order, quadrature=3):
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

    def form(l):
        L = grad+l*(l+1)*ang
        L[-1,-1] += (l+1)*R
        return (L-loc)/eval_legendre(l,0.)**2+pol
    B2,B4=form(2),form(4)
    # Two narrow populations sampled in the circular radius and
    # j / j_c(E). The measures below already include the action volume.
    def population(r0):
        assert quadrature%2==1
        nodes,weights=gauss(quadrature,-1.,1.)
        weights*=np.exp(-1/(1-nodes**2))
        weights/=weights.sum()
        tests=[]
        for u,wu in zip(nodes,weights):
            rc=r0*(1+.015*u)
            E=U(rc)+rc*U(rc,1)/2
            jc=np.sqrt(rc**3*U(rc,1))
            for v,wv in zip(nodes,weights):
                j=jc*(.997+.002*v)
                r,pr,_=orbit(U,R,E,j,rc,angles)
                tests.append((hats(grid,r,pr),wu*wv,j*j))
        return tuple(np.stack(q) for q in zip(*tests))
    r0=.265
    t1,p1,J1=population(r0)

    t2,p2,J2=population(2*r0)
    t3,p3,J3=population(6*r0)
    av=np.vstack([t1,t2,t3])
    J=np.r_[J1,J2,J3]
    dirs=np.kron(np.eye(3),p1).T
    M=J@dirs
    def weights(a):
        return dirs@np.array([-1,2*a,(M[0]-2*a*M[1])/M[2]])
    def tuning(a):
        s=eigh(av.T@(weights(a)[:,None]*av),B2,eigvals_only=True)
        return s[-1]+s[0]

    a=brentq(tuning,.5,1.5,xtol=1e-14)
    b=weights(a)
    spectrum,V=eigh(av.T@(b[:,None]*av),B2)
    lam=spectrum[-1]
    x,y=(av@V[:,[-1,0]]).T
    center=(quadrature**2)//2
    x=x*np.sqrt(J[center])/x[center+quadrature**2]
    y=y*np.sqrt(J[center])/y[center]
    assert abs(J@b)<1e-14 and abs(spectrum[0]+lam)<1e-12
    assert np.linalg.matrix_rank(np.array([x*x,y*y,J])@dirs)==3
    @lru_cache(None)
    def K(l):
        return av@solve(form(l),av.T,assume_a="pos")
    assert np.max(abs(K(2)@(b*x)-lam*x))<1e-12
    assert np.max(abs(K(2)@(b*y)+lam*y))<1e-12
    assert np.linalg.norm(av@solve(B2-pol,av.T,assume_a="pos")-K(2))>1e-5
    ratio=max(l*max(abs(np.linalg.eigvals(K(l)*b)))/(2*lam) for l in range(4,22,2))
    assert ratio<.92
    print(f"k={k} grid={cells} mass error {masserr:.3e} |lambda|={lam:.8f} "
          f"ratio through l=20 {ratio:.5f}")
    def observers(points):
        rows,js=[],[]
        for u,v in points:
            assert -1<u<1 and -1<v<1
            rc=r0*(1+.015*u)
            en=U(rc)+rc*U(rc,1)/2
            jr=np.sqrt(rc**3*U(rc,1))*(.997+.002*v)
            rr,pr,_=orbit(U,R,en,jr,rc,angles)
            rows.append(hats(grid,rr,pr))
            js.append(jr)
        @lru_cache(None)
        def obs(l):
            return np.array(rows)@solve(form(l),av.T,assume_a="pos")
        return obs,np.array(js)
    K.observers=observers
    return K,b,np.sqrt(J),lam,x,y,dirs
