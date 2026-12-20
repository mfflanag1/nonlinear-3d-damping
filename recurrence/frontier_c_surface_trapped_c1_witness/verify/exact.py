"""Deterministic diagnostics. Mathematical proofs have no runtime inputs."""
from fractions import Fraction as Q
from math import comb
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

# Newton normalization and trimming. Jacobian in x, no rescaling of v.
for i in range(2,21):
    lam = Q(i+1,i)
    mass, original = Q(i+1), Q(i)
    check(lam**2*mass/lam**3 == original, "scaled integral")
    reject(lam**3*mass/lam**3 == original, "wrong phase prefactor")
    d = Q(1, i*i)
    check(d**2 / d == d, "k=2 derivative cost")
    reject(d/d == d, "nonvanishing surface slope")
    # Paired cap replacement and rotational inversion.
    y, y0 = Q(100+i,100), Q(9,8)
    a = y0**2 - y**2
    check(y**2+a==y0**2 and y**2+a+y**2-a==2*y**2 and abs(a)<y**2/2, "flatten")
    reject(2*(y**2+a)==2*y**2, "both caps same sign")
    # Test first moment of filled ball by integrating each polynomial.
    r = Q(i,7)
    check(2*(r*r*r-r**3/3)==4*r**3/3, "ball volume divided by pi")
    reject(2*r**3==4*r**3/3,"omit transverse disk correction")
report("A1  Trim, moment and plateau")
for d in range(1,8):
    for j in range(1,7):
        # Odd and even powers under continuation of the turn square root.
        x=Q(j,d+1)
        for n in range(1,9):
            y=x**(n-1)
            cont=(-x)**n/(-x)
            check(cont==(-1)**(n-1)*y,"sheet change")
            reject(cont==(-1)**n*y,"forget reciprocal velocity")
        # Tail for constant acceleration at rational remaining velocity.
        g=Q(d+4,8)
        v=Q(j+1,5)
        L=Q(1,(d+1)**2)
        tail=L*2*v**3/(3*g)
        # Scaling both velocity and squared angular momentum.
        h=Q(1,3)
        check(L*h**2*2*(v*h)**3/(3*g)==tail*h**5,"5/2 layer power")
        reject(tail*h**3==tail*h**5,"omit angular width")
report("A2  Turn parity and flight scaling")
# Generalized moments of the inverted time kernel. Test parameters are
# rational and do not establish the irrational continuation step.
for nu in [Q(4,5),Q(5,4),Q(7,4),Q(9,5)]:
    a=[Q(comb(2*j,j),4**j) for j in range(42)]
    b=Q(0)
    for n in range(1,42):
        direct=sum(a[j]*a[n-j]/(j-nu) for j in range(1,n+1))
        rhs=(n-nu-Q(1,2))*b+a[n]/(2*n-1)
        check((n-nu)*direct==rhs, "moment recurrence")
        reject((n-nu)*direct==rhs-a[n]/(2*n-1), "omit boundary contribution")
        b=direct
report("A3  Fractional moments")
# Extract the cubic imaginary-axis logarithm using formal multiplication.
c=[Q(0)]
for n in range(1,5):
    quadratic=sum(c[j]*c[n-j] for j in range(1,n))
    cubic=sum(c[j]*c[k]*c[n-j-k] for j in range(1,n) for k in range(1,n-j))
    curvature=-2+2*sum((j-1)*c[j] for j in range(1,n))
    rhs=6*quadratic+2*cubic+curvature
    if n<4:
        c.append(rhs/Q((n-4)*(n+1)))
        check(c[-1]==[0,Q(1,3),Q(2,9),Q(4,27)][n],"Frobenius coefficient")
    else:
        check(rhs==Q(2,27) and rhs/5==Q(2,135),"resonant logarithm")
        reject(rhs==0,"analytic ansatz without logarithm")
        reject(rhs-curvature==Q(2,27),"drop curvature")
        check((6+4)*rhs/5==Q(20,135),"energy constant of J")
for N in range(1,45):
    indices=[(N-2*n,n) for n in range(N//2+1)]
    check(len({j+n for j,n in indices})==len(indices),"distinct singular orders")
    if N>1:
        reject(len({j+2*n for j,n in indices})==len(indices),"confuse total and weighted degree")
report("A4  Cubic logarithm and moment separation")
# A two-leg continuation also interchanges the directions.  Use a
# rational parametrization of the unit circle in the turning plane.
for j in range(1,21):
    t=Q(j,23)
    x,y=(1-t*t)/(1+t*t),2*t/(1+t*t)
    plus,minus=1+x+2*y,1+x-2*y
    check(x*x+y*y==1, "unit direction")
    for k in range(1,8):
        a,b=Q(k,3),Q(k+1,9)
        u,v=Q(j+3,11),Q(2*j+5,7)
        g=lambda z:a+b*z
        h=lambda z:u+v*z
        original=minus*g(t)+plus*h(-t)
        continued=-plus*g(-t)-minus*h(t)
        mean=lambda z:(g(z)+h(z))/2
        wanted=minus*mean(t)+plus*mean(-t)
        check((original-continued)/2==wanted, "orientation under continuation")
        reject((original+minus*g(-t)+plus*h(t))/2==wanted, "freeze directions")
# The force estimates give different exponents for the hole-volume
# obstruction and the short-flight contraction.
check(1+Q(11,2)==Q(13,2) and Q(11,2)/Q(13,2)==Q(11,13),"hole cylinder")
check(2*Q(1,2)+Q(3,2)==Q(5,2),"three-dimensional displacement")
reject(Q(1,2)+Q(3,2)==Q(5,2),"replace displacement by velocity")
report("A5  Spatial orientation and field exponents")
print(f"PASS exact {checks} comparisons and {bad} rejected negative controls")
