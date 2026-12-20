"""Finite exact identities and power inequalities. No spectral or PDE verdict."""
import sys
from fractions import Fraction as F
from math import comb, factorial
from collections import defaultdict


def require(truth, name):
    if not truth:
        raise ArithmeticError(name)


def moment(a):
    def odd(n):
        return factorial(2*n) // (2**n*factorial(n))
    if any(x % 2 for x in a):
        return F()
    return F(odd(a[0]//2)*odd(a[1]//2)*odd(a[2]//2), odd(sum(a)//2+1))


def prod(p,q):
    out = defaultdict(F)
    for a,u in p.items():
        for b,v in q.items():
            out[tuple(i+j for i,j in zip(a,b))] += u*v
    return {a:u for a,u in out.items() if u}


def deriv(p,i):
    return {tuple(x-(j==i) for j,x in enumerate(a)):u*a[i]
            for a,u in p.items() if a[i]}


def dot(p,q):
    return sum(moment(a)*u for a,u in prod(p,q).items())


def bracket(p,q):
    out = defaultdict(F)
    for k in range(3):
        for sign in (1,-1):
            i,j = (k+sign)%3,(k-sign)%3
            for a,u in prod(deriv(p,i),deriv(q,j)).items():
                out[tuple(x+(k==l) for l,x in enumerate(a))] += sign*u
    return {a:u for a,u in out.items() if u}


def planes(bad):
    zz={(0,0,2):F(1)}
    q={(2,0,0):F(1),(0,2,0):F(-1)}
    leg={(0,0,2):F(3,2),(0,0,0):F(-1,2)}
    require(dot(prod(leg,leg),leg)/dot(leg,leg)==F(2,7),"Legendre")
    q1={(0,0,2):F(1),(0,0,0):F(-1,3)}
    w=prod(zz,q)
    cross=bracket(q,q1)
    acc=bracket(cross,q1)
    require(dot(cross,cross)>0 and dot(cross,q)==dot(cross,w)==0,"odd")
    require(acc=={a:-16*b for a,b in w.items()},"second derivative")
    marker=dict(w)
    for a,v in q.items():
        marker[a]=-v/7
    require(dot(marker,q)==0 and dot(marker,marker)>0,"degree four")
    funk4=F(0) if bad else F(3,8)
    require(funk4*dot(acc,marker)==-6*dot(marker,marker)<0,"vrr")
    for k in range(0,30,2):
        equator=(-1)**(k//2)*F(comb(k,k//2),2**k)
        require(equator!=0 and abs(equator)<=1,"equator")
    print("PASS exact sphere moments, Legendre 2/7, odd first torque, degree-four second derivative")


def powers(bad):
    # Linear on each segment in log_R / log_L, so extrema occur at the ends.
    u=F(1,200)
    sig=3*u/2
    e=F(1,5) if bad else u/10
    low = [u/2-sig+v/4+j for v in (0,3*u)
           for j in (0,sig+e-u-v/2,sig+e-2*u)]
    high = [j for v in (3*u,F(5,4)) for j in
            (u-v/2,sig+e-u-v/2,u/2-sig-v/4,-F(1,2)+u/2+sig+e+v/4,
             -F(7,2)+u/2+v/4)]
    require(max(low+high)<0, "phase")
    require(-20*u+3*u+e < 0 and 1+F(2,3)*(-2+sig+e)<0,"rough")
    require(u/40+2*u/1000<u/10,"weight split")
    # Largest log exponents relative to the three-dimensional budgets.
    field=(2-60,3+18-60,3+18+14-120,4+36-120)
    phase=(5+2-18,5-10+2,4+2+18-120,3+2-60)
    require(max(field+phase)<0 and F(13,16)<1,"stability")
    for q in (F(1),F(3,2),F(13),F(101,3)):
        for gamma in (2,3):
            a=F(1,51)
            target=max(5,gamma+2*q)+(1+4*q)*a
            require(max(gamma+2*q+(gamma-2+4*q)*a,5+5*a)<=target,"launch")
    print("PASS exact phase endpoints, representative u=1/200, worst low/high",max(low),max(high))
    print("PASS stability log margins and launch powers for four sample orders")


def timing(bad):
    tests=0
    for N in [21,73,256]:
        L=10**16+11
        M=N**3+7
        t=F(L)
        for j in range(N//3):
            next_t=F(N*L+(j+1)*M,N-j-1)
            m=N-j
            require((m-1)*next_t==m*t+(-M if bad else M),"time")
            require(next_t>t and (t+M)/(m-1)==next_t-t,"lag")
            require((t+M)*N**2>=L*(m-1)**2,"gain")
            t=next_t
            tests+=1
    print("PASS",tests,"exact successive delay identities and unweighted gains")


def work(bad):
    # The power of m in m^(1-alpha/2-rho*alpha).
    def power(a,rho):
        return 1-a/2-rho*a
    require(power(F(2,5),2)==0 and power(F(2,5),F(2001,1000))<0,"raw")
    require(power(F(2,3),1)==0,"radial endpoint")
    for rho in (F(1001,1000),F(5,4),F(3,2),3):
        alpha=F(2,3) if bad else (F(2,3)+1/(rho+F(1,2)))/2
        require(power(alpha,rho)<0 and 2*alpha/(2-alpha)<1,"work")
        radius = -F(2*rho+1)/3
        require(1+radius == F(1,2)-rho-radius/2 < 0, "tube")
    require(F(116,15)-1>5 and F(58,3)*F(2,5)==F(116,15),"quiet")
    print("PASS local tube balance and quiet-field height margin")
    print("PASS both block endpoints and strict central residence thresholds")


def zonal(bad):
    # P_n defined directly from Rodrigues. Integrate the product over probability area.
    def poly(n):
        return {n-2*j:F((-1)**j*comb(n,j)*comb(2*n-2*j,n),2**n)
                for j in range(n//2+1)}
    def integrate(r,s,d):
        return sum(x*y*z*F(1,i+j+k+1) for i,x in poly(r).items()
                   for j,y in poly(s).items() for k,z in poly(d).items())
    total=0
    for d in (2,4,6,8):
        reached={0}
        edges=[]
        for r in range(0,19,2):
            for s in range(r,19,2):
                k=(r+s+d)//2
                raw=integrate(r,s,d)
                expected=F()
                if abs(r-s)<=d<=r+s:
                    expected=F(factorial(k)**2,factorial(2*k+1))
                    for n in r,s,d:
                        expected*=comb(2*k-2*n,k-n)
                if bad and r==s==d:
                    expected=0
                require(expected==raw>=0,"zonal")
                if raw:
                    edges.append((r,s))
                total+=1
        for _ in range(10):
            for r,s in edges:
                if r in reached or s in reached:
                    reached.update((r,s))
        require(len(reached)==10 and (d,d) in edges,"self-loop")
        # Great circle Hessian average on a monomial t^j, t=x_3.
        # The operator is 1/2 times ((1-t^2) d^2 - 2t d).
        avg=defaultdict(F)
        for j,w in poly(d).items():
            avg[j-2]+=w*F(j*(j-1),2)
            avg[j]-=w*F(j*(j+1),2)
        require({j:w*F(2,d*(d+1)) for j,w in avg.items() if w}
                =={j:-w for j,w in poly(d).items()},"density correction")
    print("PASS",total,"Legendre triple products, connected sectors, loops and density correction")


def drift(bad):
    # Normalized masses, velocities and derivatives of a cutoff position in one coordinate.
    for j in (2,7,17,67,131):
        eps=F(1,j)
        weights=(F(1),2*eps**2,eps**2)
        speeds=(-5*eps**2,F(3),F(-1))
        derivative=(1,0,F(-1,2))
        require(sum(a*b for a,b in zip(weights,speeds))==0,"momentum")
        lhs=sum(a*b*d for a,b,d in zip(weights,speeds,derivative))/eps**2
        rhs=sum(a*b*(d-1) for a,b,d in zip(weights,speeds,derivative))/eps**(1 if bad else 2)
        cost=sum(a*(1+b*b) for a,b in zip(weights[1:],speeds[1:]))/eps**2
        require(lhs==rhs and abs(rhs)<=cost,"drift")
        # Complete the quadratic error for scalar p=1, P_m=0.
        a,b,v,w=F(j,7),F(-j,8),F(7,11),F(3,j)
        g0=b-v
        h=g0+a
        test=b-v-w
        lower=h*test-test**2/2-(v+w)**2/2-h*b+g0*b/2
        # Before applying potential duality, the uncancelled terms include -a(V+W).
        require(lower==-a*(v+w)-b*v/2-v*w-w*w,"relative expansion")
    print("PASS cutoff momentum at five amplitudes and the relative quadratic expansion")



def main():
    options={"vrr":planes,"phase":powers,"time":timing,"work":work,"zonal":zonal,"drift":drift}
    if sys.argv[1:]:
        if len(sys.argv)!=3 or sys.argv[1]!="--corrupt" or sys.argv[2] not in options:
            raise SystemExit(2)
        name=sys.argv[2]
        try:
            options[name](True)
        except ArithmeticError as err:
            if str(err)!=name:
                raise
            print("REJECT",name)
            raise SystemExit(7)
        raise SystemExit("mutation survived")
    for fn in options.values():
        fn(False)


if __name__=="__main__":
    main()
