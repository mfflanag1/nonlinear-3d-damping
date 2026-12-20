"""Exact algebra for the sharp endpoint and the v2 changes. Run with Python -I -B."""
import os
for name in ("OMP_THREAD_LIMIT", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS",
             "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS",
             "NUMEXPR_NUM_THREADS", "GOTO_NUM_THREADS", "RAYON_NUM_THREADS"):
    os.environ[name] = "1"

from sympy import (Float, Function, I, Matrix, Rational as Q, binomial, cancel,
                   cos, diff, discriminant, exp, expand, expand_power_base,
                   im, integrate, limit, log, oo, pi, powsimp, resultant,
                   simplify, sin, sqrt, symbols, sympify)

groups = {}
def require(name, condition):
    if not condition:
        raise ArithmeticError(name)
    groups[group] = groups.get(group, 0) + 1

def eq(name, lhs, rhs):
    value = sympify(lhs) - sympify(rhs)
    if value.has(Float):
        raise TypeError("inexact comparison: " + name)
    residual = cancel(value)
    if residual != 0:
        residual = simplify(residual)
    require(name + " residual " + str(residual), residual == 0)

def pos(names):
    return symbols(names, positive=True)

group = "Lemma 2 / signed coordinate and joint inverse"
s,t,x,z = symbols("s t x z", real=True)
P = Function("P")
F = Function("F")
f = F(z+s*x)
# A primitive of the difference between the two sides under the s-integral.
# Its boundary values are tested independently. No division by x is used.
x_flux = s*(1-s)*f
z_flux = (1-s)*f
eq("x M_x integration by parts", x*diff((1-s)*f,x)+(1-2*s)*f, diff(x_flux,s))
eq("x M_x left endpoint", x_flux.subs(s,0), 0)
eq("x M_x right endpoint", x_flux.subs(s,1), 0)
eq("x M_z integration by parts", x*diff((1-s)*f,z)-f, diff(z_flux,s))
eq("x M_z endpoints", z_flux.subs(s,1)-z_flux.subs(s,0), -F(z))
eq("diagonal x derivative term", integrate((1-2*s)*F(z),(s,0,1)), 0)
eq("diagonal parameter term", integrate(F(z),(s,0,1))-F(z), 0)
# Taylor remainder at arbitrary P and the derivative of the signed coordinate.
p = P(z+s*x)
primitive = (1-s)*diff(p,s)+p
eq("Taylor integrand", diff(primitive,s), (1-s)*diff(p,s,2))
eq("Taylor boundary", primitive.subs(s,1)-primitive.subs(s,0),
   P(z+x)-P(z)-x*diff(P(z),z))
eq("2M+x M_x integrand after parts",2*(1-s)*f-(1-2*s)*f, f)
M = Function("M")(x,z)
phi = x*sqrt(M)
eq("signed x derivative",diff(phi,x),(2*M+x*diff(M,x))/(2*sqrt(M)))
eq("signed z derivative",diff(phi,z),x*diff(M,z)/(2*sqrt(M)))
eq("signed square", phi**2,x**2*M)
# Integrate an independent polynomial jet directly, with x of either sign.
c0,c1,c2,c3 = symbols("c0:4")
jet = c0+c1*(z+s*x)+c2*(z+s*x)**2+c3*(z+s*x)**3
avg = integrate((1-s)*jet,(s,0,1))
eq("x M_x integrated", x*diff(avg,x), -integrate((1-2*s)*jet,(s,0,1)))
eq("x M_z integrated", x*diff(avg,z), integrate(jet,(s,0,1))-jet.subs(s,0))
eq("xM derivative",diff(x*avg,x),integrate(s*jet,(s,0,1)))
eq("omitted minus sign is detectable", (x*diff(avg,x)-integrate((1-2*s)*jet,(s,0,1)))
   .subs({c0:0,c1:1,c2:0,c3:0}), x/3)
