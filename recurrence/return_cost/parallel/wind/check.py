"""Independent finite controls for equations in main.tex. No proof by quadrature."""
import os
from math import atan2, cos, log, pi, sin, sqrt
import cmath

assert os.getenv("OPENBLAS_NUM_THREADS") == os.getenv("OMP_NUM_THREADS") == "1"
assert os.getenv("PYTHONDONTWRITEBYTECODE") == "1"
assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
print("Priority and single-worker environment checked.")


def orbit(i, theta):
    return 4 + sqrt(2 * i) * complex(cos(theta), -sin(theta))


def increment(z, u):
    d = u * z.conjugate()
    return -atan2(d.imag, d.real)


def period_test():
    i, j, b = 1.1, 0.9, 0.08
    for turns in (1, 7, 31):
        n = turns * 1024
        step = 2 * pi * turns / n
        z = orbit(i, 0)
        c = orbit(b, 0.2)
        value = 0
        arg = 0
        for k in range(1, n+1):
            u = orbit(i, k * step)
            v = orbit(b, 0.2 + 3*k * step)
            value += (u.real-z.real) * (z.imag+u.imag)/2 - (i-j)*step
            arg += increment(z-c, u-v)
            z, c = u, v
        residual = value-j*arg
        print(f"period    {turns:2d} turns raw {value:.6f} corrected {residual:.6f}")
        assert abs(residual) < 5e-5 * turns
        assert abs(value) > 5 * turns


def orbit_means():
    # H=-1/(2(1+i)^2), u=(1+i)^(-3); circular angle coordinates
    # are a symplectic toy model, with  w dr/dt evaluated directly.
    j = 0.94
    def h(i):
        return -0.5 / (1+i)**2
    def u(i):
        return (1+i)**-3
    def observed(i, b):
        n, dt = 180000, 0.08
        z, c = orbit(i, .71), orbit(b, 0)
        total = 0.
        for k in range(1, n+1):
            y = .71 + u(i) * k * dt
            a, d = orbit(i, y), orbit(b, u(b) * k * dt)
            total += (h(i)-2*i*u(i)*sin(y-.5*u(i)*dt)**2)*dt
            total += j * increment(z-c, a-d)
            z, c = a, d
        actual = total / (dt*n)
        predicted = h(i)-i*u(i)+j*u(max(i,b))
        assert abs(actual-predicted) < .0015
        print(f"gap       i={i:.3f} center={b:.3f} measured {actual-h(j): .6f}"
              f" predicted {predicted-h(j): .6f}")
        return actual-h(j)
    for i in (0, .02, .04, .041, .5, 1.7, 3.4):
        assert observed(i, .04) > .01
    assert observed(0, .85) < -.1  # center too far from the well bottom


def uncross():
    # R_0(x,p)=px, single step G(x,y)=(x-y)^2/2.
    # For a reversed left pair compute before/after prefix sorting directly.
    def cost(x, y, p):
        return x*p + (x-y)**2/2
    def saving(p1, p2):
        return cost(1, -1, p1)+cost(-1, 1, p2)-cost(-1, -1, p1)-cost(1, 1, p2)
    correct = saving(1.5, -1.5)
    reverse = saving(-1.5, 1.5)
    assert correct == 10 and reverse == -2
    # Reversal through contact: sorting alone ties, varying the middle wins.
    def contact(x):
        return ((-1-x)**2 + (x+1)**2 + (1+x)**2 + (-x-1)**2)/2
    assert contact(0) == 2 and contact(-1) == 0
    print(f"sorting   ordered saving {correct} reversed {reverse} contact gain {contact(0)}")


def test_transform():
    # Slit boundary density integrated independently of the complex formula.
    intervals = ((-1., -.7), (-.35, .1), (.18, .22), (.41, 1.))
    mass = sum(b-a for a,b in intervals)/4
    targets = [.14, -.41, -.72+.001j, .19+.003j, 2+1j, -.21-.005j]
    vals = [0j]*len(targets)
    recovered = 0.
    for a,b in intervals:
        n = 9000
        for k in range(n):
            t = pi*(k+.5)/n
            y = (a+b)/2 - (b-a)*cos(t)/2
            real = sum(log(abs((v-y)/(u-y))) for u,v in intervals)/4
            weight = (b-a)*sin(t)/(2*n*cmath.cosh(2*real).real)
            recovered += weight
            for m,z in enumerate(targets):
                vals[m] += weight/(y-z)
    err = 0.
    for z,v in zip(targets, vals):
        exact = cmath.tanh(sum(cmath.log((b-z)/(a-z)) for a,b in intervals)/4)
        err = max(err, abs(v-exact))
        assert abs(v) <= 1 + 1e-8
    assert abs(recovered-mass) < 2e-9 and err < 1e-7
    print(f"slits     mass error {abs(recovered-mass):.2e} transform error {err:.2e}")
    # Bare uniform measure on one interval has divergent endpoint transform.
    bare = abs(cmath.log((1-1e-10j)/(-1e-10j)))
    assert bare > 20
    print(f"control   endpoint magnitude without weighting {bare:.3f}")


