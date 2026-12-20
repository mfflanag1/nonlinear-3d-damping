"""Independent split Hamiltonian integration and finite-difference shell tests."""
from math import sqrt, pi, sin, cos
tests=0
def close(name, observed, target, wrong, tol):
    global tests
    if not (abs(observed-target)<=tol<abs(observed-wrong)):
        raise ArithmeticError((name,observed,target,wrong,tol))
    observed=0. if abs(observed)<1e-10 else observed
    print(f"{name}: observed {observed:.7f}   rejected {wrong:.7f}")
    tests+=1

def cross(a,b):
    x,y,z=a
    i,j,k=b
    return y*k-z*j,z*i-x*k,x*j-y*i

def dot(a,b):
    return sum(i*j for i,j in zip(a,b))

def scaled(c,a):
    return tuple(c*i for i in a)

def add(*v):
    return tuple(map(sum,zip(*v)))

def unit(v):
    return scaled(dot(v,v)**(-.5),v)

def rotate(a,n,t):
    return add(scaled(cos(t),a),scaled(sin(t),cross(n,a)),scaled(dot(n,a)*(1-cos(t)),n))

alpha=1.13
A=(-2.0,0.5,1.5)
def quad(v,a):
    return sum(i*i*j for i,j in zip(v,a))

def invariants(e,y,a,spin):
    k=alpha*dot(y,y)/2+quad(e,a)
    return k,k-spin*y[2],quad(y,a)-2*quad(e,(a[1]*a[2],a[0]*a[2],a[0]*a[1]))/alpha

def flow(e,y,a,T,n,spin=0):
    dt=T/n
    axis=(0,0,1)
    def kick(e,y):
        return add(y,scaled(-dt,cross(e,tuple(i*j for i,j in zip(a,e)))))
    for _ in range(n):
        y=kick(e,y)
        e=rotate(e,unit(y),alpha*dt*sqrt(dot(y,y)))
        if spin:
            e,y=rotate(e,axis,-spin*dt),rotate(y,axis,-spin*dt)
        y=kick(e,y)
    return e,y

e=unit((.83,-.24,.69))
y=cross(e,(.22,1.1,-.07))
k0,_,b0=invariants(e,y,A,0)
e1,y1=flow(e,y,A,5.3,18000)
k1,_,b1=invariants(e1,y1,A,0)
close("split frozen K",k1,k0,alpha*dot(y,y)/2+quad(e1,A),2e-6)
close("split frozen B",b1,b0,quad(y1,A),2e-6)
close("tangency",dot(e1,y1),0,dot(e1,y),1e-10)
close("matched shelf",-alpha*b1/(4*k1),-alpha*b0/(4*k0),-quad(unit(y1),A)/2,2e-6)
def deviation(R):
    k,_,b=invariants(e,scaled(R,unit(y)),A,0)
    return -alpha*b/(4*k)+quad(unit(y),A)/2
close("inverse square tail",deviation(200)/deviation(400),4,2,1e-3)
spin=.113
a=(1.7,0.,0.)
ef,yf=flow(e,y,a,pi/spin,65000,spin)
dk=invariants(ef,yf,a,spin)[0]-invariants(e,y,a,spin)[0]
close("one cycle Jacobi",dk,spin*(yf[2]-y[2]),-spin*(yf[2]-y[2]),4e-6)
er,yr=flow(ef,yf,a,-pi/spin,65000,spin)
close("reverse driven flow",dot(yr,y),dot(y,y),dot(yf,y),1e-7)

# Gauss-Legendre in latitude and trapezoids in both frame angles.
def latitudes(n):
    for i in range(n):
        x=cos(pi*(i+.75)/(n+.5))
        for _ in range(12):
            p0,p1=1.,x
            for j in range(2,n+1):
                p0,p1=p1,((2*j-1)*x*p1-(j-1)*p0)/j
            dp=n*(x*p1-p0)/(x*x-1)
            x-=p1/dp
        yield x,1/((1-x*x)*dp*dp)

da=(.4,-.9,.5)
kc=4.
def averages(t,k):
    a=add(A,scaled(t,da))
    mass=current=tag=0.
    for x,w in latitudes(8):
        r=sqrt(1-x*x)
        for i in range(16):
            p=pi*i/8
            e=(r*cos(p),r*sin(p),x)
            u=(-sin(p),cos(p),0.)
            v=cross(e,u)
            for j in range(16):
                n=add(scaled(cos(pi*j/8),u),scaled(sin(pi*j/8),v))
                y=scaled(sqrt(2*(k-quad(e,a))/alpha),n)
                K,_,B=invariants(e,y,a,0)
                d=(-alpha*B/(4*K)-quad(e,a))*w/256
                mass+=d
                current+=d*quad(e,da)
                tag+=(kc-1.7*e[0]**2)**2*n[2]**2*w/(256*alpha**2)
    return mass,current,tag
