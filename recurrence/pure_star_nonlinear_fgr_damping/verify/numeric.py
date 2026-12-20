"""Independent model quadratures. These are not stellar sign computations."""
import math
import cmath


def midpoint(fn, a, b, n):
    h = (b-a)/n
    return h*math.fsum(fn(a+(j+0.5)*h) for j in range(n))


# Spectral density 1/(1+x^2), Fourier transform pi*exp(-|time|).
for t in (2., 12., 48.):
    def kernel(x):
        return 4.*math.sin(x*t/2)**2/(x*x*(1+x*x))
    mass = 2*midpoint(kernel, 0., 120., 180000)
    predicted = 2*math.pi*(t-1+math.exp(-t))
    assert abs(mass-predicted) < 3e-6 and abs(mass-predicted/2) > 1
    print(f'Lorentzian t={t:.0f} norm2/t={mass/t:.6f} transform={predicted/t:.6f}')

# Differentiate the modulation integral at zero. Project the real product
# on the third fast harmonic independently by a discrete Fourier sum.
s, la, tilt, r = 1.75, .55, 5/13, -2/7+4j/9
def wave(x):
    n = 4000
    return -1j*la*r*s*sum(cmath.exp(-1j*x*s*(j+.5)/n) for j in range(n))/n
dx = (wave(1e-5)-wave(-1e-5))/2e-5
line = 0j
for j in range(127):
    q = cmath.exp(2j*math.pi*j/127)
    line += q**3*(2*tilt*q.real)*(2*(dx/q**2).real)/127
expect = -tilt*la*r*s*s/2
assert abs(line-expect) < 1e-8 and abs(line) > .01
print(f'third harmonic={line.real:.7f} {line.imag:+.7f}i')

# Integrate the scalar law in log time by RK4, including the cost variable.
# y=(1+t)*I, x=log(1+t); I(0)=1.
g = .42
def rhs(y):
    return y-2*g*y*y
y, cost, h = 1., 0., .001
for j in range(1, 12001):
    b = y+h*rhs(y)/2
    c = y+h*rhs(b)/2
    d = y+h*rhs(c)
    cost += h*(y+2*b+2*c+d)/6
    y += h*(rhs(y)+2*rhs(b)+2*rhs(c)+rhs(d))/6
    if j in (1000, 6000, 12000):
        t = math.expm1(j*h)
        assert abs(cost-math.log1p(2*g*t)/(2*g)) < 1e-9
        assert abs(y-(1+t)/(1+2*g*t)) < 1e-9
        print(f'scalar only t={t:.2f} ratio={math.sqrt(y/(1+t)):.6f} cost={cost:.6f}')

# D(s)=exp((-1+i*nu)*s), integrated in the strip by analytic evaluation.
# The phase shifts the center, while the full detuning mass is unchanged.
duration, nu = 1.4, 1.75
def resonant(x):
    z = -1+1j*(x+nu)
    return abs((cmath.exp(duration*z)-1)/z)**2


power = midpoint(resonant, -2000., 2000., 200000)
target = math.pi*(1-math.exp(-2*duration))
assert abs(power-target) < .0012 and abs(power-2*target) > 1
assert abs(resonant(-nu)-resonant(nu)) > .1
print(f'complex envelope power={power:.6f} Plancherel={target:.6f}, asymmetry detected')

# At the vacuum surface a negative constant displacement fills a velocity
# ball. The exact order is k+3/2, by direct integration of that ball.
idx = 1.0001
beta = math.gamma(1.5)*math.gamma(1+idx)/math.gamma(2.5+idx)
for eps in (.03, .003, .0003):
    val = midpoint(lambda v: 2*v*v*(eps-v*v)**idx, 0., math.sqrt(eps), 24000)
    scale = val/eps**(idx+1.5)
    assert abs(scale-beta) < 1e-8 and abs(val/eps**(idx+1)-beta) > .1
    print(f'vacuum edge eps={eps:.4f} scaled={scale:.7f} beta integral={beta:.7f}')
