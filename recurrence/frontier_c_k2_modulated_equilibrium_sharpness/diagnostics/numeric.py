"""Independent floating-point checks. No PDE proof inputs."""
from math import pi, sin, cos, sqrt, exp, fsum, log, isfinite
from cmath import exp as cexp

tests = 0


def compare(name, got, reference, altered, tol):
    global tests
    correct = abs(got-reference)
    wrong = abs(got-altered)
    if not (isfinite(correct+wrong) and correct < tol < wrong):
        raise ValueError((name, got, reference, altered, tol))
    tests += 1
    print(f"PASS {name} | error < {tol:g}, control outside tolerance")


# Dimensionless Lane-Emden profile. Integrate mass, pressure and field energy
# by RK4, including the exterior field independently of pressure.
def rhs(r, state):
    depth, mass = state[:2]
    dm = r*r*max(0., depth)**3.5
    return (-mass/r**2, dm, dm*depth, mass**2/r**2) if r else (0.,)*4


def profile(step):
    r, z = 0., (1., 0., 0., 0.)
    def stage(x, v):
        return rhs(r+x*step, [u+x*step*y for u, y in zip(z, v)])
    while z[0] > 0 and r < 15:
        a = rhs(r, z)
        b = stage(.5, a)
        c = stage(.5, b)
        d = stage(1., c)
        z = tuple(u+step*(p+2*q+2*s+t)/6 for u,p,q,s,t in zip(z,a,b,c,d))
        r += step
    if z[0] > 0:
        raise ValueError("no crossing")
    mass, pressure, interior = z[1:]
    return r, mass, 3*pressure/4.5, interior/2., mass*mass/(2*r)


lo = profile(.002)
radius, mass, twice_k, inside, outside = profile(.0005)
compare("Lane-Emden mass refinement", mass, lo[1], .99*lo[1], 1.e-6)
compare("virial including Newton tail", twice_k, inside+outside, inside, 2.e-7)
scale = .92
compare("scaled virial", twice_k/scale, (inside+outside)/scale, twice_k*scale, 3.e-7)


# Eccentric surrogate orbit. Direct angle quadrature versus the radial force
# trace on the two legs. The angle is a probability coordinate.
def orbit(angle):
    a, c = .6, 2.8
    r = sqrt(a+(c-a)*sin(angle/2)**2)
    return r, (c-a)*sin(angle)/(4*r)


panels = 8192
angles = [(j+.5)*pi/panels for j in range(panels)]
rows = [(u,*orbit(u)) for u in angles]
for m in (1, 2, 4, 7):
    direct = fsum(exp(-r)*cos(m*u) for u,r,_ in rows)/panels
    trace = fsum(exp(-r)*sin(m*u)*dr for u,r,dr in rows)/(panels*m)
    compare(f"two-leg trace m={m}", direct, trace, -trace, 3.e-12)
rmin, rmax = orbit(0)[0], orbit(pi)[0]
for m in (32, 96):
    value = fsum(sin(m*u)**2*dr/r**2 for u,r,dr in rows)/(pi*panels)
    predicted = (1/rmin-1/rmax)/(2*pi*pi)
    compare(f"large-mode norm m={m}", value, predicted, 2*predicted, 4.e-5)

# Assemble a signed shear and compare it with the lowering coefficient.
for m in (3, 9, 21):
    x, ex, old, time = .73, -.31, 1.21, 17.32
    n = m-1
    obs = (m*time+old)/n
    value = 0j
    for k in range(1024):
        theta = 2*pi*k/1024
        dg = -2*x*sin(theta-(time+old)*x)
        dv = 1j*m*x*cexp(1j*m*theta)
        test = cexp(-1j*n*(theta+(obs-time)*x))
        value += (ex/x)*dv*dg*test/1024
    compare(f"resonant sign and timing m={m}", value, m*x*ex,
            m*x*ex*cexp(-2j*old*x), 1.e-10)

# Weighted gain and time ratio along a finite chain.
for N in (64, 193, 509):
    lam = 2.08*N
    value = max(exp(2-lam/n)*(N/n)**2 for n in range(1,6*N))
    compare(f"discrete weighted maximum N={N}", value, (2*N/lam)**2,
            (lam/(2*N))**2, 1.e-4)
    L, M = 100*N*N, 11.
    t, log_ratio = L, 0.
    for j in range(N//12):
        n = N-j-1
        log_ratio += log(exp(-lam*(t+M)/(n*L)))
        t = ((n+1)*t+M)/n
    compare(f"weight telescope N={N}", log_ratio, -lam*(t-L)/L, lam*(t-L)/L, 1.e-9)
print("NUMERICAL", tests, "pairs")
