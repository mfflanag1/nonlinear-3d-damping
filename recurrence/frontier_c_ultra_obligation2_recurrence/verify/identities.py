"""Exact algebra and finite controls. No time evolution or proof by sampling."""
from fractions import Fraction as F

passed = []
def verify(name, correct, wrong):
    if not correct or wrong:
        raise AssertionError((name, correct, wrong))
    passed.append(name)

# The ellipsoid / equal-volume-ball cost, with u=b^(-1/3).
for u in (F(1, 5), F(2, 3), F(99, 100)):
    difference = 1 + 2*u**3 - 3*u**2
    verify(f"ellipsoid {u}", difference == (1-u)**2*(1+2*u) > 0,
           difference == (1-u)**2*(1+u))
# Set c=t^4 for exact rational dilation factors.
t, r = F(5, 4), F(3, 7)
c = t**4
verify("cubic metric", (c*r)**3 == t**3 * (t**3*r)**3,
       (c*r)**3 <= t**2 * (t**2*r)**3)
eta = F(1, 4)
gamma = (3+eta)/4
verify("positive lambda metric", eta+3*(1-gamma) == gamma < 1,
       eta+3*(1-F(3, 4)) <= F(3, 4))
kin, pot, j2, lam = F(2, 9), F(-7, 9), F(4, 5), F(1, 7)
new_k = c*c*kin + c*c*pot + lam*j2
verify("canonical scaling", new_k == c*c*(kin+pot+lam/c**2*j2),
       new_k == c*c*(kin+pot+lam/c*j2))

# Exact dilution thresholds on a finite volume histogram with plateaus.
p = [F(8), F(8), F(5), F(1), F(0), F(0), F(0)]
q = [(p[max(0,i-1)]+2*p[i]+p[min(len(p)-1,i+1)])/4 for i in range(len(p))]
a = F(9, 4)
jac = F(3, 2)**3
def D(law, y):
    return sum(max(b-y, 0) for b in law)
verify("mass", sum(q)==sum(p)==jac*sum(b/jac for b in q),
       jac*sum(b/a for b in q)==sum(p))
ys = sorted(set([F(i, 6) for i in range(49)]+[v/jac for v in q]))
verify("strict threshold intervals", all(
       jac*D([b/jac for b in q], y)==D(q,jac*y)<=D(p,jac*y)<D(p,y)
       for y in ys if 0 < y < max(p)),
       D(p,jac*0)<D(p,0))
verify("square loss", jac*sum((b/jac)**2 for b in q) <= sum(b*b for b in p)/jac,
       jac*sum((b/jac)**2 for b in q) == sum(b*b for b in p))
H, HB = F(-4, 9), F(-1)
verify("negative energy", HB/a == H and HB/H==a>1, HB*a==H)

e = F(5, 8)
verify("phase smoothing", F(3,5)<e<F(2,3) and e*F(5,6)>F(1,2)
       and e*F(5,3)>1, F(3,5)*F(5,6)>F(1,2))
verify("axial interpolation", F(2,5)*F(5,6)==F(1,3)
       and F(3,5)*F(5,6)==F(1,2), F(3,5)*F(5,6)==F(2,3))
# Exact vector cancellation in a rotational sampler. Opposite unit directions
# give identical ranks and the launch law survives the rank averaging.
dirs = [(1,0), (0,1), (-1,0), (0,-1)]
weights = [3,1,3,1]
def currents(ws):
    return tuple(sum(w*d[i] for d,w in zip(dirs,ws)) for i in (0,1))
verify("azimuthal current",currents(weights)==(0,0),
       currents([3,1,1,3])==(0,0))
print(f"{len(passed)} rational checks and {len(passed)} altered controls passed.")
print(", ".join(passed))

