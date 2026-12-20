# Diagnostic only. No comparison or computed bound is a proof input.
checks = 0


def paired(name, correct, broken):
    global checks
    if not correct or broken:
        raise RuntimeError(f"{name} at {checks + 1}: expected acceptance and rejection")
    checks += 1


from math import sin, cos, fsum
from cmath import exp


# Local radial oscillator, with radial frequency 2*omega. Freeze the output
# well over the history, but vary Y and H with their historical time.
def om(t):
    return 1.2+.24*sin(t)


def y(t):
    return om(t)*.24*cos(t)


def h(t):
    return .22+.13*sin(2*t-.7)


def integral(t, x, v, o, L, count, remainder=False):
    # Cartesian orbit on a diameter. Evaluate radial observables after the
    # backward flow. No use of the normal-form identity.
    accum = []
    for i in range(count):
        a = (i+.5)/count
        u = L*a
        c, s = cos(o*u), sin(o*u)
        X, V = x*c-v*s/o, o*x*s+v*c
        mean = (X*X+V*V/o**2)/2
        value = (y(t-u)*(X*X-mean)-h(t-u)*X*V)/(2*o)
        wt = 30*a*a*(1-a)**2 if remainder else L*(1-a**3*(10-15*a+6*a*a))
        accum.append(wt*value)
    return fsum(accum)/count


def action(t,x,v):
    return (v*v/om(t)+om(t)*x*x)/4


def compare(t,x,v,L,N):
    o = om(t)
    acc = -(o**2+h(t))*x
    step = 2.e-5

    def along(u):
        T,X,V = t+u,x+u*v,v+u*acc
        return action(T,X,V)-integral(T,X,V,om(T),L,N)

    def v_shift(u):
        return integral(t,x,v+u,o,L,N)

    def p_shift(u):
        return integral(t,x,v,om(t+u),L,N)

    def diff(func):
        return (func(step)-func(-step))/(2*step)

    net = diff(along)
    force = h(t)*x*diff(v_shift)
    moving = diff(p_shift)
    res = integral(t,x,v,o,L,N,True)
    return abs(net-(res+force-moving)), abs(net-(res+force)), abs(net-(res-moving))


for L in (.4,1.,1.65):
    errors = []
    for t in (2.2, 3.1, 4.3, 5.7, 6.2):
        err, stale, free = compare(t, .95, -.41, L, 1200)
        paired('freeze well', err < 5e-7, stale < 5e-7)
        paired('omit residual', err < 5e-7, free < 5e-7)
        errors.append(err)
    print('L',L,'largest chain rule residual',format(max(errors),'.2g'))

# A causal filter applied to Y and H must leave exactly the resonant work.
for m in (1,2,4):
    for window in (.45,1.3,3.7):
        o = .83
        xi = m*o
        theta = sum(exp(1j*xi*window*(j+.5)/300) for j in range(300))/300
        work = -1j*(xi*theta + m*o*(1-theta))/o
        paired('temporal filter', abs(work+1j*m)<1.e-12,
               abs(-1j*m*(1-theta)+1j*m)<1.e-12)

# Vary the drive frequency across the resonant pole.
for L in (.5,2.,8.,32.):
    def multiplier(b):
        return L*sum((1-x**3*(10-15*x+6*x*x))*exp(-1j*b*L*x)
                     for x in ((i+.5)/1024 for i in range(1024)))/1024
    k = 1.e-4/L
    derivative = (multiplier(k)-multiplier(-k))/(2*k)
    paired('zero detuning', abs(multiplier(0)/L-.5)<1e-10,
           abs(multiplier(0)/L-1)<1e-10)
    paired('shear', abs(derivative/L**2 + 1j/7)<1.e-6,
           abs(derivative/L**2 + 1j/14)<1.e-6)

# A nonzero far-strip test. Integrate directly in height.
for k in (1.5,2.):
    for e in (-.8,-.22,.07):
        for shift in (-.08,.034):
            f = 2.3
            lo = max(-e,0.)**k
            start = max(lo, max(2*abs(shift)-e,0.)**k)
            exact = k*f**(1+1/k)/(k+1) + (e-shift)*f + max(shift-e,0.)**(k+1)/(k+1)
            n = 8192
            value = (f-start)*fsum(e+(start+(i+.5)*(f-start)/n)**(1/k)
                                     for i in range(n))/n
            paired('far strip', 0 < value <= 2*exact, 0 < value <= .25*exact)
# A derivative of a long radial integral. Freeze the observation, change
# the phase increment, then compare with transfer of its shear derivative
# to the time dependence of the field and the terminal value.
for a in (0., .03, .8):
    for T in (3., 12., 48.):
        n = 32768
        nu, xi = 1.03, .87

        def obs(u):
            # r^2=a+(1-a)(1-cos(u))/2 and V=r^4.
            return (a+(1-a)*(1-cos(u))/2)*(1-a)*sin(u)

        def H(s, freq):
            return obs(.29+s*freq)*cos(xi*s)

        def average(func):
            return T*fsum(func((i+.5)*T/n) for i in range(n))/n

        step = 1.e-6
        direct = average(lambda s: (H(s,nu+step)-H(s,nu-step))/(2*step))
        broken = (T*H(T,nu)-average(lambda s: H(s,nu)))/nu
        transferred = broken+average(lambda s: xi*s*obs(.29+s*nu)*sin(xi*s))/nu
        paired('temporal shear', abs(direct-transferred)<.0001, abs(direct-broken)<.0001)
    print('inner turn',a,'longest shear discrepancy',format(abs(direct-transferred),'.2g'))
print(f'PASS 14B numerical: {checks} comparisons and {checks} rejected controls')