a0,b0,mu,R = pos("a0 b0 curvature radius")
# Jacobian of (phi(y,z),z) and the joint inverse map.
J = Matrix([[a0,b0],[0,1]])
require("inverse with parameter",J.inv()==Matrix([[1/a0,-b0/a0],[0,1]]))
eq("both radial branches", 2*R*sin(t)/sqrt(2*R**2)/sin(t),sqrt(2))
eq("period reflection", -R*cos(pi-t), R*cos(t))
eq("harmonic period at a circle",sqrt(2)*pi/sqrt(mu/2),2*pi/sqrt(mu))
invprime = c0+c1*R*cos(t)+c2*R**2*cos(t)**2+c3*R**3*cos(t)**3
period = sqrt(2)*integrate(invprime,(t,0,pi))
eq("period jets",period,sqrt(2)*pi*(c0+c2*R**2/2))
eq("radial derivative at zero",diff(period,R).subs(R,0),0)

group = "Shell / measure, endpoints, resolvents and interpolation"
a,b,q,Om,T,rho = pos("a b q Omega T rho")
d = b-a
sec = (P(b)-P(a))/d
ell = a*sec-P(a)
Da = (sec-diff(P(a),a))/d
Db = (diff(P(b),b)-sec)/d
Dq = ((P(b)-P(q))/(b-q)-(P(q)-P(a))/(q-a))/d
w = d*Da*Db/2
eq("label determinant",Matrix([sec,ell]).jacobian([a,b]).det(),-2*w)
eq("orbit factorization",sec*q-P(q)-ell,(q-a)*(b-q)*Dq)
speed = pos("speed")
phase = 4*pi**2/q*(2*w)*q/speed*speed/Om
eq("phase measure",phase,8*pi**2*w/Om)
eq("mass Fourier coefficient",2*pi*phase,16*pi**3*w/Om)
omega = symbols("omega",real=True)
rp,rm = 1/(rho+I*omega),1/(-rho+I*omega)
eq("two signs",rp-rm,2*rho/(rho**2+omega**2))
eq("positive jump mass",integrate(2*rho/(rho**2+omega**2),(omega,-oo,oo)),2*pi)
eq("reversed jump at zero",(rm-rp).subs(omega,0),-2/rho)
c,g,Ap,Am = symbols("c g Aplus Aminus")
Bp,Bm = g*Ap/(1-c*Ap), g*Am/(1-c*Am)
eq("jump feedback sign",(1-c*Am)*(Bp-Bm),(Ap-Am)*(g+c*Bp))
eq("half wavelength",exp(I*pi),-1)
beta,gamma,astar,theta = pos("beta gamma astar theta")
bc = (sqrt(3)-1)/2
eq("window width",(2*beta-1/(1+beta))*(1+beta),2*beta**2+2*beta-1)
eq("threshold",2*bc**2+2*bc,1)
eq("logarithmic balance",bc,1/(2*(1+bc)))
require("strictly below half",0<bc<Q(1,2))
require("test exponent 2/5 admitted",1/(1+Q(2,5))<2*Q(2,5))
eq("cutoff log cost",5-30,-25)
require("modulus log budget",10+30*bc-100 < -79)
eq("last convolution budget",-25+7+1,-17)
eq("chirp scaling",Q(1,2)-beta*(astar+Q(1,2))/(1+beta),
   (Q(1,2)-astar*beta)/(1+beta))
eq("shell escape", (beta-gamma)/(1+beta)-(1+gamma)/(1+beta)*(beta-gamma)/(1+gamma),0)
eq("connected escape", theta/(2+theta)-2/(2+theta)*theta/2,0)

