"""Independent rational identities. These finite tests do not enclose any star."""
from fractions import Fraction as F


def pair(name, good, wrong):
    if not good or wrong:
        raise ArithmeticError(name)
    print("PASS", name, "| REJECT altered control")


def add(z, w):
    return (z[0]+w[0], z[1]+w[1])


def mul(z, w):
    return (z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0])


def sq(z):
    return mul(z, (z[0], -z[1]))[0]


# Scalar P=2, T=1, c=5, b=0. Write h=M/pi. Test every phase sign.
Q = (F(2, 5), F(1, 5))
r = (F(2), F(1))
h = (F(2, 7), F(5, 11))
S = add((1, 0), mul((0, 2), Q))
bad = add((1, 0), mul((0, -2), Q))
pair("outgoing jump on unforced rows", sq(S) == 1, sq(bad) == 1)
pair("normalized conjugate input", mul(S, (2, -1)) == r, mul(S, r) == r)
q = add(r, mul((-1, 0), mul(Q, h)))
jump = add(h, mul((0, -2), q))
work = (sq(jump)-sq(h))/4
pair("flux versus signed principal moment", work == sq(r)-mul(h, r)[1],
     work == sq(r)-mul(h, (2, -1))[1])
print("principal work per 2 lambda =", work)

# A diagonal response at the first spectral edge has one zero row.
# The orbit trace must annihilate the entire kernel, not its complement.
def edge(vector):
    vals = (F(-2, 3), F(0), F(3, 7))
    lifted = [v / a if a else F(0) for a, v in zip(vals, vector)]
    return tuple(x*y for x, y in zip(lifted, vals)) == vector


pair("edge range test", edge((1, 0, 3)), edge((1, F(1, 10000), 3)))
area = lambda d: (d*d-(d/2)**2)/2
scales = [F(1, 2**i) for i in range(24)]
pair("threshold shell exponent", sum(area(d) for d in scales) < F(1, 2),
     sum(area(d)/d**2 for d in scales) < F(1, 2))
print("24-shell singular lower sum =", sum(area(d)/d**2 for d in scales))

# Use n^-1/4 bounded above by 1/floor(n^1/4). Reindex the finite
# sum in two directions. Dropping the primitive weight fails the test.
def root(n):
    return max(i for i in range(1, 6) if i**4 <= n)


R = 384
by_row = sum(F(1, p*root(n)) for p in range(1, R+1)
             for n in range(1, p+1) if p % n == 0)
by_ray = sum(F(1, n*m*root(n)) for n in range(1, R+1)
             for m in range(1, R//n+1))
wrong = sum(F(1, n*m) for n in range(1, R+1) for m in range(1, R//n+1))
pair("weighted divisor reindexing", by_row == by_ray, by_row == wrong)

# On a real two-coordinate plane the pushforward must cancel the clock
# motion even with a nonzero transverse current.
de, dv, omega_e = F(7, 9), F(5, 8), F(-3, 4)
raw = -omega_e*de
parameter_rate = -omega_e*(-dv)
pair("pushforward clock sign", raw+parameter_rate == -omega_e*(de-dv),
     raw-parameter_rate == -omega_e*(de-dv))

# Minimize x+k*(l*r-sqrt(l)*x)_+ at the two corners.
def minimum(k, u, r):
    return min(k*u*u*r, u*r)


data = [(F(i, 7), F(j, 3), F(2, 5)) for i in range(1, 18) for j in range(1, 15)]
pair("feedback lower envelope", all(minimum(k, u, r) == u*r*min(1, k*u) for k, u, r in data),
     all(minimum(k, u, r) == u*r*min(1, k) for k, u, r in data))

# Each radial bound is encoded as (power of inverse radius, A, D).
# Use convex combinations, without evaluating any irrational powers.
def mix(left, right, theta):
    return tuple((1-theta)*x + theta*y for x, y in zip(left, right))


entry1 = (F(0), F(2, 3), F(0))
entry2 = (F(1, 2), F(1), F(0))
entry3 = (F(1), F(1, 2), F(1, 2))
theta = F(7, 10)
weak = mix(entry1, entry2, theta)
strong = mix(entry2, entry3, theta)
pair("first radial interpolation", weak == (F(7, 20), F(9, 10), F(0)),
     mix(entry1, entry2, 1-theta) == weak)
pair("second radial interpolation", strong == (F(17, 20), F(13, 20), F(7, 20)),
     mix(entry2, entry3, F(4, 5))[0] <= F(17, 20))
alpha, a_power, d_power = strong
window = 2 - d_power/2
delta_max = F(1, 10)
a_min = 2 - delta_max
pair("window exponent and lower margin",
     window == F(73, 40) and a_min-window == F(3, 40),
     window == F(9, 5))
pair("weight transfer and internal term",
     min(alpha + a_min*F(2, 3), d_power + a_min) == F(127, 60),
     F(7, 10) + a_min*F(2, 3) > 2)
print("radial powers =", *(str(x) for x in strong),
      "| window =", window, "| margin at delta=1/10 =", a_min - window)

# A signed zero-mass shell with enclosed mass A*R^(3/2)*phi(r/R)
# has weighted force A*R^(alpha-1/2) and field norm A*R, up to fixed
# shape factors. The spatial estimate must accommodate this scaling.
delta = F(2, 25)
a = 2 - delta
radius = 5*delta/2
field = a + radius
force = a + (alpha - F(1, 2))*radius
old = a*F(3, 5) + field*F(2, 5)
pair("bounded shell with shifted D and sharp weight",
     a - 3*radius/2 > 0 and field < a+1 and
     force == a_power*a + d_power*field == 2-delta/8,
     force >= min(2, old))
pair("former 7/10 shell estimate",
     a + (F(7, 10)-F(1, 2))*radius == 2-delta/2,
     a + (F(7, 10)-F(1, 2))*radius >= old)
print("shell force exponent =", force, "| old RHS exponent =", old,
      "| deficit =", old-force)
