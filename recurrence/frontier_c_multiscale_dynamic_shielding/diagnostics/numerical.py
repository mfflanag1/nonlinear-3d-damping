"""Scale quadrature, compact response and prescribed material dynamics."""
from math import cos, sin, exp, pi, log, log1p, sqrt, fsum
from cmath import exp as cexp
checks=0
def pair(name,actual,target,wrong,tol):
    global checks
    if not (abs(actual-target)<=tol<abs(actual-wrong)):
        raise ArithmeticError((name,actual,target,wrong,tol))
    actual=0. if abs(actual)<1e-10 else actual
    print(f"{name}: observed {actual:.7f}   rejected {wrong:.7f}")
    checks+=1

# x=log(h*/y), b=log(H h*), c=log(h*/eta). Omit the factor 2 sigma / pi.
def quad(b,c,shape):
    n=int(140*min(c,b+24))+1
    dx=min(c,b+24)/n
    def kernel(x):
        return shape(x)/(1+exp(2*(x-b)))
    return dx*fsum(kernel((j+.5)*dx) for j in range(n))

def sp(x):
    return max(0.,x)+log1p(exp(-abs(x)))
for b,c in [(51,32),(51,78),(51,51.5)]:
    val=quad(b,c,lambda x:1.)
    pair(f"regular b={b} c={c}",val,(sp(2*b)-sp(2*(b-c)))/2,max(b,c),3e-6)
for b in [90,360,1440]:
    val=quad(b,2*b,lambda x:1/(1+x))
    pair(f"non-Dini b={b}",val,log1p(b),log(b),8e-5)
    val=quad(b,2*b,lambda x:1/sqrt(1+x))
    pair(f"slow power b={b}",val,2*(sqrt(1+b)-1),sqrt(b),4e-4)
val=quad(80,140,lambda x:cos(pi*x/4))
pair("alternating log-scale modulation",val,0.,80.,2e-5)
weights=[1/(k*k) for k in range(1,601)]
y=[1+.2*cos(k) for k in range(len(weights))]
def response(g):
    return [1/(k**3+g-1j) for k in range(1,len(y)+1)]
def norm2(q):
    return fsum(abs(z)**2*w for z,w in zip(q,weights))
g=1e12
r=[z*v for z,v in zip(response(g),y)]
pair("compact penalty norm",g*g*norm2(r),norm2(y),norm2(r)*g,3e-6)
q=response(5)
pair("unitary trace",max(abs(1+2j*z) for z in q),1.,abs(1-2j*q[0]),2e-14)
pair("vanishing line feedback",abs(response(g)[0])*g,1.,0.,2e-10)

# Prescribed two-harmonic field. Independent Verlet and RK4 on different clocks.
def acc(t,psi):
    return -1.62*(.86*sin(psi)+.44*t*sin(2*psi-.3*t))
def physical(T,psi,y,g,n):
    dt=T/n
    for j in range(n):
        y+=.5*dt*acc(j*dt/sqrt(g),psi)/g
        psi+=dt*y
        y+=.5*dt*acc((j+1)*dt/sqrt(g),psi)/g
    return psi,y
def reference(T,psi,y,n):
    dt=T/n
    for j in range(n):
        t=j*dt
        p1,y1=y,acc(t,psi)
        p2,y2=y+dt*y1/2,acc(t+dt/2,psi+p1*dt/2)
        p3,y3=y+dt*y2/2,acc(t+dt/2,psi+p2*dt/2)
        p4,y4=y+dt*y3,acc(t+dt,psi+p3*dt)
        psi+=dt*(p1+2*p2+2*p3+p4)/6
        y+=dt*(y1+2*y2+2*y3+y4)/6
    return psi,y
T,g=2.15,49.
mesh=[(i*pi/5,-1.8+.45*j) for i in range(-5,5) for j in range(9)]
scale=sqrt(g)
ref=[reference(T,p,y,640) for p,y in mesh]
run=[physical(T*scale,p,y/scale,g,1250) for p,y in mesh]
wrong=[physical(T,p,y/scale,g,500) for p,y in mesh]
err=lambda traj:max(abs(cexp(1j*a)-cexp(1j*b)) for (a,_),(b,_) in zip(ref,traj))
pair("angle after trapping time",err(run),0.,err(wrong),6e-6)
work=fsum((y-y0/scale)**2 for (_,y),(_,y0) in zip(run,mesh))/(len(mesh)*scale)
refwork=fsum((y-y0)**2 for (_,y),(_,y0) in zip(ref,mesh))/len(mesh)
pair("material work scale",work*scale**3,refwork,work*scale**2,6e-6)
slopes=[(ref[i+9][0]-ref[i][0])/(pi/5) for i in range(len(ref)-9)]
pair("folded angle map",float(min(slopes)<0<max(slopes)),1.,0.,0.)
def time_kernel(y,T,n):
    return sum(cexp(-1j*y*(T-(i+.5)*T/n)) for i in range(n))*T/n
Y=1.19
pair("causal pole mass",abs(time_kernel(Y,T,4096))**2,2*(1-cos(Y*T))/Y**2,T**2,1e-6)
# Whole-line compulsory profile. The omitted tail has leading mass 4/R.
# The trapezoid resolves the zeros of the oscillatory kernel in each period.
def spectral_mass(s,periods):
    r=2*pi*periods/s
    n=48*periods
    d=r/n
    return 2*d*(s*s/2+fsum((2*sin(s*i*d/2)/(i*d))**2 for i in range(1,n)))+4/r
for t in (.125, .6, 1.):
    pair(f"two-sided kernel s={t}",spectral_mass(t,128),2*pi*t,pi*t,8e-8)
# Compare fixed and rescaled non-Dini envelopes at the same outer width exp(-.7 L).
for L in (200,800):
    b=.3*L
    fixed=quad(b,L,lambda x:1/(.7*L+x+log1p(exp(1-.7*L-x))))
    dilated=quad(b,L,lambda x:1/(x+log1p(exp(1-x))))
    pair(f"fixed non-Dini L={L}",fixed,log(1/.7),log(L),3e-5)
    pair(f"dilated non-Dini L={L}",float(dilated>4*fixed),1.,0.,0.)
# Integrate the adaptive bump's squared free norm, then check two
# carrier averages for a complex drive on a truncated time window.
def width_mass(u,h):
    a=1+1/sqrt(u)
    def psi(t):
        return 15/16*max(0.,1-t*t)**2
    size=4096
    dy=2*a/h/size
    y=[-a/h+(j+.5)*dy for j in range(size)]
    return h*dy*fsum((t*h/a*psi(t*h/a))**2*u for t in y)
for u in (1./256,1./9):
    val=width_mass(u,1300.)
    # Integral t^2 (15(1-t^2)^2/16)^2 on [-1,1] is 5/77.
    pair(f"adaptive norm u={u}",val,(u+sqrt(u))*5/77,u*5/77,2e-10)
def carrier_averages(n):
    dt=1.73/n
    z=0j
    a=1.7+.8j
    b=-.6+.19j
    for j in range(n):
        t=dt*(j+.5)
        ph=cexp(1j*t)
        z+=dt*ph*(a*ph+b/ph)*cos(3*t)
    def integral(m):
        return (cexp(1j*m*1.73)-1)/(1j*m)
    v0=(integral(-3)+integral(3))/2
    v2=(integral(5)+integral(-1))/2
    return abs(z),abs(b*v0+a*v2),abs(a*v0+b*v2)
pair("truncated carrier moments",*carrier_averages(8192),2.e-8)
print(f"PASS numerical | {checks} independent comparisons, {checks} failing controls")