group = "Prop 9 / angular parity and ordered rectangles"
eps,h = pos("eps h")
eq("two crossings",expand((exp(I*t)-exp(-I*t)).as_real_imag()[1]),2*sin(t))
eq("secular diagonal odd term",integrate(sin(t)*(1+cos(t)**2),(t,0,2*pi)),0)
eq("parity-breaking control",integrate(sin(t)**2,(t,0,2*pi)),pi)
n = symbols("n", integer=True, nonnegative=True)
side = T*2**(-n-1)
eq("area per generation",2**n*side**2,T**2/2**(n+2))
eq("total retarded area",T**2/4/(1-Q(1,2)),T**2/2)
eq("small rectangle gain",sqrt(side.subs(n,n+1)/side),1/sqrt(2))
eq("Dini logarithm",integrate(1/s,(s,h,sqrt(h))),-log(h)/2)

group = "Theorem 10 / weighted vacuum edge and k>2 converse"
X,S,L,U = pos("X S L U")
# X=b_e-b in (7.3), S the nonnegative distance to the edge pole.
be = pos("be")
eq("retained width", (b-a).subs(b,be-X), (be-a)-X)
eq("k=3/2 change of scale",sqrt(S*U)*S/(S*U+S)**2,
   sqrt(U)/(1+U)**2/sqrt(S))
eq("finite scaled integral by U=t^2",
   integrate(2*t**2/(1+t**2)**2,(t,0,oo)),pi/2)
eq("quadratic contact with linear width",L/sqrt(L**2),1)
# For S=L^2, 0<L<1, the interval [0,S] lies inside [0,L].
# On that interval 1/(X+S)^2 >= 1/(4*S^2) without the width.
missing = integrate(sqrt(X)/(4*S**2),(X,0,S)).subs(S,L**2)
eq("unweighted lower bound",missing,1/(6*L))
require("unweighted log divergence",limit(integrate(missing,(L,eps,1)),eps,0,dir="+")==oo)
eq("k=2 log primitive",diff(log(X+S)+S/(X+S),X),X/(X+S)**2)
eq("k=2 majorant gap",1/(X+S)-X/(X+S)**2,S/(X+S)**2)
eq("integrable log after double contact",integrate(-2*log(L),(L,0,1)),2)
eq("positive denominator gain",(X+S)**2-X**2,S*(2*X+S))
# k=2+eps, eps>0. This computes the claimed uniform majorant.
eq("converse majorant",X**(1+eps)/X**2,X**(eps-1))
eq("k>2 endpoint integral",integrate(X**(eps-1),(X,0,L)),L**eps/eps)
require("borderline loss",limit(1/eps,eps,0,dir="+")==oo)
eq("Abel exponent",Q(9,2)-Q(1,2)-5,-1)
eq("Abel coefficient",binomial(10,5)/4**5,Q(63,256))

group = "Section 7.2 / exact mass, comparison, polynomial and signs"
moment = integrate(t**2*(2-t**2)**3,(t,0,1))
eq("mass moment",moment,Q(319,315))
eq("independent expansion",moment,Q(8,3)-Q(12,5)+Q(6,7)-Q(1,9))
require("strict mass improvement",moment>1)
eq("upper endpoint for u_c",1/moment,Q(315,319))
require("upper endpoint below one",1/moment<1)
rc,yc = pos("r_c y_c")
eq("v=2 circle comparison",yc+integrate(X*2*yc/rc**2,(X,t*rc,rc)),yc*(2-t**2))
V,D,H,Hp,Hpp = pos("V D H Hp Hpp")
def radial(f):
    return diff(f,V)*D+diff(f,D)*H+diff(f,H)*Hp+diff(f,Hp)*Hpp
G = radial(V/D**2)
Z = D**4*radial(G)
eq("signed inverse density",radial(2*sqrt(V)/D)*2*sqrt(V)/D,2*G)
eq("comparison (7.4)",radial(Z/H**Q(5,3)),
   2*V*D*(5*Hp**2-3*H*Hpp)/(3*H**Q(8,3)))
u,v,A = symbols("u v A")
def dot(f):
    return diff(f,u)*u*(3-u-3*v)+diff(f,v)*v*(u-1+v)+diff(f,A)*A*(u-3)
