"""Rational balances and constructive negative controls. No data enter the paper."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, floor

hits = set()


def check(label, good, bad):
    if label in hits or not good or bad:
        raise SystemExit(f"failed or insensitive: {label} {good=} {bad=}")
    hits.add(label)
    print(f"PASS {label}")


def pair(label, expr, target, mutant):
    check(f"{label} = {target}, reject {mutant}", expr == target, expr == mutant)


# Vertices by elimination, rows a.x <= b. No floating point LP solver.
def solve(rows):
    a = [[F(v) for v in r] for r in rows]
    for i in range(len(a)):
        pivot = next((k for k in range(i, len(a)) if a[k][i]), None)
        if pivot is None:
            return
        a[i], a[pivot] = a[pivot], a[i]
        a[i] = [x / a[i][i] for x in a[i]]
        for j in range(len(a)):
            if j != i:
                a[j] = [x - a[j][i] * y for x, y in zip(a[j], a[i])]
    return tuple(row[-1] for row in a)


def feasible(rows, x):
    return all(sum(u*v for u, v in zip(row, x)) <= row[-1] for row in rows)


def optimum(rows):
    pts = {x for group in combinations(rows, len(rows[0])-1)
           if (x := solve(group)) and feasible(rows, x)}
    if not pts:
        raise SystemExit("empty LP")
    return min(pts)


# q, n=log_R N, w=-log_R u at D=1, r=R. Prices divided by e.
# Half-power spatial tail, unit derivative, scaled good set and exceptional volume.
regular = [(0,-1,0,-1), (-1,1,0,0), (0,0,-1,-1), (-1,0,1,0)]
pair("regular LP (q,n,w)", optimum(regular), (1,1,1), (F(139,120),1,1))
for k in [2, 10, 120, 10000]:
    for i, axes in enumerate([(0,1), (2,3)]):
        q = 1-F(1,k)
        rows = [regular[a] for a in axes]
        # Dual certificate from adding the rows, with no bounded search box.
        summed = tuple(map(sum, zip(*rows)))
        check(f"dual {i} excludes q={q}", feasible([summed], (1,1,1)),
              feasible([summed], (q,1,1)))

# Good/bad estimates after u=(A*e_left/r^2/D^2)^(1/3).
for r, d, z in product((F(0),F(2,5),F(1)), (F(0),F(3,7),F(1)), (F(-1),F(-5,2))):
    u=(z-2*r-2*d)/3
    good=u+r+d/2
    bad=(z-u-d)/2
    target=(r+z)/3-d/6
    pair(f"anisotropic price r{r} D{d} Ae{z}", (good,bad),
         (target,target), (target+F(1,8),target))
    if r:
        check(f"angle metric r{r} D{d} Ae{z}", bad==target, bad+r/2==target)
    pair(f"node count r{r} D{d} Ae{z}", target+(1-r)/3, (1+z)/3-d/6,
         (1+z)/3+d/6+F(1,9))

# Log LP minimize 3u+v (twice d0), u>=1 and 2u+v>=6 after closure.
logs = [(1,-3,-1,0),(-1,3,1,0),(0,-1,0,-1),(0,-2,-1,-6),(0,0,-1,0)]
# First variable is the objective itself.
pair("regular log LP", optimum(logs), (7,1,4), (6,1,3))
pair("Hölder level exponent", 1-F(1,2)-F(1,6), F(1,3), F(1,2))
pair("Schur log plus levels after closure", (2-F(4,3))*F(3,2), 1, F(1,2))
for p in [-1,0,1]:
    pair(f"continuous Schur speed p={p}", F(2*p+2+1,2), p+F(3,2),p+F(5,2))
    if p>=0:
        pair(f"sampled speed p={p}", p+F(3,2)-1, p+F(1,2),p+F(3,2))

# Mixed bound q, a with cutoff sigma=R^-a. Bottom area and anchor precision.
mixed=[(0,-2,-1),(-1,3,0),(-2,0,-3),(-1,1,-1)]
pair("mixed LP", optimum(mixed), (F(3,2),F(1,2)), (1,F(1,2)))
for d in [F(0),F(1,7),F(1,2),F(3,4),F(1)]:
    r=1-d
    costs=[r+d, r+F(1,2), F(3,2)*r+d/2, r/2+F(1,4)+d/2,
           d/2+2*r-6+d/2, r/2+d/2-F(1,2)]
    bounds=[1,F(3,2),F(3,2),F(3,4),-4,0]
    # The alternative calculations eliminate r using rD=R. Each rival
    # keeps an extra half-power of the block or drops half the frequency gain.
    reduced=[1,F(3,2)-d,F(3,2)-d,F(3,4),-4-d,0]
    for name, value, cap, independent in zip(("chart","mask","lag","angle","floor","discard"),
                                              costs,bounds,reduced):
        check(f"mixed {name} D{d} price {value} <= {cap}",
              value<=cap and value==independent, value+F(1,2)==independent)
    for a in (F(0),F(1,6),F(1,2)):
        # Tiling count R^a, mass per square R^-d in the sparse branch.
        if d<=a:
            pair(f"sparse L1 D{d} s{a}", (a-d)/2-a/2, -d/2, -(d+1)/2)
        else:
            check(f"dense interval fits D{d} s{a}", -d<=-a, -a<=-d)
            pair(f"dense L1 D{d} s{a}", -d/2+a/2-a/2, -d/2, -(d+1)/2)
        pair(f"weighted lag D{d} s{a}", d+(a-d)/2-a, (d-a)/2, (d+a+1)/2)

for q,u,v,gamma,p,b,dc in (
    (F(1),F(1),F(4),F(1,2),F(4,3),F(4),F(7,2)),
    (F(3,2),F(3),F(0),F(3,5),F(5,4),F(27,5),F(24,5)),
    (F(139,120),F(12),F(0),F(139,259),F(259,199),F(4915,259),F(4776,259))):
    t=1/(q+1)
    y=(u-v)*t
    k=1/(q+F(1,2))
    L=u+v*k/2
    for name, val, exact in [
        ("free time",1-t,gamma),("source time",q*t,gamma),
        ("free log",2*u-y,dc),("source log",u+v+q*y,dc),
        ("root free",1+k/2,p),("root source",2-q*k,p),
        ("root log",u+v-q*v*k,L),("borderline Holder",(L-b*p/2)*2/(2-p),-1)]:
        pair(f"q={q} {name}", val, exact, exact-F(1,100))
    for sign in [-1,0,1]:
        threshold=b+F(sign,1000)
        test=(L-threshold*p/2)*2/(2-p)<-1
        check(f"q={q} strict summability b={threshold}", test==(sign>0),test!=(sign>0))

# Compactness interpolation, including the central endpoint.
for a,b in [(0,3),(1,8),(7,9),(23,24)]:
    for k in (1,2,3):
        x=F((4-k)*a+k*b,4)
        left=F(b**4-x**4,b**4-a**4)
        right=1-left
        f=lambda t: 3*t**4+(0 if not a else -7)
        pair(f"r4 interpolation {a},{x},{b}",left*f(a)+right*f(b),f(x),
             F(4-k,4)*f(a)+F(k,4)*f(b))
        check(f"maximum principle {a},{x},{b}",
              left*a**3+right*b**3<=x**3, F(4-k,4)*a**3+F(k,4)*b**3<=x**3)
pair("short crossings, area times Jacobian", 2+1, 3, 2)
pair("relative grazing", 1+F(1,2), F(3,2), F(1,2))
pair("absolute grazing at r=h", 1+F(1,2)-F(1,2), 1, F(3,2))
for power in (F(3),F(3,2)):
    check(f"trim smallness power {power}",power*(1/power+F(1,100))>1,power*(1/power)>1)

# Exact Chebyshev orthogonality and support-line identity in the mixed lemma.
def moment(k):
    return F(0) if k%2 else F(comb(k,k//2),2**k)
for k in (0,1):
    pair(f"critical family moment {k}",2*moment(k+2)-moment(k),0,moment(2*k))
for t in [F(1,4),F(1,2),F(3,2),F(3)]:
    # x=t^3, affine test=1
    check(f"strict tangent residual t={t}",
          3*t**5-5*t**3+2>0, 3*t**5-5*t**3+2<0)
for s,W,l in ((1,2,1),(2,3,3),(3,4,7)):
    x=2*s*W-s*s-l
    # Multiply by 4*x^(5/2) in the interior. The distribution proof uses homogeneity.
    op=lambda c: 3*(s*s-2*s*W+l)+2*c*x
    pair(f"null operator s={s}",op(F(3,2)),0,op(1))

for q in [F(0),F(1,3),F(1,2),F(3,4),F(99,100),F(9999,10000)]:
    r=min(F(3,2),3/(2*q+1))
    gain=min(F(1,4),(1-q)/(2*q+1))
    pair(f"pulse ratio q={q}",max((1-r)/2,q*r-1),-gain,0)
    eps=gain/4
    M=3+floor(1/(2*eps))
    check(f"pulse area q={q}",2*eps<gain,4*eps<gain)
    check(f"finite order q={q} M={M}",F(1,2)-M*eps<-2*eps,F(1,2)-(M-2)*eps<-2*eps)
    check(f"parameter drift q={q}",F(1,2)-1-eps<-2*eps,F(1,2)-eps<-2*eps)

print(f"{len(hits)} exact paired checks. Rational arithmetic only.")
