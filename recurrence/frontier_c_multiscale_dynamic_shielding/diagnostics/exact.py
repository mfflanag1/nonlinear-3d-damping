"""Exact finite-dimensional diagnostics. No continuum claims."""
from fractions import Fraction as F
from itertools import product

checks=0
def pair(name,actual,expected,wrong):
    global checks
    if actual!=expected or actual==wrong:
        raise ArithmeticError((name,actual,expected,wrong))
    checks+=1
    print(f"{name}: {actual}   rejected {wrong}")

# Rational real block solve for a penalized indefinite operator with a kernel of T.
def solve(a,b):
    m=[list(map(F,r))+[F(y)] for r,y in zip(a,b)]
    for i in range(len(m)):
        p=next(j for j in range(i,len(m)) if m[j][i])
        m[i],m[p]=m[p],m[i]
        m[i]=[v/m[i][i] for v in m[i]]
        for j in range(len(m)):
            if j!=i:
                m[j]=[v-m[j][i]*w for v,w in zip(m[j],m[i])]
    return [r[-1] for r in m]

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def quad(a):
    return dot(a,a)

def mix(a,b):
    return [x+y for x,y in zip(a,b)]

def scale(a,s):
    return [x*s for x in a]

# T is projection onto the first two axes. Compressing P to the complementary
# two directions gives diag(2,-1). Its Schur complement is [[3,1],[1,3]].
P=[[1,3,2,2],[3,5,2,0],[2,2,2,0],[2,0,0,-1]]
g=F(17,2)
def outgoing(r,s):
    a=[[F(0)]*8 for _ in range(8)]
    for i in range(4):
        for j in range(4):
            a[i][j]=a[4+i][4+j]=P[i][j]+(g if i==j and i<2 else 0)
        if i<2:
            a[i][4+i]=1
            a[4+i][i]=-1
    x=solve(a,r+[0,0]+s+[0,0])
    return x[:2],x[4:6]

zero=[0,0]
y=[3,-1]
r,s=outgoing(y,zero)
G=quad(r)+quad(s)
eigs=[F(2,(g+4)**2+1),F(8,(g+2)**2+1)]
pair("full inverse vs Schur modes",G,sum(eigs),quad(y)/g**2)
pair("imaginary penalty sign",dot(y,s),G,-G)
pair("asymptotic norm",quad(y),10,8)
def scatter(a,b):
    q,t=outgoing(a,b)
    return mix(a,scale(t,-2)),mix(b,scale(q,2))

x1,x2=[-2,3],[1,5]
o1,o2=scatter(x1,x2)
pair("jump unitarity",quad(o1)+quad(o2),quad(x1)+quad(x2),quad(o1))
t1,t2=scatter(r,scale(s,-1))
pair("reversal",quad(mix(t1,scale(r,-1)))+quad(mix(t2,scale(s,-1))),0,quad(t2))
# Absorb pi into trace variables. The work comes entirely from the forcing.
new1,new2=mix(o1,scale(s,2)),mix(o2,scale(r,-2))
delta=quad(new1)+quad(new2)-quad(x1)-quad(x2)
pair("jump work",delta/4,G-dot(x1,s)-dot(x2,r),G+dot(x1,s)+dot(x2,r))
for n in (2,6,30):
    b=F(2,7)
    incoming,outgoing2=quad(x1)+quad(x2),quad(new1)+quad(new2)
    flux=n*((1+b/(2*n))*incoming-(1-b/(2*n))*outgoing2)
    pair(f"positive trace term n={n}",flux+n*delta,b*(incoming+outgoing2)/2,b*(incoming-outgoing2)/2)