H3 = A*(1+u)/2
B = 9*u**2*v+27*u*v**2-39*u*v+20*u-18*v**2+72*v-60
eq("log radius derivative",2*dot(H3),A*(u-3-3*u*v))
eq("positive factor in S",5*dot(H3)**2-3*H3*(dot(dot(H3))-2*dot(H3)),A**2*u*B/4)
u0 = 3-Q(3,5)*s+Q(16,175)*s**2
v0 = s/3-Q(2,45)*s**2
eq("central series",B.subs({u:u0,v:v0}).series(s,0,3).removeO(),Q(148,35)*s**2)
eq("left branch",B.subs(u,0),12-18*(v-2)**2)
eq("right endpoint",B.subs(u,3),9*v*(7*v+4))
require("B_u positive on u,v>=0",discriminant(diff(B,u).subs(u,0),v)<0
        and diff(B,u).subs({u:0,v:0})>0 and diff(B,u,2)==18*v)
quintic = 81*u**5-378*u**4-2619*u**3-2406*u**2-832*u-96
eq("Sylvester determinant",resultant(B,dot(B),v),-6480*(u-3)**2*(u+1)*quintic)
require("quintic top pair negative for 0<u<3",81*3<378)
for sign in (-1,1):
    endpoint = 2+sign*sqrt(Q(2,3))
    require("crossing direction",simplify(-sign*dot(B).subs({u:0,v:endpoint}))>0)
outside = (1-2*t)**3/(1-t)**4
eq("I",integrate(outside,(t,0,Q(1,2))),8*log(2)-Q(16,3))
eq("J",integrate((Q(1,2)-t)*outside,(t,0,Q(1,2))),Q(67,6)-16*log(2))
partial = sum(Q(2,(2*j+1)*3**(2*j+1)) for j in range(5))
log_upper = partial + Q(2,11*3**11)/(1-Q(1,9))
require("rational I bound",8*log_upper-Q(16,3)<Q(11,50))
require("rational J bound",Q(67,6)-16*partial<Q(2,25))
Rstar = 2/(1+4*u/25)
eq("endpoint comparison",Rstar-1-(3+5*u)/(3*(1+u)**2),
   u*(1+31*u-12*u**2)/(3*(u+1)**2*(4*u+25)))
eq("positive for 0<u<1",1+31*u-12*u**2,1+19*u+12*u*(1-u))

group = "Weak Hessian, cutoff powers and Prop 12 scales"
E = Function("E")(s)
outer = Function("outer")
eq("smooth outer chain rule",diff(outer(E),s,2),
   diff(outer(t),t,2).subs(t,E)*diff(E,s)**2+diff(outer(t),t).subs(t,E)*diff(E,s,2))
eq("L1 edge strip, k=1+eps",integrate(X**(eps-1),(X,0,h)),h**eps/eps)
eq("no first derivative jump",limit((1+eps)*X**eps,X,0,dir="+"),0)
eq("Hessian jump at k=2",diff(X**2,X,2),2)
# Congruence transports a Hessian jump. The continuous additive term drops out.
jump = Matrix([[c0,c1],[c1,c2]])
pull = J.T*jump*J
require("invertible Hessian congruence", (J.inv().T*pull*J.inv()-jump).applyfunc(cancel)==Matrix.zeros(2))
alpha,nu,p0,sigma,lam,delta,xi,Y = pos("alpha nu p0 sigma lambda delta xi Y")
half = Q(1,2)
eq("tangential cutoff derivative",diff((X**2/2+P(q)),X)*(-diff(P(q),q))+X*diff(P(q),q),0)
eq("Young exponents",1/(2*p0/(p0+2))+half,1+1/p0)
eq("edge regularity slack",half+nu-1/p0-alpha,
   (nu/4-1/p0)+(half+nu/4-alpha)+nu/2)
eq("comparable power",Q(3,2)-sigma-half-Q(3,8),Q(5,8)-sigma)
require("strict comparable margin",half+Q(1,4)/4==Q(9,16)<Q(5,8))
small = xi*delta
eta = xi**Q(1,12)
Mstar = sqrt(small*delta)*delta**(-lam)
remainder = (delta*sqrt(small*Y)*Y**(-Q(3,2)+lam)*delta**(-sigma)
             *Mstar*xi**(-Q(1,4))*eta**(-2))
