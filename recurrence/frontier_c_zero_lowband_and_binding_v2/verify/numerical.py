"""Quadratures for comparison only. No theorem imports a computed value."""
from collections import defaultdict
from math import sqrt, sin, cos, exp, pi, fsum, isfinite
import cmath

stats = defaultdict(list)


def compare(group, actual, expected, planted, tol):
    scale = max(1.e-10, abs(expected))
    err, bad = abs(actual-expected)/scale, abs(planted-expected)/scale
    if not (isfinite(err) and isfinite(bad) and err < tol < bad):
        raise ArithmeticError((group, actual, expected, planted, err, bad, tol))
    stats[group].append((err,bad))


def simpson(fun, a, b, n):
    if n < 2 or n % 2:
        raise ValueError("Simpson needs a positive even number")
    h = (b-a)/n
    return h/3*(fun(a)+fun(b)+4*fsum(fun(a+i*h) for i in range(1,n,2))
                +2*fsum(fun(a+i*h) for i in range(2,n,2)))


# Invert a smooth Fourier bump and compare the transform of eta^2
# to a translated convolution in frequency.
center, width = 2.0, 0.62


def bump(x):
    y = (abs(x)-center)/width
    return exp(1-1/(1-y*y)) if abs(y) < 1 else 0.0


a,b = center-width, center+width
dt = 0.08
samples = [simpson(lambda x: bump(x)*cos(x*i*dt),a,b,400)/pi for i in range(3001)]


def cosine_sum(freq, power):
    return 2*dt*fsum(v**power*cos(freq*dt*i)*(0.5 if i in (0,len(samples)-1) else 1)
                     for i,v in enumerate(samples))


for x in (0.0,0.08,0.2,0.36):
    conv = simpson(lambda y: bump(y)*bump(x-y),a,b,1000)/pi
    compare("low leakage",cosine_sum(x,2),conv,cosine_sum(x,1),3e-7)
for x in (1.79,1.86,2.0,2.15,2.32):
    th = 0.37
    compare("orbital impulse",sin(th)*cosine_sum(x,1),sin(th)*bump(x),
            cos(th)*cosine_sum(x,1),2e-6)

# Solve the scalar equation by bisection, with a mixed Gram entry.
for a0 in (0.015,0.03,0.09,-0.12):
    def residual(y):
        return 1.6*y+2*a0*a0+0.6*a0*y+1.2*y*y
    l,u = -0.25,0.
    for _ in range(70):
        mid = (l+u)/2
        if residual(mid)<0:
            l=mid
        else:
            u=mid
    w = 1.6+0.6*a0
    exact = -4*a0*a0/(w+sqrt(w*w-9.6*a0*a0))
    compare("Gram correction",mid,exact,-2*a0*a0/1.6,1.e-10)

# Uniform sphere with homologous radial motion at one instant.
for M,R,v in [(0.7,1.2,0.38),(1.,1.3,0.63),(2.,3.,0.94)]:
    moment2 = simpson(lambda u: 6*M*u**4*(v*v-M/R),0,1,400)
    kinetic = simpson(lambda u: 1.5*M*u**4*v*v,0,1,400)
    norm2 = simpson(lambda u: M*M*u**4/R,0,1,400)+M*M/R
    compare("virial sign",moment2,4*kinetic-norm2,4*kinetic+norm2,2e-9)

# Compare the mass deficit work on a short outgoing arc to its
# radial primitive. This tests only the sign and endpoints.
for r0 in (0.92,0.95,0.98):
    for rate in (0.17,0.38):
        speed = sqrt(2/r0-2)
        def rad(t): return r0+speed*t-0.5*t*t
        t1,t2 = 0.02*speed,rate*speed
        exact = 1/rad(t1)-1/rad(t2)
        work = simpson(lambda t: (speed-t)/rad(t)**2,t1,t2,500)
        compare("mass deficit work",work,exact,-work,1e-9)

# Integrate the secular lag, including zero detuning.
for L in (0.4,3.,19.,57.):
    for d in (0.,0.003,-0.16,0.47,1.86):
        z = (simpson(lambda t:t*cos(d*t),0,L,8000)
             +1j*simpson(lambda t:t*sin(d*t),0,L,8000))
        ref = (cmath.exp(1j*d*L)*(1-1j*d*L)-1)/(d*d) if d else L*L/2
        wrong = (cmath.exp(1j*d*L)-1)/(1j*d) if d else L
        compare("oscillatory lag",z,ref,wrong,4e-8)

# Direct velocity integration vs. scaling on ellipsoids of model
# frequency E+0.4*l. Tangential speed u gives l=r^2*u^2.
for r in (1.e-5,0.02,0.19,0.8,1.3):
    for width in (0.001,0.05,0.23):
        lo,hi = 0.9-width,0.9+width
        k = 1+0.8*r*r
        def radial(w):
            return 2*pi*w*w*(max(0,2*hi-w*w)-max(0,2*lo-w*w))/k
        vol = simpson(radial,0,sqrt(2*lo),400)+simpson(radial,sqrt(2*lo),sqrt(2*hi),400)
        theory = 4*pi*((2*hi)**2.5-(2*lo)**2.5)/(15*k)
        compare("velocity strips",vol,theory,theory/2,2e-8)

# Radial oscillator with j=ab, Omega=2. Include nearly circular orbits.
for a0,b0 in [(0.19,1.6),(0.58,1.04),(1.,1.05),(1.,1.008),(1.,1.002)]:
    j = a0*b0
    def r(th):
        return sqrt(a0*a0+(b0*b0-a0*a0)*sin(th/2)**2)
    def avg(fn):
        return simpson(lambda t:fn(r(t)),0,pi,2400)/pi
    compare("radial acceleration",avg(lambda y:j*j/y**3),avg(lambda y:y),
            avg(lambda y:j*j/y**2),2e-10)
    q = avg(lambda y:y*y)-j
    compare("circle moment",q,(b0-a0)**2/2,avg(lambda y:y*y)-a0*a0,5e-9)
    action = simpson(lambda th:(0.5*(b0*b0-a0*a0)*sin(th)/r(th))**2,0,pi,2400)/(2*pi)
    compare("radial action",action,(b0-a0)**2/4,2*action,5e-10)

# Toy exterior positive operator with known spectral radius.
for val in (0.125,0.25,0.45):
    x,y=0.,0.
    for _ in range(90):
        x,y=val*(1+y),val*(0.5+x)
    compare("exterior iteration",x,val*(1+val/2)/(1-val*val),val*(1-val/2)/(1-val*val),1e-12)

for group, pairs in stats.items():
    print("%-25s %3d matched, %3d controls rejected" % (group,len(pairs),len(pairs)))
total = sum(map(len,stats.values()))
print("PASS %d numerical comparisons, %d rejected controls" % (total,total))

