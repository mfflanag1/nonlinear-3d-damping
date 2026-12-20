# Diagnostic only. No comparison or computed bound is a proof input.
checks = 0


def paired(name, correct, broken):
    global checks
    if not correct or broken:
        raise RuntimeError(f"{name} at {checks + 1}: expected acceptance and rejection")
    checks += 1


from fractions import Fraction as Q
from math import comb, factorial, gcd


def ordered_path(n, wrong=False):
    """Integrate directly in consecutive time gaps after removing the first.

    The free gaps are t_j>=0, sum (j+1)t_j<=1, j=0,...,n.
    Each retained gap after crossing zero has multiplicity j.
    Entries carry the monomial factorials, independently of a cycle expansion.
    """
    size = n + 1
    poly = {(0,)*size: Q(1)}
    for i in range(size):
        out = {}
        for powers, coefficient in poly.items():
            for j in range(max(i, 1), size):
                p = list(powers)
                p[j] += 1
                w = j + int(wrong)
                out[tuple(p)] = out.get(tuple(p), 0) + coefficient * Q(w*p[j], j+1)
        poly = out
    return sum(poly.values()) / (factorial(size) * factorial(2*size))


for n in range(1, 11):
    constant = Q(comb(2*n, n-1), 2**(n+1) * factorial(2*n+2))
    paired('integrate path', ordered_path(n) == constant,
           ordered_path(n, True) == constant)
    print(f'ordered path n={n:2}   C={constant}')

# Additional ray with relative steps (-1,+2), time-dependent second input.
for k in range(10):
    val = sum(Q(comb(k, i)*(-1)**i, (i+2)*2**(i+2)) for i in range(k+1))
    by_parts = (1-Q(k+3, 2**(k+2))) / ((k+1)*(k+2))
    paired('second input argument', val == by_parts, val == 1/Q((k+1)*(k+2)))
    if k in [0, 6]:
        print(f'(-1,+2) input exponent {k}: M / (i pi nu conjugate(q1) Q) = {-4*val}')

# Changes of variables on a ray. Keep the probability angular convention.
for p in range(1, 24):
    for j in range(1, 24):
        if gcd(p, j) != 1:
            continue
        for m in range(1, 5):
            x = Q(3*p, 10*j)
            a = Q(7, 13)
            weight = Q(11, 17)
            slope = x*j*weight
            jac = Q(1, j)/a
            jump = x*weight/a
            if m > 1:
                paired('ray jump', slope*jac == jump, slope*jac*m == jump)
            if j > 1:
                paired('sheet Jacobian', slope*jac == jump, slope*jac*j == jump)
                paired('twist', j*x*a*j == j*j*x*a, j*x*a == j*j*x*a)

# Check the comparison mass calculation directly at t=1.
def endpoint(row):
    return sum(row), sum(i*c for i, c in enumerate(row))


N, Np = endpoint([1000000, -39450, -1239258, 420577, -162871])
D, Dp = endpoint([1000000, 4793897, 4409199, -1746383, 807846])
q = Q(-2*(Np*D-N*Dp), 29*D*D)
paired('outer mass', 0 < q < Q(3, 200) and 29**3*(q+Q(1,50000))**2 < Q(25,4),
       0 < q < Q(3, 200) and 29**3*(2*q+Q(1,50000))**2 < Q(25,4))
print('R45 rational comparator at outer test radius', q)

# phi''/xi via differentiating z(xi) successively on a nonquadratic well.
# V=z^2/2-z^3/24-E*z, z0=1.
E = Q(7, 8)
for i in range(1, 39):
    z = Q(i, 10)
    if z == 1:
        continue
    d, c, h = z-z*z/8-E, 1-z/4, Q(1, 4)
    xi2 = 2*(z*z/2-z**3/24-E*z-(Q(1,2)-Q(1,24)-E))
    # z'/xi=1/d, c z'^2+d z''=1, -h z'^3+3c z'z''+d z'''=0.
    zz = (1-c*xi2/d**2)/d
    zzz = (h*xi2/d**3-3*c*zz/d)/d
    chain = 3*zz/d+z*zzz
    e = d*d-c*xi2
    rhs = (3*e*(d-z*c)+xi2*z*d*h)/d**5
    paired('twist', chain == rhs and chain*d > 0, chain == 3*e*(d-z*c)/d**5)

