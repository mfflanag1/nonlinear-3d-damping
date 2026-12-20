"""Rational cross-checks of local algebra. These finite examples are not proof inputs."""
from collections import Counter
from fractions import Fraction as Q
from math import comb

counts = Counter()


def compare(group, value, target, planted):
    if value != target or value == planted:
        raise ArithmeticError((group, value, target, planted))
    counts[group] += 1


# Uniform sphere. Compare the virial from the two parts of the field energy
# with the radial moment in constant density. Omit the vacuum in the control.
for m in range(1, 9):
    for r in range(1, 6):
        C = Q(m*m, r)
        compare("virial", C/5 + C, 2*3*C/5, C/5)
        # Finite Fourier polynomial with a spectral gap. Square a pair of
        # conjugate modes, retaining difference frequencies below the gap.
        k = 10 + m
        a = Q(1, r)
        coeff = {k: Q(1), -k: Q(1), k+1: a, -k-1: a}
        low = sum(c*d for n, c in coeff.items() for j, d in coeff.items() if n+j == 1)
        compare("quadratic low frequency", low, 2*a, a)
        # Two unit Gram vectors, <P,Y>=1. Rational parametrization of
        # the circle vs. the signed scalar correction.
        t = Q(m, 20+r)
        amp, y = 2*t/(1+t*t), -2*t*t/(1+t*t)
        compare("virial correction", -2*y, amp**2+y**2, amp**2)
        # Opposite odd pairs with the same ordinary moment but distinct
        # action weights. Both legs of each pair enter.
        v, u = Q(m, r), Q(m+1, r)
        fluxes = [(v, 1/v, 2), (-v, -1/v, 2), (u, -1/u, 5), (-u, 1/u, 5)]
        ordinary = sum(w*f for w, f, _ in fluxes)
        compare("two currents", sum(w*f*phi for w, f, phi in fluxes), -6, ordinary)

# Rotation step and its characteristic sequence. The symplectic kick
# followed by the drift has quadratic invariant 2 p^2 - p t + t^2.
for p in range(-5, 6):
    for t in range(-5, 6):
        if not t:
            continue
        def form(x, y):
            return 2*x*x-x*y+y*y
        q = p - Q(t, 2)
        compare("elliptic linearization", form(q, t+q), form(p, t),
                form(q, t+q) - Q(t*t,4)  # omit the square of the kick
               )

for j in range(17):
    q = Q(j, 19)
    R = min(Q(3, 2), 3/(2*q+1))
    # Exponents in K after dividing both terms by m/K, m=K^(1/2).
    gap = min(Q(1, 4), (1-q)/(2*q+1))
    compare("strobe exponents", max((1-R)/2, q*R-1), -gap, gap)

# Leading collar geometry in units s and v0. Each relative displacement
# is affine in tau for fixed launch data, so time endpoints and the
# extreme radii and speeds certify the entire window and packet box.
def collar(offset, speed, start, stop):
    left, right, mass = [], [], []
    for tau in (start, stop):
        probe = 2*tau - tau**2
        for dr in (-Q(1,100), Q(1,100)):
            for dw in (-Q(1,100), Q(1,100)):
                minus = offset + dr - 2*(speed+dw)*tau - tau**2
                plus = offset + dr + 2*(speed+dw)*tau - tau**2
                left.append(probe-minus)
                right.append(plus-probe)
                mass.append(int(minus <= probe) - int(plus <= probe))
    return min(left), min(right), min(mass), max(mass), 1-stop


fixed = collar(Q(3,4), Q(1,4), Q(35,100), Q(45,100))
# The old launch and window put BOTH packets inside the probe.
old = collar(Q(0), Q(1,2), Q(1,10), Q(1,5))
if not (old[0] > 0 and old[1] < 0 and old[2:4] == (0, 0)):
    raise ArithmeticError("v1 must give zero signed mass")
# Move the packets too far outward to break the other inequality alone.
far = collar(Q(9,10), Q(1,4), Q(35,100), Q(45,100))
def straddles(data):
    left, right, low, high, outward = data
    return left > 0 and right > 0 and low == high == 1 and outward > Q(1,2)


compare("full window vs v1", straddles(fixed), True, straddles(old))
compare("full window vs overshoot", straddles(fixed), True, straddles(far))
for j in range(11):
    tau = Q(35+j,100)
    sample = collar(Q(3,4), Q(1,4), tau, tau)
    # Reversing the sign of the indicator difference cannot give +1.
    compare("signed window samples", sample[2], 1, -sample[3])
