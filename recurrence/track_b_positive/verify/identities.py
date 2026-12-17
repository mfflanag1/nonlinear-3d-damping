"""Exact checks for the real multiplier, Poisson-only control and powers."""
from fractions import Fraction as F
import sympy as s

def require(ok, label):
    if not ok:
        raise AssertionError(label)
    print("PASS", label)

def reject(ok, label):
    if ok:
        raise AssertionError("negative control accepted: " + label)
    print("REJECT", label)

I = s.eye(2)
def diag(a, b):
    return s.diag(a*I, b*I)
def real(a, b):
    return s.simplify(s.re((s.conjugate(a).T*b)[0]))

# Complex amplitudes of two polarisations, with the conjugate block implicit.
# K is negative semidefinite. This is finite dimensional, not a stellar mode.
L, w, omega = diag(2, 3), diag(3, 4), 1
K = -s.kronecker_product(s.ones(2), I)/5
J = s.Matrix([[0,-1],[1,0]])
X = s.diag(2*J, -J)
a, b = s.Matrix([-2,0,-3,0]), s.Matrix([0,-2,0,-3])
def residual(u):
    return (omega*s.eye(4)+L)*u + w*L*K*u
def term(u,v,x=X):
    return real(u, x*K*v)
require(X.T == -X and X*L == L*X and X*w == w*X, "commuting skew test")
require(all(residual(u).is_zero_matrix for u in [a,b]), "two equal-frequency responses")
require(term(a,b) == 1 and term(b,a) == -1, "ordered cross terms +1 and -1")
z1,z2,z3,z4 = s.symbols("z1 z2 z3 z4",real=True)
h = (z1+s.I*z2)*a+(z3+s.I*z4)*b
require(term(h,h)==0, "arbitrary complex superposition cancels")
reject(term(a,b)==0,"each ordered term vanishes alone")
bad = a+s.Matrix([0,1,0,-1])
require(K*bad == K*a and not residual(bad).is_zero_matrix, "same negative coupling, broken fast equation")
reject(term(bad,bad)==0, "coupling alone cancels torque")
wrong = s.zeros(4)
wrong[0,2], wrong[2,0] = 1,-1
reject(term(a,a,wrong)==0,"skewness without commutation suffices")

# A literal Poisson pair. Smooth radial factors can be replaced by compact
# polynomial bumps. Verify the v tensor average and a full spatial integral.
x,y,z,u,v,t = s.symbols("x y z u v t",real=True)
phi=x*(1-x*x-y*y-z*z)**4
rot=x*s.diff(phi,y)-y*s.diff(phi,x)
lz=x*v-y*u
P=lz**2
bracket=-sum(s.diff(P,b)*s.diff(phi,c) for b,c in zip([u,v,t],[x,y,z]))
require(s.expand(bracket+2*lz*rot)==0,"Cartesian torque sign for L3 squared")
def ball_integral(poly, coords):
    # simplex formula after squaring each Cartesian coordinate
    out=0
    for powers,c in s.Poly(poly,*coords).terms():
        if any(p%2 for p in powers):
            continue
        out += c*s.prod(s.gamma(s.Rational(p+1,2)) for p in powers)/s.gamma(s.Rational(sum(powers)+5,2))
    return s.simplify(out)
q=(1-u*u-v*v-t*t)**3
q=q/ball_integral(q,(u,v,t))
cq=ball_integral(q*v*v,(u,v,t))
rho=sum(s.diff(phi,c,2) for c in [x,y,z])/(4*s.pi)
def velocity_average(poly):
    # Integrate velocity monomials before expanding spatial coefficients.
    total=0
    for powers,c in s.Poly(poly,u,v,t,domain='EX').terms():
        monomial=s.prod(w**n for w,n in zip((u,v,t),powers))
        total+=c*ball_integral(q*monomial,(u,v,t))
    return total
g_without_q=rho+lz*rot
rho0=velocity_average(g_without_q)
require(s.expand(rho0-rho)==0,"velocity integral equals Laplacian over 4 pi")
pairing=velocity_average(g_without_q*bracket)
require(s.expand(pairing+2*cq*(x*x+y*y)*rot**2)==0,"radial velocity tensor")
mean=ball_integral(pairing,(x,y,z))/2
print("unit balls, cosine-averaged signed torque =", mean)
reject(mean==0,"Poisson and odd inversion alone imply zero")
# Rescaling unit balls into the star preserves the sign.

N=s.symbols("N",positive=True,integer=True)
alpha=1/N
beta=alpha/80
gamma=4*beta
Lpow=-s.Rational(1,4)
Mpow=alpha*Lpow/5
require(s.simplify(-Mpow-gamma)==0 and
        s.simplify(3*Mpow/2-Lpow*alpha/2-gamma)==0,"both Fourier truncation powers")
require(s.simplify(gamma-beta-3*beta)==0 and
        s.simplify(1+3*beta/2-(1+beta)-beta/2)==0,"tag budget and trajectory power margin")
reject(s.simplify((1+3*beta/2)*2/3-(1+beta)).is_positive,
       "instantaneous supremum closes the same time scale")
require(F(1,2)+F(1,9)==F(5,6)-2*F(1,9)==F(11,18),"balanced quadrupole exponents")
require(F(1,2)+F(1,18)==F(5,9),"old bandwidth retains radial-edge cost")
require(F(7,12)+F(1,4)==F(5,6),"tail potential interpolation")
# Exact barycenter of two translated profiles, total mass normalized to one.
for denom in (32,1024,32768):
    e=F(1,denom)
    satellite=-(1-e)/e
    if (1-e)+e*satellite or e*satellite**2 <= denom/2:
        raise AssertionError("snapshot moment")
reject(abs(satellite)*e < F(1,2),"small mass forces small first moment at arbitrary distance")
print("PASS exact identities; diagnostic pairs are not nonlinear solutions")
