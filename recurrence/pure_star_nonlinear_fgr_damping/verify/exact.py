"""Exact sign, normalization, and scale checks. Toy data only."""
from fractions import Fraction as F


def add(z, y):
    return z[0] + y[0], z[1] + y[1]


def mul(z, y):
    return z[0]*y[0] - z[1]*y[1], z[0]*y[1] + z[1]*y[0]


def sc(a, z):
    return a*z[0], a*z[1]


def pair(z, y):
    ans = (F(0), F(0))
    for x, w in zip(z, y, strict=True):
        ans = add(ans, mul(x, (w[0], -w[1])))
    return ans


def mv(mat, u):
    return [tuple(sum(c*z[j] for c, z in zip(row, u, strict=True))
                  for j in range(2)) for row in mat]


# A noncommuting frequency and metric model. Inner product linear first.
metric = [[F(4, 5), F(1, 10)], [F(1, 10), F(3, 4)]]
freq = [F(3, 7), F(-9, 8)]
la = F(11, 20)
norm = 2*la**2
d = [(F(2), F(-1, 3)), (F(5, 7), F(4))]
v = [(F(1, 5), F(7, 8)), (F(-2, 9), F(-6, 5))]
p = [mul((0, -s), z) for s, z in zip(freq, d, strict=True)]
vp = [add(add(mul((0, -s), m), mul((0, la), z)), q)
      for s, m, z, q in zip(freq, mv(metric, v), v, p, strict=True)]
work = mul((0, -la/norm), pair(v, d))[0]
stored = pair(mv(metric, vp), v)[0]
cross = pair(vp, d)[0]
assert work == -(stored + cross)/norm
assert work != -stored/norm and work != 0
assert pair(mv(metric, p), v)[0] == stored
print(f'reciprocity work={work} energy_derivative={stored} cross_derivative={cross}')
trace = F(13, 29)
assert la*trace/norm == trace/(2*la) != trace
assert F(8, 125)*4 > F(71, 500) and F(12, 125) < F(97, 1000)
assert 4*F(12, 125) < F(4, 3)
print(f'normalized Gamma={la*trace/norm} trace_square={trace} band comparisons OK')
# The third fast-time harmonic of a real product, computed by convolution.
def conv(a, b):
    ans = {}
    for j, u in a.items():
        for k, y in b.items():
            ans[j+k] = add(ans.get(j+k, (0, 0)), mul(u, y))
    return ans


s = F(7, 4)
tilt = F(5, 13)
r = F(-2, 7), F(4, 9)
dx = sc(-la*s*s/2, r)
lines = conv({1: (tilt, 0), -1: (tilt, 0)}, {-2: dx, 2: (dx[0], -dx[1])})
assert lines[-3] == sc(tilt, dx) != (0, 0)
assert conv({1: (tilt, 0)}, {-2: dx}).get(-3) is None
print(f'fast -3 real={lines[-3][0]} imag={lines[-3][1]}')
power = F(2, 7)
assert 1-F(7,2)*power == 0 and F(1,2)-power > 0
assert 1-3*power > 0 and 1-F(7,2)*F(1,3) < 0
# The signed edge primitive is the second-order Taylor difference
# of u^(k+1)/(k+1). Its first two coefficients cancel identically.
idx = F(10001,10000)
assert ((idx+1)*idx/2)/(idx+1) == idx/2
assert idx-2 < 0 and idx-F(3,2) < 0
i0 = F(1, 37)
g = la*trace/norm
for t in [F(0), F(1, 2), F(37), F(10**5)]:
    i = i0/(1+2*g*i0*t)
    assert 1/i-1/i0 == 2*g*t
    assert -2*g*i0**2/(1+2*g*i0*t)**2 == -2*g*i*i
print(f'little-oh time exponent={power} flow margin={1-3*power} signed edge margin above {F(1,2)-power}')
print('rejected missing cross term, unnormalized trace, missing fast line and extrapolated time')

# Fixed-J positive-part inequality and the signed test for the missing mean.
f0 = [F(5), F(3), F(2), F(1)]
cut = F(5, 2)
f = f0[::-1]
def plus(y):
    return max(y, F(0))
assert sum(plus(y-cut) for y in f0) == sum(plus(y-cut) for y in f)
b = [1, 1, 0, 1]
assert sum(c*(y-x) for c,x,y in zip(b,f0,f,strict=True)) <= cut-f0[3]
assert f[3]-f0[3] > cut-f0[3]  # discarding the cumulative mean fails
angles = [(1,F(1,2)), (0,F(1,4)), (-1,0), (0,F(1,4))]
# weights include the test (1+cos)/2 and twice the uniform measure
assert sum(c*wt for c,wt in angles) == F(1,2)
print('fixed-J rearrangement and signed first harmonic OK, rejected omitted mean')
