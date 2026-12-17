"""Integrate the two annular continuations at bridge coefficient zero.

Independent velocity formula: polar coordinates in (E-s,sqrt(s)*w).
The exact harmonic deficit is evaluated with its convergent binomial
series. A tabulated signed lift removes it before Poisson continuation.
The integration retains the negative values of E^2-l allowed off the
harmonic interval. The tests use high finite-order joins.
"""
from functools import lru_cache
import numpy as np
from scipy.special import roots_legendre, binom, beta, betainc
from scipy.interpolate import RectBivariateSpline
from scipy.integrate import solve_ivp
from math import comb, pi

rho = 3/(4*pi)


@lru_cache(None)
def quad(n):
    x, w = roots_legendre(n)
    return (1+x)/2., w*.5


def smooth(t):
    return betainc(10, 10, np.clip(t,0.,1.))


def smooth_p(t):
    u = np.clip(t, 0., 1.)
    return (u*(1.-u))**9/beta(10,10)


class Band:
    def __init__(self, d):
        self.d = d
        self.h = h = d/32.
        # integral of j(L/h^2) d(L/h^2) = .75
        self.base = rho/(2*pi*pi*h*h*.75)
        z,w = quad(45)
        self.deficit = []
        for m in range(1,5):
            radial = (.5**(m+1)/(m+1)
                      +.5*np.dot(w, (.5+.5*z)**m*smooth(1.-z)))/.75
            self.deficit.append(-rho*binom(.5,2*m)*radial*
                                h**(2*m)*comb(2*m,m)/4**m)
        # tabulate the Green lift on the energy / lambda strip.
        t = np.unique(np.r_[np.linspace(-5.35,-4.9,100),
                             np.linspace(-4.9,4.9,99),
                             np.linspace(4.9,5.35,100)])
        e = 1+t*d
        lam = np.linspace(h/4,h/2,81)
        v = self.lift(e[:,None,None], lam[None,:,None])
        self.p = RectBivariateSpline(e,lam,v)
        self.ratio = max(abs(v.ravel()))/self.base
        assert self.ratio < .01

    def lift(self,E,lam):
        y,weight = quad(48)
        th = pi*(.5-.5*np.cos(pi*y))
        weight = weight*(pi/2)*np.sin(pi*y)
        r = E+lam*np.cos(th)
        t = (5.25-np.abs((r-1)/self.d))*4.
        cut = smooth(t)
        dcut = -4*np.sign(r-1)*smooth_p(t)/self.d
        g = sum(c/r**(2*i) for i,c in enumerate(self.deficit,1))
        dg = sum((-2*i)*c/r**(2*i+1) for i,c in enumerate(self.deficit,1))
        A = np.sqrt(r)*g*cut/(4*pi*pi)
        dA = np.sqrt(r)*((dg+.5*g/r)*cut+g*dcut)/(4*pi*pi)
        Z = np.log(lam/(self.h/2))+2*np.log(np.sin(th))
        V = (Z*A) @ weight
        Vp = (Z*dA*np.cos(th)+A/lam) @ weight
        z = 4*lam.ravel()/self.h-1.
        dp = -4/self.h*smooth_p(z)
        ddp = -(4/self.h)**2*9*(z*(1-z))**8*(1-2*z)/beta(10,10)
        return -(ddp+dp/lam.ravel())*V-2*dp*Vp

    def density(self,s,offset,trim=False,add=True):
        # offset = (s-2W)*s / h^2. This can have either sign.
        lo = max(0.,-offset) if trim else -offset
        if lo>=1.:
            return 0.
        y,w = quad(36)
        c = np.cos(pi*(np.arange(60)+.5)/60.)
        value = 0.
        for a,b in [(lo, min(1.,.5)),(max(lo,.5),1.)]:
            if a>=b: continue
            L = (a+(b-a)*y)[:,None]
            E = s + self.h*np.sqrt(L+offset)*c
            q = self.base*np.sqrt(np.maximum(E,0.))*smooth((6.-np.abs(
                (E-1.)/self.d))*2.)*smooth(2.-2.*L)
            value += (b-a)*(w@q.mean(axis=1))
        if add and lo<.25:
            a,b = max(lo,.0625),.25
            L = (a+(b-a)*y)[:,None]
            E = s+self.h*np.sqrt(L+offset)*c
            p = self.p.ev(E,self.h*np.sqrt(L))
            p[np.abs(E-1.)>5.35*self.d] = 0.
            value += (b-a)*(w@p.mean(axis=1))
        return 2*pi*pi/np.sqrt(s)*self.h**2*value

    def solve(self,side,trim=False):
        d = self.d
        def rhs(t, x):
            s = 1.+t*d
            den = self.density(s, 2*s*x[0]*32**2,trim)
            return [-x[1]/(2*s**1.5),2*pi*np.sqrt(s)*(den-rho)]
        # state ((s/2-W)/d^2, (M-s^1.5)/d)
        def out(t,x):
            return 1.+2*(1.+d*t)*x[0]*32**2 - (32*max(abs(t)-6.,0.))**2
        out.terminal = True
        sol = solve_ivp(rhs, (side*5.,side*14.), [0.,0.], rtol=3.e-8,
                        atol=1.e-10,events=out,max_step=.06,method="DOP853")
        assert sol.status==1
        stop=sol.t[-1]
        mass=(1.+stop*d)**1.5+sol.y[1,-1]*d
        return stop,mass


def main():
    prior = 1.
    for d in [.032,.012,.004]:
        band = Band(d)
        with_p,raw = [],[]
        for s in 1.+np.linspace(-5,5,19)*d:
            with_p.append(abs(band.density(s,0.)/rho-1.))
            raw.append(abs(band.density(s,0.,add=False)/rho-1.))
        s1,mc = band.solve(-1)
        s2,mt = band.solve(1)
        bad = band.solve(1,True)[1]
        print(f"d {d:.3f} max correction/base {band.ratio:.2e}, "
              f"flatness error {max(with_p):.2e}, no lift {max(raw):.2e}")
        print(f"exits {s1:.4f} {s2:.4f}, M_in {mc:.6f}, M_out {mt:.6f}, "
              f"shell/d {(mt-mc)/d:.4f}, reject negative L {bad:.6f}")
        assert max(with_p)<max(raw)*.03
        assert .5<mc<1<mt<2 and (mt-mc)<prior and 12<(mt-mc)/d<28
        assert abs(mt-bad)>.01*d
        prior = mt-mc
    print("PASS signed density restoration, both ODE ends and negative-L control")


if __name__ == "__main__":
    main()
