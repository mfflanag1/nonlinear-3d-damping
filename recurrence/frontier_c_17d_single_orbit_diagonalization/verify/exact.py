"""Rational orbital identities and endpoint budgets. No PDE constants supplied."""
from fractions import Fraction as Q


def check(tag, good, bad):
    assert good and not bad, tag
    print("PASS", tag, "| altered control rejected")


# At M=a=1 use X=1-r, Y=rw. Rotate by the eccentric anomaly
# increment u, holding mean motion and lag d=u-(Y_d-Y) fixed.
# T is the tangent of half the increment. No transcendental numbers
# occur in this Jacobian test.
for i, (r, w, T) in enumerate(((Q(3, 4), Q(2, 5), Q(1, 3)),
                              (Q(7, 5), Q(0), Q(2)),
                              (Q(6, 5), Q(-1, 3), Q(-3, 4)))):
    X, Y = 1-r, r*w
    c, s = (1-T*T)/(1+T*T), 2*T/(1+T*T)
    xd, yd = c*X-s*Y, s*X+c*Y
    R, V = 1-xd, yd/(1-xd)
    assert 0 < X*X+Y*Y < 1

    def column(dx, dy, rotate_phase):
        du = (s*dx+(c-1)*dy)/R if rotate_phase else 0
        dR = -c*dx+s*dy+yd*du
        dV = (s*dx+c*dy+xd*du-V*dR)/R
        return dR, dV

    def jac(rotate_phase):
        a, b = column(-1, w, rotate_phase)
        g, h = column(0, r, rotate_phase)
        return a*h-b*g

    check(f"fixed-frequency volume {i+1}, freeze anomaly",
          R**2*jac(True)==r*r, R**2*jac(False)==r*r)
    G, B = column(0, r, True)
    # G = sr + r Y_d (c-1)/R. Differentiate directly with respect to d.
    Gprime = r*(c+(xd*(c-1)-yd*s)/R-yd**2*(c-1)/R**2)/R
    check(f"Jacobi derivative {i+1}, drop d-anomaly factor",
          Gprime==B and G*G+B*B>0, R*Gprime==B)

def powers(gamma):
    a = 1-gamma
    b = a/4
    cut = (1-a)/2
    bad, good = 2*a-cut, 3*a-1+cut
    assert bad == good == (5*a-1)/2
    assert (1-b)/(1+b)>gamma
    return a+bad

check("dyadic cost at 6/7 and below", powers(Q(6,7))==0,
      powers(Q(6,7)-Q(1,700))<=0)
for g in [Q(7,8), Q(63,64), Q(999,1000)]:
    a = 1-g
    check(f"packet gain at {g}, omit inverse-Jacobi localization",
          powers(g)<0, powers(g)+(1-a)/2<0)

# Three coordinates encode powers of the height, length and velocity scales.
def degrees(k, m, K, V):
    return (k+m+K, 3*(m+K), 3*m+5*K+V)
target = (1, Q(5,2), 3)
check("tail via kinetic moment, change velocity power",
      degrees(Q(1,6),Q(7,12),Q(1,4),0)==target,
      degrees(Q(1,6),Q(7,12),Q(1,3),0)==target)
check("tail via velocity box, omit common speed",
      degrees(Q(1,6),Q(5,6),0,Q(1,2))==target,
      degrees(Q(1,6),Q(5,6),0,0)==target)
check("width-selected powers, replace squared mass law by linear",
      (Q(1,6)+2*Q(7,12), Q(1,6)+2*Q(5,6))==(Q(4,3),Q(11,6)),
      Q(1,6)+Q(7,12)==Q(4,3))
# All consecutive J-windows have the same ratio.
def separates(radius):
    return 1-radius > (1+radius)/2
check("disjoint J intervals, widen to overlap", separates(Q(1,16)), separates(Q(1,2)))
# Shell theorem. Integrate |F|²/(4 pi) for a uniform ball of mass M,
# excluding the exterior would miss most of the energy.
M, R = Q(7,5), Q(13,4)
kin = M**2/(5*R)
check("radial field energy, omit exterior", kin+M**2/R==Q(6,5)*M**2/R,
      kin==Q(6,5)*M**2/R)
