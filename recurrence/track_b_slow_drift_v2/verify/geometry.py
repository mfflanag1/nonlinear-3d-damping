"""Lemma A and (32). Exact turn identities and second-order chain-rule bounds."""
from pathlib import Path
import sympy as s

paper = (Path(__file__).resolve().parents[1] / "paper/main.tex").read_text()
a, d, y, J, p, r, t, R = s.symbols("a d y J p r t R", positive=True)
B = s.Function("B")
S = (B(d) - B(a)) / (d - a)  # 2E
Z = a*S - B(a)                # J^2
C = ((B(y)-B(d))/(y-d) - S)/(y-a)
Ca, Cd = (S-B(a).diff(a))/(d-a), (B(d).diff(d)-S)/(d-a)
assert s.cancel(S*y-B(y)-Z - (y-a)*(d-y)*C) == 0
assert s.cancel(Z-a*d*C.subs(y, 0).subs(B(0), 0)) == 0
assert s.expand((y-a)*(d-y) + (y-(a+d)/2)**2 - (d-a)**2/4) == 0
turns = s.Matrix([S, Z]).jacobian([a, d])
assert (turns-s.Matrix([[Ca, Cd], [d*Ca, a*Cd]])).applyfunc(s.cancel).is_zero_matrix
assert s.cancel(turns.det() + (d-a)*Ca*Cd) == 0
mid, l2, C1, C2 = s.symbols("mid l2 C1 C2", positive=True)
ad = s.Matrix([mid-s.sqrt(l2), mid+s.sqrt(l2)])
det = -(d-a)*C1*C2
reg = det.subs({a: ad[0], d: ad[1]}) * ad.jacobian([mid, l2]).det()
assert s.simplify(reg + 2*C1*C2) == 0
Bpp = B(mid).diff(mid, 2)
assert reg.subs({C1:Bpp/2, C2:Bpp/2}) == -Bpp**2/2
assert s.simplify(det * (2*p)/(4*J) + p*(d-a)*C1*C2/(2*J)) == 0
assert s.simplify(p*(d-a)/(2*p*s.sqrt(d*C1)) - (d-a)/(2*s.sqrt(d*C1))) == 0
# The two angular integrations, followed by the two radial signs making T.
assert s.simplify(4*s.pi*r**2*2*s.pi*(J/r)*s.diff(J/r,J) - 8*s.pi**2*J) == 0
# tan(theta/2) substitution in the constant term of the advance.
assert s.integrate(2/(a+d*t**2), (t,0,s.oo)) == s.pi/s.sqrt(a*d)
print("PASS chord, midpoint comparison, determinants -(d-a)Ca Cd, -2Ca Cd, -(B'')^2/2")
print("PASS radial p Jacobian, 8 pi^2 J, constant advance integral pi/sqrt(ad)")

# Surface regularity: the second density derivative still has a positive
# vanishing exponent when k approaches 1. No fifth derivative is needed.
k1, x = s.symbols("k_minus_one x", positive=True)
power = s.Rational(5,2)+k1
for j in range(3):
    derivative = s.diff(x**power, x, j)
    assert (power-j).is_positive
    assert s.simplify(derivative/x**(power-j)-s.ff(power,j)) == 0
assert (power-3).subs(k1,s.Rational(1,4)).is_negative
# At the actual stellar surface an orbit has E >= e0, with equality only
# if radial velocity and angular momentum both vanish.
vr, e0 = s.symbols("v_r e0", real=True)
surface_energy = e0+vr**2/2+J**2/(2*R**2)
assert (surface_energy-e0).is_positive
assert surface_energy.subs({J:0,vr:0}) == e0
print("PASS C^2 density at surface for k>1, no C^3 assumption; unique stellar surface corner")

