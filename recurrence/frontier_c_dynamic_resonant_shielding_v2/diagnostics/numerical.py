"""Independent scalar, transport and contour tests. No stellar proof inputs."""
from cmath import exp as cexp, log as clog
from math import cos, exp, log, pi, sin, sqrt

checks = controls = 0


def require(condition, label):
    global checks
    if not condition:
        raise SystemExit("FAIL " + label)
    checks += 1


def paired(value, target, wrong, tol, name):
    global controls
    require(abs(value-target) < tol, name)
    if abs(value-wrong) < tol:
        raise SystemExit("control escaped " + name)
    controls += 1


def simpson(f, a, b, n):
    h = (b-a)/n
    return h/3*(f(a) + f(b) + sum((2 if j%2 == 0 else 4)*f(a+h*j)
                                    for j in range(1,n)))


# Inverse transform computed on a horizontal line, against direct free transport.
for t,y in [(1.25,0), (2.75,-1.125), (3.25,1.5)]:
    pole = lambda x: x+0.35j
    f = lambda x: 1j*cexp(-1j*pole(x)*t)/(2*pi*pole(x)*(y-pole(x)))
    value = simpson(f,-512.,512.,65536)
    direct = simpson(lambda v: 1j*cexp(-1j*y*v),0,t,512)
    paired(value, direct, -direct, 1.5e-5, "causal orientation")
print("contour | 3 horizontal integrals vs time integration, including zero detuning")

# Rounded derivative with both transitions implemented by a quintic ramp.
def rise(x):
    if x <= 0:
        return 0.
    if x >= 1:
        return 1.
    return x**3 * (10+x*(-15+6*x))


def scalar(H,eta,shift=0.):
    z = shift+1j/H
    # Integrate both sides in x=exp(v); no principal-value approximation.
    def f(v):
        x = exp(v)
        return rise(x/eta-1)*rise(2-2*x)*x*(1/(x-z)-1/(-x-z))
    if shift:
        # Resolve the narrow off-axis peak analytically between endpoints
        # inside the two shoulders. The two logarithms stay in their
        # respective half-planes throughout this positive interval.
        a,b = shift/2,2*shift
        require(2*eta<a and b<.5, "flat shoulder")
        primitive = lambda x: clog(x-z)+clog(x+z)
        return (simpson(f,log(eta),log(a),16384)+primitive(b)-primitive(a)
                +simpson(f,log(b),0.,16384))/2
    return simpson(f,log(eta),0.,32768)/2


for p in [.25,.75,1.,2.]:
    a = scalar(exp(16.),exp(-16*p))
    b = scalar(exp(32.),exp(-32*p))
    slope = (b.real-a.real)/16
    paired(slope, min(p,1.), max(1,p) if p!=1 else 2., 0.0001, "log cutoff")
    print(f"rounded | a={p:.2f}   measured log slope={slope:.6f}")
shifted = scalar(exp(22.),exp(-35.),exp(-8.))
paired(shifted.real,8.,22.,1., "off-axis cutoff")
paired(shifted.imag,pi/2,-pi/2,2.e-6,"upper jump")
print(f"off-axis | logarithm={shifted.real:.6f} jump={shifted.imag:.6f}")

# Continuum benchmark. x in [-1,1], w=(1-sigma*sgn(x)*1_{|x|>=eta})/pi.
# i u' = x u + q, u(0)=0, q=1-int(w u). Integrating the continuum
# exactly before time stepping gives q=1+i K*q with the kernel below.
# d int w |u|² /dt=2 Im q. No stellar or matching data enter this test.
def volterra(eta, sigma, H, step):
    n = int(H/step)
    K = [2/pi]
    for k in range(1,n+1):
        t = k*step
        K.append(2*(sin(t)+1j*sigma*(cos(eta*t)-cos(t)))/(pi*t))
    q = [1.+0j]
    for k in range(1,n+1):
        past = .5*K[k]+sum(K[k-j]*q[j] for j in range(1,k))
        q.append((1+1j*step*past)/(1-.5j*step*K[0]))
    return (sum(z.imag for z in q)-.5*q[-1].imag)/n, q


