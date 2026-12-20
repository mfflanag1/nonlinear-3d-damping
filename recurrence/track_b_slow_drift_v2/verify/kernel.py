"""Equation (17). Check the subtracted angular bound and its borderline failure."""
from pathlib import Path
import sympy as s

a,b,r,t,R,d,h = s.symbols("a b r t R d h", positive=True)
assert s.expand(r**2+t**2-2*r*t*(1-a**2/2) - ((r-t)**2+r*t*a**2)) == 0
assert s.diff(1-a**2/2, a) == -a
# For t/r in [1/2,3/2], d^2/r^2 >= b^2+a^2/2 >= (a+b)^2/4.
assert s.expand(b**2+a**2/2-(a+b)**2/4-((a-b)**2+2*b**2)/4) == 0
# Extend the radial separation integral to infinity for an upper bound.
inner = s.integrate((a+b)**-3, (b,0,s.oo))
assert s.simplify(inner - 1/(2*a**2)) == 0
near = s.integrate(a*s.sqrt(a)*inner, (a,0,2))
assert near == s.sqrt(2)
# With no subtraction the already finite b interval gives a logarithmic divergence.
raw = s.integrate(a/(a+b)**3,(b,0,s.Rational(1,2)))
assert s.limit(a*raw,a,0) == s.Rational(1,2)
assert s.integrate(raw,(a,0,2)) == s.oo
far = s.integrate((r**2/d**3+r/d**2)*d**2,(d,r/2,2*R))
assert s.simplify(far - r**2*s.log(4*R/r) - r*(2*R-r/2)) == 0
assert s.limit(far,r,0,dir="+") == 0
# 1/2-Holder follows from the rotation modulus. Osgood uses the reciprocal.
assert s.limit(h*s.log(s.E/h)/s.sqrt(h),h,0,dir="+") == 0
assert s.simplify(s.diff(-s.log(s.log(4/h)),h)-1/(h*s.log(4/h))) == 0
assert s.limit(-s.log(s.log(4/h)),h,0,dir="+") == -s.oo
tex = (Path(__file__).resolve().parents[1] / "paper/main.tex").read_text()
for fragment in (r"\frac{a^{1/2}\,a}{(a+b)^3}",r"r^2\log(4R/r)+rR",
                 r"\cite{Osgood}",r"\cite{DL}",r"8\pi^2 w(E)JT(s)"):
    assert fragment in tex, fragment
print("PASS angular Jacobian a, extended inner integral 1/(2a^2), near integral sqrt(2)")
print("PASS far integral r^2 log(4R/r)+r(2R-r/2), limit 0 at center, Osgood divergence")
print("REJECTED unsubtracted kernel: logarithmic divergence even on 0<b<1/2")
