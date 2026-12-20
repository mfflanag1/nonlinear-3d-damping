"""Deterministic diagnostics. Mathematical proofs have no runtime inputs."""
from math import exp, log, sqrt, sin, cos, pi, fsum, hypot
checks = bad = 0

def check(ok, what):
    global checks
    if not ok:
        raise RuntimeError("failed: "+what)
    checks += 1

def reject(ok, what):
    global bad
    if ok:
        raise RuntimeError("negative control passed: "+what)
    bad += 1

def report(what):
    print(f"{what}  |  {checks} comparisons, {bad} rejected controls (cumulative)")

def simpson(f, a, b, n=800):
    h=(b-a)/n
    return h/3*fsum(f(a+h*j)*(1 if j in (0,n) else 2+2*(j%2)) for j in range(n+1))

def star(power, h):
    # Dimensionless Lane-Emden equation, density y_+^power.
    r=h
    y=1-h*h/6+power*h**4/120
    v=-h/3+power*h**3/30
    mass=0
    def field(r,y,v):
        return v,-2*v/r-max(0,y)**power
    while r<40:
        k1,l1=field(r,y,v)
        k2,l2=field(r+h/2,y+h*k1/2,v+h*l1/2)
        k3,l3=field(r+h/2,y+h*k2/2,v+h*l2/2)
        k4,l4=field(r+h,y+h*k3,v+h*l3)
        ym=y+h*(k1+2*k2+2*k3+k4)/6
        vm=v+h*(l1+2*l2+2*l3+l4)/6
        mass+=h/2*(r*r*y**power+(r+h)**2*max(ym,0)**power)
        if ym<=0:
            R=r+h*y/(y-ym)
            return R,-(r+h)**2*vm,mass
        r,y,v=r+h,ym,vm
    raise RuntimeError("surface not reached")

import cmath
for k in (1.2,1.5,2,sqrt(5),2.5):
    r,m,integ=star(k+1.5,.002)
    r2,m2,_=star(k+1.5,.001)
    check(abs(m-integ)<1e-7 and abs(m-m2)<1e-7 and abs(r-r2)<1e-6,"surface and mass")
    reject(abs(m/r-integ)<1e-3,"incorrect mass-radius scaling")
    for d in (.01,.001):
        h=d/10000
        diff=((d+h)**k-(d-h)**k)/(2*h)
        check(abs(diff/(k*d**(k-1))-1)<2e-8, "binding derivative")
        reject(abs(diff/k-1)<.05,"ignore degeneracy")
report("A1  Lane-Emden surface and slope")
# Continue a square root on a loop surrounding all simple outer roots.
for L in (.06,.24,.41):
    for a in (.82,.85,.91,.98):
        q=lambda z: (a-z)*(1+L*z)
        z0=.9-.25
        start=prev=cmath.sqrt(q(z0))
        for j in range(1,801):
            z=.9-.25*cmath.exp(2j*pi*j/800)
            root=cmath.sqrt(q(z))
            prev=min((root,-root),key=lambda u:abs(u-prev))
        check(abs(prev/start+1)<1e-12, "two-sheet continuation")
        reject(abs(prev/start-1)<1e-12, "single sheet")
        h=1e-8
        r=a+.05
        for trig,sign in ((cmath.cos,-1),(cmath.sin,1)):
            def term(z):
                return trig(2*cmath.sqrt(a-z))/cmath.sqrt(q(z))
            x,y=term(r+1j*h),term(r-1j*h)
            check(abs(x-sign*y)<2e-6,"allowed parity")
            reject(abs(x+sign*y)<2e-6,"exchanged jump")
report("A2  Root monodromy and boundary values")
# Integrate departure speeds first at each observation age.
for g in (.8,1.,1.5):
    for d in (.001,.004,.018,.065):
        top=sqrt(d)
        x=d/9
        lo,hi=[(top+j*sqrt(d-2*g*x))/g for j in (-1,1)]
        def entry(u): return x/u+g*u/2
        actual=d*simpson(lambda u:(d-entry(u)**2)/2,lo,hi,3000)
        formula=d*2*(d-2*g*x)**1.5/(3*g)
        check(abs(actual/formula-1)<2e-9, "occupation from ages")
        unweighted=d*simpson(lambda u:top-entry(u),lo,hi)
        reject(abs(unweighted/formula-1)<.1,"omit flux weight")
report("A3  Actual and virtual crossing volume")
for omega in (.75,1.2,2.):
    for t in (1,10,100,1000):
        theta=omega*t+pi/2
        h=1e-5/t
        f=lambda z:cos(theta-(omega+z)*t)
        diff=(f(h)-f(-h))/(2*h)
        check(abs(diff/t-1)<1e-6,"linear shear")
        reject(abs(diff)<.5,"frozen derivative")
        angular=[cos(2*j*pi/48)*sin(theta-.2*t) for j in range(48)]
        check(abs(fsum(angular))<1e-12,"tangential reversal")
        reject(abs(fsum(map(abs,angular)))<1e-12,"same-sign cap")
for u in (15,25,40):
    h=exp(-u)
    def val(x): return x*simpson(lambda y:exp(-y)/log(exp(1)+exp(y)/x),0,42,2000)
    slope=(val(1.001*h)-val(.999*h))/(.002*h)
    check(abs(slope*log(exp(1)+1/h)-1)<1e-7,"inverse-log slope")
    reject(abs(slope/h**.5-1)<.01,"replace by half Holder")
report("A4  Non-Dini transverse derivative, shear and invisibility")
print(f"PASS numerical {checks} comparisons and {bad} rejected negative controls")
