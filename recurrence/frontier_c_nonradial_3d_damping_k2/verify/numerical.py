"""Direct angle, action, time and radial Poisson integrations on fixed test models."""
from cmath import exp as wave
from math import comb, cos, exp, fsum, pi, sqrt, sin


def require(ok):
    if not ok:
        raise ArithmeticError('diagnostic failed')


def legendre(l,x):
    p, q = 1., x
    for k in range(1,l+1):
        p, q = q, ((2*k+1)*x*q-k*p)/(k+1)
    return p


# Start with the direction in the actual tilted circle. No azimuthal
# selection is made when sampling the spatial harmonic.
def orbit(l,k,y):
    a = sqrt(max(0.,1-y*y))
    return fsum(legendre(l,a*cos(t))*cos(k*t) for t in angles)/len(angles)


angles = [2*pi*i/32 for i in range(32)]
def mean(func):
    n = 160
    return fsum((1 if i in [0,n] else 2 if i%2==0 else 4)*func(-1+2*i/n)
                for i in range(n+1))/(3*n)


for l in [1,2,3,4]:
    first = mean(lambda y: legendre(l,y)*orbit(l,0,y))
    second = mean(lambda y: orbit(l,0,y)**2)
    top = mean(lambda y: (1-y*y)**(l/2)*orbit(l,l,y)*orbit(2*l,2*l,y))
    missing = mean(lambda y: (1-y*y)**(l/2)*orbit(l,l,y)*orbit(2*l-1,2*l,y))
    c = lambda j: comb(2*j,j)/4**j
    prediction = c(l)*c(2*l)*4**(2*l)/((4*l+1)*comb(4*l,2*l))
    require(abs(first-legendre(l,0)/(2*l+1))<2e-6)
    require(abs(second-legendre(l,0)**2/(2*l+1))<2e-6)
    require(abs(top-prediction)<1e-8 and top>1e-3 and abs(missing)<1e-13)
    if l%2:
        first,second=0.,0.
    print(f'l={l} mixed radial={first:+.6f},{second:+.6f} doubled={top:.6f} forbidden below 1e-13')


# Integrate the lag against rectangular pulses by direct sums. The test
# frequencies have an affine twist proportional to the central Hessian.
nodes = [(i+0.5)/64-1 for i in range(128)]
bump = [exp(-1/(1-y*y)) for y in nodes]
norm = fsum(bump)
def transform(v):
    return fsum(w*cos(v*y) for y,w in zip(nodes,bump))/norm


def pulse(m,n,L):
    offsets = [(i-3)*0.02 for i in range(7)]
    out = []
    for a in offsets:
        for b in offsets:
            s,t = L+a, 2*L+b
            k,j = (s*m[i]-t*n[i] for i in range(2))
            v1, v2 = (12*k+6*j)/50, (6*k+2*j)/50
            out.append((t-s)*cos(3*k+1.6*j)*transform(v1)*transform(v2))
    return fsum(out)/len(out)/L


for n in ((1,0),(0,1),(1,1)):
    m = tuple(2*k for k in n)
    wrong = (m[0]-1,m[1])
    exact = [pulse(m,n,t) for t in (35,70,140)]
    detuned = [abs(pulse(wrong,n,t)) for t in (35,70,140)]
    require(min(exact)>0.8 and max(exact)-min(exact)<1e-11)
    require(detuned[-1] < 1e-4 and detuned[0]>detuned[-1])
    print(f'index {n}: coherent lag/time={exact[-1]:.6f}, detuned envelope={max(detuned):.2e} to {detuned[-1]:.2e}')


# A signed Newton pairing independent of the angle representation. Use a
# smooth centered radial source rho = Laplacian V for V=(1-r^2)^4_+.
def newton(n):
    h=1/n
    r=[(i+0.5)*h for i in range(n)]
    rho=[-24*(1-x*x)**2*(1-3*x*x) for x in r]
    mass=[a*x*x*h for a,x in zip(rho,r)]
    inside, outer = 0., fsum(a/x for a,x in zip(mass,r))
    pairing, energy = [], []
    for x, dm in zip(r,mass):
        potential = -(inside/x + outer)
        derivative = (inside+dm/2)/x**2
        pairing.append(dm*potential)
        energy.append(h*x*x*derivative**2)
        inside += dm
        outer -= dm/x
    return fsum(pairing),fsum(energy)


coarse = newton(128)
pair, cost = newton(1024)
require(abs(pair+cost)<1e-5 and abs(pair+cost)<abs(sum(coarse))/40)
require(pair<0 and cost>0 and abs(pair-cost)>0.1)
print(f'Newton work={pair:.6f}, gradient energy={cost:.6f}. Opposite work sign fails')

# Evaluate the cutoff on Cartesian radial velocity rays without a
# surface delta in the integrand. Compare errors of quadratic/cubic laws.
def velocity(h):
    n=3072
    step=1.6/n
    def val(k):
        v=step*k
        return max(0.,1-v*v/2-h)**2*v*v
    return step*fsum((4 if i%2 else 2)*val(i) for i in range(1,n))/3


for sign in (-1,1):
    errors=[]
    for j in (4,5,6):
        h=sign*2.**(-j)
        quadratic=velocity(0.)*(1-3.5*h+4.375*h*h)
        residual=velocity(h)-quadratic
        errors.append((abs(residual),abs(residual+sqrt(2)*h**3/3)))
    before,after=[errors[0][i]/errors[-1][i] for i in (0,1)]
    require(59<before<69 and 220<after<300)
    print(f'velocity-ray sign {sign:+d}: fourfold refinement error ratio quadratic {before:.1f}, cubic {after:.1f}')

# A corrected azimuth has only the selected sidebands. A periodic
# radial oscillation in the angle produces new lines if left in place.
def sideband(l,n,j,raw):
    pts=[2*pi*k/128 for k in range(128)]
    return abs(sum(cos(n*t)*wave(1j*(l*0.31*sin(t)*raw-j*t)) for t in pts)/len(pts))


require(abs(sideband(3,7,7,0)-0.5)<1e-12)
require(sideband(3,7,8,0)<1e-12 and sideband(3,7,8,1)>0.1)
print('Corrected angular packet: adjacent radial line vanishes. Raw periodic angle restores it')
