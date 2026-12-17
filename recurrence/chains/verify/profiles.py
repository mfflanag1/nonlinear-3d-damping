"""Tune two opposite speeds at different degrees, measure the
inner overlap and test the low-j projections of a second pair.
The assembly through masserr adapts the previous response.py.
No finite mesh is a certification of the continuous operator.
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

    def form(l):
        L = grad+l*(l+1)*ang
        L[-1,-1] += (l+1)*R
        return (L-loc)/eval_legendre(l,0.)**2+pol
    B2,B4=form(2),form(4)
    # Two narrow populations sampled in the circular radius and
    # j / j_c(E). The measures below already include the action volume.
    def population(r0):
        nodes,weights=gauss(5,-1.,1.)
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
    def data(L):
        t2,p2,J2=population(L*r0)
        av=np.vstack((t1,t2))
        weights=np.r_[-p1,p2*((J1@p1)/(J2@p2))]
        assert abs(weights@np.r_[J1,J2])<1.e-14
        assert abs(weights@np.sqrt(np.r_[J1,J2]))>1.e-5
        return av.T@(weights[:,None]*av)
    def pair(L, report=False):
        D=data(L)
        u,x=eigh(D,B2,subset_by_index=[cells-1,cells-1])
        v,y=eigh(D,B4,subset_by_index=[0,0])
        if report:
            inner=abs((t1@x)*(t1@y))
            check=max(np.linalg.norm(D@x-u*(B2@x)),np.linalg.norm(D@y-v*(B4@y)))
            assert check<1.e-10 and np.min(inner)>1.e-5
            wrong=eigh(D,B2,eigvals_only=True,subset_by_index=[0,0])[0]
            assert abs(wrong/v[0]-1)>.10
            print(f"  mixed L={L:.6f} rates {u[0]:+.6f} {v[0]:+.6f} min inner product {inner.min():.3e}")
        return -v[0]/u[0]-1
    left,right=pair(1.12),pair(2.25)
    assert left<-.01 and right>.01
    root=brentq(pair,1.12,2.25,xtol=1.e-11)
    print(f"k={k} cells={cells} signed ratio errors {left:+.5f} {right:+.5f}")
    assert abs(pair(root,True))<1.e-8
    # Use degree two twice, reverse the weights, and directly
    # average both eigenvectors on near-radial orbits.
    spectrum,modes=eigh(-data(3.),B2)
    rate=abs(spectrum[0]/spectrum[-1])
    assert 1.e-4<rate<.03
    V=modes[:,[-1,0]]
    observations=[]
    for turn in [1.85,2.,2.15]:
        E=U(turn*r0)
        rc=circular(U,R,E)
        jc=np.sqrt(rc**3*U(rc,1))
        vals=[]
        for frac in [3.e-4,1.e-3]:
            r,pr,_=orbit(U,R,E,jc*frac,rc,gauss(256,0.,pi))
            vals.append(hats(grid,r,pr)@V)
        assert max(abs(vals[0]/vals[1]-1))<.005
        observations.append(abs(vals[0][1]/vals[0][0]))
    low=min(observations)
    assert low>.005 and rate*max(observations)<.02
    print(f"  two quadrupoles speed ratio {rate:.7f} near-radial |y/x| {low:.6f} to {max(observations):.6f}")
    # A third population balances spin while the first two set
    # the speeds within degree two.
    t2,p2,J2=population(2*r0)
    t3,p3,J3=population(6*r0)
    m1,m2,m3=J1@p1,J2@p2,J3@p3
    B1=t1.T@(p1[:,None]*t1)
    BX=t2.T@(p2[:,None]*t2)
    BY=t3.T@(p3[:,None]*t3)
    Bprime=2*BX-2*m2/m3*BY
    def same(a,show=False):
        scale=(m1-2*a*m2)/m3
        assert abs(-m1+2*a*m2+scale*m3)<1.e-13
        D=-B1+2*a*BX+scale*BY
        p,x=eigh(D,B2,subset_by_index=[cells-1,cells-1])
        n,y=eigh(D,B2,subset_by_index=[0,0])
        ratio=-p[0]/n[0]
        if show:
            direct=ratio*((x.T@Bprime@x).item()/p[0]-(y.T@Bprime@y).item()/n[0])
            fd=(same(a+1.e-5)-same(a-1.e-5))/(2.e-5)
            assert abs(direct-fd)<1.e-6 and direct>.1
            assert abs(-m1+2*a*m2)>.0001
            assert np.min(abs((t1@x)*(t1@y)))>1.e-6
            print(f"  degree two ratio {ratio:.6f} a={a:.6f} derivative {direct:.5f} missing spin-balancer fails")
        return ratio

    def quartic(a):
        # Discrete T_r T_r^* b in degree four, with all three
        # finite-width packets and the full radial form.
        scale=(m1-2*a*m2)/m3
        av=np.vstack([t1,t2,t3])
        signed=np.r_[-p1,2*a*p2,scale*p3]
        J=np.r_[J1,J2,J3]
        D=av.T@(signed[:,None]*av)
        spec,vec=eigh(D,B2)
        lam=spec[-1]
        assert abs(spec[0]+lam)<1.e-9
        x,y=(av@vec[:,[-1,0]]).T
        first=len(t1)//2
        second=len(t1)+first
        x=x/x[second]
        y=y/y[first]
        C4=(av@solve(B4,av.T,assume_a="pos"))*signed[None,:]
        assert max(abs(np.linalg.eigvals(C4)))/lam<.55
        d=x*y*J[first]/J
        ident=lam*np.eye(len(d))
        def jp(u):
            return solve(C4+ident,lam*u)
        def jm(u):
            return solve(C4-ident,lam*u)
        P=-x*jp(d*x)+.5*d*x*x
        Q=-y*jm(d*y)-.5*d*y*y
        S=2*x*jp(d*y)+2*y*jm(d*x)
        ratio=S[second]/S[first]
        signed=np.array([P[second]-ratio*P[first],Q[second]-ratio*Q[first]])
        print(f"  fourth-order elimination {signed[0]:+.7f} {signed[1]:+.7f}")
        assert max(signed)<-1.e-6
        assert abs(S[second]-ratio*S[first])<1.e-13
        assert abs(S[second]+ratio*S[first])>1.e-6

    for goal in [1.,2.]:
        a=brentq(lambda a:same(a)-goal,.18,3.6,xtol=1.e-11)
        assert abs(same(a,True)-goal)<1.e-8
        if goal==1.:
            quartic(a)
    return np.array([root,rate,low])

if __name__=="__main__":
    for k in [1.5,2.25]:
        a=assemble(k,212,36)
        b=assemble(k,338,48)
        change=max(abs(a/b-1))
        print(f"  largest relative mesh change {change:.2e}")
        assert change<.13
    print("PASS spin, stellar tuning, active overlap, low-j averages and wrong degree control")
