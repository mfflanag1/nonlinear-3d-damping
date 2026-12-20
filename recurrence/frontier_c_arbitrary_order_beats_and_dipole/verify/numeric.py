"""Independent orbit and contour checks, outside every proof."""
from math import sqrt, sin, cos, pi, fsum, exp
import cmath

def avg(fn, n=8192):
    return fsum(fn((i+.5)*pi/n) for i in range(n))/n


# Trace-free A = diag(-1,0,1). The numerator is fixed by H and its
# value at zero. Recover the same action from its two real cuts.
def contour(energy2, ell, radius=5., n=1024):
    total = 0j
    for j in range(n):
        z = radius*cmath.exp(2j*pi*j/n)
        total += cmath.sqrt(z*z*(z*z+energy2*z+ell)/(z*(z*z-1)))
    assert abs(total.imag/n) < 1e-10
    return total.real/n


def oval(energy2, ell):
    c = -2*ell/(energy2+sqrt(energy2**2-4*ell))
    d = -energy2-c
    poles = [-1., 0., 1.]
    def cut(l, r):
        def integrand(t):
            z = .5*(r+l+(r-l)*cos(t))
            return .5*(r-l)*sin(t)*sqrt(abs((z-c)*(z-d)/
                                             ((z-poles[0])*z*(z-poles[2]))))
        return avg(integrand)
    return cut(-1., min(0., c))+cut(max(0., c), 1.)


# q=(1,0,0), y/r=(0,4/5,3/5), so n.A.n=16/25.
last = None
for r in (8., 16., 32., 64.):
    energy2, ell = r*r-1, -r*r*16/25
    act = contour(energy2, ell)
    real = oval(energy2, ell)
    tail = .5*(energy2-act**2)
    error = abs(tail+4/25)
    assert abs(real-act) < 2e-7 and abs(tail) > .1
    if last is not None:
        assert 3.9 < last/error < 4.1
    last = error
    print(f'R={r:.0f} contour={act:.7f} real cuts={real:.7f} tail={tail:.8f}')
for ell in (-.001, 0., .001, 50.):
    j = contour(99., ell)
    assert abs(j-oval(99., ell)) < 2e-7
planar = avg(lambda t: sqrt(99.+cos(2*t)))
assert abs(planar-contour(99., 0.)) < 1e-11
print(f'planar passing action={planar:.8f}, both sides of the separatrix checked')

# Independent radial integration in log radius, RK4 with analytic start.
# Compare the last circle against the central limit and the slope barrier.
for p in (2.5001, 2.8, 3.5, 4.5):
    def rhs(x, y, g):
        return -g, (max(0., y)**p)*exp(2*x)-g
    x, h = -10., .0005
    y, g = 1-exp(2*x)/6, exp(2*x)/3
    while g < 2*y:
        t0, y0, g0 = x, y, g
        b, c = rhs(x, y, g)
        d, e = rhs(x+h/2, y+h*b/2, g+h*c/2)
        f, k = rhs(x+h/2, y+h*d/2, g+h*e/2)
        l, m = rhs(x+h, y+h*f, g+h*k)
        y += h*(b+2*d+2*f+l)/6
        g += h*(c+2*e+2*k+m)/6
        x += h
        assert x < 10
    ratio = (2*y0-g0)/(g-g0-2*(y-y0))
    radius = exp(t0+ratio*h)
    gc = g0+ratio*(g-g0)
    mc = radius**2*(gc/2)**p/gc
    edge = (sqrt(1+mc)-1)*sqrt(gc)/radius
    assert 0 < mc < 7/9 and 0 < edge < 1/sqrt(3)
    print(f'p={p:.4f} last circle={radius:.6f} H={mc:.6f} dipole edge={edge:.7f}')

# A two-sheet translation model for the obstruction in the m=-2 to m=2 block.
# The even projection between shifted sheets has paired symbol cos^2.
def coefficient(phase):
    return avg(lambda t: cos(4*t)*cos(phase*cos(2*t))**2)


c = .18
for ell in (100, 500, 2500):
    eps = c/ell
    actual = coefficient(eps*ell)/ell**3
    defect = actual + eps**2/(4*ell)
    assert .080 < defect/(ell*eps**4) < .084
    assert .014 < defect/eps**3 < .016
    print(f'paired model l={ell} residual/eps^3={defect/eps**3:.8f} fourth/l={defect/(ell*eps**4):.8f}')

# Direct quadrature of the angular chord majorant and the velocity integral
# at representative radii (outside the proof).
def chord(t):
    nodes = [0., .25, .5, 5/7]
    values = [4.125, 3., 2.53, 2.28]
    if t >= nodes[-1]:
        return 0.
    i = next(j for j in range(3) if t < nodes[j+1])
    y = (t-nodes[i])/(nodes[i+1]-nodes[i])
    return (1-1.4*t)*(values[i]*(1-y)+values[i+1]*y)


ch = avg(lambda t: chord(sin(t)**2))
assert 1.38 < ch < 1.4
from math import atan
def divisor(x):
    # u=z^2, exact integration of the first term in velocity direction
    def integrand(z):
        u = z*z
        y = 3.85*x*u
        first = atan(sqrt(.16/y))/sqrt(.16*y) if x*u <= 1/16 else 1/y
        return 3*z*sqrt(1-u)*(.66*first+.34/(y+.6))
    return x**.75*avg(lambda t: integrand(t/pi), 65536)


vals = [divisor(x) for x in (.01, .1, .4, .8, 1., 2., 10.)]
assert 1.2 < max(vals) < 1.549
print(f'angular chord={ch:.6f} sampled divisor maximum={max(vals):.5f}')
