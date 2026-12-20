"""Exact arithmetic checks on an imposed dilation with a nonhomogeneous field."""
from fractions import Fraction as F
from itertools import product
import sys

fault = sys.argv[1:] or ['ok']
if len(fault) != 1 or fault[0] not in {'ok', 'stretch', 'convect', 'pole', 'flux'}:
    raise ValueError('unknown motion switch')
fault = fault[0]
# A unit scale jet (lambda, lambda', lambda'', lambda''') at one time.
a, acc, jerk = F(2, 5), F(-1, 7), F(3, 11)
adot = acc - a*a
beta = acc + (0 if fault == 'convect' else a*a)
bdot = jerk - acc*a + 2*a*adot
for r, p, angular in product([F(3, 4), F(5, 3)], [F(-1), F(4, 5)], [F(1, 8), F(7, 9)]):
    # F(t,r) = lambda^-3 G(r/lambda) - lambda'' r / lambda.
    g = 1/r**2 + r**2/31
    dg = -2/r**3 + 2*r/31
    field = g - acc*r
    fr = dg - acc
    ft = -3*a*g - a*r*dg - (jerk - acc*a)*r
    b = (a if fault == 'stretch' else -a)*p + beta*r
    if a + (a if fault == 'stretch' else -a):
        raise ValueError('radial area')
    force = angular/r**3 - field
    # Bracket obtained by applying each vector field to the other one's components.
    cr = b - (adot*r + p*a)
    cp = (-ft + a*r*(-fr - (2 if fault == 'pole' else 3)*angular/r**4)
          - (-adot*p + bdot*r + beta*p - a*force))
    if cr != -2*a*(p-a*r):
        raise ValueError('radial commutator')
    if cp != -2*a*(force-b):
        raise ValueError('centrifugal commutator')
    # Continuity for transported shell mass differs from the imposed source.
    material = -a*r*(fr + (3 if fault == 'flux' else 2)*field/r)
    if material-ft != a*field + (bdot+2*a*beta)*r:
        raise ValueError('continuity mismatch')
print('PASS motion: bracket, dilation and continuity')
