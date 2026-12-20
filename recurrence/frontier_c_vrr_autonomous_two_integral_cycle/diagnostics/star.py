"""Index-two Lane--Emden and finite static kernel checks, standard library only.
The quadrature is illustrative. No continuum error enclosure or PDE integration.
"""
import sys

if sys.argv[1:] not in ([],["--negative"]):
    raise SystemExit(2)
mutate = bool(sys.argv[1:])

from math import cos, fsum, isfinite, pi, sin, sqrt

count=0
def check(name,value,ref,mutant,atol):
    global count
    def accepts(v):
        return isfinite(v) and abs(v-ref)<=atol
    if not accepts(value) or accepts(mutant):
        raise RuntimeError((name,value,ref,mutant,atol))
    print(f"PASS {name} | {value:.7f} | rejected {mutant:.7f}")
    count+=1

def bisect(f,a,b):
    f0=f(a)
    if f0*f(b)>0:
        raise ValueError("root not bracketed")
    for i in range(55):
        x=(a+b)/2
        if f(x)*f0>0:
            a=x
        else:
            b=x
    return (a+b)/2

def star(h):
    # theta=e_c-U, theta(0)=1. Integrate theta and enclosed mass.
    w=[1.,1-h*h/6+3.5*h**4/120]
    m=[0.,h**3/3-3.5*h**5/30]
    def f(r,w,m):
        return (-m/r**2,r*r*max(0,w)**3.5)
    while w[-1]>0:
        r=(len(w)-1)*h
        u,v=w[-1],m[-1]
        a,b=f(r,u,v)
        c,d=f(r+h/2,u+h*a/2,v+h*b/2)
        e,g=f(r+h/2,u+h*c/2,v+h*d/2)
        j,k=f(r+h,u+h*e,v+h*g)
        w.append(u+h*(a+2*c+2*e+j)/6)
        m.append(v+h*(b+2*d+2*g+k)/6)
    def theta(x):
        i=min(len(w)-2,int(x/h))
        t=x/h-i
        d0=-m[i]/(i*i*h) if i else 0
        d1=-m[i+1]/((i+1)**2*h)
        return (w[i]*(1+2*t)+d0*t)*(1-t)**2+(w[i+1]*(3-2*t)-d1*(1-t))*t*t
    R=bisect(theta,0,(len(w)-1)*h)
    return R,m[-1],theta

def dot(a,b):
    return fsum(x*y for x,y in zip(a,b))

def mul(A,x):
    return [dot(row,x) for row in A]

def solve(A,rhs):
    B=[row+[v] for row,v in zip(A,rhs)]
    n=len(rhs)
    for i in range(n):
        p=max(range(i,n),key=lambda j:abs(B[j][i]))
        B[i],B[p]=B[p],B[i]
        fac=B[i][i]
        if abs(fac)<1e-11:
            raise ArithmeticError("small pivot")
        B[i]=[x/fac for x in B[i]]
        for j in range(n):
            if j!=i:
                t=B[j][i]
                B[j]=[x-t*y for x,y in zip(B[j],B[i])]
    return [row[-1] for row in B]

R,M,theta=star(0.001)
R2,M2,_=star(0.002)
check("radius refinement",R2,R,R2/2,2e-6)
check("mass refinement",M2,M,2*M2,2e-6)
mass=R/1600*fsum((r:=R*(i+.5)/1600)**2*theta(r)**3.5 for i in range(1600))
check("mass by spatial integration",mass,M,4*pi*mass,2e-7)
ka=105/(256*sqrt(2)*pi*pi)
# rho(theta) = theta^3.5/(4 pi). Independent velocity quadrature.
w=theta(1.75)
integral=0.
for i in range(2048):
    v=sqrt(2*w)*(i+.5)/2048
    integral+=4*pi*v*v*ka*(w-v*v/2)**2*sqrt(2*w)/2048
check("index-two density",4*pi*integral,w**3.5,integral,1.e-8)