h=1.e-4
k=5.
m,j,tag=averages(0,k)
d2=2*dot(A,da)
d3=3*sum(i*i*j for i,j in zip(A,da))
close("high shell mass",m,-7*dot(A,A)/(60*k),-dot(A,A)/(12*k),1.e-10)
close("signed shell current",j,-d2/20+d3/(63*k),-d2/20,1.e-10)
err=(averages(h,k)[0]-averages(-h,k)[0]+averages(0,k+h)[1]-averages(0,k-h)[1])/(2*h)
close("slow continuity defect",err,-7*d2/(60*k)-d3/(63*k*k),0,1.e-8)
pred=(2*kc**2/3-8*kc*1.7/15+6*1.7**2/35)/(2*alpha**2)
close("tagged tube moment",tag,pred,2*pred,1.e-10)
# Exact time quadrature of a nonlinear polar libration using u=cos(theta)
# and u=sqrt(r) sin(phi). Integrate the mean-zero primitive around its true period.
def polar_variance(energy, intervals=2048):
    m,k,adot=1.21,.72,.34
    C=energy+k+alpha*m*m/2
    r=2*energy/(C+sqrt(C*C-4*k*energy))
    step=2*pi/intervals
    u2=[r*sin((i+.5)*step)**2 for i in range(intervals)]
    dt=[step/sqrt(2*alpha*(energy/r-k*u)) for u in u2]
    period=sum(dt)
    avg=dot(u2,dt)/period
    prim=[]
    value=0.
    for f,t in zip(u2,dt):
        inc=-adot*(f-avg)*t
        prim.append(value+inc/2)
        value+=inc
    av=dot(prim,dt)/period
    var=dot([(x-av)**2 for x in prim],dt)/period
    return var,period
w2=alpha**2*1.21**2+2*alpha*.72
v,p=polar_variance(1.e-5)
limit=(alpha*.34)**2/(8*w2**3)
close("non-rigid polar variance",v/(1.e-10*limit),1.,2.,8.e-5)
close("polar density derivative",polar_variance(2.e-5)[0]/v,4.,2.,2.e-4)
close("polar period",p,2*pi/sqrt(w2),2*pi/(alpha*1.21),8.e-5)
# Compute the real separated periods without any complex branch convention.
# A sine-squared coordinate regularizes both endpoints of each interval.
import cmath
def real_action(b,k,count=1024):
    acc=0.
    # A colliding root and pole cancel at the singular level.
    intervals=(((A[0],A[2]),) if b==A[1] else
               ((A[0],min(b,A[1])),(max(b,A[1]),A[2])))
    for lo,hi in intervals:
        for j in range(count):
            t=pi*(j+.5)/(2*count)
            x=lo+(hi-lo)*sin(t)**2
            Q=(x-b)*(x+k+b)
            D=(x-A[0])*(x-A[1])*(x-A[2])
            acc+=sqrt(-Q/D)*(hi-lo)*sin(2*t)
    return acc/(2*count*sqrt(alpha/2))
def action_contour(a,k,C,r=6.,count=96):
    total=0j
    for j in range(count):
        z=cmath.rect(r,2*pi*j/count)
        D=(z-a[0])*(z-a[1])*(z-a[2])
        total+=cmath.sqrt(z*z*(z*z+k*z-C)/D)
    if abs(total.imag)>1.e-10:
        raise ArithmeticError("branch inconsistency")
    return total.real/(count*sqrt(alpha/2))
for b in (-.43,A[1],1.18):
    k=41.
    value=action_contour(A,k,b*(b+k))
    target=real_action(b,k)
    close(f"two angular periods b={b}",value,target,target/2,2.e-8)
# Independent substitution in the shell equation. Use the contour itself,
# retaining all of its powers, and differentiate the mass and current.
def action_shell(t,k):
    a=add(A,scaled(t,da))
    mass=current=0.
    for x,w in latitudes(8):
        r=sqrt(1-x*x)
        for i in range(16):
            p=pi*i/8
            e=(r*cos(p),r*sin(p),x)
            u=(-sin(p),cos(p),0.)
            v=cross(e,u)
            for j in range(16):
                n=add(scaled(cos(pi*j/8),u),scaled(sin(pi*j/8),v))
                y=scaled(sqrt(2*(k-quad(e,a))/alpha),n)
                K,_,B=invariants(e,y,a,0)
                act=action_contour(a,K,alpha*B/2,count=48)
                d=(K-alpha*act*act/2-quad(e,a))*w/256
                mass+=d
                current+=d*quad(e,da)
    return mass,current
k=41.
step=.001
defect=(action_shell(step,k)[0]-action_shell(-step,k)[0]+
        action_shell(0,k+step)[1]-action_shell(0,k-step)[1])/(2*step)
close("two-integral slow continuity",defect,0.,-7*d2/(60*k)-d3/(63*k*k),2.e-8)
# Differentiate the variance before integrating over the moving window.
# Radial samples have means 1 and 0 with mean square of the second law 2.
def gated(bias):
    out=0.
    for x,w in latitudes(8):
        q=x*x-1/3
        for j in range(240):
            t=2*pi*j/240
            W=q*cos(t)
            g=[q*(a*cos(t)+b*(bias+sin(t))) for a,b in ((1,1),(0,1),(2,-2))]
            gp=[q*(-a*sin(t)+b*cos(t)) for a,b in ((1,1),(0,1),(2,-2))]
            varprime=2*dot(g,gp)/3+2*W*q*sin(t)
            out-=w*(4-W)*varprime/240
    return out
for bias in (-1.25,1.25):
    pair_target=2*bias*16/945
    close(f"moving-window work b={bias}",gated(bias),pair_target,-pair_target,1.e-10)
print(f"PASS numerical | {tests} independent comparisons, {tests} failing controls")
