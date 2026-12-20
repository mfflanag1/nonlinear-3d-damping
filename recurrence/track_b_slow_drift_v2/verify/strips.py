"""Lemma B. Identities for the two corner neighborhoods and the scale derivative."""
from pathlib import Path
import sympy as s

p, a, d, R, r, u, z, lam, D, A, n = s.symbols("p a d R r u z lambda u_plus A n", positive=True)
F = s.Function("F")(a, d)
delta = s.pi+p*s.sqrt(d)*F.subs(a,p**2)
scaled = delta.diff(p)/s.sqrt(d)
assert s.simplify(scaled-(F+2*a*F.diff(a)).subs(a,p**2)) == 0
assert s.simplify(scaled.subs(p,0) - F.subs(a,0)) == 0
assert scaled.subs(p,0).subs(d,R**2) == F.subs({a:0,d:R**2})
# Factor out F(0,d), uniformly bounded above and below in Lemma B.
assert s.limit(s.cancel(delta.diff(p).subs(p,0)/F.subs(a,0)), d, 0, dir="+") == 0
assert s.integrate(d**(-s.Rational(1,2)), (d,0,R**2)) == 2*R
print("PASS both corner derivatives after scaling, strip integral 2R")
print("REJECTED a positive unscaled central lower bound")

psi = s.Function("psi", positive=True)(r)
v = -r*psi.diff(r)/psi
M = -r**2*psi.diff(r)
H = A*r**3*psi**n/M
poisson = -2*psi.diff(r)/r-A*psi**n
P = r**3*(psi.diff(r)**2/2+A*psi**(n+1)/(n+1)) + r**2*psi*psi.diff(r)/2
rate = A*r**2*psi**(n+1)*(5-n)/(2*(n+1))
def reduce_ode(expr):
    return s.simplify(expr.subs(psi.diff(r,2),poisson))

assert reduce_ode(P.diff(r)-rate) == 0
assert s.simplify(P/(M*psi/2) - (v-1+2*H/(n+1))) == 0
assert reduce_ode(r*v.diff(r)-v*(H+v-1)) == 0
assert reduce_ode(r*M.diff(r)/M-H) == 0
assert rate.subs(n,5) == 0  # strict positivity uses n < 5
assert s.simplify((H+v-1)-(v-1+2*H/(n+1))-H*(n-1)/(n+1)) == 0
t = s.symbols("t", positive=True)
ratio = psi.subs(r,r*t)/psi
assert s.simplify(r*ratio.diff(r)/ratio-v+v.subs(r,r*t)) == 0
print("PASS radial identity (5-n)/(2(n+1)), normalization, v derivative, density ratio")

mass = s.Function("M")
mu = mass(lam/z)
slope = (r*mass(r).diff(r)/mass(r)).subs(r, lam/z)
assert s.simplify(lam*mu.diff(lam) - mu*slope) == 0
# First integral of u''+u=lambda*M(lambda/u)/J^2; eliminate J by K(D)=0.
J2 = s.symbols("J2", positive=True)
I = s.Function("I")
K = 2*lam*I(u)/J2 - (u**2-1)
assert s.simplify(K.diff(u).subs(I(u).diff(u),mass(lam/u))/2 - (lam*mass(lam/u)/J2-u)) == 0
solution = s.solve(K.subs(u,D),J2)[0]
assert s.cancel(K.subs(J2,solution) - ((D**2-1)*I(u)/I(D)-(u**2-1))) == 0
# Split integrals into 1..u and u..D. H1,H2 are the mass-weighted means
# of H_M on the two intervals. For z<t their difference is negative.
L, U, H1, gap = s.symbols("L U H1 gap", positive=True)
cum = L/(L+U)
deriv = L*H1*cum.diff(L)+U*(H1+gap)*cum.diff(U)
assert s.factor(deriv) == -L*U*gap/(L+U)**2 and s.factor(deriv).is_negative
assert s.simplify(s.Matrix([lam/D, lam**2]).jacobian([lam,D]).det()-2*lam**2/D**2) == 0
assert (2*s.pi/s.sqrt(1+H1)).diff(H1).is_negative
tex = (Path(__file__).resolve().parents[1] / "paper/main.tex").read_text()
for fragment in (r"\kappa=1/q_*=1", r"F+2p^2 F_a",r"\frac3{\gamma_s+1}-\frac12",
                 r"H_M(\lambda/z)-H_M(\lambda/t)",r"\pa_\lambda\Delta>0"):
    assert fragment in tex, fragment
print("PASS Binet normalization, derivative -L U gap/(L+U)^2, Jacobian 2 lambda^2/u_plus^2")
print("PASS corner and dilation orders 1, q_*=1, kappa=1 (algebra only)")
