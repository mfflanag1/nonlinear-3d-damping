"""Radial orbit reconstruction with a central density perturbation of fixed height."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import roots_legendre
from star import Star

gx, gw = roots_legendre(112)
tau = np.pi*(gx+1)/2

class Orbit:
    def __init__(self, k=1.5, width=None):
        star = Star(k)
        self.k, self.width = k, width
        self.u0 = star.e0-1.
        r = np.linspace(1.e-6, min(12.,star.R),24001)
        self.umax, self.rmax = star.e0,r[-1]
        self.base = CubicSpline(r,star.values(r)[0])

    def pot(self, r):
        # Compact potential change, zero net mass. 4 pi density shift
        # at center is -24*0.03, uniformly in width.
        b = self.width
        return self.base(r) if b is None else (
            self.base(r)+.03*b*b*np.maximum(1-(r/b)**2,0.)**4)

    def slope(self, r):
        b = self.width
        return self.base(r,1) if b is None else (
            self.base(r,1)-.24*r*np.maximum(1-(r/b)**2,0.)**3)

    def V(self, r, E, ell):
        return 2*(E-self.pot(r))-ell/(r*r)

    def turns(self, E, ell):
        def eq(r):
            return self.V(r,E,ell)
        assert eq(.52)>0 and eq(self.rmax)<0
        return (brentq(eq,1.e-8,.52,xtol=2.e-15),
                brentq(eq,.52,self.rmax,xtol=2.e-15))

    def freq(self, E, ell):
        a,c = self.turns(E,ell)
        # Travel time in radius itself, independent of divided differences.
        r = a+(c-a)*np.sin(tau/2)**2
        half = np.pi*(c-a)*np.dot(gw,np.sin(tau)/np.sqrt(self.V(r,E,ell)))/4
        return np.pi/half

    def fixed(self, x, ell, center):
        energy = brentq(lambda e:self.freq(e,ell)-x,center-.06,center+.06,
                         xtol=1.e-10)
        assert abs(self.freq(energy,ell)-x)<2.e-8
        return energy

    def phase(self, E, ell, x, r):
        a,c = self.turns(E,ell)
        assert np.max(r)<c
        out = np.zeros_like(r)
        # Above the first turn substitute z=a+(r-a)u^2.
        mask = r>a*(1+1.e-6)
        width = (r[mask]-a)[:,None]
        u = (gx[None,:]+1)/2
        z = a+width*u*u
        v2 = self.V(z,E,ell)
        assert np.min(v2)>0.
        out[mask] = x*((width*u/np.sqrt(v2))@gw)
        return out