# Exhaust signs on two-sided, nonuniform discrete collar, including the circle weight.
U=F(1,3)
cap=F(2,11)
ys=[F(-5,7),F(-1,4),F(-1,31),F(1,31),F(1,4),F(5,7)]
mu=F(1,40)
weights=[abs(v) for v in ys]
cost=[v*a/(v*v+mu*mu) for a,v in zip(weights,ys)]
values=[-U*dot(cost,[i*cap/U for i in signs]) for signs in product((-1,1),repeat=len(ys))]
bound=cap*sum(map(abs,cost))
pair("worst signed stack",max(values),bound,bound*len(ys))
pair("even perturbation",dot(cost,[cap]*len(ys)),0,bound)
pair("nonuniform width",sum(cap*a/abs(v) for a,v in zip(weights,ys))>bound,True,False)
# Point-frequency cancellation under the material correction.
for ti,tj in [(3,2),(-5,-4)]:
    bi,bj=F(7,abs(ti)),F(7,abs(tj))
    factor=ti-tj+(bi-1)*ti-(bj-1)*tj
    pair(f"adjacent frequencies {ti},{tj}",factor,0,ti-tj)
# For T = eps^(-6/5) Gamma^p, the stopping error T A has power
# (5p-3)/2 of Gamma. Causal and Abel time scales meet when R=T.
def exponent(p):
    return (5*p-3)/2
pair("cubic endpoint",exponent(F(3,5)),0,exponent(F(2,5)))
pair("earlier logarithmic horizon",exponent(F(1,3)),-F(2,3),0)
pair("later logarithmic horizon",exponent(F(7,10)),F(1,4),0)
eps,Gamma,Q=F(1,600),F(9),F(13)
T=F(5,eps)
R=Gamma/(eps**2*T)
A2=R**-3
B2=eps**4*R/Q**2
pair("Abel residual over phase squared",T**2*B2/(R**2*A2),(Gamma/Q)**2,1)
pair("cubic work scale",A2,eps**6*T**3/Gamma**3,eps**6*T**3/Gamma**2)
pair("resolution and time",eps**2*R**2/Q,(R/T)*Gamma/Q,R/T)
trap=3/eps
pair("maximum loss scale",eps**6*trap**3/Gamma**3,eps**3/F(27),eps**3/Gamma**2)
gamma,beta=F(4,15),F(13,18)
pair("free inverse margin",min(3*(1-gamma)/2,3*beta/2)-4*gamma,F(1,60),0)
pair("outer power room",1-gamma-beta,F(1,90),0)
pair("conditional endpoint",1-F(3,11)-8*F(3,11)/3,0,F(1,11))
# Mechanical similarity, T = sqrt(g) v, y = Y/sqrt(g), uhat=sqrt(g) u.
scale0=F(7)
widths=[F(1,4),F(2,5),F(1,6)]
heights=[-2,1,5]
E=sum(w*h*h for w,h in zip(widths,heights))
E2=sum((w*scale0)*(h*scale0)**2 for w,h in zip(widths,heights))
pair("folded work scaling",E2/E,scale0**3,scale0**4)
pair("zero direct overtone work",quad(o1)+quad(o2)-quad(x1)-quad(x2),0,G)
def margin(b,p):
    return ((p-2)*(1-b)-2*b)/3
pair("trace interpolation",margin(F(9,20),F(7,2)),-F(1,40),margin(F(3,8),F(7,2)))
pair("material loss exponent",2*(1-1/F(7,2))-1,F(3,7),0)
# Phase-only trace cutoff, relative width, and two carrier frequencies.
power=F(1,8)
arc=F(1,2)
pair("discarded endpoint exponent",1-2*arc,0,F(1,2))
pair("phase material balance",2*power-1+F(3,2)*arc,0,F(1,8))
pair("phase deficit exponent",power-2,-F(15,8),-F(3,2))
pair("relative material balance",2*F(1,2)-1,0,F(1,4))
u=F(1,49)
width=1+7
pair("relative width cost",F(1,7)/(u*width),F(7,8),7)
# Compare a time convolution against its two output frequencies in Q[i].
phases=[(1,0),(0,1),(-1,0),(0,-1)]
signal=[F(7,3),2,-4,F(3,2)]
cplus,cminus=F(4,5),F(-2,7)
total=sum(z*(a*a*(cplus+cminus)-b*b*(cplus-cminus))
          for z,(a,b) in zip(signal,phases))
dc=sum(signal)
second=sum(z*(a*a-b*b) for z,(a,b) in zip(signal,phases))
pair("two carrier averages",total,cminus*dc+cplus*second,cplus*dc+cminus*second)
print(f"PASS exact | {checks} rational comparisons, {checks} failing controls")
