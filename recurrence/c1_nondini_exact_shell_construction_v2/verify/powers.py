"""Sampled rational apertures and bookkeeping. This program proves no bound."""
from fractions import Fraction as F
import sys

fault = sys.argv[1:] or ['ok']
if len(fault) != 1 or fault[0] not in {'ok', 'enlarge', 'narrow', 'core', 'division',
                                       'shift', 'weight', 'trace', 'wrong-degree'}:
    raise ValueError('unknown power switch')
fault = fault[0]
for k in (2, 3, 4, 5, 7, 17, 32, 64):
    pole = F(k, k-1)
    prev = F(k-1, k-2) if k > 2 else F(5, 2)
    end = (pole+prev)/2
    if fault == 'enlarge' and k > 2:
        end = prev + F(1, 100)
    if fault == 'narrow':
        end = pole - F(1, 100)
    tested = [(m, n) for n in range(2, k+1) for m in range(1, n)
              if 1 < F(n, m) < end]
    if tested != [(k-1, k)]:
        raise ValueError('first fraction')
    # Evaluate pure energy products for each possible length on the scale s=w.
    def cost(order):
        return (1 if fault == 'wrong-degree' else 2)*(order-1)
    for length in range(2, k+1):
        raw = cost(k-length+1) + length
        if cost(k)-raw != length-2:
            raise ValueError('quadratic selection')
# Use exponents of w, omitting a common D and logarithmic factors.
h = F(2 if fault == 'core' else 4 if fault == 'division' else 3)
edge = F(2 if fault == 'weight' else 1)
disp = F(2 if fault == 'shift' else 6)
saved = min(5, disp)
if h/2-edge <= 0:
    raise ValueError('deleted core')
if saved-edge-h <= 0:
    raise ValueError('divided error')
power = F(1) if fault == 'trace' else F(4, 3)
if (power-1)*6 <= 0:
    raise ValueError('trace gain')
print('PASS powers: apertures, lengths and errors')