U = s.Function("U")(r)
dy = lambda expr: expr.diff(r)/(2*r)
rho = (U.diff(r,2)+2*U.diff(r)/r)/(4*s.pi)
assert s.simplify(dy(dy(2*r**2*U))-U.diff(r)/(2*r)-2*s.pi*rho) == 0
M = s.Function("M")(r)
f = M/r**3
assert s.simplify((r*f.diff(r)+4*f)/f - (1+r*M.diff(r)/M)) == 0
# u' = v, u'' = w, w' = -(1+r^2 M'/J^2)v.
v, w, D = s.symbols("v w D", positive=True)
dw = -(1+r**2*M.diff(r)/J**2)*v
assert s.simplify((w*w-v*dw)/(w*w+v*v)-1-r**2*M.diff(r)/J**2*v**2/(w*w+v*v)) == 0
assert s.trigsimp(s.expand_complex((s.exp(2*s.I*D)-1)*(s.exp(-2*s.I*D)-1))-4*s.sin(D)**2) == 0
# The order-two divisor is protected. Order four would vanish at 3*pi/2.
assert s.limit(2*s.sin(t)/t, t, 0) == 2
assert s.exp(4*s.I*3*s.pi/2) == 1 and s.exp(2*s.I*3*s.pi/2) != 1
print("PASS B'' density, Binet rate, circular limit and first-order planar divisor")
print("REJECTED a uniform fourth-order divisor")

# Upper exponents for values and derivatives, using Leibniz and the two terms
# in the second derivative of a reciprocal or composition. No sampled scales.
def product(f, g):
    return tuple(max(f[i]+g[j-i] for i in range(j+1)) for j in range(3))

def inverse(lower, f):
    return lower, 2*lower+f[1], max(2*lower+f[2], 3*lower+2*f[1])

def smooth(f):
    return 0, f[1], max(f[2],2*f[1])

# A simple root has slope >= c*rho, the second implicit derivative
# divides a quadratic in first derivatives by the same slope.
root = (0, 1, 1+2*1)
period = smooth(root)
iy = inverse(2, root)
assert iy == (2, 5, 8)
integrand = product(iy, period)
delta = (0, *integrand[1:])    # actual value bounded by (32)
plane = smooth(delta)
divisor = inverse(1, plane)
assert delta == (0, 5, 8) and divisor == (1, 7, 13)
point = smooth(period)
# First derivative of V bounded, Hessian costs two more powers.
numerator = product(period, (0, point[1], max(point[2], 2+2*point[1])))
primitive = product(numerator, divisor)
assert numerator == (0, 1, 4) and primitive == (1, 7, 13)
cut = (0, 1, 2)
P = product(cut, numerator)
bracket = (P[1]+primitive[1], max(P[1]+primitive[2], P[2]+primitive[1]))
loss = max(bracket[1], 2+bracket[0], primitive[1])
assert loss == 14 and loss*6 == 84
# sqrt(a)>=c*rho and |J/sqrt(a)| bounded separately.
radius = (0, 1+root[1], max(1+root[2],3+2*root[1]))
speed = (0, *inverse(1,radius)[1:])
flow = smooth(speed)
chart = product(flow, plane)
assert (radius,speed,flow,chart) == ((0,2,5),(0,4,7),(0,4,8),(0,5,10))
inv1 = 5*chart[1]+1
inv2 = 3*inv1+chart[2]
matrix_derivative = 2*inv1+chart[2]
row = matrix_derivative+inv1
assert (inv1,inv2,matrix_derivative,row) == (26,88,62,88)
assert max(row,inv2,4+chart[2]+4) <= 100
for snippet in (r"\det d\mathcal A=-2C_a C_d", r"C_0(m_0)g_T^2/4", r"m_0'=13",
                r"m_{\rm pr}=84",r"3\cdot26+10=88", r"\|Y\|_{C^1}\le C\rho^{-88}"):
    assert snippet in paper, snippet
print("PASS inverse y (2,5,8), advance (0,5,8), divisor and primitive (1,7,13), cutoff 84")
print("PASS chart (0,5,10), inverse 26/88, matrix derivative 62, Poisson coefficients 88")
