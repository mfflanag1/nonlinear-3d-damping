"""Illustrations of the normalized inverse logarithm and paired integration."""
from math import fsum, log, log1p
import sys

fault = sys.argv[1:] or ['ok']
if len(fault) != 1 or fault[0] not in {'ok', 'plain', 'uncap', 'odd', 'one-sided'}:
    raise ValueError('unknown modulus switch')
fault = fault[0]

# Logarithmic scale u = log(1/s). The +2 makes the sampled law concave.
for end in [4.0, 16.0, 64.0]:
    step = end/4096
    mid = fsum(step*2/(2+step*(i+0.5)) for i in range(4096))
    target = end if fault == 'plain' else 2*log1p(end/2)
    if abs(mid-target) > 1e-5:
        raise ValueError('slope integral')
    for x in [1.25, 2.0, 4.0, 8.0, 16.0]:
        ratio = (2+end)/(2+end-log(x))
        if fault == 'uncap':
            ratio *= x
        if ratio > x:
            raise ValueError('concave cap')
# Constant and quadratic parts drop out in a symmetric deletion.
cut, width = 1/1024, 1/4
step = (width-cut)/1024
def numerator(x):
    return 2+3*x+x*x

def pair(x):
    other = 0 if fault == 'one-sided' else numerator(-x)
    return (numerator(x)+(1 if fault == 'odd' else -1)*other)/x

value = fsum(step*pair(cut+(i+0.5)*step) for i in range(1024))
if abs(value-6*(width-cut)) > 1e-11:
    raise ValueError('symmetric deletion')
print('PASS modulus: inverse log, cap and pole pairing')
