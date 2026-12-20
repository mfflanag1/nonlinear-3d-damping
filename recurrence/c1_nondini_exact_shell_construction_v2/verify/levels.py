"""Synthetic level laws. All polynomial quadratures here use rational numbers."""
from fractions import Fraction as F
import sys

fault = sys.argv[1:] or ['ok']
if len(fault) != 1 or fault[0] not in {'ok', 'skew', 'chain', 'curvature', 'edge', 'double'}:
    raise ValueError('unknown level switch')
fault = fault[0]


def integrate(samples):
    """Integral of the Lagrange interpolating polynomial on a unit interval."""
    n = len(samples)-1
    ans = F(0)
    for i, value in enumerate(samples):
        poly = [F(1)]
        for j in range(n+1):
            if i != j:
                poly = [(n*a-j*b)/(i-j) for a, b in zip([F(0)]+poly, poly+[F(0)])]
        ans += value * sum(c/(k+1) for k, c in enumerate(poly))
    return ans


def energy(x):
    return -x**2/2 - x**3/9


def frequency(x):
    return -x-x**2/3


def balances(j):
    # A discrete set of phases with displacements summing to zero.
    # On the displaced label the total Hamiltonian is H(J)+(n/m)v.
    m, n = 3, 4
    weight, slope = j*(1-j), 1-2*j
    direct = curvature = forcing = F(0)
    for scale in [F(-1, 4), F(-1, 4), F(1, 2)]:
        v = scale*weight*(1+j/2)
        dv = scale*(slope*(1+j/2)+weight/2)
        x, dx = j+v, 1+dv
        total, rate = energy(j)+F(n, m)*v, frequency(j)+F(n, m)*dv
        potential = total-energy(x)
        derivative = (rate-frequency(x)*dx)/dx
        direct += weight**2 * (v*rate + (1 if fault == 'skew' else -1)*total*dv)
        first = v*frequency(x)-energy(x)+energy(j)
        second = energy(x)-energy(j)-v*frequency(j)
        curvature += weight**2 * (first*dx + (-1 if fault == 'curvature' else 1)*second)
        forcing += (1 if fault == 'double' else 2) * (
            weight**2*v*derivative*(1 if fault == 'chain' else dx)
            + (0 if fault == 'edge' else weight*slope*v*potential))
    return direct, curvature, forcing


# Maximum degree is 15 after cancellation of dx in the correct integrand.
direct, curvature, forcing = map(integrate, zip(*(balances(F(k, 16)) for k in range(17))))
if direct:
    raise ValueError('skew average')
if curvature >= 0 or forcing <= 0 or curvature + forcing != direct:
    raise ValueError('two measure identity')
# Jump across a gap in a quadratic Hamiltonian. The discrete wedge has
# the opposite sign from the continuous curvature term if it straddles J.
left, right = F(-1, 3), F(1, 4)
jump = left*(-right**2/2)-right*(-left**2/2)
if jump <= 0:
    raise ValueError('jump guard')
print('PASS levels: skew product, two measures and a jump counterexample')