period_test()
orbit_means()
uncross()
test_transform()


def check_order():
    # Discrete check of the pair charge in (9), with holes in the action grid.
    points = [k/200 for k in range(201) if k % 7]
    def cost(labels):
        inv = sum(x-y for i,x in enumerate(points) for j,y in enumerate(points)
                  if y < x and labels[j] > labels[i])/200**2
        loss = sum((x-m)**2 for x,m in zip(points, labels))/200
        return inv, loss

    mixed = [x + .08*sin(100*x) for x in points]
    inv, loss = cost(mixed)
    assert 0 < inv < 4.1*loss
    # A decreasing selector fits reversed labels exactly, invalidating the bound.
    rev, _ = cost([-x for x in points])
    assert rev > .05
    print(f"order     inversion {inv:.6f} gap {loss:.6f} reverse at zero gap {rev:.6f}")


check_order()


def projections():
    # A branch with upward jumps in i is projected to r near outward pericenter.
    # Dropping the sign restriction can leave a large uncovered radial interval.
    def sample(sign, width):
        values = []
        for k in range(10001):
            y = 0.2 + width * k / 10000
            i = 0.1 + sign*.018*(1 if k >= 5000 else -1)
            values.append(3-sqrt(2*i)*cos(y))
        if values[-1] <= values[0]:
            return None
        ordered = sorted(r for r in values if values[0] <= r <= values[-1])
        return max(y-x for x,y in zip(ordered,ordered[1:]))
    assert sample(1, .4) is None  # jump too large for the angular span
    good, bad = sample(1, .7), sample(-1, .7)
    assert good < 3e-5 and bad > .05
    print(f"anchors   max gap {good:.2e} wrong jump sign {bad:.4f}")


projections()


def test_truncation():
    # Exact projection sweep on a polygonal spiral. A narrow band of
    # additional teeth raises the raw count without raising the truncated
    # integral appreciably. These are line segments, not VP trajectories.
    def sweep(points, limit):
        events = []
        for a,b in zip(points, points[1:]):
            events.extend([(min(a,b),1), (max(a,b),-1)])
        prev = min(points)
        n = 0
        total = 0.
        raw = 0.
        for x,jump in sorted(events):
            total += min(n,limit)*(x-prev)
            raw += n*(x-prev)
            n += jump
            prev = x
        assert n == 0
        return raw,total
    n = 16
    arc = [(1+.18*k/(n*256))*cmath.exp(-2j*pi*k/256) for k in range(n*256+1)]
    arg = sum(increment(a,b) for a,b in zip(arc,arc[1:]))
    raw,cut = sweep([z.real for z in arc], n)
    teeth = [1., 1.0001]*20000
    tooth_raw,tooth_cut = sweep(teeth, n)
    assert abs(arg-2*pi*n) < 1e-9 and cut >= 2*n and raw > cut
    assert tooth_raw > 3.99 and tooth_cut < .002
    print(f"spiral    {n} turns raw {raw:.4f} capped {cut:.4f}"
          f" teeth raw {tooth_raw:.4f} capped {tooth_cut:.4f}")


test_truncation()


def streaming():
    # Synthetic two-bin projection, core shift one and exterior shift zero.
    # The second case has an arbitrarily small exterior mass but large I_r.
    scale = 1e-6
    r = 1./scale
    def fit(mass):
        alpha = 1. / (1. + mass*r*r)
        err = (1-alpha)**2 + mass*(alpha*r)**2
        measured = .5*alpha
        assert abs(err - (1-2*measured)) < 1e-13
        assert mass*(alpha*r)**2 <= err
        return measured
    near = fit(scale**3)
    far = fit(scale**1.5)
    assert .5-near < scale and far < .001
    print(f"streaming core K=0.5 near projection {near:.8f} distant leverage {far:.8f}")


streaming()
