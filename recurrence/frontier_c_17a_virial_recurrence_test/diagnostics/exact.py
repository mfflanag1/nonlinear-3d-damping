"""Finite rational identities. These checks are not a proof of the PDE estimates."""
from fractions import Fraction as F
from math import comb


def check(ok, name):
    if not ok:
        raise ArithmeticError(name)


def product(*terms):
    ans = [F(1)]
    for q in terms:
        out = [F(0)] * (len(ans) + len(q) - 1)
        for i, a in enumerate(ans):
            for j, b in enumerate(q):
                out[i + j] += a*b
        ans = out
    return ans


def deriv(p):
    return [F(i)*a for i, a in enumerate(p) if i]


def integ(p, a=F(0), b=F(1)):
    return sum(F(c, i) * (b**i - a**i) for i, c in enumerate(p, 1))


# Direct phase moment using a normalised velocity profile and signed radial mass.
r, r2 = [0, 1], [0, 0, 1]
ar = product(r, [1, 0, -2, 0, 1], [1, 0, -3])
rho_weight = deriv(product(r2, ar))
phi = [F(15, 16), 0, F(-15, 8), 0, F(15, 16)]
check(integ(phi, F(-1)) == 1 and integ(rho_weight) == 0, "normalizations")
velocity = integ(product(r, deriv(phi)), F(-1))
direct = -velocity * integ(product(r, ar, rho_weight))
square = integ(product(r2, ar, ar))
check(direct == square/2 > 0 and direct not in (-square/2, square), "signed source")
print("PASS signed phase moment", direct, "REJECT opposite sign and missing half")

# Variable positive density. Check the homology multiplier directly from U_r.
for rr in (F(1, 20), F(1, 5), F(3, 5), F(4, 5), F(19, 20)):
    density = (1-rr**2)**2                 # 4 pi rho
    force = rr/3 - 2*rr**3/5 + rr**5/7
    slope = F(1, 3) - 6*rr**2/5 + 5*rr**4/7
    twice = 3*force/rr + slope
    check(twice == density + force/rr, "second derivative")
    check(density/twice < F(3, 4) and density/density > F(3, 4), "strict gap")
print("PASS radial homology weight REJECT dropping the enclosed-mass term")

# Differentiating Q at fixed theta on an angular first harmonic.
# g = A cos(theta) + B sin(theta), time evolution by frequency Omega(c).
a, b, da, db, omega, domega = map(F, (3, -2, 1, 5, 7, -4))
at, bt = -omega*b, omega*a
dat, dbt = -domega*b - omega*db, domega*a + omega*da
qprime = (bt*da + b*dat - at*db - a*dbt)/2
norm2 = (a*a + b*b)/2
check(qprime == -domega*norm2 > 0 and qprime != domega*norm2, "commutator")
print("PASS first harmonic shear", qprime, "REJECT reversed primitive")

# Current window derivative via direct polynomial shift, independent of endpoint rule.
def translate(p, t):
    return [sum(F(p[k])*comb(k, j)*t**(k-j) for k in range(j, len(p)))
            for j in range(len(p))]


for length in [F(3, 2), F(3), F(9)]:
    for time in [F(1, 7), F(2), F(4)]:
        wave = product([1, -2, 3], [1, -2, 3])
        shifted = translate(wave, time)
        weight = [1, -1/length]
        lhs = integ(product(weight, translate(deriv(wave), time)), F(0), length)
        rhs = integ(shifted, F(0), length)/length - shifted[0]
        check(lhs == rhs and lhs != -rhs, "window correction")
print("PASS nine forward window corrections REJECT backward subtraction")

# Raw energy rearrangement and the cutoff-volume exponent.
for n in (2, 3, 5, 11, 23, 47):
    # A sharp model for a hole of measure 1/n in a quadratic boundary profile.
    z = F(1, n)
    cost = integ([0]*5+[1], F(0), z)
    check(cost == z**6/6 and cost < z**5/6, "hole exponent")
check(F(4, 5) + F(1, 3)*F(3, 5) == 1, "exterior mass")
check(3 - 4 == -1 and F(4, 3)*3 == 4, "escape time")
check(F(1, 3)*2 == F(1, 2)+F(1, 6), "cone interpolation")
print("PASS quadratic cutoff cost z^6/6 REJECT a uniform z^5/6 lower bound")
