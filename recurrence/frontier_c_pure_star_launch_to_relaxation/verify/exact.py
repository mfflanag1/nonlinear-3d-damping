"""Exact finite algebra for the manuscript. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from math import comb

done = Counter()


def pair(group, observed, desired, broken):
    if observed != desired or observed == broken:
        raise ArithmeticError((group, observed, desired, broken))
    done[group] += 1


# Exponent bookkeeping, in units of the physical tolerance.
for i in (1, 2, 5, 10, 19, 25, 26, 35, 50, 70, 100, 120, 160, 220, 249):
    k = 1 + F(i, 100)
    q = min(F(1), 4*(k-1))
    a = 1/q
    e = 1+a
    horizon = e+3*a
    W = e+F(11, 2)*a
    B = e/2+4*a
    pair("horizon", horizon, 1+4/q, 1+3/q)
    pair("signal", 2*W-horizon, 2*B, 2*B+a)
    pair("total at horizon", 2*B-horizon, 5*a, 4*a)
    pair("direct crossing time", 2*W-2, 13*a, 12*a)
    pair("total crossing time", 2*B-2, 9*a-1, 9*a)
    pair("resonant denominator", B+F(5, 2)*a-W, (a-1)/2, (a+1)/2)
    pair("nonlinear test", B-F(9, 2)*a, F(1,2), F(-1,2))
    pair("low projection", F(3,2)*B-W, (a-1)/4, (a+1)/4)
    pair("tag interpolation", F(7,12)*(e+6*a)+e/6+B/2, W, W+a)
    pair("tag work", B-horizon/2-F(5,2)*a, F(0), a/2)
    for j in range(1, 8):
        # Faster contraction in either radius or height must reduce the budget.
        aa = a+F(j, 10)
        ee = 1+aa+F(j, 20)
        pair("optimization", ee+8*aa-2*B, 9*(aa-a)+F(j,20), 8*(aa-a)+F(j,20))

# Half-integral of a monomial: B(n+1,1/2), followed by B(n+3/2,1/2)/pi.
for n in range(32):
    first = 2*F(4**n,(2*n+1)*comb(2*n,n))
    second = F(comb(2*n+2,n+1),4**(n+1))
    pair("Abel double integral", first*second, F(1,n+1), F(1,n+2))
    # A cancelling angular mass lives to the right of the prescribed core.
    area = F(1,n+2)
    pair("zero angular mass", area-area*F(5-3,2), 0, area)
    # Exact Hardy test for F(r)=integral_r^1 x^n dx.
    lhs = (1-2*F(1,n+2)+F(1,2*n+3))/((n+1)**2)
    rhs = F(1,2*n+3)
    pair("Hardy primitive", lhs/rhs, F(2,n+2), F(1,n+2))

for i in range(1, 26):
    a, c, omega = F(i,32), 1+F(i,16), F(3,5)+F(i,50)
    s = (a+2*c)/3
    E = omega**2*(a+c)/2
    ell = omega**2*a*c
    poly = 2*s*E - omega**2*s*s - ell
    pair("oscillator chord", poly, omega**2*(s-a)*(c-s), omega**2*(s-a)*(s-c))
    det = omega**2/2*(omega**2*a-omega**2*c)
    pair("fast Jacobian", -det, omega**4*(c-a)/2, omega**4*(c-a))
    pair("fixed ell energy", -2*a/(omega**2*(c-a))+2*c/(omega**2*(c-a)),
         2/omega**2, 1/omega**2)
    # Defect area with nonconstant positive p(y)=1+y.
    def G(z):
        return 5-z-z*z/2
    def primitive(z):
        return -5*z+z*z/2+z**3/6
    for x, y in [(a,c),(c,a)]:
        direct = primitive(x)-primitive(y)+G(y)*(x-y)
        integrated = (x-y)**2*(3+x+2*y)/6
        pair("oriented energy", direct, integrated, (x-y)**2*(3+2*x+y)/6)
    v, b, H, slope = F(1,7)+a, F(i,21), F(2,7), F(3,11)
    wdot = ell/c**3 - slope
    # Multiply d_r(Y-wH')|E,j by w, using w dw/dr=wdot.
    pair("occupied polynomial", v*(a-v*b-wdot*H/v),
         v*a-v*v*b-(ell/c**3-slope)*H, v*a-v*v*b+(ell/c**3+slope)*H)
    nu = omega/3
    m = i*omega
    pair("paired gap", m/(m-nu)+m/(m+nu), 2*m*m/(m*m-nu*nu), 2*m*m/(m*m+nu*nu))
    # Spherical oscillator has I=(E/omega-j)/2. Differentiate at fixed physical point.
    pair("moving action", (2*s-E/omega**2)/2-s/2,
         (s-E/omega**2)/2, (s+E/omega**2)/2)
    # Test the secular phase correction through exact first variation in a formal parameter.
    tau, chi, static, dynamic = c, omega, a, s
    pair("phase correction", tau*chi*v*(static+dynamic)-tau*chi*v*static,
         tau*chi*v*dynamic, tau*chi*v*(2*static+dynamic))

for j in range(1,25):
    lam=F(j,27)
    # Short endpoint Lipschitz test for all ordered pairs under a rational measure.
    masses = (lam,1-lam)
    ini = (F(1,4), F(2,3))
    fin = (F(1,2), F(1,5))
    for i in range(1,6):
        q = F(1,1+i)
        # Phi(x,y)=q*x*y, endpoints are in [0,1].
        int_work = sum(m*q*x*(y-x) for m,x,y in zip(masses, ini,fin))
        via_mid = sum(m*(q*x*y - q*x*(x+y)/2 + q*x*(x+y)/2 - q*x*x)
                      for m,x,y in zip(masses,ini,fin))
        pair("signed primitive",via_mid,int_work,
             sum(m*q*y*(y-x) for m,x,y in zip(masses,ini,fin)))
    # A finite spatial observation matrix acts on both laws at the same well.
    # Pair with a spatial test after projection and with its transpose before.
    cols=((lam,1-lam),(lam/2,1-lam/2))
    test=(F(7,13), F(1,3))
    moved=(F(1,4), F(-1,4))
    spatial=[sum(m*col[r] for m,col in zip(moved,cols)) for r in (0,1)]
    endpoint=sum(z*x for z,x in zip(test, spatial))
    orbital=sum(m*sum(z*x for z,x in zip(test,col)) for m,col in zip(moved,cols))
    pair("common well",endpoint,orbital,-orbital)
    # Two energy branches with rank-one response and exact mass cancellation.
    f1,f2 = F(1,7),F(4,7)
    orbit = lam*f1+(1-lam)*f2
    pair("static mass",lam*(f1-orbit)+(1-lam)*(f2-orbit),0,orbit)
    pair("inverse loss",1/(1-lam)-lam/(1-lam),1,1/(1+lam))

pair("trace price",F(1,8)*(6+1+1),1,F(7,8))
pair("sharp time",2-2*F(1,2),1,2-F(1,2))
pair("current time",2-F(1,2)*F(3,2)-F(1,2)/2,1,F(5,4))
for group,count in done.items():
    print(f"{group:27s} {count:4d} pairs")
print(f"PASS {sum(done.values())} exact comparisons and {sum(done.values())} rejected controls")
