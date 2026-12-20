"""Independent representations, discrete sensitivity and scope checks, standard library."""
import math as m
from pathlib import Path

labels = set()


def trial(name, good, rival, detail=""):
    if name in labels or not good or rival:
        raise SystemExit(f"bad or insensitive trial: {name} {good} {rival} {detail}")
    labels.add(name)
    print(f"PASS {name}{detail}")


# Independent period evaluation. Recompute the chord at all four displaced pairs.
# The fixed physical perturbation uses D=1-x^2, x=s-2.
def period(a, c, eps, wrong=False):
    def B(s):
        x=s-2
        D=1-x*x
        Q=(1+eps*D*(2*x*x-(0 if wrong else 1)))**(-2/3)
        return s*s+D*(1-Q)
    n=240
    A,C=B(a),B(c)
    def integrand(i):
        u=m.sin(m.pi*(i+0.5)/(2*n))**2
        y=a+(c-a)*u
        q=((1-u)*A+u*C-B(y))/((c-a)**2*u*(1-u))
        return 1/m.sqrt(q)
    return m.pi*m.fsum(integrand(i) for i in range(n))/n


def gradient(step, eps, wrong=False):
    T=lambda x,y:period(1+x,3+y,eps,wrong)
    h=step
    return ((T(h,0)-T(-h,0))/(2*h),(T(0,h)-T(0,-h))/(2*h),
            (T(h,h)+T(-h,-h)-T(h,-h)-T(-h,h))/(4*h*h))


def finite_part(eps):
    # Remove the affine part AND the vanishing first-order moment analytically.
    # kappa = -1 and mixed affine term pairs to zero.
    n=400
    def value(i):
        t=(i+0.5)*m.pi/n
        D=m.sin(t)**2
        y=eps*D*m.cos(2*t)
        return (m.expm1(5/3*m.log1p(y))-5/3*y)/D
    return -0.75*m.pi*m.fsum(value(i) for i in range(n))/n


for eps in (-0.22,-0.11,0.08,0.16,0.25):
    first=gradient(0.001,eps)
    second=gradient(0.0005,eps)
    vals=[(4*b-a)/3 for a,b in zip(first,second)]
    wrong=gradient(0.0005,eps,True)
    predicted=finite_part(eps)
    trial(f"stationary chord {eps}",max(map(abs,vals[:2]))<2e-6,
          max(map(abs,wrong[:2]))<2e-6)
    trial(f"mixed sign {eps}",vals[2]<-1e-4,vals[2]>=0,
          f" finite-difference={vals[2]:.4f}")
    trial(f"finite part {eps}",abs(vals[2]-predicted)<3e-5,
          abs(vals[2]+predicted)<3e-5,f" integral={predicted:.4f}")
trial("harmonic exception",abs(gradient(0.002,0)[2])<1e-5,
      abs(gradient(0.002,.2)[2])<1e-5)

# Midpoint composition. Use separate paths for true and accumulated free angle.
def packet(t, z):
    I,th = z
    return (1+I/7)*m.sin(th+0.31*t)+m.cos(2*th-0.1*t)/(4+t)


def advance(t,z):
    I,th=z
    J=I+0.014*m.sin(t*0.7+th)
    return J,th+J+0.001*t


def free(z,a,b):
    I,th=z
    return I,th+(b-a)*I+0.001*(a+b-1)*(b-a)/2


for n in (4,9,21,37):
    z=[(.33,.14)]
    for t in range(n):
        z.append(advance(t,z[-1]))
    raw=m.fsum(packet(t,z[t]) for t in range(n))
    def obs(start,a,b):
        return m.fsum(packet(t,free(start,a,t)) for t in range(a,b))
    def error(a,b,omit_lag):
        if b-a<2:
            return 0
        k=(a+b)//2
        pred=free(z[a],a,k)
        if omit_lag:
            pred=(pred[0],z[k][1])
        return (obs(z[k],k,b)-obs(pred,k,b)
                +error(a,k,omit_lag)+error(k,b,omit_lag))
    diff=raw-obs(z[0],0,n)
    trial(f"time tree {n}",abs(error(0,n,False)-diff)<1e-11,
          abs(error(0,n,True)-diff)<1e-6,f" defect={diff:.5f}")
    # A shear at the midpoint has identical measures after either map.
    h=1/n**2
    dx=abs(free((1+h,0),0,n)[1]-free((1,0),0,n)[1])
    trial(f"angle rescale {n}",m.isclose(dx/n,h),m.isclose(dx,h))

