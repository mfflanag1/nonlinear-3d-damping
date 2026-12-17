"""Projected detuning system on a Lane-Emden star.

Assembly of the polarized radial matrices adapts chains/profiles.py.
The independent calculation works in the rotating equation BEFORE
the time-dependent pullback. Only time indices feeding the static
quartic equations and the two resonant projections are required.
A discretization of three patches is not a genericity certificate.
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
        nodes,weights=gauss(2,-1.,1.)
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
    x=x*np.sqrt(J[0])/max(abs(x))
    y=y*np.sqrt(J[0])/max(abs(y))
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
    return K,b,np.sqrt(J),lam,x,y,dirs


def test(star_data, L, delta_ratio, launches=False):
    K,b,j,lam,x,y,dirs=star_data
    delta=delta_ratio*lam
    z,w=gauss(36,-1.,1.)
    w/=2
    g=1-z*z
    gp=-2*z
    h=g*gp
    hp=6*z*z-2
    count=len(j)
    # column 0 = actual forcing. Next three columns are spin/tuning.
    # Each retained positive static harmonic gets one block per action.
    keys=[(m,l) for m in range(4,L+1,4) for l in range(m+1,L+1,2)]
    cols=4+len(keys)*count
    zeros=np.zeros((len(z),count,cols))
    @lru_cache(None)
    def Y(l,m):
        a=np.exp(.5*(np.log(2*l+1)+gammaln(l-m+1)-gammaln(l+m+1)))
        val=a*lpmv(m,l,z)
        der=(a*(l+m)*lpmv(m,l-1,z)-l*z*val)/g
        assert abs(w@(val*val)-1)<1.e-12
        return val[:,None,None],der[:,None,None]
    def proj(A,l,m):
        return np.einsum('z,zac->ac',w*Y(l,m)[0][:,0,0],A)
    def field(op,x):
        return (op@x)
    order=range(4,L+1,4)
    Z={0:(zeros.copy(),zeros.copy())}
    Z[0][0][:,:,1:4]=z[:,None,None]*(j[:,None]*dirs)
    Z[0][1][:,:,1:4]=j[:,None]*dirs
    for idx,(m,l) in enumerate(keys):
        if m not in Z:
            Z[m]=(zeros.copy(),zeros.copy())
        sl=slice(4+idx*count,4+(idx+1)*count)
        for k in [0,1]:
            Z[m][k][:,:,sl]=Y(l,m)[k]*np.eye(count)
    # Residual divided by i. The bracket of (a,az) with (c,cz)
    # is (p a cz - r az c)/j for orders p,r.
    def bracket(p,a,r,c):
        return (p*a[0]*c[1]-r*a[1]*c[0])/j[:,None]
    def wave(t,field=False):
        amp=(x if t==1 else y)/2
        amp=amp*(-t*lam if field else b)
        return tuple(u[:,None,None]*amp[:,None] for u in [g,gp])
    residual={m:-m*delta*Z[m][0] for m in order}
    cubic={}
    solvability=[]
    for p in range(2,L+3,4):
        for n in [-1,1]:
            rhs=zeros.copy()
            rhs[:,:,0]=delta*p*wave(n)[0][:,:,0] if p==2 else 0.
            for r in [2,-2]:
                if p-r in Z:
                    rhs-=bracket(p-r,Z[p-r],r,wave(n*r//2,True))
            if p==2:
                # B has n=2,-2 so only the wave with index -n contributes.
                bz=hp[:,None]*b*x*y/(2*j)
                rhs[:,:,0]+=2*bz*wave(-n,True)[0][:,:,0]/j
            H,Hd,AH,AHd=[zeros.copy() for _ in range(4)]
            for l in range(p,L+2,2):
                M=p*b[:,None]*K(l)-2*lam*n*np.eye(count)
                v=proj(rhs,l,p)
                if l==2:
                    left=x if n==1 else y
                    row=left/(left@(b*left))
                    solvability.append(row@v)
                    P=np.outer(b*left,row)
                    v-=P@v
                    M=M+P
                u=solve(M,v)
                if launches:
                    cubic[p,l]=cubic.get((p,l),0.)+u
                au=-field(K(l),u)
                val,der=Y(l,p)
                H+=val*u
                Hd+=der*u
                AH+=val*au
                AHd+=der*au
            for r in [2,-2]:
                if p+r in residual:
                    residual[p+r]+=bracket(p,(H,Hd),r,wave(-n*r//2,True))
                    residual[p+r]+=bracket(r,wave(-n*r//2),p,(AH,AHd))
    spin=np.zeros(cols)
    spin[1:4]=j**2@dirs
    rows=np.vstack([spin,*solvability])
    layer=np.vstack([proj(residual[m],l,m)/m for m,l in keys])
    # A zonal dipole cannot affect the static nonzonal residual.
    assert np.linalg.norm(layer[:,1:4])<2.e-12
    D=layer[:,4:]
    Id=np.eye(len(D))
    inv_ratio=np.linalg.norm(D+delta*Id,ord=2)/abs(delta)
    assert inv_ratio<.9
    u=solve(D,-layer[:,0])
    d=solve(rows[:,1:4],-rows[:,0]-rows[:,4:]@u)
    answer=np.r_[1.,d,u]
    both=np.vstack([rows,layer])
    err=np.linalg.norm(both@answer)
    wrong=np.linalg.norm(layer@answer+2*delta*u)
    frozen=np.linalg.norm(layer[:,0])
    spin_miss=abs(spin[1:3]@solve(rows[1:,1:3],-rows[1:,0]-rows[1:,4:]@u))
    tail=np.vstack([proj(residual[m],l,m)/m for m in range(4,L+1,4)
                    for l in (L+2,L+4)])@answer
    assert frozen>1.e-9 and wrong>frozen and err<1.e-11 and spin_miss>1.e-5
    print(f" L={L:2d} delta/lambda={delta_ratio:.0f} norm ratio {inv_ratio:.4f} "
          f"residual {err:.2e} no U {frozen:.3e} wrong drift {wrong:.3e} "
          f"spin miss {spin_miss:.2e} outer rows {np.linalg.norm(tail):.2e}")
    if launches:
        # Include n=+/-3 only for evaluating the cubic launch. Both
        # are off resonance, since the wave speeds are extremal.
        for n in [-3,3]:
            side=2*(hp[:,None]*b*x*y/(2*j))*wave(n//3,True)[0][:,:,0]/j
            for l in [2,4]:
                v=proj(side[:,:,None],l,2)
                cubic[2,l][:,0]+=solve(2*b[:,None]*K(l)-2*n*lam*np.eye(count),v[:,0])
        def initial(answer):
            z2={(0,1):(dirs@answer[1:4])*j/np.sqrt(3.)}
            for l in [1,3]:
                z2[0,l]=z2.get((0,l),0.)+np.dot(w*h,Y(l,0)[0][:,0,0])*b*x*y/j
            for idx,key in enumerate(keys):
                z2[key]=answer[4+idx*count:4+(idx+1)*count]
            v3={key:arr@answer for key,arr in cubic.items()}
            return z2,v3
        zonal=np.zeros_like(answer)
        zonal[0]=1.
        zonal[1:4]=solve(rows[:,1:4],-rows[:,0])
        return initial(answer),initial(zonal)
    return u[:count],np.linalg.norm(tail),np.linalg.norm(u)


if __name__ == '__main__':
    for cells in [160,260]:
        data=assemble(1.5,cells,20)
        vals=[test(data,L,6.) for L in [5,9,13]]
        diffs=[np.linalg.norm(vals[i+1][0]-vals[i][0]) for i in range(2)]
        print(" first coefficient changes",*(f"{d:.2e}" for d in diffs))
        assert diffs[1]<.1*diffs[0] and vals[-1][1]<.02*vals[0][1]
        slow=test(data,13,12.)
        assert slow[2]<.75*vals[-1][2]
    print("PASS detuning on projected equations and sign, spin, field controls")