def orbit(depth,jfrac,n):
    # J² = 2r²(theta-depth) at either turn.
    def F(x):
        return 2*x*x*(theta(x)-depth)
    a,b=0.,R
    for _ in range(66):
        l,r=(2*a+b)/3,(a+2*b)/3
        if F(l)<F(r):
            a=l
        else:
            b=r
    rc=(a+b)/2
    jm=F(rc)
    j2=jm*jfrac*jfrac
    u=bisect(lambda x:F(x)-j2,0.,rc) if j2 else 0.
    v=bisect(lambda x:F(x)-j2,rc,R)
    dt=[]
    law=[0.]*n
    angle=0.
    for i in range(128):
        t=pi*(i+.5)/128
        x=u+(v-u)*(1-cos(t))/2
        inv=x/sqrt(F(x)-j2)
        weight=pi/128*inv*(v-u)*sin(t)
        dt.append(weight)
        angle+=sqrt(j2)*weight/x**2
        k=max(0.,min(n-1.,x/R*n-.5))
        low=int(k)
        law[low]+=weight*(low+1-k)
        if low<n-1:
            law[low+1]+=weight*(k-low)
    P=fsum(dt)
    return P,angle,jm,[x/P for x in law]

def discrete(n,s):
    # Collocate the bare radial Green kernel. Subtract the torus-mean
    # square from the velocity-integrated lift at the same action nodes.
    rs=[R*(j+.5)/n for j in range(n)]
    means=[[0.]*n for i in range(n)]
    lift=[0.]*n
    for i in range(s):
        dep=(i+.5)/s
        for j in range(s):
            frac=(j+.5)/s
            P,ang,jm,r=orbit(dep,frac,n)
            z=8*pi*pi*jm*frac*P*(2*ka*dep)/s**2
            nz=[k for k,x in enumerate(r) if x]
            for k in nz:
                lift[k]+=z*r[k]
                for l in nz:
                    means[k][l]+=z*r[k]*r[l]
    analytic=R/n*fsum(3.5*r*r*theta(r)**2.5 for r in rs)
    check(f"label volume {n}",fsum(lift),analytic,.5*fsum(lift),.04*analytic)
    j1=orbit(.59,.65,n)
    j2=orbit(.23,.82,n)
    for i,(_,adv,_,_) in enumerate((j1,j2)):
        check(f"apsidal interior {n}/{i}",float(pi<adv<2*pi),1.,
              float(pi<adv/2<2*pi),0.)
    r1,r2=j1[3],j2[3]
    data=[]
    for deg,P0 in [(2,-.5),(4,.375)]:
        G=[[min(x,y)**deg/((2*deg+1)*max(x,y)**(deg+1)) for y in rs] for x in rs]
        B=[[lift[k]*(k==i)-P0**2*means[k][i] for k in range(n)] for i in range(n)]
        work=[[int(i==j)-dot(row,col) for j,col in enumerate(B)] for i,row in enumerate(G)]
        g1,g2=mul(G,r1),mul(G,r2)
        p1,p2=solve(work,g1),solve(work,g2)
        cross=dot(r1,p2)
        check(f"reciprocity {n}/{deg}",cross,dot(r2,p1),dot(r1,g2),1e-10)
        # Direct fixed-point iteration checks the assembled inverse.
        cur=g1
        for i in range(38):
            cur=[x+y for x,y in zip(g1,mul(G,mul(B,cur)))]
        check(f"static solve {n}/{deg}",dot(r1,g1 if mutate else cur),dot(r1,p1),dot(r1,g1),1e-10)
        a,b,c=dot(r1,p1)*P0**2,cross*P0**2,dot(r2,p2)*P0**2
        gap=sqrt((a-c)**2+4*b*b)
        check(f"Gram rank {n}/{deg}",float(a+c>gap>0),1.,float(a+c>sqrt((a-c)**2+4*(a+c)**2)>0),0.)
        data.append((a+c,gap))
    return data
coarse=discrete(48,16)
fine=discrete(84,28)
for j,(t,gap) in enumerate(fine):
    check(f"spectral gap refinement {2*j+2}",coarse[j][1],gap,0.,.11*gap)
    if not j:
        T=pi/gap
        high,low=(t+gap)/2,(t-gap)/2
        def shape(t):
            return (cos(2*t*high)+cos(2*t*low))**2+(sin(2*t*high)+sin(2*t*low))**2
        check("two-mode beat",shape(T),shape(0),shape(T/2),1.e-9)
        check("relative precession",shape(T/2),0.,shape(0),1.e-9)
print("PASS star |",count,"finite comparisons and",count,"failing controls")
