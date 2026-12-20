"""C3. Interval checks for the exterior sign, plus independent local identities.
Use python-flint 0.9.0, with -B. No output files or trajectory integrations.
"""
import sys
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F

root = Path(__file__).resolve().parent
source = root.parent / "verify/inputs/profile_arb.py"
sys.dont_write_bytecode = True
sys.path.insert(0, str(source.parent))
from profile_arb import Profile, B, one, cover, check, ctx
print("profile source", sha256(source.read_bytes()).hexdigest(), "bits", ctx.prec)
P = Profile(200)
P.certify()
R, C = P.R, P.C
M = P.A(R)*R**3
def jet(r):
    y, A, rho, a, b, c, d = P.shape(r)
    return y, A, (A+rho)/2, (a+b)/2, (c+d)/2

def edge(r):
    return r*r*P.A(r)/2-P.y(r)

check(C**4*P.A(C)<9 and 2*(M/R-edge(B(4))) < one/2, "stellar bounds")
check(edge(B("5.55")) > B(".026")
      and edge(B("6.1")) > B(".04") and edge(B("6.5")) > B(".05")
      and edge(B("4.97")) > B(".004"), "centre bins")
y,A,H,g,_=jet(B(4))
check(16*A>y and -g/(3*H**(B(5)/3)) < (2/M)**(B(2)/3)/2, "left tangent")
for u,l in zip((26,40,50),(35,56,84)):
    lam = B(u)/4500
    b = lam / (H*(1+16*lam))
    check((1+b/2)>(B(l)/400).exp(), "exponential comparison")

# S/(3 H^2 H') via the regular factored expression from profile_arb.
def signs(r, bound):
    y = P.y(r).nonnegative_part()
    A = P.A(r)
    rho = y**3*y.sqrt()
    H = (A+rho)/2
    g = (rho-3*A)/(4*r*r)-7*A*y**2*y.sqrt()/8
    S = P.switch(r)*A*y*y.sqrt()/(16*r**4)
    lam = B(1)/1125
    return (g < 0 and S > 3*bound*H**2*g
            and (1+lam*r*r)*S > 9*lam*H*g)

def near(c):
    e = edge(c)
    base = 2*c*c*(P.y(c)+e)
    def G(r, outer=False):
        if outer:
            d, v, h = M/r, base, M/(2*r**3)
        else:
            y, a, h, _, _ = jet(r)
            d, v = r*r*a-2*(y+e), base-2*r*r*(y+e)
        return (d*d-2*v*h)/d**3
    _,_,h,g,_=jet(c)
    return (G(B("6.25")) > -g/(3*h*h)
            and G(M/(M/R-e),True) > G(B("4.1")))
a, b = B("4.1"), B("6.25")
check(a*a*(P.y(a)+B(".004")) > b*b*(P.y(b)+B(".004")), "paired roots")
cells = [cover(C.lower(), B("4.97").upper(), near)]
for lo,hi,k in [("5.55","6.1",35),("6.1","6.5",56),("6.5",R,84)]:
    cells.append(cover(B(lo).lower(),B(hi).upper(),lambda r: signs(r,B(k)/100)))
print("certified near, shape bins", cells)

# Translated material disks in the canonical plane. m=1-j, H=3I-I²/2-jI.
# The translated disk crosses the pole at y=d²/2. Compare (7)-(8) with
# the two independently integrated terms in (9), including the j=0 trace.
nodes = [(F(i,4),F(w,90)) for i,w in enumerate((7,32,12,32,7))]
def quad(fn):
    return sum(w*fn(x) for x,w in nodes)

for slope in [0, F(1,4), -F(1,3)]:
    # Degree <= 7 after the inner polynomial quadrature. Integrate in j
    # by interpolation at eight points with closed Newton-Cotes weights.
    def parts(j,bulk):
        m,d=1-j,F(1,2)+slope*j
        def term(y):
            q=m-y
            # <I>-y, <I²>-y², lambda on a displaced contour
            if bulk:
                return (2*q**3/3-y*q*q)*d*d/2+q*q*(2*y*d*d+d**4/4)/2
            return q*q*(d*d*y/2+slope*d*y*(y+d*d/2))
        return m*quad(lambda x: term(m*x))
    weights = (751,3577,1323,2989,2989,1323,3577,751)
    direct,bulk = [sum(F(w,17280)*parts(F(i,7),b) for i,w in enumerate(weights))
                   for b in (False,True)]
    trace = quad(lambda y: (1-y)**3*(y/2+F(1,64))/6)
    if direct != bulk-trace or direct == bulk:
        raise ArithmeticError((slope,direct,bulk,trace))

