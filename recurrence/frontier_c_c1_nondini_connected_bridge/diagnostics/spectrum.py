"""Independent finite tests of the singular scalar, field map and line selection."""
from cmath import exp, phase
from math import cos, sin, pi, sqrt, log, fsum, e

def midpoint(f, a, b, n=4096):
    h = (b-a)/n
    return h*sum(f(a+h*(j+.5)) for j in range(n))

def cusp(fault):
    mu = lambda s: 1/log(log(e**e + 1/s))
    ell = .31
    vals = []
    for y in [.02, .004, .001]:
        # Two signed branches, integrated in a log coordinate on (0,ell).
        def raw(q):
            s = ell*exp(-q).real
            return s*mu(s)*(1/(s-1j*y) + (1 if fault else -1)/(-s-1j*y))
        # Independent substitution s=y tan(u).
        from math import atan, tan
        angle = lambda n: midpoint(lambda u: 2*tan(u)*mu(y*tan(u)),0,atan(ell/y),n)
        other = (4*angle(131072)-angle(65536))/3
        a = (4*midpoint(raw,0,42,65536)-midpoint(raw,0,42,32768))/3
        if abs(a-other)>1e-8: return False
        vals.append(a.real)
    return vals[2]>vals[1]>vals[0]>0

def slope(fault):
    # Derivative with respect to log(y), sampled independently.
    for y in (.13,.007,1e-5):
        def pair(q, h):
            s = exp(-q).real
            return 2/(1+q)/(1+(y*exp(h).real/s)**2)
        h = 1e-4
        d = midpoint(lambda q: (pair(q,h)-pair(q,-h))/(2*h),0,42,24000)
        p = midpoint(lambda q: 4/(1+q)*(y*exp(q).real)**2/
                     (1+(y*exp(q).real)**2)**2,0,42,24000)
        if abs(d+(2 if fault else 1)*p)>1e-8: return False
    return True

def kepler(fault):
    # Mean anomaly phi=u-e sin u. Compare direct projection and radial integration by parts.
    for ecc in (.17,.31,.62):
        r = lambda u: 1-ecc*cos(u)
        phi = lambda u: u-ecc*sin(u)
        a = midpoint(lambda u: r(u)**3*cos(phi(u))*r(u),0,pi)/pi
        b = -midpoint(lambda u: 3*r(u)**2*sin(phi(u))*ecc*sin(u),0,pi)/pi
        if abs(a-(-1 if fault else 1)*b)>2e-12 or a>=0: return False
    return True

def harmonics(fault):
    # Full signed-frequency sum vs paired expression in the field response.
    for nu in (1.1, 1.8, 2.2):
        z = 1.04+.05j
        w = lambda m: cos(.7*m)**2/m**2
        a = sum(w(m)*m/(m*nu-z) for m in range(-30,31) if m)
        b = sum(w(m)*(1/(nu-z/m)+(0 if fault else 1)/(nu+z/m)) for m in range(1,31))
        if abs(a-b)>1e-12: return False
    return True

def cluster(fault):
    # Two poles collide in a finite positive block. Compare a winding count to multiplicity.
    def det(z):
        c = .0003
        return (1-z/3)*(1-z/(3+1e-9)) - c*c
    radius = .0001 if fault else .03
    d = [det(3+radius*exp(2j*pi*j/600)) for j in range(601)]
    n = sum(phase(y/x) for x,y in zip(d,d[1:]))/(2*pi)
    return abs(n-2)<1e-10

def trace(fault):
    # Independent unit-circle integration of the resolvent-square identity.
    for r in (.4,.87,.985):
        a = fsum(abs(1/(1-r*exp(1j*(2*pi*j/8192+.31))))**2 for j in range(8192))/8192
        if abs(a-1/(1-r**(1 if fault else 2)))>1e-10: return False
    return True

def determinant(fault):
    # Schur determinant and inverse for a diagonal background with a rank-one correction.
    for w in (.73+.13j, -.24+.71j, .99j):
        p,q=(.4,-.8),(.3,.11)
        a,b=(1-w*u for u in (1.001,-.998))
        m,n,o,l=a-w*p[0]*q[0],-w*p[0]*q[1],-w*p[1]*q[0],b-w*p[1]*q[1]
        det=m*l-n*o
        d=1+ (1 if fault else -1)*w*(q[0]*p[0]/a+q[1]*p[1]/b)
        if abs(det-a*b*d)>1e-13 or abs(-n/det-w*p[0]*q[1]/(a*b*d))>1e-13: return False
    return True

def inverse(fault):
    # An expanding coordinate needs negative Fourier indices.
    for a in (.62,1.31*exp(.34j)):
        k = lambda n: sum(exp(-2j*pi*j*n/512)/(1-a*exp(2j*pi*j/512)) for j in range(512))/512
        for n in range(-6,8):
            prev=0 if fault and n==0 else k(n-1)
            if abs(k(n)-a*prev-(n==0))>1e-12: return False
    return True

def exponent(fault):
    # Compare the two log budgets without evaluating underflowing exponentials.
    from math import log1p
    rows=[]
    for x in (16,64,256,1024):
        log_D = x + (5 if fault else 3)*log(x)
        log_T = log_D + x + log1p(3*exp(-x).real)
        rows.append(.5*log_T+2*log(log_T)-log_D)
    return all(v>u for u,v in zip(rows,rows[1:])) and rows[-1]>4

tests = {
    "cusp-pair": (cusp, "reverse the negative branch"),
    "log-slope": (slope, "double the scale derivative"),
    "kepler": (kepler, "negate the sine kernel"),
    "harmonics": (harmonics, "drop the negative frequency"),
    "cluster": (cluster, "cut both split zeros out of the contour"),
    "resolvent": (trace, "drop the square of the circle radius"),
    "schur": (determinant, "reverse the rank-one sign"),
    "two-sided": (inverse, "discard the negative index at zero"),
    "time-scale": (exponent, "replace log cubed by log to the fifth"),
}