# Exact outgoing trace in a scalar channel plus a zero row. Store pairs (Re,Im).
for t in [Q(1, 2), Q(3, 2), Q(2), Q(9, 7)]:
    for p in range(-3, 4):
        D = p*p + t**4
        x, y = t*t*p/D, t**4/D
        paired('outgoing optical identity', y == x*x+y*y, -y == x*x+y*y)
        paired('unitarity', (1-2*y)**2 + 4*x*x == 1, (1+2*y)**2 + 4*x*x == 1)
        # Inhomogeneous adjoint test, with an invisible kernel.
        for c in [Q(-4, 5), Q(3, 7), Q(5)]:
            b = Q(3, 11)
            u, v = (p*c-t**3*b)/D, (t*t*c+p*t*b)/D
            r = t*u+b
            if v:
                paired('Poisson adjoint', c*v+b*r == r*r+t*t*v*v,
                       -c*v+b*r == r*r+t*t*v*v)
            if r:
                paired('dressed trace', p*v == t*r, p*v == t*(r-b))

# Evaluate the four profile rows by Horner recurrence at rational z.
def horner(row, t):
    v, d = Q(0), Q(0)
    for a in row[::-1]:
        v, d = v*t+a, d*t+v
    return v, d


for z, yrange, qrange in [
        (Q('8.75'), (3154,3156), (717,718)),
        (Q('8.85'), (3118,3120), (708,709)),
        (Q('28.09'), (40,50), None),
        (Q('29'), (-30,-20), (139,141))]:
    t = z/29
    n, dn = horner([1000000,-39450,-1239258,420577,-162871], t)
    d, dd = horner([1000000,4793897,4409199,-1746383,807846], t)
    y = n/d
    q = -2*(dn-y*dd)/(29*d)
    def inside(v, interval, error):
        return interval[0] < 10000*(v-error) and 10000*(v+error) < interval[1]
    err = Q(15,100000)*t
    paired('cutoff profile', inside(y,yrange,err), inside(y,yrange,10*err))
    if qrange:
        err = Q(2,100000)
        paired('cutoff force', inside(q,qrange,err), inside(q,qrange,10*err))

# Check the fractional cusp of the central Poisson potential by applying
# the 3D radial Laplacian to r^(2+2b) before changing to squared radius.
for b in [Q(1,i) for i in (10000, 20000, 100000, 1000000)]:
    c = 4/((2+2*b)*(3+2*b))
    paired('cusp curvature', c*(1+b)*b == 2*b/(3+2*b),
           c*(1+b)*b == b/(3+2*b))
# For an ordered pair and its conjugate reversal sum both orientations,
# independently of the formula with the difference of weighted frequencies.
for base in [Q(4,3),Q(19,7),Q(9)]:
    for i in range(9):
        x, y = base+i, base+i+1
        for direction in (1,-1):
            x,y = direction*x,direction*y
            dot = (y-x)/2+(x-y)*(-1)/2
            corr = (base/abs(y)-1)*y-(base/abs(x)-1)*x
            paired('phase rotation', dot+corr == 0, dot-corr == 0)
# Square the reciprocal difference after multiplication by the free
# transport factor. Dropping that factor forfeits a full Abel width.
for size in (4, 11, 32, 105):
    width = Q(1,size)
    def outgoing(det):
        norm = det**2+width**2
        return det/norm, width/norm
    for i in range(-3,4):
        for j in range(-3,4):
            if i == j:
                continue
            x, y = i*width/4, j*width/4
            loss = sum((p-q)**2 for p,q in zip(outgoing(x),outgoing(y)))
            paired('Abel gain', x*x*loss <= size**2*(x-y)**2, loss <= size**2*(x-y)**2)

# Balance the two independent time scales and the material error.
for g in (Q(1,13),Q(1,7),Q(1,5)):
    rho, b = 1-g, (1-3*g)/2
    H = 2*g
    paired('relative energy rate', 2-rho == 2+rho/2-(1+b) == 1+g,
           2-3*rho/2 >= 1+g)
    paired('window', min(H/2,2*(1+g)/3-3*H/2,b) >= g,
           min(H/3,2*(1+g)/3-3*H/2,b) >= g)
paired('beyond one fifth', 2*(1+Q(1,5))/3-3*Q(1,5) == Q(1,5),
       2*(1+Q(201,1000))/3-3*Q(201,1000) >= Q(201,1000))
# R_t(x) = sum a_n t^n with a_n/i^n real. Check the derivative
# at material x when the phase carries y, after stripping i^(n+1).
for x in (Q(-1,4), Q(2,5), Q(1,3)):
    for y in (Q(-3,7), Q(0), Q(1,7)):
        for n in range(1, 17):
            a = (-x)**(n-1)/factorial(n)
            step = (-x)**n/factorial(n+1)
            observed = (n+1)*step+y*a
            paired('material free derivative', observed == (y-x)*a,
                   observed == (x-y)*a)
print(f'PASS 14A exact: {checks} comparisons and {checks} rejected controls')
