"""Finite-scale assembly in actual Lane-Emden units.

Resolvable analog of the proof (three angular widths, quenched bridge).
The angular inverse is tested in physical velocity directions. At large
radius use the same constructed invariant law to integrate Poisson's
equation, including the entire angular transition at each energy.
"""
from functools import lru_cache
from math import pi
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline, RectBivariateSpline
from scipy.special import beta, betainc, roots_legendre

rho0 = 3/(4*pi)
TINY = 1.e-60


@lru_cache(None)
def quad(n):
    z, w = roots_legendre(n)
    return .5*(1+z), .5*w


def smooth(z):
    return betainc(8, 8, np.clip(z, 0., 1.))


def lower(E, ell):
    return ell/(E+np.sqrt(np.maximum(E*E-ell, 0.)))


def upper(E, s):
    return s*(2*E-s)


def inverse(E, l, fn, n=40):
    # use u=sin^2(theta) to integrate the end singularities
    z, weight = quad(n)
    E, l = np.broadcast_arrays(E, l)
    P = l[..., None] * np.sin(.5*pi*z)**2
    s = lower(E[..., None], P)
    m, dm = fn(E[..., None], s)
    return (m+P/(E[..., None]-s)*dm) @ weight


class Confined:
    def __init__(self, R):
        self.R = R
        self.S = S = R**2/4
        self.low, self.high = R**2/29, R**2/18
        grid = np.linspace(0., S, 361)
        v, w = quad(42)
        z = (1-grid[:,None]/S)*(1-v**2)
        low = 4*pi*S*np.sqrt(S-grid)*(np.exp(-1/np.maximum(z,TINY)) @ (v*v*w))
        self.b = CubicSpline(grid, low, bc_type=("not-a-knot",(1,0.)))
        self.widths = R*np.array([.0025,.005,.01])
        self.Q = []
        for a in self.widths:
            E = np.linspace(self.low, self.high, 55)
            y = np.linspace(0.,2.,24)
            def law(e,s):
                val = (rho0-self.b(s))/(4*pi*np.sqrt(2*e-s))
                der = val*(.5/(2*e-s)-self.b(s,1)/(rho0-self.b(s)))
                return val, der
            q = inverse(E[:, None],upper(E[:, None],a*a)*y,law)
            self.Q.append(RectBivariateSpline(E, y, q))
        pts = np.geomspace(self.widths[0]**2*.92, 1.5001*R**2, 1154)
        vals = self.density(pts)
        self.grid, self.vals = pts, vals
        self.interp = CubicSpline(np.log(pts), vals)
        check = (pts > self.widths[0]**2*1.01) & (pts < R**2/128)
        self.max_step = max(np.diff(vals[check]))

    def p(self,E):
        u = np.clip((E-self.low)/(self.high-self.low), 0., 1.)
        return (u*(1-u))**7/((self.high-self.low)*beta(8,8))

    def density(self, pts):
        # one velocity integration at fixed energy near the center.
        # beyond 2a use cylindrical velocity (w,l), resolving the cutoff
        # by l/Pi_E(a^2)=y. The two formulas have an overlap.
        pts = np.asarray(pts)
        low = self.b(np.minimum(pts,self.S))
        total = 0.
        for a, q in zip(self.widths, self.Q):
            high = np.zeros_like(pts)
            inner = pts <= 4*a*a
            s = pts[inner,None,None]
            z, wz = quad(28)
            E = (self.low+(self.high-self.low)*z)[None,:,None]
            t, wt = quad(68)
            y = upper(E,s)*(1.-t*t)/upper(E,a*a)
            val = q.ev(E,np.clip(y,0.,2.))*smooth(2.-y)
            high[inner] = (4*pi*(self.high-self.low)*(
                (self.p(E)*np.sqrt(2*E-s)*val) @ wt) @ wz)
            z, wz = quad(44)
            # compact w-interval from 0 through sqrt(2*high-s)
            pick = np.flatnonzero(~inner & (pts < 2*self.high))
            for ids in np.array_split(pick, max(1,len(pick)//72)):
                s = pts[ids,None,None]
                wmax = np.sqrt(2*self.high-s)
                w = wmax*z[None,:,None]
                t, wt = quad(26)
                y = 2*t
                root = 1.-a*a*y/s
                base = a*a*(w*w+s-a*a)
                ell = base*y/root
                E = .5*(s+w*w+ell/s)
                jac = base/root**2
                val = self.p(E)*q.ev(E,y)*smooth(2-y)*jac
                high[ids] = ((4*pi*wmax/s).ravel()*((val @ wt) @ wz))
            total = total+high/len(self.widths)
        return low+total

    def interp_B(self,s):
        mask = s <= self.widths[0]**2
        t = np.log(np.maximum(self.grid[0],s))
        return (np.where(mask,rho0,self.interp(t)),
                np.where(mask,0.,self.interp(t,1)/np.maximum(s,TINY)))


class Star:
    def __init__(self, R, k, core):
        self.R, self.k, self.core = R,k,core
        self.A = rho0/(4*pi*np.sqrt(2)*beta(1.5,k+1))
        z, weight = quad(52)
        bands = [(3*R*R,4*R*R),(4*R*R,1-R*R),(1-R*R,1.)]
        self.E = E = np.concatenate([a+(b-a)*z for a,b in bands])
        self.w = w = np.concatenate([(b-a)*weight for a,b in bands])
        self.G = self.A*(1.-E)**k*smooth(E/R**2-3)*smooth((1-E)/R**2)
        pts = np.linspace(0., 1.5*R**2, 220)
        self.D = CubicSpline(pts, 4*pi*np.sqrt(2*E-pts[:,None]) @ (self.G*w))

    def fill(self, E, s):
        B, dB = self.core.interp_B(s)
        A = (rho0-B)/self.D(s)
        return A,-(dB+self.D(s,1)*A)/self.D(s)

    def check(self):
        # Compare velocity restoration independently in 3 energy ranges.
        # Integral over direction cosine. Split at exponentially small
        # angles by a power change of variable.
        z, w = quad(108)
        mu, weights = 1-z*z,z*2*w
        err = np.zeros(3)
        control = np.zeros(3)
        for radius in np.array([.002,.0029,.004,.0065,.008,.013,.025,.06,.17,.42,.79,1.]):
            s = (self.R*radius)**2
            # explicit velocity integration for low and high b
            B = self.core.density(np.array([s]))[0]
            for i in range(3):
                pick = slice(52*i,52*(i+1),4)
                E = self.E[pick,None]
                speed = np.sqrt(2*E-s)
                ell = s*(2*E-s)*(1.-mu**2)
                m = inverse(E,ell,self.fill,144)
                expected = (rho0-B)/self.D(s)
                err[i] = max(err[i],np.max(abs(m@weights-expected)))
                raw = self.fill(E,lower(E,ell))[0] @ weights
                control[i] = max(control[i],np.max(abs(raw-expected)))
        print("angular mean errors by energy", " ".join("%.2e"%x for x in err))
        print("omit fractional derivative   ", " ".join("%.2e"%x for x in control))
        assert max(err) < .003 and min(control) > .06

    def tabulate(self):
        # regular grid in energy and log(ell/E), using the pericenter
        # as grid variable to include the whole transition to m=1.
        E = np.geomspace(3*self.R**2, 1., 36)
        s = np.geomspace(self.core.widths[0]**2,1.5*self.R**2,392)
        m = inverse(E[:,None],upper(E[:,None],s),self.fill,134)
        m = 1+smooth(3.-2*s/self.R**2)*(m-1)
        self.m = RectBivariateSpline(E,np.log(s),m)
        print(f"sampled m range {m.min():.2e} .. {m.max():.6f}")
        assert m.min()>-1.e-4 and 1.0 < m.max() < 2.5

    def rho(self, r, U):
        if U>=1.: return 0.
        # integrate at fixed speed and restricted range of polar angles
        z,w = quad(25)
        E = self.E[:,None]
        speed = np.sqrt(2*np.maximum(0.,E-U))
        P = np.maximum(r*r*speed**2,TINY)
        mu0 = np.sqrt(np.maximum(0.,1.-upper(E,1.5*self.R**2)/P))
        mu = 1.-(1.-mu0)*z**2
        ell = P*(1.-mu**2)
        s = lower(E,ell)
        m = np.where(s<self.core.widths[0]**2,0.,
                     self.m.ev(E,np.log(np.maximum(s,TINY))))
        mean = mu0.ravel() + ((1-mu0)*m) @ (2*z*w)
        return 4*pi*np.dot(self.w*self.G*speed.ravel(), mean)

    def solve(self, ref=False):
        start = self.R if not ref else 1.e-5
        def rhs(r,y):
            U, mass = y
            rho = rho0*max(0.,1.-U)**(self.k+1.5) if ref else self.rho(r,U)
            return [mass/r**2,4*pi*r*r*rho]
        def cut(r,y):
            return y[0]-1.
        cut.terminal = True
        sol = solve_ivp(rhs,(start,80.),[start*start/2,start**3],method="DOP853",
                        rtol=1.e-6,atol=1.e-9,events=cut,max_step=.24)
        assert sol.status==1
        return np.array([sol.t[-1],sol.y[1,-1]])


def main():
    for R,k in ((.16,1.25),(.11,2.2)):
        core = Confined(R)
        print(f"R={R} k={k}, largest rise in inner interval {core.max_step:.2e}")
        assert core.max_step<1.e-6
        star = Star(R,k,core)
        star.check()
        star.tabulate()
        ref, shifted = star.solve(True), star.solve()
        print("r(W=1), mass: reference %.5f %.5f, assembled %.5f %.5f"%(*ref,*shifted))
        assert np.max(np.abs(shifted/ref-1))<.07
    print("PASS stationary populations, angular restoration and radial stellar continuation")


if __name__ == "__main__":
    main()