def spectral(q,eta,sigma,step):
    # Independent final velocity integral by direct summation of every phase.
    def amp(x):
        phase = cexp(-1j*x*step)
        u = .5*q[0]
        for a in q[1:]:
            u = phase*u+a
        return abs(step*(u-.5*q[-1]))**2/pi
    total = simpson(amp,-1.,-eta,512)*(1+sigma)
    total += simpson(amp,-eta,eta,512)
    total += simpson(amp,eta,1.,512)*(1-sigma)
    return total/(2*step*(len(q)-1))


H = 128.
sig = .7
res = []
for eta in [1., .125, .01, .0001, .000001]:
    coarse, _ = volterra(eta,sig,H,.125)
    loss, qs = volterra(eta,sig,H,.0625)
    energy = spectral(qs,eta,sig,.0625)
    paired(loss,energy,-energy,1.e-4,"continuum work")
    require(abs(coarse-loss)<.0003,"time refinement")
    res.append(loss)
    stat = 1/((1+2*sig/pi*log(1/eta))**2+1)
    print(f"continuum | eta={eta:.6f} work/(2H)={loss:.6f} norm/(2H)={energy:.6f} static={stat:.6f}")
paired(res[-1],res[-2],stat,1.e-5,"unresolved plateau")
require(res[0]>res[1]>res[2]>res[-1]>0., "ordering")

# Exact characteristics for a quadratic twist under a constant bar of height
# 2 eps² |q|. Time stepping by kick-drift-kick from the separatrix center.
def island(eps,q,nu):
    peak=eps*sqrt(8*nu*q)
    a, p = 0., peak/nu
    n = 4096
    dt=3/(eps*sqrt(2*nu*q)*n)
    for _ in range(n):
        p-=eps**2*q*dt*sin(a)
        a+=nu*dt*p
        p-=eps**2*q*dt*sin(a)
    return (nu*p*p/2-2*eps**2*q*cos(a))/(2*eps**2*q),peak


for eps in [1.e-2,1.e-4,1.e-6]:
    energy, peak = island(eps,.25,.75)
    paired(energy,1.,-1.,1.e-6,"saddle energy")
    paired(peak/eps,sqrt(1.5),sqrt(1.5/eps),1.e-11,"island scale")

# Direct angle-by-label counting vs the boundary translation integral.
for q in [.15,1.,8.]:
    patch = [sin(2*pi*(j+.5)/512) for j in range(512)]
    counted = sum(abs(q*(-1+(2*n+1)/512)+u)>q for n in range(512) for u in patch)/512**2
    pred = sum(min(1,abs(u)/(2*q)) for u in patch)/512
    paired(counted,pred,sum(min(1,abs(u)/q) for u in patch)/512,.0011,"exit")
# With y=-E, test the energy derivative directly against the pole and
# after moving the derivative to the pole by integration by parts.
for r in [.1,.025,.00625]:
    def Z(E):
        return (1-E*E)**2*sin(11*E)
    def dZ(E):
        return 11*(1-E*E)**2*cos(11*E)-4*E*(1-E*E)*sin(11*E)
    direct = simpson(lambda E:-dZ(E)/(-E-1j*r),-1.,1.,16384)
    adjoint = simpson(lambda E:Z(E)/(-E-1j*r)**2,-1.,1.,16384)
    paired(direct,adjoint,-adjoint,1.e-9,"slope probe")
    norm2 = simpson(lambda E:1./(E*E+r*r)**2,-1.,1.,16384)
    paired(r**3*norm2,pi/2,r*pi/2,.001,"slope power")

# Count entrants for a smooth nonconstant detuning displacement by
# locating both boundary roots. The limiting average |cos| is 2/pi.
for s in [.5,1.,2.,4.]:
    h = .001
    amp = lambda y: 2*sin(y/2)/y
    nphi = 512
    moved = 0.
    for j in range(nphi):
        phi = (j+.5)*2*pi/nphi
        for sign in [-1,1]:
            edge = sign*s
            root = edge
            for _ in range(6):
                root = edge+h*amp(root)*cos(phi-root/2)
            moved += max(0.,sign*(edge-root))
    measured = moved/(2*s*h*nphi)
    paired(measured,abs(amp(s))/(pi*s),2*abs(amp(s))/(pi*s),
           .0001,"resolved exits")
print("slices | Cauchy differentiation, scaled norm and resolved exit factor")
print(f"PASS numerical | {checks} checks, {controls} paired failing controls rejected")
