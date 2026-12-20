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

r,m,integ=star(3.5,.002)
r2,m2,_=star(3.5,.001)
check(abs(r-r2)<1e-6 and abs(m-integ)<1e-7 and abs(m-m2)<1e-7, "Lane-Emden root and two mass readings")
reject(abs(m/r-integ)<1e-3,"wrong surface mass")
for h in (.001,.02,.2,.5,1.2):
    for shift in (-.31*h,.41*h):
        drop=h+shift
        q=simpson(lambda v:v*v*max(0,drop-v*v/2)**2,0,sqrt(2*max(drop,h))*1.2,4000)
        val=(2**1.5)*drop**3.5*8/105
        check(abs(q/val-1)<2e-9,"moving velocity domain")
        reject(abs(q/((2**1.5)*h**3.5*8/105)-1)<.01, "frozen cutoff")
report("B1  Mass and moving edge")
# On a cubic test well P(s)=s^2-s^3/20, P[a,s,c]=1-(a+s+c)/20.
# Invert a contour of fixed Omega numerically, holding the other
# coordinates fixed as in the mixed derivative calculation.
def omega(a,c):
    return 2*pi/simpson(lambda z:1/sqrt(1-(a+c+a+(c-a)*sin(z/2)**2)/20),0,pi,160)
def u2(a,c,r):
    y=r*r
    return (y-a)*(c-y)*(1-(a+c+y)/20)/y
def on_level(a,target,c):
    lo,hi=c-.05,c+.05
    for _ in range(46):
        x=(lo+hi)/2
        if omega(a,x)>target:lo=x
        else:hi=x
    return (lo+hi)/2
for a,c in ((.02,1.),(.2,.44),(.4,.62),(.84,.91)):
    w=omega(a,c)
    h=1.e-5
    cp,cm=on_level(a+h,w,c),on_level(a-h,w,c)
    dc=(cp-cm)/(2*h)
    check(dc<0 and abs(omega(a+h,cp)-w)<1.e-11, "nested level")
    for frac in (.1,.25,.7,.9):
        x=a+(c-a)*frac
        obs=(u2(a+h,cp,sqrt(x))-u2(a-h,cm,sqrt(x)))/(2*h)
        truth=(-(c-x)*(1-(2*a+c)/20)+dc*(x-a)*(1-(a+2*c)/20))/x
        check(abs(obs/truth-1)<2.e-7, "speed derivative on level")
        reject(abs((-(c-x)*(1-(2*a+c)/20)/x)/obs-1)<1.e-3,"freeze other turn")
report("B2  Fixed-frequency nested turns")
# For varying radii test Schur integrals; use independent piecewise
# quadrature of intersection and the diameter limit.
for r in (.005,.019,.14,.31):
    for t in (.01,.39,.87):
        def radii(s):return .5*(s-.45)**2+.04
        def kernel(s):
            q=radii(s)
            return r*q/max(r,q,abs(s-t))**3
        check(simpson(kernel,0,1,5000)<4.01, "positive kernel row")
        if r<.1:
            reject(simpson(lambda s:1/r,0,1)<4.01,"no large-lag improvement")
# An independent direct evaluation of a sheared Duhamel mode:
# phase theta(t) = theta(0) + omega t. The retarded displacement
# of a velocity impulse is integrated twice along characteristics.
def kick(t):
    return cos(3*t)+.2*sin(2*t)
for T in (.5,1.,2.,3.,5.):
    for nu in (.31,.89):
        v=lambda s:kick(s)*sin(nu*s+.2)
        direct=simpson(lambda s:(T-s)*v(s),0,T,2000)
        u=x=0.
        n=20000
        h=T/n
        for j in range(n):
            u += h*v((j+.5)*h)/2
            x += h*u
            u += h*v((j+.5)*h)/2
        check(abs(x-direct)<2e-7,"impulse shift vs age integral")
        reject(abs(x-T*simpson(v,0,T))<1e-5,"drop one endpoint")
report("B3  Unit force kernel and causal impulse")
# Smooth frequency packet, exact transform by repeated integration.
for k in (1,2,5,10,17,33):
    y=2*pi*k
    mixed=simpson(lambda u: u**2*(1-u)**2*cos(y*u),0,1,10000)
    check(abs(mixed+24/y**4)<1.e-12,"free Fourier trace")
    reject(abs(mixed-1/30)<.001,"freeze frequency")
# Independent scalar response with K(t)=alpha*exp(-t).
# Its causal inverse equals I+alpha*exp((alpha-1)t).
for a in (.2,.5,.81):
    for t in (.1,.6,2.,5.):
        def sol(s):return 1+a*(1-exp(-(1-a)*s))/(1-a)
        feed=simpson(lambda s:a*exp(-(t-s))*sol(s),0,t)
        check(abs(sol(t)-1-feed)<1.e-9, "resolvent reconstruction")
        reject(abs(sol(t)-1+feed)<1.e-4, "repulsive sign")
report("B4  Free trace and scalar feedback")
# Finite smoothing on the frequency line. Check independently the
# transform of every box by quadrature and the finite derivative bound.
def sinc(x):
    return sin(x)/x if x else 1.
for n in (4,8,16,32):
    D=log(exp(1)+n)
    widths=[.1/(j*D) for j in range(1,n+1)]
    check(sum(widths)<.2 and sum(d*d/3 for d in widths)<.006/D**2,"uniform support and variance")
    reject(n*.1/D<.2 and n*(.1/D)**2/3<.006/D**2,"remove harmonic spacing")
    for t in (0.7,17.,42*n*D):
        exact=quad=bound=1.
        for d in widths:
            exact*=sinc(t*d)
            quad*=simpson(lambda s:cos(t*d*s),0,1,4000)
            bound*=min(1.,1/(t*d))
        check(abs(quad-exact)<1.e-10 and abs(exact)<=bound*(1+1.e-12),"product of intervals")
        if t>40*n*D:
            reject(abs(quad-1)<1.e-6,"replace all intervals by atoms")
report("B5  Finite convolution of interval densities")
# Lemma 1 on the cubic fixture in B2, extended smoothly across the diagonal.
# The derivatives of the inner node are cos^2(z/2) and sin^2(z/2).
for a,c in ((0.,0.),(0.,1.),(.1,.76),(.5,.5),(.66,.661)):
    period=2*pi/omega(a,c)
    for da,dc in ((1,0),(0,1)):
        h=1.e-5
        observed=(omega(a+h*da,c+h*dc)-omega(a-h*da,c-h*dc))/(2*h)
        def integrand(z,move_node):
            q=sin(z/2)**2
            F=1-(a+c+a+(c-a)*q)/20
            ds=da*(1-q)+dc*q if move_node else 0.
            return (1+ds)/(40*F**1.5)
        def predicted(move_node):
            return -2*pi/period**2*simpson(lambda z:integrand(z,move_node),0,pi,160)
        check(observed<0 and abs(observed-predicted(True))<1.e-8, "both frequency derivatives")
        reject(abs(observed-predicted(False))<1.e-8, "freeze the intermediate node")
report("B6  Frequency derivatives including repeated turns")
print(f"PASS numerical {checks} comparisons and {bad} rejected negative controls")