compare("probe above minus", fixed[0], Q(108,1000), far[0])
compare("probe below plus", fixed[1], Q(56,1000), old[1])
compare("signed packet mass", fixed[2:4], (1, 1), old[2:4])
compare("outward probe", fixed[4], Q(55,100), 1-Q(3,5))
compare("packet energy margin", Q(24,100)-Q(26,100)**2-Q(1,100)**2,
        Q(1723,10000), Q(24,100)-Q(51,100)**2-Q(1,100)**2)

for m in range(1, 26):
    p = Q(m+1, m+2)
    cutoff = Q(1, m+2)
    # Logarithmic slopes of the smoothed trace terms on the first annulus.
    h = (1-Q(3,2)*cutoff)/(m+Q(1,2))
    compare("central scale", 1-(h+cutoff)/2, p, 1-h/2)
    compare("Taylor remainder", cutoff+m*h, p, m*h)
    compare("time weight", 2/p-1, 1+Q(2,m+1), 2/p)
    if m >= 3:
        product = (m/(m+Q(3,2))) + ((m-1)/(m+Q(3,2)))
        compare("frozen window", 2/product-1, Q(4,2*m-1), Q(4,2*m+1))
for j in range(1, 30):
    s = Q(j, 30)
    # Holder exponents from the localized observation, in powers of time.
    w = Q(5,3)+Q(2,3)*s
    compare("moving radius", (s/4-Q(3,8)*w)*Q(8,5), -1,
            (s/4-Q(3,8)*w)*Q(8,3))
    k = 1+s
    compare("snapshot", (2+k)/(3+k)>Q(3,4), True, (2+s)/(3+s)>Q(3,4))

# Polynomial B(s)=2u*s+s^2+v*s^3. Use a secant for (2E,l), then
# independent partials to check the density in turn space.
for i in range(1, 8):
    for j in range(i+1, 11):
        a,c,v = Q(i,11), Q(j,11), Q(1,7)
        B = lambda x: -4*x+x*x+v*x**3
        slope = (B(c)-B(a))/(c-a)
        l = a*slope-B(a)
        compare("turn product", l, a*c*(1+v*(a+c)), a*c)
        da,dc = 1+v*(2*a+c),1+v*(a+2*c)
        la,lc = c*da,a*dc
        compare("turn determinant", abs(da*lc-dc*la), (c-a)*da*dc, (c-a)*da**2)
        # A two-radius quadrature chosen to have mean radial acceleration zero.
        l0 = ((a+c)/2)**4
        fa,fc = (l0-a**4)/a**3,(l0-c**4)/c**3
        avg = lambda x,y: (-fc*x+fa*y)/(fa-fc)
        compare("circle subtraction", avg(fa,fc), 0, avg(l0-a**4,l0-c**4))

# Integrate the polynomial Taylor gap directly vs. primitive subtraction.
for E in range(1, 8):
    for F in range(1, 8):
        if F == E:
            continue
        a,b = Q(F,9), Q(E,9)
        for m in range(1, 4):
            poly = b**m*(b**3-a**3)/3 - (b**(m+3)-a**(m+3))/(m+3)
            # Put q=b-u, expand q^2 [b^m - q^m] in the displacement u.
            expanded = sum(-comb(2,k)*comb(m,j)*(-1)**(j+k)*b**(m+2-j-k)
                           *(b-a)**(j+k+1)/(j+k+1)
                           for k in range(3) for j in range(1,m+1))
            compare("projected primitive", expanded, poly, -poly)
for i in range(1, 21):
    # In powers of epsilon, T=eps^(-i/40).
    t = Q(i,40)
    compare("square cost", 2-t, Q(80-i,40), 2-2*t)
    compare("scalar error ratio", 2-3*t-(1-t), 1-2*t, 1-Q(5,2)*t)
    compare("projection ratio", Q(4,3)*(1-t/2)-1, (1-2*t)/3,
            Q(5,4)*(1-t/2)-1)
    compare("support ratio", (1-t)-t, 1-2*t, Q(2,3)-Q(5,3)*t)

for name, n in counts.items():
    print("%-28s %4d matched, %4d controls rejected" % (name,n,n))
print("PASS %d exact rational comparisons, %d rejected controls" % ((sum(counts.values()),)*2))

