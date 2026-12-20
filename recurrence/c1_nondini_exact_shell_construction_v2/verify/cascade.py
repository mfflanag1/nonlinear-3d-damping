"""Independent scalar reduction and a finite-dimensional response diagnostic."""
from fractions import Fraction as F
from math import comb
import sys

fault = sys.argv[1:] or ['ok']
if len(fault) != 1 or fault[0] not in {'ok', 'sign', 'half', 'detune', 'uncoupled', 'index'}:
    raise ValueError('unknown cascade switch')
fault = fault[0]
# x*y - y^2/2 = g*z. Generate a series, check against the square-root branch.
for x in (F(1), F(3, 2), F(11, 3)):
    g = F(5, 7)
    co = [F(0), g/x]
    for j in range(2, 13):
        term = sum(co[i]*co[j-i] for i in range(1, j))
        co.append((-1 if fault == 'sign' else 1)*term/
                  ((1 if fault == 'half' else 2)*(j if fault == 'detune' else 1)*x))
        model = F(comb(2*j-2, j-1), j*2**(j-1))*g**j*x**(1-2*j)
        if co[j] != model:
            raise ValueError('positive cascade')
# Test an algebraic rank-one response including the inverse. Choose a
# different first test component on a second orbit to distinguish the two.
vec = (F(1), F(-2), F(1))
test = (F(2), F(1), F(3))
def dot(a, b):
    return sum(x*y for x, y in zip(a, b))
denom = 13
source = tuple(-3*v for v in vec)
gain = 1 if fault == 'uncoupled' else 1/(1-dot(vec, vec)/denom)
field = tuple(gain*q for q in source)
if any(u-v*dot(vec, field)/denom != q for u, v, q in zip(field, vec, source)):
    raise ValueError('coupled field')
if dot(vec if fault == 'index' else test, field) != -F(117, 7):
    raise ValueError('off diagonal test')
print('PASS cascade: ordered products, square root branch, coupled test')
