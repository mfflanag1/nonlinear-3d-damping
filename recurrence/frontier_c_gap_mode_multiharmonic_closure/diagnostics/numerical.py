# Diagnostic only. No comparison or computed bound is a proof input.
checks = 0


def paired(name, correct, broken):
    global checks
    if not correct or broken:
        raise RuntimeError(f"{name} at {checks + 1}: expected acceptance and rejection")
    checks += 1


from math import cos, exp, fsum, pi, sin, sqrt


def characteristic_moment(width, power, count):
    """First variation at zero twist of the backward characteristic force.

    At delay t the variation of angle is -int_0^t (t-u) U'(1-u) du.
    Integrate the resulting U'' U' product against a Gaussian in velocity
    analytically. Midpoint sums are over the full triangle (both orderings).
    Report imaginary part divided by pi. The control interchanges derivatives.
    """
    gain = sqrt(2/pi)/width
    total = bad = 0.
    for a in range(count):
        t = (a+.5)/count
        for b in range(a):
            u = (b+.5)/count
            f = exp(-.5*((t-2*u)/width)**2)*(1-u)**power
            r = exp(-.5*((2*t-u)/width)**2)*(1-t)**power
            total += (t-u)*(-2*f+4*r)
            bad += (t-u)*(4*f-2*r)
    return gain*total/count**2, gain*bad/count**2


for power, target in [(0, -.5), (6, -247/3584)]:
    errors = []
    for n in [96, 192, 384, 768]:
        val, bad = characteristic_moment(5/n, power, n)
        errors.append(abs(val-target))
        paired('mixed second variation', errors[-1] < .035, abs(bad-target) < .035)
    paired('resolution trend', errors[-1] < errors[0]/15, errors[0] < errors[-1]/15)
    print('mixed harmonic power', power, 'errors', *(f'{x:.3g}' for x in errors))


def profile(p):
    """Integrate the physical Lane--Emden ODE in radius, with cubic sampling."""
    dr = 1/2048
    rows = [(1., 0.), (1-dr**2/6+p*dr**4/120, -dr/3+p*dr**3/30)]

    def acc(r, y, v):
        return -2*v/r-max(y, 0.)**p

    for i in range(1, 6*2048):
        r = i*dr
        y, v = rows[-1]
        a = acc(r, y, v)
        v2 = v+.5*dr*a
        b = acc(r+.5*dr, y+.5*dr*v, v2)
        v3 = v+.5*dr*b
        c = acc(r+.5*dr, y+.5*dr*v2, v3)
        v4 = v+dr*c
        d = acc(r+dr, y+dr*v3, v4)
        rows.append((y+dr*(v+2*v2+2*v3+v4)/6, v+dr*(a+2*b+2*c+d)/6))

    def y(z):
        i, u = divmod(sqrt(z)/dr, 1)
        lo, a = rows[int(i)]
        hi, b = rows[int(i)+1]
        return lo + (hi-lo)*u*u*(3-2*u) + dr*u*(1-u)*(a*(1-u)-b*u)

    return y


def periods(y, E, ell):
    # Energy relative to the surface, angular momentum squared.
    def gap(z):
        return 2*z*(y(z)+E)-ell

    pts = [24*(i/256)**2 for i in range(257)]
    mid = max(pts, key=gap)
    if min(gap(mid), -gap(24)) <= 0:
        raise ValueError('orbital parameters')
    roots = []
    for edge in (0., 24.):
        inner = mid
        for _ in range(60):
            m = (inner+edge)/2
            if gap(m) > 0:
                inner = m
            else:
                edge = m
        roots.append((edge+inner)/2)
    a, b = roots
    D = pi/128
    T, B = [], []
    for i in range(128):
        theta = (i+.5)*D
        z = a+(b-a)*(1-cos(theta))/2
        weight = D*(b-a)*sin(theta)/(2*sqrt(gap(z)))
        T.append(weight)
        B.append(weight*z)
    return fsum(T), fsum(B)


