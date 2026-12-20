"""Independent exact arithmetic diagnostics. All stellar inequalities are in the paper."""
from fractions import Fraction as F
from math import comb


def integrate(poly):
    return sum(F(c, j+1) for j, c in enumerate(poly) if not j % 2)


projection = integrate([1, 0, -5, 0, 7, 0, -3])/integrate([1, 0, -2, 0, 1])
assert projection == F(4, 7) and projection != F(1, 2)
fourth = F(comb(4, 1), 16)
assert fourth == F(1, 4)
print(f'fundamental projection={projection} fourth longitude coefficient={fourth}')
for m in (6, 13, 41):
    b = F(1, 1000*m)
    q = 1 - (m-5)*b/4
    bp = (m-1)*b/(4*q)
    assert q*(1+bp) == 1+b and q*(1+5*bp) == 1+m*b and 5*bp*q >= m*b
    assert q < 1
assert F(100-22, 4) > 17 and 140 - 17 > 100+2
print('fifth-clock absorption and larger-dipole exponent conversions OK')

# Uniform-node collocation and exact elimination instead of the monomial rule.
def recover(values):
    n = len(values)-1
    mat = []
    for i, value in enumerate(values):
        x = F(i, n)
        mat.append([comb(n, j)*x**j*(1-x)**(n-j) for j in range(n+1)] + [value])
    for col in range(n+1):
        v = mat[col][col]
        mat[col] = [item/v for item in mat[col]]
        for j in range(n+1):
            if j != col:
                w = mat[j][col]
                mat[j] = [a-w*b for a, b in zip(mat[j], mat[col], strict=True)]
    return [row[-1] for row in mat]


def curvature(x, m, b, t, side):
    q = 1+m+2*x
    d = t-3+m
    expr = ((9*d+6-2*m)*q - 5*m*d*d/q + 3*d*d - 8*d*m +
            9*d + 3*m*m - 12*m + 9 - F(6, 5)*t*t - 24*b*d)
    bound = F('.46')-F('1.4')*x if side == '+' else F('.5')-3*x*x
    return m*q*expr - 9*bound*q**4*(1+x-b)**2


def minimum(side, upper_b, upper_t):
    rows = []
    n = 11 if side == '+' else 8
    for i in range(n+1):
        if side == '+':
            x = F('0.3')*i/n
            b = [F('.17')*(1+F('.8')*x), F('.266')*(1+2*x)][upper_b]
            t = [F('4.5')*(1+x), F(9)][upper_t]
            lo, hi = F('.45')-F('1.8')*x+F('2.25')*x**2, F('.86')
        else:
            x = F(i-n, 4*n)
            b = [F('.1'), F('.266')*(1+F('.8')*x)][upper_b]
            t = [F('4.7')*(1+F('1.37')*x), F('5.6')*(1+10*x/9)][upper_t]
            lo, hi = F('.47')-F('1.2')*x, F('.86')-F('2.2')*x
        rows.append(recover([curvature(x, lo+(hi-lo)*j/4, b, t, side)
                             for j in range(5)]))
    return min(min(recover(col)) for col in zip(*rows, strict=True))


for side, margins in [('+', ('.84','20','.80','16')), ('-', ('1.23','5.71','.96','1.01'))]:
    results = [minimum(side, j, k) for j in range(2) for k in range(2)]
    print('dipole curvature', side, *(str(v) for v in results))
    assert all(a > F(b) for a, b in zip(results, margins, strict=True))
    assert min(results) < max(map(F, margins))

lower = [3, -F(84, 25), F(1, 3), F(1, 2)]
def residual(u):
    m = sum(c*u**i for i, c in enumerate(lower))
    dm = sum(i*lower[i]*u**(i-1) for i in range(1, 4))
    return u*(m+2*u-1)*dm - m*(3-m-F(28, 5)*u)
coeffs = [-2338,-1477,-5203,-10952,-1138]
for i in range(9):
    u = F(i, 8)
    assert 3750*residual(u) == u*u*sum(a*u**j*(1-u)**(4-j) for j, a in enumerate(coeffs))
def moment(poly, degree):
    return sum(F(c)*F(1, 4)**(i+degree+1)/(i+degree+1) for i,c in enumerate(poly))


polys = (('.46','-1.65'), ('.5','-1','-3','6'))
a, b = ([moment(poly,j) for poly in polys] for j in (0,1))
assert F('.063') < a[0] < F('.064') and F('.083') < a[1] < F('.084')
assert b[0] < F('.0058') and b[1] < F('.0087')
slope = sum(a)*7/22 - F('.77')*sum(b)
assert F('.035') < slope < F('.036') and 2*F('.035')/F('.42') > F('.16')
print(f'branch moments={a}, {b} shift lower bound={slope}, rejected .036')


def radius_gap(u):
    b = F('1.36')-u/3-u*u/2
    return (F('.69')+F('.36')*u-F('.39')*u**2-F('.29')*u**3)*(2-u*b)-b


rgap = min(min(recover([radius_gap(F(i+6*j, 12)) for i in range(7)])) for j in range(2))
assert rgap >= F('.01')
assert F(4,21)*F('43.3') < F('8.25')
assert 2*F(1,2) == 1 and F(1,2) != 1  # two signs in the positive-frequency sum
assert F('.5') + F('1.375')*F('1.46')/(4*F('3.1415')) < F('.66')
print(f'radius minorant={rgap}, paired frame weight=1, angular bound below .66')

# Compare the rounded endpoint table by fourth powers, including the cutoff cost.
L, gamma, d0 = map(F, ('3.85','.66','.16'))
table = [('1.638','.049'), ('2.214','.181'), ('3.200','.574'),
         ('4.416','1.380'), ('5.727','2.512')]
sums = []
for j,(upper1,upper0) in enumerate(table):
    x = F('.04')*4**j
    total = gamma*F(upper1)+(1-gamma)*F(upper0)+16*gamma*d0/(3*L)
    sums.append((3*total/2)**4/(L**3*x))
assert F('1.52')**4 < max(sums) < F('1.524')**4
assert F('1.524')*F('1.016') < F('1.549') < F(31,20)
print('upper endpoint comparison passes at 1.524, fails at 1.52, strict gap after interpolation')

# A rational Neumann point, with y tangent to the sphere.
q = (F(3, 5), F(4, 5), F(0))
y = (F(-4), F(3), F(2))
a = (F(-2), F(2), F(0))
def dot(x, z):
    return sum(u*v for u, v in zip(x, z, strict=True))
aq = tuple(u*v for u, v in zip(a, q, strict=True))
dy = tuple(-u+(dot(q, aq)-dot(y, y))*v for u, v in zip(aq, q, strict=True))
for z in (3, 7, 11):
    def op(x, r):
        return sum(x[i]*r[i]/(z-a[i]) for i in range(3))
    u, v, w = op(q, q), op(q, y), op(y, y)
    du, dv, dw = 2*v, w+op(q, dy), 2*op(y, dy)
    assert du*(1+w)+u*dw-2*v*dv == 0 and du != 0
print('Neumann generating function conserved, single-term control rejected')
