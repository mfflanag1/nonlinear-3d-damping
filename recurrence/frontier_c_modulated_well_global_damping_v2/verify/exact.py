"""Finite diagnostics only. Every check also has to reject a perturbed control."""
from fractions import Fraction as F

count = 0


def paired(name, value, reference, control):
    global count
    if value != reference or value == control:
        raise SystemExit(f"FAIL {name} {value} {reference} {control}")
    count += 1
    print(f"{name} = {value}   rejected {control}")


def margin(name, value, bad):
    global count
    if value <= 0 or bad > 0:
        raise SystemExit(f"FAIL {name} {value} {bad}")
    count += 1
    print(f"{name} margin {value}   rejected {bad}")


# Exact scalar product rule, dot = full material derivative.
q, B, C, D, Bdot, Cdot, R = map(F, [7, 3, -2, 5, 2, -3, 8])
qdot = -C*D+R
Wdot = (D+Bdot)*q + B*qdot + B*(D+Bdot)*C + B*B*Cdot/2
recovered = Wdot-(q+C*B)*Bdot-B*R-B*B*Cdot/2
paired("double static derivative", recovered, q*D, recovered+B*D*C)
paired("half factor in primitive", Wdot, q*D+(q+C*B)*Bdot+B*R+B*B*Cdot/2,
       Wdot+B*(D+Bdot)*C+B*B*Cdot/2)
mu, seed = F(2, 7), F(13, 17)
fixed = seed/(1-mu)
paired("static polarization", seed+mu*fixed, fixed, seed-mu*fixed)
# p=2 moving-edge Taylor remainder, crossing from either side.
for h, b in [(F(1, 7), F(-1, 4)), (F(-1, 8), F(1, 3))]:
    plus = lambda x: max(F(0), x)
    rem = plus(h+b)**2-plus(h)**2-2*plus(h)*b
    ref = -h*h-2*h*b if h > 0 else (h+b)**2
    paired("vacuum crossing "+str(h), rem, ref, b*b)

a, b, u = F(1, 10000), F(1, 1000), F(3, 2000)
# (4.1). Take omega*B identically one. Square the Cauchy bound;
# the control charges lambda^(-1/2) a second time at lambda=1.
span, lam = F(9), F(1)
xw_squared = span
paired("weighted prefix equality", span*xw_squared, span**2, xw_squared/lam)
xp, qp = 2-a, 2-b
margin("weighted prefix vs delta squared", 1-F(1, 2)+xp-2, 1-1+xp-2)
# (5.2). Delta powers in delta*(delta+sqrt(h_*)*X+X)+Q*(delta+sqrt(h_*)*Q).
half_h = (u-1)/2
costs = [F(2), 1+half_h+xp, 1+xp, qp+1, half_h+2*qp]
margin("local static derivative vs Q", min(costs)-qp, half_h)
margin("time interpolation vs Q", (xp+qp)/2-qp, qp-qp)
loss = lambda h: max((b+3*a)/2, a+h/2, 2*b-h, a+b-h/2)
paired("largest phase loss", loss(u), F(17, 20000), loss(0))
margin("phase closure", b-loss(u), b-loss(2*b))
margin("high radial frequencies", min(F(1, 80), F(1, 40))-2*b, -2*b)
margin("low radial frequencies", F(1, 2)-3*b-5*F(1, 40), F(1, 2)-3*b-5*F(1, 10))
margin("inner path", F(1, 16)-b-F(1, 20), F(1, 16)-b-F(1, 16))
margin("outer path", F(1, 8)-(a+b)/2-F(1, 20), -(a+b)/2)
force = (1+F(1, 20))/3+2*(2-b)/3
margin("joint force rate", force-1-F(17, 25), force-1-F(7, 10))
# Powers in M for d=M^-5 and delta=M^-4.
T = F(16, 3)
paired("clock conversion", T/4, F(4, 3), T/5)
margin("beyond inverse height", T-5, F(5)-5)
margin("delayed strip gain with log slack", F(7, 8)-(T-5)-F(1, 2),
       F(1, 2)-(T-5)-F(1, 2))
paired("probe decay exponent", (F(1, 2)-(T-5))/T, F(1, 32), F(1, 2)/T)
m = F(9)-4*T/4
paired("derivative allowance", m, F(11, 3), F(9)-3*T/4)
growth = (2*T-5)/4
paired("square-norm probe loss", growth, F(17, 12), T/4)
margin("height stop", (20-growth)*F(2, 3)-growth-9,
       (16-growth)*F(2, 3)-growth-9)
paired("weighted derivative expense", m-T/4-growth, F(11, 12), m-T/4)
# Ordered time rectangles tile the integral exactly for polynomial tests.
def triangle(S):
    return F(S**3, 6)  # integral of input s over s<t<S


def partition(left, right, both=True):
    h = (right-left)/2
    if right-left <= 1:
        return left/2+F(1, 6)
    mid = left+h
    return (h*(mid*mid-left*left)/2 + partition(left, mid, both)
            + (partition(mid, right, both) if both else 0))


for power in (2, 4, 7):
    span = F(2**power)
    paired(f"causal rectangles {span}", partition(F(0), span),
           triangle(span), partition(F(0), span, False))

# Exponents under radius scaling by lambda.
radius, velocity, potential, height = F(1), F(-1, 2), F(-1), F(-3, 2)
clock = velocity-radius
paired("homology force", velocity+clock, potential-radius, velocity-clock)
paired("homology mass", 3*(radius+velocity)+height, 0, 3*(radius+velocity)-height)
paired("homology Poisson", height+3*velocity, potential-2*radius, potential-radius)
paired("homology defining energy", 2*F(-3, 4), height, F(-2))
paired("force L2 scaling", potential-radius+3*radius/2, F(-1, 2), potential-radius)
modes = [(m,n) for m in range(-12,13) for n in range(-12,13)
         if m*n and abs(m-n)==1]
paired("delayed pulse harmonics", [(m,n) for m,n in modes if m==2*n],
       [(-2,-1),(2,1)], [(m,n) for m,n in modes if 2*m==n])
print(f"PASS exact {count} pairs, all controls rejected")
