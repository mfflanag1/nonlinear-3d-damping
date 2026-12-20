"""Rational stress tests for the identities, no stellar bounds."""
from fractions import Fraction as F


def check(label, ok, bad):
    if not ok or bad:
        raise ArithmeticError(label)
    print("PASS", label, "| REJECT altered control")


# One mean coordinate z and one moving coordinate y.
# O(z,y)=z+y, M B = −p B. y' = −ω(y+p O)+input.
z, y, p, freq = F(5, 9), F(7, 16), F(2, 7), F(5, 6)
dz, source = F(7, 22), F(3, 8)
A = z+y
B = z/(1+p)
dB = dz/(1+p)
dy = -freq*(y+p*A) + source
check("static subtraction", A-B == y+p*B, A-B == y-p*B)
reduced = -freq*(1+p)*(y+p*B)+source
check("moving-coordinate source", dy+p*dB == reduced+p*dB, dy+p*dB == reduced)

# The orbital phases cancel on the indicated rays. Test clock
# coefficients without exponentials or a phase modulo operation.
for d in range(2, 12):
    L, M = F(8192), F(7, 4)
    times = [(d*L+j*M)/(d-j) for j in range(d)]
    # For forward lowering the low profile carries the opposite phase.
    good = [(d-j)*times[j]+M == (d-j-1)*times[j+1] for j in range(d-1)]
    wrong = [(d-j)*times[j]-M == (d-j-1)*times[j+1] for j in range(d-1)]
    if not all(good) or any(wrong):
        raise ArithmeticError("forward centers")
print("PASS forward d=2..11 | REJECT reversed low age")
a2 = F(512)
a3, a4 = 2*a2/3, a2/2
check("advanced 2 to 3 to 4", 2*a2 == 3*a3 == 4*a4, 2*a2 == a3 == 2*a4)

# The local coefficient is squared before the change of frequency.
power = 2*F(-3, 4)-F(3, 2)+F(3, 4)+F(7, 4)
check("escape factor after coarea", power == F(-1, 2), power-F(-3, 4) == F(-1, 2))
for N in range(1, 200):
    beta = F(1, 100*N)
    if max(2*beta-F(1, 16*N), -1+5*beta+F(3, 8)) > -2*beta:
        raise ArithmeticError("delay margin")
check("delay powers for N=1..199", True, 2*F(1, 10)-F(1, 16) <= -2*F(1, 10))

# A bounded path of successively observed unit vectors. With coordinate
# observations a fixed row has square sum 1, the moving diagonal has n.
n = 48
v = [tuple(F(i == j) for i in range(n)) for j in range(n)]
increments = [tuple(x-y for x, y in zip(v[i+1], v[i])) for i in range(n-1)]
variation = sum(x*x for row in increments for x in row)
diag = sum(v[i][i]**2 for i in range(n))
check("moving versus frozen Bessel observations",
      sum(x*x for x in v[0]) == 1 and variation == 2*(n-1), diag <= 1)
print("diagonal sum =", diag, "sampled squared variation =", variation)

# I''=4*energy+field_square at a stationary point has zero right hand
# side. A raw mean-free addition changes energy by -q^2/2.
star, q = F(12), F(7, 8)
energy = -star**2/4 - q**2/2
new = star**2+2*q*q
check("virial shift including both cross terms", 4*energy+new == 0,
      4*energy+star**2+q*q == 0)
# Mixed derivative loss when mollifying the dual third-harmonic test.
beta = F(1, 100)
check("localized inverse test margin", beta/40*F(1, 2)*(1-F(6, 7)) > beta/1000,
      beta/40*F(1, 2)*(1-F(6, 7)) > beta/500)
