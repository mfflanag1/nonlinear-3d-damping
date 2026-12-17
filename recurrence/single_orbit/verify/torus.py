"""Reconstruct the shifted two-integral source. No phase simulation."""
from math import comb, pi
import numpy as np
import sympy as sp
from scipy.special import betaln, roots_legendre
import mpmath as mp

mp.mp.dps = 65
h, m = 9, 20
p, e = sp.Rational(1, 3), sp.Rational(-7, 15)
R, Z, s, d, ep = sp.symbols("R Z s d ep", positive=True)
# Plummer potential -1/sqrt(1+r^2), eta=3/(4pi).
P = -1/sp.sqrt(1+R**2+Z**2)
W = R**(2*h)*(e-P-p/(2*R**2))**m
cart = sp.diff(W, R, 2)+sp.diff(W, R)/R+sp.diff(W, Z, 2)
direct = sp.lambdify((R, Z, ep),
        ep*cart+3*((-P)**5-(-P-ep*W)**5), "mpmath")

# Collect the source in d, then use coefficient extraction for H(z)^b.
y = d-e+p/(2*s)
lap = (4*h*h*s**(h-1)*d**m
       + 4*h*m*s**(h-1)*d**(m-1)*(-s*y**3+p/s)
       + m*s**h*d**(m-1)*(-3*y**5-2*p/s**2)
       + m*(m-1)*s**h*d**(m-2)*(y**4-y**6-2*p*y**3/s+p**2/s**3))
terms = sp.Poly(sp.expand(ep*lap+3*(y**5-(y-ep*s**h*d**m)**5)),
                ep, s, d).terms()
assert min(n for (i,n,b),c in terms) == 3
assert min(b-n for (i,n,b),c in terms) == 9
terms = [(i,n,b,mp.mpf(int(c.p))/int(c.q)) for (i,n,b), c in terms]
print(f"source monomials={len(terms)} min N=3 min B-N=9")


def run(r, z, scale):
    r, z, scale = map(mp.mpf, (r, z, scale))
    t = r*r
    base = -7/mp.mpf(15)+1/mp.sqrt(1+t+z*z)-1/(6*t)
    assert base > 0
    eps = scale/(t**h*base**(m-1))
    tau = base*(1-scale)
    exact = direct(r, z, eps)
    val = mp.mpf(0)
    for j in range(24):
        for i,n,b,c in terms:
            N, B = n+j*h, b+j*(m-1)
            hij = mp.mpf(b)*comb(b+m*j, j)/(b+m*j)
            val += c*hij*eps**(i+j)*t**N*tau**B
        if j == 0:
            bad = abs(val/exact-1)
    err = abs(val/exact-1)
    print(f"R={r} z={z}  full rel={float(err):.2e}"
          f"  ignoring shifted energy rel={float(bad):.3e}")
    assert err < mp.mpf("1e-18") and bad > mp.mpf("1e-4")


for args in (("1.03",".1",".001"), (".93",".08","-.002"),
             ("1.2",".13",".0025")):
    run(*args)

# Direct cylindrical velocity quadrature with linear L and speed nodes.
# Neither the beta weight nor the integration in L^2 is used by the rule.
u, w = roots_legendre(112)
u, w = (u+1)/2, w/2
rr, tau, threshold = 1.09, .095, float(p)
low = np.sqrt(threshold)
high = np.sqrt(threshold + 2*rr**2*tau)
L = (low+(high-low)*u)[:,None]
gap = tau-(L**2-threshold)/(2*rr**2)
vm = np.sqrt(2*gap)
v = vm*u
weights = (2*(high-low)/rr)*w[:,None]*2*pi*v*vm*w
for N, B in ((3,18),(9,18),(18,40),(45,100),(72,159)):
    g = B-N-1.5
    logc = np.log((g+1)/(2*pi))-(N+.5)*np.log(2)-betaln(N+.5,g+2)
    z = np.exp(logc+(N-.5)*np.log(L**2-threshold)
               +g*np.log(gap-.5*v*v)-B*np.log(tau)-2*N*np.log(rr))
    good = abs(np.sum(weights*z*L)-1)
    wrong = abs(np.sum(weights*z)-1)
    assert good < 5e-10 and wrong > .1
    print(f"N={N:2d} B={B:3d}  velocity rel={good:.2e}"
          f"  omitted angular factor rel={wrong:.5f}")
