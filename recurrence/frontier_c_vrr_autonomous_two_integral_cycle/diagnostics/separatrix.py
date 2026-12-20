"""Two independent representations of a passage. No input to the proofs."""
import sys

if sys.argv[1:] not in ([],["--negative"]):
    raise SystemExit(2)
mutate = bool(sys.argv[1:])

from math import exp, fsum, isfinite, log, pi, sin, sqrt

checks=0
def compare(name,observed,reference,mutant,tolerance):
    global checks
    def good(v):
        return isfinite(v) and abs(v-reference)<=tolerance
    if not good(observed) or good(mutant):
        raise RuntimeError((name, observed, reference, mutant, tolerance))
    if abs(observed)<1e-10:
        observed=0.
    print(f"PASS {name} | {observed:.7f} | rejected {mutant:.7f}")
    checks+=1

def step(f,x,h):
    a=f(x)
    b=f([p+q*h/2 for p,q in zip(x,a)])
    c=f([p+q*h/2 for p,q in zip(x,b)])
    d=f([p+q*h for p,q in zip(x,c)])
    return [p+h*(q+2*r+2*s+t)/6 for p,q,r,s,t in zip(x,a,b,c,d)]

# H = |Y|²/2 - e1² + b e3² + rho e2⁴. Integrate the six Cartesian
# equations, the kick of F, and the potential along the trajectory.
def cart(b,D,m,y,T,rho=0.,steps=1100):
    def f(w):
        x,u,z,l,j,k,_,_=w
        return (j*z-k*u,k*x-l*z,l*u-j*x,-2*b*u*z+4*rho*u**3*z,
                2*(b+1)*x*z,-2*x*u-4*rho*x*u**3,-4*u**3*(k*x+l*z/b),u**4)
    q=exp((m+y)/2)
    cs=(q*q-1)/(q*q+1)
    sn=2*q/(q*q+1)
    x=1/sqrt(b+1)
    z=sqrt(b)*x
    l=sqrt(2*D)
    state=[x,0,z,-z*l*sn,-l*cs,x*l*sn,0,0]
    for _ in range(steps):
        state=step(f,state,T/steps)
    return state

def clocks(b,D,n=1024):
    nodes=[-1+(b+1)*sin(pi*(j+0.5)/(2*n))**2 for j in range(n)]
    T=pi*fsum(1/sqrt(2*(D+x)) for x in nodes)/n
    m=pi*fsum(sqrt(b)/(D*sqrt(1+x/D)*(1+sqrt(1+x/D))) for x in nodes)/n
    return T,m

# Integrate the desingularized separated equations, without using the
# predicted return time or the Cartesian equations.
def pulses(b,D,m,mesh):
    ds=m/mesh
    omega=4*sqrt(0.5*b*D)
    def f(w):
        u,v=w
        X,Z=1-u*u,b*(1-v*v)
        return (0.5*X*sqrt((1+X/b)*(1-X/D)),
                0.5*Z/b*sqrt((1+Z)*(1+Z/D)))
    U,V={},{}
    w=(0.,0.)
    for i in range(int(36/ds)+1):
        u,v=w
        X,Z=1-u*u,b*(1-v*v)
        U[i]=U[-i]=X
        V[i]=V[-i]=(Z,-2*b*v*f(w)[1])
        V[-i]=(Z,-V[i][1])
        w=step(f,w,ds)
    period=ds*fsum(U[i]+V[i][0] for i in U)/omega
    j=round(16/ds)
    shift=log(U[j]/V[j][0])
    def passage(offset):
        integral=deriv=0.
        for i,X in U.items():
            Z,Zp=V.get(i-offset,(0.,0.))
            integral+=(X+Z)*X*X*Z*Z
            deriv-=Zp*X*X*Z*(2*X+3*Z)
        return integral*ds/(omega*b*b),-deriv*ds/(b**3)
    return period,shift,passage

def F(w,b):
    x,u,z,l,j,k=w[:6]
    return u*u+0.5*(k*k-l*l/b)

for b,D in [(8,1.25),(8,3.0)]:
    print("parameters b =",b,"D =",D,"c = 0.5")
    T,m=clocks(b,D)
    mesh=360
    Tp,mp,pulse=pulses(b,D,m,mesh)
    y=m/2
    w=cart(b,D,m,y,T)
    compare("flight time",Tp,T,T*sqrt(2),2e-8)
    compare("log ratio of amplitudes",mp,m,-m,4e-6)
    compare("antipodal endpoint",w[2],-sqrt(b/(b+1)),-w[2],2e-8)
    compare("second integral",F(w,b),0.,w[5]**2,2e-8)
    q0=exp((y+m)/2)
    q1=sqrt((sqrt(2*D)-w[4])/(sqrt(2*D)+w[4]))
    compare("projective multiplier",q1/q0,exp(-m),1.,2e-8)
    I,K=pulse(mesh//2)
    compare("one integral",w[-1],I,I*2,2e-8)
    compare("one bracket kick",w[-2],K,-K,2e-8)
    r=0.0002
    diff=(F(cart(b,D,m,y,T,r),b)-F(cart(b,D,m,y,T,-r),b))/(2*r)
    compare("perturbed flight derivative",diff,K,2*diff,5e-7)
    offsets=range(-11,12)
    calc=fsum(cart(b,D,m,y+2*m*j,T)[-2] for j in offsets)
    expected=fsum(pulse(mesh//2+2*mesh*j)[1] for j in offsets)
    compare("branch sum",K if mutate else calc,expected,K,3e-8)
    compare("zero at reflection",fsum(pulse(2*mesh*j)[1] for j in offsets),
            0.,expected,4e-8)
    half=fsum(pulse(mesh+2*mesh*j)[0] for j in offsets)
    center=fsum(pulse(2*mesh*j)[0] for j in offsets)
    direct=fsum(cart(b,D,m,2*m*j,T)[-1]-cart(b,D,m,m+2*m*j,T)[-1] for j in offsets)
    compare("periodization contrast",direct,center-half,0.,3e-8)
print("PASS separatrix |",checks,"numerical comparisons and",checks,"failing controls")