for p in (2.50001, 2.5001):
    y = profile(p)
    errs = []
    for E in (-.8, -.51, -.33, -.21, -.11):
        for ell in (.002, .04, .09):
            h = 2e-5
            dT = (periods(y,E+h,ell)[0]-periods(y,E-h,ell)[0])/(2*h)
            dB = (periods(y,E,ell+h)[1]-periods(y,E,ell-h)[1])/(2*h)
            err = abs(dT+2*dB)/abs(dT)
            paired('period reciprocity', dT > 0 and err < 2e-5, abs(dT+dB)/abs(dT) < 2e-5)
            errs.append(err)
    print('stellar p',p,'max relative mixed derivative error',format(max(errs), '.2g'))

# Level graph versus a plateau at a shrinking but fixed interior location.
for k in [1.00001, 1.0001]:
    for b in range(4, 24, 2):
        h = 2.**(-b)
        sec = ((.5-h)**k-(.5+h)**k)/(2*h)
        paired('interior secant', abs(sec+k*.5**(k-1)) < .001, abs(0.+k*.5**(k-1)) < .001)
# Evaluate the transverse detection integral after scaling the inner
# turn. Compare with its infinite-line integral using the beta function.
from math import gamma
for beta in (.00001, .0001):
    limit = sqrt(pi)*gamma(.5-beta)/(2*gamma(1-beta))
    errs = []
    for m in (6, 12, 18):
        a = 2.**(-m)
        n = 16384
        val = a**(.5-beta)*fsum((a+((i+.5)/n)**2)**(beta-1) for i in range(n))/n
        bad = a**(.5-beta)*fsum((a+((i+.5)/n)**2)**beta for i in range(n))/n
        paired('threshold detection', abs(val-limit)<.13, abs(bad-limit)<.13)
        errs.append(abs(val-limit))
    print('cusp exponent', beta, 'errors',*(f'{x:.3g}' for x in errs))
# Differentiate a moving-height material primitive along a toy
# characteristic. The lower endpoint moves, each inner label is fixed.
from cmath import exp as phase
for H in (2,8,32):
    k, freq, g0 = 1.0001, .7, .59
    def E(t):
        return -.55+.16*sin(t)
    def amp(t):
        return (1+.4*cos(t))*phase(1j*(.3*t+cos(t)))
    def div(q):
        return 1-q**(1/k)-freq-1j/H
    def P(t):
        q = (-E(t))**k
        n = 3072
        return (g0-q)/n * sum(1/div(q+(g0-q)*(i+.5)/n) for i in range(n))
    for t in (.1,.5,1.4,2.1):
        h = .00002
        direct = (amp(t+h)*P(t+h)-amp(t-h)*P(t-h))/(2*h)
        dA = amp(t)*(1j*(.3-sin(t))-.4*sin(t)/(1+.4*cos(t)))
        edge = amp(t)*k*(-E(t))**(k-1)*.16*cos(t)/div((-E(t))**k)
        paired('material endpoint', abs(direct-dA*P(t)-edge)<1.e-5,
               abs(direct-dA*P(t)+edge)<1.e-5)

# Free transport of the finite-time pole, including the resonant value.
# Recover R by integration and differentiate the product independently.
def finite_wave(x, t):
    n = 2048
    return 1j*t/n*sum(phase(-1j*x*(i+.5)*t/n) for i in range(n))


for x in (-.6, 0., .15):
    for y in (-.3, .11, .7):
        for t in (.2, 1., 3.4):
            dt = 1.e-5
            diff = (phase(1j*y*dt)*finite_wave(x,t+dt)
                    -phase(-1j*y*dt)*finite_wave(x,t-dt))/(2*dt)
            term = 1j*(y-x)*finite_wave(x,t)
            paired('retarded pole', abs(diff-1j-term)<2.e-6,
                   abs(diff-1j+term)<2.e-6)
print(f'PASS 14A numerical: {checks} comparisons and {checks} rejected controls')