upper = (delta*sqrt(delta*Y)*Y**(-Q(3,2)+lam)*sqrt(Y/delta)
         *small**(-sigma)*Mstar*eta**theta)
def powers(name,lhs,rhs):
    eq(name,powsimp(expand_power_base(lhs/rhs),combine="exp"),1)
powers("radial remainder (8.6)",remainder,
       delta**(Q(3,2)-sigma)*xi**(lam-Q(1,4)-Q(1,6))*(small/Y)**(1-lam))
powers("upper radial term after eta^theta",upper,
       delta**(Q(3,2)-sigma)*xi**(lam-sigma+theta/12)*(small/Y)**(half-lam))
eq("AS upper power when theta=1/2",(theta/12).subs(theta,half),Q(1,24))
eq("radial remainder threshold",Q(1,4)+Q(1,6),Q(5,12))
eq("upper gap",lam-sigma+theta/12,theta/12-(sigma-lam))
eq("transverse identity (8.2)", (2*a*b/(2*q*X)).subs(q,a*b*H/X**2),X/H)

group = "Lemma 13 / closed half-plane, mode signs and center obstruction"
gap = pos("gap")
tail2 = L**(-2*gap)/(2*gap)
eq("squared reciprocal weight",diff(tail2,L),-L**(-1-2*gap))
eq("vanishing column tail",limit(tail2,L,oo),0)
eq("bounded delay phase error",integrate(Om+eps,(s,0,L))-L*Om,L*eps)
eq("unbounded-delay control",(L*eps).subs(L,1/eps),1)
eq("normalized interval distance",L*(1/L-1/(L+h))**2+h/(L+h)**2,h/(L*(L+h)))
Zc = symbols("Zc",nonzero=True)
step = (exp(-L*Zc)-exp(-(L+h)*Zc))/Zc
eq("Laplace transform of a step",integrate(exp(-s*Zc),(s,L,L+h)),step)
eq("removable singularity",limit(step,Zc,0),h)
eq("closed half-plane envelope",limit(2/R,R,oo),0)
eq("mode pair (9.1)",I*Om/(Zc+I*Om)-I*Om/(Zc-I*Om),2*Om**2/(Zc**2+Om**2))
eq("imaginary sign",im(2*Om**2/((rho+I*omega)**2+Om**2)),
   -4*Om**2*rho*omega/((rho**2-omega**2+Om**2)**2+4*rho**2*omega**2))
eq("boundary sign",im(I*Om/(rho+I*(omega+Om))),rho*Om/(rho**2+(omega+Om)**2))
eq("static coercivity",1/(1+Q(1,3)),Q(3,4))
f,g = Function("f")(s), Function("g")(s)
picone = g**2*diff(f/g,s)**2+diff(f**2*diff(g,s)/g,s)
eq("Picone identity",picone.subs(diff(g,s,2),-H*g),diff(f,s)**2-H*f**2)
r = pos("r")
mass = integrate(eps*X**(1+beta)*X**2,(X,0,r))
eq("cusp twist",diff(mass/r**3+eps*r**(1+beta),r)/r,
   eps*(1+beta)*(5+beta)/(4+beta)*r**(beta-1))
eq("velocity moment",8*pi/3*(2*X)**Q(3,2),16*sqrt(2)*pi*X**Q(3,2)/3)
eq("fractional inversion order",Q(5,2)+half-3,0)
eq("oscillator rotation",(v-I*u),-I*(u+I*v))
eq("transported quadrupole",2*I*Om*(u+I*v)**2+2*(u+I*v)*Om*(v-I*u),0)

for title,count in groups.items():
    print(f"PASS  {count:2d}  {title}")
print(f"PASS  {sum(groups.values())} exact checks, including negative controls.")
