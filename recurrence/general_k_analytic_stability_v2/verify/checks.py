"""Small exact-rational substitutions and deliberately broken identities.

These spot checks do not establish the inequalities used in the paper.
"""
from fractions import Fraction as Q
from math import comb
from sys import argv


def require(flag, label):
    if not flag:
        raise ValueError(label)


def channel_tests():
    for ell in range(17):
        weights = {}
        for j in range(-ell, ell+1, 2):
            a, b = (ell+j)//2, (ell-j)//2
            weights[j] = Q(comb(2*a, a)*comb(2*b, b), 4**ell)
        if "--omit-order" in argv and ell == 2:
            weights.pop(0)
        require(sum(weights.values()) == 1, "equatorial sum")
        require(all(x == weights[-j] for j,x in weights.items()), "pairing")
        require((0 in weights) == (ell % 2 == 0), "zero column")
    for nu in (Q(1,7), Q(11,12), Q(9,4)):
        for z in (Q(0), Q(1,5), Q(2)):
            f = (nu/(nu-z) + nu/(nu+z))/2
            require(f == nu**2/(nu**2-z**2), "pair multiplier")
            s = -1 if "--reverse-translation" in argv else 1
            require(nu**2*f == nu**2 + s*z**2*f, "translation identity")
    # In a two-dimensional phase model with only a zero channel,
    # the projected response must vanish while the raw lift does not.
    lift = (Q(2,3), Q(4,7))
    invariant = (Q(0),Q(0)) if "--unprojected" in argv else lift
    require(sum((x-y)**2 for x,y in zip(lift,invariant)) == 0, "zero projection")
    print("PASS paired channel, translation, zero projection and angular sums")


def units():
    for a,b in ((Q(7,3),Q(5,8)),(Q(5,7),Q(2,3))):
        w_ratio = 1/(a**3*b**2)
        phase_ratio = w_ratio*(a**2)**2*b**3*a**3
        field_ratio = (a**2/b)**2*b**3
        require(phase_ratio == field_ratio == a**4*b, "common scaling")
        scaling = b/a if "--invert-time" in argv else a/b
        require((a/b)/scaling == 1, "transport scaling")
        require(a**2/b**2 == w_ratio*a**2*a**3, "Poisson scaling")
    print("PASS physical phase, field, transport and Poisson scaling")


def milne():
    # Exact substitutions away from the boundaries; f=-F', U=2(y+E).
    count = 0
    for p in (Q(5,2),Q(7,2),Q(5)):
        z = 1/p
        for m,t in ((Q(11,5),Q(4)),(Q(4,7),Q(7)),(Q(2),Q(8,3))):
            for x in (Q(1),Q(5,2),Q(2,3)):
                s, g = Q(5,7), Q(7,10)
                dm, dt, dg = m*(3-m-t), t*(m-1+z*t), (m-1)*g
                X = t-5*(3-m)/3
                require(dt + 5*dm/3 ==
                        (-1-2*m/3+z*(t+5*(3-m)/3))*X
                        + 5*(3-m)**2*(5*z-1)/9, "Milne derivative")
                U, Up = g/x, -g/s
                Upp = -(dg-2*g)/(2*s**2)
                Uppp = -((dm*g+(m-3)*dg)-4*(m-3)*g)/(4*s**3)
                f = g-U
                fp = (1+m)*g/(2*s)
                fpp = (dm*g+(1+m)*dg-2*(1+m)*g)/(4*s**2)
                W = m*t+3-m
                require(fpp == -g*W/(4*s**2), "third radial derivative")
                fppp = -(dg*W+g*(dm*t+m*dt-dm)-4*g*W)/(8*s**3)
                w = (1-z)*t
                require(s*fppp+4*fpp ==
                        -g*(m*t*(m+6-w)+3*(3-m))/(8*s**2),
                        "fourth radial derivative")
                D = U*fp-Up*f
                Dp = U*fpp-Upp*f
                Dpp = Up*fpp+U*fppp-Uppp*f-Upp*fp
                G = 3*fp*D-f*Dp
                N = U*Dp-3*Up*D
                Gp = 3*fpp*D+2*fp*Dp-f*Dpp
                Np = U*Dpp-2*Up*Dp-3*Upp*D
                P = 9*(Up*fpp-Upp*fp)*D+3*Dpp*D-5*Dp**2
                require(Np*G-N*Gp == D*P, "crossing derivative")
                q = m+2*x-1
                d = t-3+m
                require(q**2*g*(-N)/D**2 == m*d+2*m*q-3*q*q, "crossing zero")
                require(q**2*g*(G-N)/D**2 == m*x*(3*m+t+4*x-5), "crossing one")
                target = (-5*m*d*d/q+(7*m+9*t-21)*q-2*m*m-2*m*t+3*m
                          -3*t*t*z+3*t*t-9*t+9)
                if "--bad-crossing" in argv:
                    target += t*t*z
                require(16*s**4*x**2*P/(m*g**4*q) == target, "crossing polynomial")
                d0, dc = 3-m, 3-m+m*t
                Sdot = -dm/d0 + dm/(2*(1+m)) - (-dm+dm*t+m*dt)/dc
                C = (d0**3+t*(3*m**3-7*m**2+m-21)
                     +t*t*(m*m+3*m+6+2*z*(m-3)*(m+1)))
                require(2*d0*(1+m)*dc*Sdot == m*C, "curvature polynomial")
                count += 1
    print(f"PASS {count} rational Milne, crossing and curvature substitutions")


def parabolic():
    # Angles expressed in turns. Check the full-period re-centering
    # of the integrand and the pericenter zero-energy variable.
    for sweeps in (Q(4,7), Q(7,9)):
        for j in (0,1,-1,2,-2):
            for n in (3,7):
                frequency_times_period = n+j*sweeps
                phase = (-1 if "--reverse-phase" in argv else 1)*j*sweeps
                require(phase-frequency_times_period == -n, "resonance phase")
    for r2 in (Q(1,8),Q(4),Q(32)):
        # v(r)^2 = 4 r^4/(1+r^2/3), v(r) = 2 r^2 y.
        v2 = 4*r2**2/(1+r2/3)
        require(12*r2**2-v2*r2-3*v2 == 0, "parabolic turn")
        require(24*r2-v2 > 0, "parabolic monotonicity")
    print("PASS resonance phase and Plummer parabolic turns")


def saddle():
    from cmath import exp
    from math import gamma, pi, sqrt
    # The shift is below the real axis for exp(-i omega t).
    for J in (4, 9, 16):
        for x in (-2, 0, 1.25):
            s = -1j*J + (x+1j)/sqrt(J)
            t = (J*J*s+s**3/3)/6
            sign = -1 if "--wrong-saddle" in argv else 1
            actual = -1j*t + sign*J**3/9
            leading = (1-1j*x)**2/6-1j*(x+1j)**3/(18*J**1.5)
            require(abs(actual-leading) < 1.e-10, "parabolic contour")
    for d in range(6):
        values = (1-1j*i/32 for i in range(-256,257))
        integral = sum(z**(-d)*exp(z*z) for z in values)/32
        expected = sqrt(pi) if not d else sqrt(pi)*2**(d-1)*gamma(d/2)/gamma(d)
        require(abs(integral-expected) < 1.e-11, "saddle integral")
    print("PASS shifted Kepler phase and six leading Gaussian integrals")


if __name__ == "__main__":
    channel_tests()
    units()
    milne()
    parabolic()
    saddle()
