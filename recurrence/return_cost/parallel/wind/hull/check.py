"""Finite controls of identities used in the three manuscripts."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import cos, sin, pi, log, atan2, sqrt
from pathlib import Path
import os
import re

assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
assert os.getenv("OPENBLAS_NUM_THREADS") == os.getenv("OMP_NUM_THREADS") == "1"
assert os.getenv("PYTHONDONTWRITEBYTECODE") == "1"
print("One low-priority process and one-thread environment checked.")


def costs():
    # Twice the action for a convex signed Hamiltonian, integer lattice.
    # The forcing is deliberately not translation invariant.
    angles = range(-4, 5)
    labels = range(-2, 3)

    def step(k, x, y):
        return (y-x-1)**2 + (k*x+4) % 5 + (y-2*k) % 3

    def increasing(values, sign):
        for a, b in combinations(angles, 2):
            for j, k in combinations(labels, 2):
                gain = values[k, b]-values[k, a]-values[j, b]+values[j, a]
                assert sign*gain >= 0

    forward = {(j, x): -2*j*x+(x*x % 3) for j in labels for x in angles}
    backward = {(j, x): 2*j*x for j in labels for x in angles}
    n = 0
    wrong = 0
    for t in range(1, 7):
        increasing(forward, -1)
        increasing(backward, 1)
        f = {(j, y): min(forward[j, x]+step(t, x, y) for x in angles)
             for j in labels for y in angles}
        b = {(j, x): min(step(7-t, x, y)+backward[j, y] for y in angles)
             for j in labels for x in angles}
        for j, k in combinations(labels, 2):
            for u, v in combinations(angles, 2):
                for y, z in combinations(angles, 2):
                    def slack(label, x, target):
                        return forward[label, x]+step(t, x, target)-f[label, target]
                    bound = 2*(v-u)*(z-y)
                    assert slack(j, v, y)+slack(k, u, z) >= bound
                    wrong += int(slack(k, v, y)+slack(j, u, z) < bound)
                    n += 1
        forward, backward = f, b
    increasing(forward, -1)
    increasing(backward, 1)
    assert wrong > 0
    print(f"Lifted uncrossing   {n} tests, opposite label order fails {wrong} times.")


def shear():
    # H(i)=4i-i^2/2. Tilt K minimizes at constant i=K.
    # The material rank at the start is i-a*sin(x).
    K, a = 1.7, .32
    x = 1.55*pi
    J = K-a*sin(x)
    assert J > K+.25
    assert 1-8*a*cos(0) < 0
    print("Concave rotor       initial mismatch %.6f, angular derivative %.6f." %
          (J-K, 1-8*a))
    counts = []
    for t in (80, 320, 1280):
        # Test angular order by root counts along a fixed final angle.
        theta = .35
        n = 240*t
        levels = [J-.1+q*.02 for q in range(11)]
        gradient = 0.
        yprev = None
        r = [0]*len(levels)
        for k in range(n+1):
            i = J-.55+1.1*k/n
            u = theta-t*(4-i)
            y = i-a*sin(u)
            if yprev is not None:
                for ix, level in enumerate(levels):
                    r[ix] += int((level-y)*(level-yprev) < 0)
            yprev = y
            gradient += abs(y-i)*abs(1-t*a*cos(u))*1.1/n
        rates = [min(t, count)/t for count in r]
        # Each full angular period in the strip of width 2*a contributes
        # two crossings away from the two turning ends.
        assert max(abs(x-2*a/pi) for x in rates) < 5/t
        assert gradient/t > .02
        counts.append(sum(rates)/len(rates))
        print(f"Rotor at {t:4d}       mean count/time {counts[-1]:.6f}, "
              f"weighted variation/time {gradient/t:.6f}.")
    assert max(counts)-min(counts) < .012
    # In an isochronous, untwisted model the same test has exactly one root.
    assert 1/1280 < counts[-1]/100


def square():
    # Exhaust all supports in the 4 x 4 grid. Equality of index sums
    # enforces strict reversal independently of within-cell positions.
    n = 4
    cells = list(product(range(n), repeat=2))
    maximum = 0
    forced = 0
    for k in range(len(cells)+1):
        for sub in combinations(cells, k):
            repeated = len({x+y for x, y in sub}) < k
            if repeated:
                assert any((a-c)*(b-d) < 0 for (a, b), (c, d) in combinations(sub, 2))
                forced += 1
            else:
                maximum = max(maximum, k)
    assert maximum == 2*n-1
    # Sharp occupancy for no strict reversal includes all cells of a staircase.
    staircase = [(q, 0) for q in range(n)]+[(n-1, q) for q in range(1, n)]
    assert len(staircase) == maximum
    assert all((a-c)*(b-d) >= 0 for (a, b), (c, d) in combinations(staircase, 2))
    print(f"Grid reversal       {forced} forced supports, staircase size {maximum}.")


def secant():
    # An increasing degree-one lift of period 1 with a plateau and a jump.
    # Primitive integration must include intervals skipped at the jump.
    n = 2000
    h = 17
    def lift(q):
        period, i = divmod(q, n)
        return period+Q(max(i-500, 0), n)+Q(int(i >= 1300), 4)

    def primitive(y):
        # Periodic perturbation of a primitive of mean slope 3.
        u = y-y.numerator//y.denominator
        return 3*y + u*(1-u)

    total, retained, jump_mass, mass = 0, 0, 0, 0
    for i in range(n):
        x, y = lift(i), lift(i+h)
        assert y >= x
        mass += (y-x)/h
        cost = (primitive(y)-primitive(x))/h
        total += cost
        if y-x > Q(1, 5):
            jump_mass += (y-x)/h
        else:
            retained += cost
    assert total == 3 and mass == 1
    assert abs(total-retained) > Q(1, 2)
    assert abs(total-retained) <= 4*jump_mass
    print(f"Lift quadrature     exact integral {total}, missing mass {float(jump_mass):.6f}, "
          f"cost of omissions {float(total-retained):.6f}.")


def frame():
    # Area-preserving kicked rotor, precisely differentiated.
    def image(state, k):
        x, i = state
        j = i+.00017*sin(x+.31*k)
        return x+2.1-j, j
    def push(state, vector, k):
        x, _ = state
        a, b = vector
        q = b+.00017*cos(x+.31*k)*a
        return a-q, q
    def det(a, b):
        return a[0]*b[1]-a[1]*b[0]

    errs = []
    for h in (.005, .0025, .00125):
        z, zx, zj = (.3, .91), (.3+h, .91), (.3, .91-h)
        tangent, error, last = (1., 0.), 0., 1.
        for k in range(55):
            a = tuple((u-v)/h for u, v in zip(zx, z))
            b = tuple((u-v)/h for u, v in zip(zj, z))
            error = max(error, abs(det(a, b)+1), abs(a[0]-tangent[0]))
            assert a[0] > 0 and b[0] >= 0
            if k:
                assert a[0] > .9 and last+a[0] > 0
            last = a[0]
            tangent = push(z, tangent, k)
            z, zx, zj = image(z, k), image(zx, k), image(zj, k)
        errs.append(error)
    assert errs[2] < .65*errs[1] < .65**2*errs[0]
    # A large matrix can still look bounded on two collinear probes.
    a = (1, 0)
    b = (2, 0)
    assert det(a, b) == 0
    print("Moving frame       maximum defects "+" ".join(f"{x:.8g}" for x in errs))


def entropy():
    # Independently check Riccati and log signs via the variational vector.
    m = Q(3, 7)
    h_ii = Q(-5, 3)
    w_xx = Q(2, 5)
    w_xi = Q(-1, 11)
    v = (Q(4), 4*m)
    dv = (w_xi*v[0]+h_ii*v[1], -w_xx*v[0]-w_xi*v[1])
    slope = (dv[1]*v[0]-dv[0]*v[1])/v[0]**2
    assert slope == -w_xx-2*w_xi*m-h_ii*m*m
    assert dv[0]/v[0] == w_xi+h_ii*m
    for k in range(-32, 33):
        z = 2.**k
        div = z-1-log(z)
        assert div >= .12*((z-1)**2 if z <= 2 else abs(z-1))
    # Excluding very small mass can lose finite secant weight.
    zbig = 10**6
    assert (zbig-1-log(zbig))/zbig > .999
    print(f"Riccati            slope derivative {slope}, log derivative {dv[0]/v[0]}.")


def exponents():
    beta = Q(1, 1000)
    step = Q(1, 4)-5*beta/4
    assert step-beta > 0
    assert min(Q(19, 40)-beta, step)-2*beta > Q(1, 5)
    assert min(2, Q(19, 10)*Q(5, 4))-2*beta > Q(19, 10)
    assert Q(1, 5) > beta
    assert 1-4+9 == 6
    assert 2*9+1+4 == 23
    assert 1-Q(2, 5)*(1+Q(1, 8)+Q(1, 2)) == Q(7, 20)
    assert 1+Q(1, 8)-Q(1, 16)-Q(1, 2) == Q(9, 16)
    print("Powers             frame, crossing group and transiting packet margins checked.")


def chord_cut():
    # Clockwise chords about two different reference labels under a shear.
    # Continuous angle changes use independent fine steps while the cut
    # losses are evaluated only at integer endpoints.
    def point(i, angle):
        return sqrt(2*i) * complex(cos(angle), -sin(angle))

    def angle(z):
        return (-atan2(z.imag, z.real)) % (2*pi)

    def chord(i, k, phi, t):
        return point(i, phi+(3-i)*t) - point(k, (3-k)*t)

    def primitive(i, k, phi, t):
        return angle(point(i, phi+(k-i)*t)-point(k, 0))

    t = 250
    for i in (.8, 1.4, 1.6, 1.8, 3.):
        phi = .021
        rotations = []
        for k in (.4, 1.5):
            arc = 0.
            z = chord(i, k, phi, 0)
            for j in range(1, t*64+1):
                u = chord(i, k, phi, j/64)
                q = u*z.conjugate()
                arc -= atan2(q.imag, q.real)
                z = u
            branch = primitive(i, k, phi, t)-primitive(i, k, phi, 0)
            correction = arc-(3-k)*t-branch
            cuts = max(0, -(phi+(k-i)*t)//(2*pi)+1) if i > k else 0
            assert abs(correction+2*pi*cuts) < 1e-8
            rotations.append(arc)
        upper = rotations[1]-(3-1.5)*t
        lower = rotations[1]-rotations[0]
        assert upper < 2*pi and lower < 4*pi
        if i > 1.5:
            assert upper < 0
        else:
            assert lower < 0
        print(f"Angular comparison i={i:3.1f}, upper {upper:9.3f}, lower {lower:9.3f}.")


def tilted_turns():
    # Keep lifts integral, using period 8. D has larger positive tilt.
    d = [-3+4*k for k in range(9)]
    p = [2*k for k in range(9)]
    # D-P crosses 0 at step 2, then 8 at step 6.
    da = [u if k < 2 else (p[k] if k < 6 else u-8) for k, u in enumerate(d)]
    pa = [u if k < 2 else (d[k] if k < 6 else u+8) for k, u in enumerate(p)]

    def action(points, tilt):
        return sum((y-x)**2 + tilt*(y-x) for x, y in zip(points, points[1:]))

    gain = action(d, 5)+action(p, 2)-action(da, 5)-action(pa, 2)
    reverse = action(d, 2)+action(p, 5)-action(da, 2)-action(pa, 5)
    assert gain >= 8*(5-2) and reverse < 0
    print(f"Two turn exchanges gain {gain}, reversed tilts {reverse}.")


def ray_difference():
    # A circle around one interior center has nonzero relative winding.
    # The angular difference is counted by crossings of the connecting segment.
    n, winds = 20000, 31
    left, right = complex(1, .5), complex(1, 1.5)
    total, count = 0., 0
    z = left+.3*complex(cos(.41), sin(.41))
    for j in range(1, n+1):
        th = .41+2*pi*winds*j/n
        u = left+.3*complex(cos(th), sin(th))
        if (z.real-1)*(u.real-1) < 0 and .5 < z.imag < 1.5:
            count += 1
        for center, sign in ((left, 1), (right, -1)):
            q = (u-center)*(z-center).conjugate()
            total -= sign*atan2(q.imag, q.real)
        z = u
    assert count == winds and abs(total+2*pi*winds) < 1e-9
    # A vertical ray above the upper endpoint misses these turns.
    assert left.imag+.3 < right.imag
    print(f"Interior segment   cuts {count}, argument difference {total/(2*pi):.6f} turns.")


def thin_peaks():
    # Smoothly attach narrow groups of cosine peaks to a constant.
    # At height 1/2 the common discrepancy sign is preserved on a ray.
    for n in (10, 100, 1000):
        width = Q(1, n*n)
        for sigma, alpha in product((-1, 1), repeat=2):
            signs = []
            for j in range(2*n):
                phase = (2*j+1)*pi/2
                w = sigma*(1+width*Q(2*j+1, 4*n))
                assert 1 < sigma*w < 1+width
                height = (1-alpha*cos(phase))/2
                assert abs(height-.5) < 1e-10
                assert alpha*(height-(1-alpha)/2) > .49
                signs.append(1 if sigma*alpha*sin(phase) > 0 else -1)
            assert sum(signs) == 0
            assert min(signs.count(s) for s in (-1, 1)) == n
            assert len(signs[1:]) == 1+2*min(signs[1:].count(s) for s in (-1, 1))
        print(f"Thin peaks         {n} per sign at width {width} on either half-line.")


def exchange_margin():
    # Local strict saving at a tie. The Hessian of G=(y-x)^2/2
    # in one interior angle of the two-step sum equals two.
    n, exact_ties = 0, 0

    def energy(v):
        return sum((y-x)**2/2 for x, y in zip(v, v[1:]))
    for a, b in product(range(10), repeat=2):
        if not a+b:
            continue
        x, y, z, w = Q(-a), Q(0), Q(b), Q(0)
        original = [[2*x-z, x, z, 2*z-x], [2*y-w, y, w, 2*w-y]]
        exchanged = [[2*x-z, x, w, 2*w-y], [2*y-w, y, z, 2*z-x]]
        total = sum(map(energy, original))
        saved = total-sum(map(energy, exchanged))
        assert saved == a*b
        if not saved:
            exact_ties += 1
        row, j = (0, 1) if b >= a else (1, 2)
        path = exchanged[row]
        path[j] = (path[j-1]+path[j+1])/2
        additional = total-sum(map(energy, exchanged))-saved
        assert additional == Q(max(a, b)**2, 4) > 0
        n += 1
    print(f"Corner exchange    {n} exact checks, {exact_ties} ties with strict improvement.")


def interlacing():
    # Read binary level hits in speed order. Runs of s can be visited
    # in arbitrary order on the moving arc. Each extra run of s requires
    # a disjoint speed interval of macroscopic height difference.
    n, repeated = 0, 0
    for word in product((0, 1), repeat=14):
        runs = [j for j, z in enumerate(word) if z == 0 and
                (j == 0 or word[j-1] == 1)]
        intervals = [(j, word.index(1, j)) for j in runs[:-1]]
        assert len(runs) <= len(intervals)+1
        assert all(word[j] != word[k] for j, k in intervals)
        assert all(k < p for (_, k), (p, _) in zip(intervals, intervals[1:]))
        repeated += int(word.count(0) > len(runs))
        n += 1
    # For a spiral with successive radii differing by one, a path in
    # the channel halfway between turns meets the same ray in between.
    for turns in (2, 11, 101):
        arc = [Q(5, 4)+k for k in range(turns)]
        path = [z+Q(1, 2) for z in arc]
        assert all(x < y < z for x, y, z in zip(arc, path, arc[1:]))
    print(f"Interlacing        {n} words, {repeated} with repeated hits in one group.")


def layer_cost():
    # Exact layer identity and conditional kinetic energies, one fiber.
    # Integrate (w-c)^2-A over represented intervals.
    def moment(interval, c, A):
        x, y = interval
        return ((y-c)**3-(x-c)**3)/3-A*(y-x)
    def size(interval):
        return interval[1]-interval[0]
    layers = [[(Q(-4), Q(-2)), (Q(1), Q(6))],
              [(Q(-3), Q(-2)), (Q(2), Q(3))],
              [(Q(2), Q(3))]]
    mass, impulse, conditional, defect = Q(0), Q(0), Q(0), Q(0)
    for z, R in zip(layers, (Q(3), Q(1), Q(-1))):
        A = R*abs(R)
        m = sum(map(size, z))
        u = sum(size(interval)*sum(interval)/2 for interval in z)/m
        mass += m
        impulse += m*u
        conditional += m*u*u
        centered = sum(moment(interval, u, A) for interval in z)
        assert centered+m*u*u == sum(moment(interval, 0, A) for interval in z)
        assert centered >= m**3/12-A*m
        radius = max(Q(0), R)
        stellar = (u-radius, u+radius)
        coordinates = sorted(set([t for pair in z+[stellar] for t in pair]))
        direct = Q(0)
        for l, h in zip(coordinates, coordinates[1:]):
            w = (l+h)/2
            if any(x < w < y for x, y in z) != (abs(w-u) < radius):
                direct += abs(moment((l, h), u, A))
        assert direct == centered-moment(stellar, u, A)
        defect += direct
    assert conditional > impulse**2/mass
    print(f"Layer moments      mean {impulse**2/mass}, conditional {conditional}, "
          f"symmetric difference cost {defect}.")


def references():
    targets = re.findall(r"\[[^\]]+\]\(([^)]+)\)", Path("README.md").read_text())
    outputs = {"main.pdf", "power.pdf", "local.pdf", "checks.log"}
    assert all(path in outputs or Path(path).is_file() for path in targets)
    print(f"Reading guide      {len(targets)} input and output links checked.")
    for name in ("main", "power", "local"):
        src = Path(name+".tex").read_text()
        labels = re.findall(r"\\label\{([^}]+)\}", src)
        refs = re.findall(r"\\(?:eq)?ref\{([^}]+)\}", src)
        bibliography = set(re.findall(r"\\bibitem\{([^}]+)\}", src))
        cites = set(re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", src))
        assert len(set(labels)) == len(labels)
        assert set(refs) <= set(labels)
        assert bibliography == cites
        print(f"{name+'.tex':18s} {len(labels)} labels, {len(refs)} references, "
              f"{len(cites)} cited manuscripts.")


if __name__ == "__main__":
    costs()
    shear()
    square()
    secant()
    frame()
    entropy()
    exponents()
    chord_cut()
    tilted_turns()
    ray_difference()
    thin_peaks()
    exchange_margin()
    interlacing()
    layer_cost()
    references()
    print("Finite controls passed. These tests do not certify the theorems.")
