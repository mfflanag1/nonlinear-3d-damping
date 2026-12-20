"""Independent finite turn, signed clock and rotation checks with rejected controls."""
from math import acos, cos, pi, sin, sqrt


def check(ok, name):
    if not ok:
        raise ArithmeticError(name)


def derivative(fn, x, h=2e-5):
    return (fn(x+h)-fn(x-h))/(2*h)


# P(s,t) = -4s+3s²-.15s³ + 2 t s B(s). All divided differences are explicit.
def B(s):
    return .1+.35*s-.02*s*s


def P(s, t):
    return -4*s + 3*s*s - .15*s**3 + 2*t*s*B(s)


def Pd(s, t=0.):
    return -4 + 6*s - .45*s**2 + 2*t*(.1+.7*s-.06*s*s)


def dd(a, c, s, t=0.):
    return 3-.15*(a+c+s) + 2*t*(.35-.02*(a+c+s))


def energy(a, c, t=0.):
    return (P(c, t)-P(a, t))/(2*(c-a))


def radius2(a, c, gamma):
    return a+(c-a)*sin(gamma/2)**2


def duration(a, c, gamma, t=0.):
    # Simpson quadrature of half the Q^{-1/2} integral.
    n = 192
    total = 0.
    for i in range(n+1):
        weight = 1 if i in (0, n) else 2 if i % 2 == 0 else 4
        total += weight/sqrt(dd(a, c, radius2(a, c, gamma*i/n), t))
    return gamma*total/(6*n)


def omega(a, c, t=0.):
    return pi/duration(a, c, pi, t)


def measure(a, c, t=0.):
    return (c-a)*dd(a, c, a, t)*dd(a, c, c, t)/omega(a, c, t)


def find_gamma(a, c, theta):
    out = theta
    freq = omega(a, c)
    for _ in range(5):
        diff = duration(a, c, out)*freq-theta
        out -= diff*2*sqrt(dd(a,c,radius2(a, c, out)))/freq
    return out


def root(start, t, e, ell):
    x = start
    for _ in range(6):
        x -= (P(x, t)-2*e*x+ell)/(Pd(x,t)-2*e)
    return x


def angular_drift(a, c, theta):
    e = energy(a,c)
    ell = 2*a*e-P(a,0.)
    s = radius2(a, c, find_gamma(a, c, theta))

    def new_theta(t):
        aa, cc = [root(start, t, e+t*B(s), ell) for start in (a,c)]
        gamma = acos(1-2*(s-aa)/(cc-aa))
        return duration(aa,cc,gamma,t)*omega(aa,cc,t)

    return derivative(new_theta, 0.)


def flux(a, c, theta, i):
    s = radius2(a, c, find_gamma(a, c, theta))
    x = (a,c)[i]
    return measure(a,c)*2*x*(B(s)-B(x))/(Pd(x)-2*energy(a,c))


samples = [(0.08, 1.60, .41), (.52, 1.20, 2.1), (.81, .93, .88), (.2,.4,1.37)]
for a, c, theta in samples:
    e = energy(a,c)
    ell = 2*a*e-P(a,0.)
    s = radius2(a,c,find_gamma(a,c,theta))
    m = measure(a,c)
    check(derivative(lambda x: omega(a,x), c) < -.01, "frequency shear")
    for i, x in enumerate((a,c)):
        predicted = flux(a,c,theta,i)/m
        observed = derivative(lambda t: root(x,t,e+t*B(s),ell),0.)
        check(abs(predicted-observed)<2e-8 and abs(predicted+observed)>1e-4, "turn drift")
    # Energy derivative of a nonconstant test at fixed angular momentum.
    def test(x):
        a1, c1 = [root(z,0.,x,ell) for z in (a,c)]
        return a1*c1-2*(a1+c1)+.2*(a1*a1+c1*c1)
    expected = (2*a*(c-2+.4*a)/(Pd(a)-2*e)
                +2*c*(a-2+.4*c)/(Pd(c)-2*e))
    observed = derivative(test,e)
    check(abs(observed-expected)<2e-7 and abs(observed+expected)>.1, "fixed ell derivative")
    # Compare the divergence in a,c with angular and volume drift from recomputing the chart.
    divergence = (derivative(lambda x: flux(x,c,theta,0),a)
                  +derivative(lambda x: flux(a,x,theta,1),c))/m
    volume = derivative(lambda t: measure(a,c,t),0.)/m
    angular = derivative(lambda t: angular_drift(a,c,t),theta,h=1e-3)
    check(abs(volume+angular+divergence)<3e-6, "chart continuity")
    check(abs(angular+divergence)>1e-2, "omitted Jacobian")
print("PASS four moving charts, turn and energy derivatives REJECT denominator reversal")
print("PASS chart continuity to 3e-6 REJECT fixed phase Jacobian")

# A direct midpoint integral of a free, mean-free wave on a triangular frequency band.
times = [15,34,60,91]
signs = [1,-1,1,-1]


def window(time, orientation):
    n = 12000
    total = 0.
    for i in range(n):
        x = (i+.5)/n
        total += (1-x)*sum(s*cos((time-orientation*age)*x) for age,s in zip(times,signs))
    return 2*total/n


def transform(t):
    return 1. if t==0 else 2*(1-cos(t))/t**2


values = []
for t,sign in zip(times,signs):
    value = window(t, 1)
    exact = sum(s*transform(t-u) for s,u in zip(signs,times))
    check(abs(value-exact)<1e-7 and value*sign>.98, "delayed free wave")
    check(abs(window(t, -1))<.02, "reversed delay")
    values.append(f"{value:.5f}")
print("PASS free window values", *values, "REJECT reversed launch delays")

# Uniform rotation has a fixed moving-test pairing and quadratic variation linear in age.
for n in [8, 17, 43]:
    points = [(sin(i),-cos(i)) for i in range(n+1)]
    discrete = sum((x-y)**2+(u-v)**2 for (x,u),(y,v) in zip(points,points[1:]))
    check(abs(discrete-2*n*(1-cos(1)))<1e-10 and discrete>4, "rotation")
    check((points[-1][0]-points[0][0])**2+(points[-1][1]-points[0][1])**2<=4,
          "bounded displacement")
print("PASS linear squared-increment cost for a bounded rotating vector REJECT endpoint bound")
