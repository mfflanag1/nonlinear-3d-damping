"""Independent finite examples. They are not estimates for a stellar solution."""
from math import cos, sin, pi, sqrt, fsum

count = 0


def paired(name, value, reference, control, tol=1e-9, floor=1e-5):
    global count
    err = abs(value-reference)
    bad = abs(control-reference)
    if not (err < tol and bad > floor and floor > tol):
        raise SystemExit(f"FAIL {name} {value} {reference} {control} {err} {bad}")
    count += 1
    print(f"{name}  error < {tol:.1e}   rejected control error > {floor:.1e}")


# Orbital time average from a Cartesian trajectory in the isotropic oscillator.
def mean_square(w, omega, n=512):
    return fsum((0.8*cos(2*pi*i/n)+w/omega*sin(2*pi*i/n))**2
                +(0.36/omega*sin(2*pi*i/n))**2 for i in range(n))/n


for w, freq in [(0.56, 1.23), (-0.41, 0.84), (0.32, 1.75)]:
    h = 1e-4
    val = mean_square(w, freq)
    closed = (0.8**2+(w*w+0.36**2)/freq**2)/2
    paired(f"orbit average {freq}", val, closed, mean_square(w, 1))
    slope = (mean_square(w+h, freq)-mean_square(w-h, freq))/(2*h)
    paired(f"radial derivative {freq}", slope, w/freq**2, 0.)

# Singly differentiated stellar shear, tested on a clock with nonzero curvature.
def clock(e):
    return 1.28-.15*e-.01*e*e


for lag in (1.1, 9.5, 33.25):
    w = 0.48
    phi = .81
    def eval_test(z):
        return cos(phi+lag*clock(z*z/2))
    step = 2e-6
    fd = (eval_test(w+step)-eval_test(w-step))/(2*step)
    secular = -lag*w*(-.15-.02*w*w/2)*sin(phi+lag*clock(w*w/2))
    paired(f"phase derivative lag {lag}", fd, secular, -secular, 5e-8)

# Nonstationary angular-momentum phase in a regular chart.
# Fourier integral of l(1-l) on [0,1] at 2 pi n.
for n in (2, 8, 32):
    m = 2*pi*n
    N = 65536
    measured = fsum((j/N)*(1-j/N)*cos(m*j/N) for j in range(N))/N
    paired(f"transverse cancellation {n}", measured, -2/m**2, 1/6, 1e-9)
    # Clock x(l)=c-l. With the opposite time sign there is a full focus.
    paired(f"forward clock sign {n}",
           fsum((j/N)*(1-j/N)*cos(2*m*j/N) for j in range(N))/N,
           -2/(2*m)**2, 1/6, 1e-9)
# The normalized pericenter derivative of r^2 and the integrated-by-parts
# sine representation are compared on a noncircular analytic radial chart.
for m in (1, 2, 3):
    N = 8192
    theta = [(i+0.5)*pi/N for i in range(N)]
    direct = fsum((1-.41*cos(t))**3*cos(m*t) for t in theta)/N
    by_parts = -fsum(3*(1-.41*cos(t))**2*.41*sin(t)*sin(m*t)
                     for t in theta)/(m*N)
    paired(f"orbital coefficient {m}", by_parts, direct, -by_parts)

# Isolate the resonant sine-cosine pairing with one detuned row.
# Each real coefficient is one, clock factor and label weight divided out.
for lag in (4., 11., 35.):
    def echo(later):
        total = []
        for j in range(256):
            x = 1+2*pi*j/(256*lag)
            for i in range(32):
                ang = 2*pi*i/32
                inp = -4*sin(2*(ang+lag*x))
                out = 2*(cos(ang+later*x)+cos(3*(ang+later*x)))
                total.append(-sin(ang)*inp*out)
        return fsum(total)/len(total)
    paired(f"delayed pulse {lag}", echo(2*lag), 2., echo(3*lag))
print(f"PASS numerical {count} pairs, all controls rejected")