# Active-slice test. A moving singleton can sweep a continuum. A joint
# intersection of per-field exceptional null sets would erase the entire mass.
for n in (9,31,121):
    swept=[{i} for i in range(n)]
    trial(f"moving singleton {n}",len(set.union(*swept))==n,
          max(map(len,swept))==n)
    x=[(i+0.5)/n for i in range(n)]
    trial(f"local witnesses {n}",all(v<.51 for v in x[:n//2]),all(v<.51 for v in x))
    # Cumulative from a mass-preserving move at one j.
    b=[0]*n
    b[n//4]=-1
    b[3*n//4]=1
    c=[sum(b[i:]) for i in range(n)]
    trial(f"cumulative gap {n}",c[n//2]>0,b[n//2]!=0)
    def enclosed(rr,bi,subtract):
        result=0.
        for i,delta in enumerate(bi):
            lo,hi=1-x[i],1+x[i]
            p=0 if rr<=lo else (1 if rr>=hi else
                2/m.pi*m.asin(m.sqrt((rr**2-lo**2)/(hi**2-lo**2))))
            result+=delta*(p-(1 if subtract and rr>1 else 0))
        return result
    broken=b[:]
    broken[0]+=1
    trial(f"j marginal {n}",abs(enclosed(1.6,b,True)-enclosed(1.6,b,False))<1e-12,
          abs(enclosed(1.6,broken,True)-enclosed(1.6,broken,False))<1e-12)

# Direct quadrature in ordinary oscillator turns tests the grazing exponents.
# r=1, outer b between 1 and 1+h, inner a in [1/4,1/2].
def graze(h):
    N=80
    def term(i,j):
        a=.25+.25*(i+.5)/N
        b=1+h*((j+.5)/N)**2
        jac=a*b*(b*b-a*a)
        tail=2/m.pi*m.asin(m.sqrt((b*b-1)/(b*b-a*a)))
        return jac*tail*.25*2*h*(j+.5)/N
    return m.fsum(term(i,j) for i in range(N) for j in range(N))/(N*N)


def short(h):
    # Integrate a*b*(b^2-a^2) on r-h<a<r<b<a+h by the inner primitive.
    return h*m.fsum(a*(((a+h)**2-a*a)**2-(1-a*a)**2)/4
                    for a in [1-h*(i+.5)/256 for i in range(256)])/256


for j in (7,9,11):
    for fn,p in [(graze,1.5),(short,3.)]:
        h=2.**-j
        slope=m.log2(fn(h)/fn(h/2))
        trial(f"{fn.__name__} slope 2^-{j}",abs(slope-p)<.04,abs(slope-p-.5)<.04,
              f" measured={slope:.4f}")

# Test the adjoint density identity by integrating the real-space differential
# expression in W,l. The patch lies wholly on the positive side of the kernel.
def bump(x):
    a=1-x*x
    return [a**6,-12*x*a**5,12*a**4*(11*x*x-1),120*x*a**3*(3-11*x*x)]


def adjoint(s,c,n=130):
    def term(i,j):
        u=(2*i+1)/n-1
        v=(2*j+1)/n-1
        W,l=2.5+.25*u,1+.25*v
        A,B=bump(u),bump(v)
        law=16*A[3]*B[0]+64*W*A[2]*B[1]+64*l*A[1]*B[2]+16*(3-c)*A[1]*B[1]
        return law/m.sqrt(2*s*W-s*s-l)
    return m.fsum(term(i,j) for i in range(n) for j in range(n))/(4*n*n)


for s in (.85,1.25,1.6,2.25):
    g,b=adjoint(s,1.5),adjoint(s,1)
    trial(f"conditional null test s={s}",abs(g)<1e-6,abs(b)<1e-6,
          f" |mutant|={abs(b):.6f}")

# Numerical stress on the limiting area map. This is not a VP integration.
def kick(a,t,p,steps):
    for _ in range(steps):
        p+=a*m.sin(t)
        t+=p
        if abs(t)>10:
            break
    return m.hypot(t,p)


for n in (15,40,87,181):
    radius=.006
    good=max(kick(-1.34,radius*m.cos(i),radius*m.sin(i),n) for i in range(11))
    bad=max(kick(.25,radius*m.cos(i),radius*m.sin(i),n) for i in range(11))
    trial(f"elliptic pulse map {n}",good<4*radius,bad<4*radius,f" radius={good:.5f}")

# Scope checks on the shipped source. Each test actually mutates a statement.
source=Path("paper/main.tex").read_text()
for marker in [r"\operatorname{dist}_r(X,X^0)=|I-I^0|+r^{-1}",
               r"\sqrt{A e_L/u}",r"r^2 D^2", r"D^{-1/6}",
               r"\ell_R^{-4}",r"1/2$ & $4$ & $7/2",r"27/5$ & $24/5",
               r"\mathcal H(P_1)\cap\mathcal H(P_2)", r"\one_{R_c<r}",
               r"\nabla_{I,j}\Omega_P",r"b>b_0",r"\cE_n(t)\to0",
               r"\supp f(t)\subset K",r"1<k<7/2", "There is no point mass.",
               "Rung 7 remains open.", "imposed externally", "single trajectory",
               r"Neither equality of all", "launch $C^1$ norm"]:
    trial(f"source {marker}", marker in source, marker in source.replace(marker,""))
print(f"{len(labels)} adversarial pairs. Finite diagnostics only.")
