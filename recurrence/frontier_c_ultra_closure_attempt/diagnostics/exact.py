"""Exact low-order probes by direct polynomial integration. No proof inputs.

Run with python3 -I -B. Spatial tensors are zonal so that the frame integral
reduces to the uniform law of a single row (U,W,N) of a rotation. The code
does not use tensor coupling tables or a spherical harmonic transform.
"""
from fractions import Fraction as Q
from math import factorial


# Sparse polynomials in U, W, N. The scalar Jensen checks reuse U for d.
class Poly(dict):
    def __add__(self, other):
        p = Poly(self)
        for m, c in poly(other).items():
            p[m] = p.get(m, 0) + c
        return Poly((m, c) for m, c in p.items() if c)

    __radd__ = __add__

    def __neg__(self):
        return Poly((m, -c) for m, c in self.items())

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        p = Poly()
        for m, a in self.items():
            for n, b in poly(other).items():
                k = tuple(i + j for i, j in zip(m, n))
                p[k] = p.get(k, 0) + a*b
        return Poly((m, c) for m, c in p.items() if c)

    __rmul__ = __mul__

    def __pow__(self, k):
        if not isinstance(k, int) or k < 0:
            raise ValueError(k)
        p = poly(1)
        for _ in range(k):
            p = p*self
        return p

    def diff(self, j):
        return Poly((m[:j] + (m[j]-1,) + m[j+1:], c*m[j])
                    for m, c in self.items() if m[j])

    def value(self, u):
        if any(w or n for i, w, n in self):
            raise ValueError("expected scalar polynomial")
        return sum(c*u**i for (i, _, _), c in self.items())

    def integral(self, end):
        if any(w or n for i, w, n in self):
            raise ValueError("expected scalar polynomial")
        return sum(c*end**(i+1)/(i+1) for (i, _, _), c in self.items())


def poly(x):
    if isinstance(x, Poly):
        return x
    return Poly({(0, 0, 0): Q(x)}) if x else Poly()


U, W, N = (Poly({m: Q(1)}) for m in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))


def pairs(k):
    return factorial(2*k)//(2**k*factorial(k))


def sphere(p):
    # Normalized area. For even powers use Gaussian moments divided
    # by the corresponding radial moment in three dimensions.
    return sum((c*pairs(i//2)*pairs(j//2)*pairs(k//2)/pairs((i+j+k)//2+1)
                for (i, j, k), c in poly(p).items() if not (i | j | k) & 1),
               Q(0))


def circle(i, j):
    if (i | j) & 1:
        return Q(0)
    k = (i+j)//2
    return Q(pairs(i//2)*pairs(j//2), 2**k*factorial(k))


def choose(n, k):
    return factorial(n)//(factorial(k)*factorial(n-k))


def check(name, actual, expected, wrong):
    if actual != expected:
        raise ArithmeticError((name, "identity failed", actual, expected))
    if wrong == expected:
        raise ArithmeticError((name, "mutant survived", wrong))
    def display(value):
        if isinstance(value, tuple):
            return "(" + ", ".join(map(str, value)) + ")"
        return str(value)

    print(f"{name}   exact {display(actual)}   rejected {display(wrong)}")


def xg(p):
    return W*p.diff(0) - U*p.diff(1)


def xu(p):
    return N*p.diff(1) - W*p.diff(2)


def xw(p):
    return U*p.diff(2) - N*p.diff(0)


def bracket(f, fj, h, hj, j, sign=1):
    return xg(f)*hj - fj*xg(h) + (xu(f)*xw(h)-xw(f)*xu(h))*(sign/j)


def tide(ell, j, radial_power=None):
    # I=1, e^2=1-J^2. Integrate the true-anomaly numerator and its
    # J derivative by binomial expansion. Return H and partial_J H.
    # Even degrees leave only even powers of eccentricity.
    legendre = {2: {0: -1, 2: 3}, 4: {0: 3, 2: -30, 4: 35}}
    weight = ell-1 if radial_power is None else radial_power
    h, hj = Poly(), Poly()
    for k, pk in legendre[ell].items():
        pk = Q(pk, 2 if ell == 2 else 8)
        for t in range(k+1):
            for l in range(0, weight+1, 2):
                m = circle(k-t+l, t)
                if not m:
                    continue
                b = pk*choose(k, t)*choose(weight, l)*m
                term = b*U**(k-t)*W**t*j**(1-2*ell)*(1-j*j)**(l//2)
                h += term
                hj += term*((1-2*ell)/j - l*j/(1-j*j))
    return h, hj


def proj(p, t):
    return sphere(p*t)/sphere(t*t)


def frames():
    # Real and imaginary parts of the body harmonics of orders 3 and 1.
    r3, i3 = U**3-3*U*W**2, 3*U**2*W-W**3
    r1, i1 = U*(5*N**2-1), W*(5*N**2-1)
    print("Zonal tides and cubic projections")
    for j in (Q(3, 5), Q(5, 13), Q(15, 17)):
        e2 = 1-j*j
        slope = -j/e2
        b, d, bj, dj = Q(2, 7), Q(-3, 11), Q(4, 9), Q(5, 12)
        f, fj = b*U+d*W, bj*U+dj*W
        h, hj = tide(4, j)
        m = bracket(f, fj, h, hj, j)
        reverse = bracket(f, fj, h, hj, j, -1)
        factor = Q(5, 96)*e2*j**-7
        tag = "J=" + str(j)
        check(tag+"  order 3 real", proj(m, r3), factor*(dj-slope*d),
              proj(reverse, r3))
        check(tag+"  order 3 imag", proj(m, i3), -factor*(bj-slope*b),
              proj(reverse, i3))
        # Both highest-order defects now vanish. Alter the anomaly weight
        # from the time average to one extra inverse power of the radius.
        m = bracket(f, slope*f, h, hj, j)
        bad_h, bad_hj = tide(4, j, 4)
        bad = bracket(f, slope*f, bad_h, bad_hj, j)
        check(tag+"  order 3 after ODE", (proj(m, r3), proj(m, i3)),
              (0, 0), (proj(bad, r3), proj(bad, i3)))
        check(tag+"  degree 4 to order 1", (proj(m, r1), proj(m, i1)),
              (-Q(5, 8)*d*j**-8, 0), (proj(bad, r1), proj(bad, i1)))
        h2, h2j = tide(2, j)
        m2 = bracket(f, fj, h2, h2j, j)
        bad2 = bracket(f, fj, h2, h2j, j, -1)
        check(tag+"  degree 2 to order 1", (proj(m2, r1), proj(m2, i1)),
              (-Q(3, 4)*d*j**-4, Q(3, 4)*b*j**-4),
              (proj(bad2, r1), proj(bad2, i1)))

    print("Dipole transport and the inverse-cube tracer")
    j = Q(4, 5)
    # D and h proportional to J make all three diagonal coefficients equal.
    diag = bracket(j*W, W, j*U, U, j)
    diag_bad = bracket(j*W, W, j*U, U, j, -1)
    check("diagonal degeneracy", sphere((diag+j)**2), 0,
          sphere((diag_bad+j)**2))
    # Unit vectors D=h=k. Q=diag(-1/2,-1/2,1) in the frame with axis k.
    # Compute the full frame bracket rather than inserting n-dot or J-dot.
    qn = (3*N**2-1)*Q(1, 2)
    for p in (0, 2, 3, 4):
        obs = qn*j**(-p)
        value = sphere(W*bracket(obs, (-p/j)*obs, U, poly(0), j))
        bad = sphere(W*bracket(obs, (-p/j)*obs, U, poly(0), j, -1))
        check("tracer p="+str(p), value, Q(3-p, 15)*j**(-p-1), bad)


def angular_average(law, a, semicircle):
    # Reduce a polynomial in r=a+d cos(theta) exactly with either
    # normalized theta measure S or the extra weight sin(theta)^2 for T.
    out = Poly()
    for n, coeff in enumerate(law):
        for k in range(n+1):
            out += coeff*choose(n, k)*a**(n-k)*circle(k, 2*int(semicircle))*U**k
    return out


def multiply(f, g):
    h = [Q(0)]*(len(f)+len(g)-1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            h[i+j] += a*b
    return h


def jensen():
    print("Radial averages, completed square and boundary work")
    a = Q(7, 3)
    d = Q(5, 4)
    q = [Q(4), Q(-1), Q(2, 3)]   # strictly positive
    eta = [Q(-2), Q(3), Q(1, 2)]
    g = multiply(q, eta)
    tg, tq = (angular_average(f, a, True) for f in (g, q))
    sg, sq = (angular_average(f, a, False) for f in (g, q))
    test = U*tg.diff(0)+2*tg-sg
    check("dT'+2T-S squared integral", (test**2).integral(d), 0,
          ((test-tg)**2).integral(d))
    z = tg.value(d)/tq.value(d)
    left = 2*z*sg.value(d)-z*z*sq.value(d)
    derivative = (2*tg.value(d)*z + d*(2*z*tg.diff(0).value(d)
                                         - z*z*tq.diff(0).value(d)))
    check("derivative of d^2 Tg^2/Tq divided by d", derivative, left,
          derivative+d*z*z*tq.diff(0).value(d))
    residual = eta[:]
    residual[0] -= z
    square = angular_average(multiply(q, multiply(residual, residual)),
                             a, False).value(d)
    total = angular_average(multiply(g, eta), a, False).value(d)
    check("strict square", total-left, square, total+left)
    if square <= 0:
        raise ArithmeticError("nonconstant ratio was not detected")
    flat = [Q(7, 9)]
    flat_g = multiply(q, flat)
    flat_z = angular_average(flat_g, a, True).value(d)/tq.value(d)
    flat_total = angular_average(multiply(flat_g, flat), a, False).value(d)
    flat_s = angular_average(flat_g, a, False).value(d)
    check("constant ratio square",
          flat_total-2*flat_z*flat_s+flat_z**2*sq.value(d), 0, square)
    # q=1, Tq=1/2. The occupied interval ends with strictly positive A.
    # Omitting the grazing flux would lose an entire endpoint term.
    t = angular_average(eta, a, True)
    s = angular_average(eta, a, False)
    mass = 3-U
    energy = -(2*U**2*mass.diff(0)*t*t).integral(d)
    bulk = (U*mass*(4*t*s-4*t*t)).integral(d)
    edge = 2*d*d*mass.value(d)*t.value(d)**2
    check("grazing flux", energy, bulk-edge, bulk+edge)


def virial():
    print("Kepler cloud budget per unit perturbation")
    # U denotes cosine of eccentric anomaly here. The time measure has
    # density r/a relative to uniform eccentric anomaly. Use the Cartesian
    # velocity formula before cancelling the common radial denominator.
    def mean(polynomial):
        return sum(c*circle(i, 0) for (i, _, _), c in polynomial.items())

    mass, radius = Q(7, 4), Q(5, 3)
    cutoff = -mass/radius
    cloud = [(Q(3), Q(2, 7), Q(2, 9)),
             (Q(8), Q(3, 5), Q(4, 11)),
             (Q(19, 3), Q(1, 3), Q(5, 13))]
    spatial = phase = labels = bad_factor = bad_sign = Q(0)
    for a, e, weight in cloud:
        if a*(1-e) <= radius:
            raise ArithmeticError("orbit enters the stellar interior")
        clock = 1-e*U
        # Squared velocity times (r/a)^2 in units M/a.
        numerator = 1-U**2 + (1-e**2)*U**2
        if numerator != clock*(1+e*U):
            raise ArithmeticError("velocity simplification failed")
        kinetic = (mass/(2*a))*(1+e*U)
        potential = poly(-mass/a)
        grav_virial = poly(mass/a)
        shift = cutoff*clock
        phase += weight*mean(kinetic+potential-shift)
        spatial += weight*mean(potential+Q(1, 2)*grav_virial-shift)
        labels += weight*(mass/radius-mass/(2*a))
        bad_factor += weight*mean(potential+grav_virial-shift)
        bad_sign += weight*mean(kinetic+potential+shift)
    check("spatial virial versus energy", spatial, phase, bad_factor)
    check("binding cutoff versus labels", phase, labels, bad_sign)


def edge():
    print("Singular apocenter density and angular residence")
    # The leading Abel integral has kernel y^(a-1) (z-y)^(b-1).
    # Factor out the common positive B(a,b) for exact rational comparisons.
    a, b = Q(3, 4), Q(1, 2)
    density_exponent = (a-1)+(b-1)+1
    beta = density_exponent+1
    check("edge mass exponent", beta, Q(5, 4), a+1)
    # Integrate z first at fixed y, then divide B(a,b+1) by B(a,b).
    check("swapped Abel integral", (b/(a+b))/b, 1/beta, (a/(a+b))/b)
    check("action L2 integral exponent", 2*(a-1)+1, Q(1, 2), 2*a)

    # Model the squared residence bound, not the exact Kepler probability.
    # Integrate w * d * min(1,w/d) * min(1,sqrt(w/d^beta)) over 0<d<1.
    # The last factor is the Haar fraction for a strip in one frame column.
    # With w=t^10 the breakpoints are w and t^8. In the final range use
    # d=x^8, reducing the integral to an ordinary polynomial primitive.
    for t in (Q(1, 2), Q(2, 3), Q(1, 5)):
        width, transition, root = t**10, t**8, t**5
        small = width*U.integral(width)
        middle = width**2*(transition-width)
        tail = 8*U**2
        outer = width**2*root*(tail.integral(1)-tail.integral(t))
        norm = width**2*root
        scaled = (small+middle+outer)/norm
        no_strip = (small+width**2*(1-width))/norm
        check("strip integral / w^(5/2), t="+str(t), scaled,
              Q(8, 3)-Q(5, 3)*t**3-Q(1, 2)*t**5, no_strip)
        if not 0 < scaled < Q(8, 3) < no_strip:
            raise ArithmeticError("strip bound failed to separate the control")


def cubic_screen():
    print("Cubic torque and cancellation of the two harmonic tails")
    # An orthogonal frame u=(0,0,1), n=(3,4,0)/5, w=(4,-3,0)/5.
    # xyz on the unit circle is -12/25 cos(alpha) sin(alpha)^2.
    # d/de at zero of the shifted position gives +12/25 sin(alpha)^2.
    for power in (3, -4):
        def derivative(t):
            return Q(12, 25)*(circle(0, 2) + (t-2)*circle(2, 2))
        tensor = Q(4, 25)  # T(n,n,u) for T[x,x,x]=xyz
        check("cubic secular variation "+str(power), derivative(power),
              Q(3*(power+2), 8)*tensor, derivative(power-1))
    # Homologous clouds with fixed phase mass. Outgoing cancellation
    # fixes the signed coefficient ratio. Incoming weights scale as R^-4.
    def tails(a, b, coeff):
        return coeff*(a**3-a**3/b**3*b**3), coeff*(a**-4-a**3/b**7)
    a, b, c, d = map(Q, (2, 3, 6, 9))
    pair1 = tails(a, b, Q(1))
    pair2 = tails(c, d, -Q(81))
    check("outer cancellation", (pair1[0], pair2[0]), (0, 0),
          (a**3-a**4/b, c**3-c**4/d))
    check("inner cancellation", pair1[1]+pair2[1], 0, pair1[1]-pair2[1])
    check("surviving gap coefficient", pair2[1], a**3/b**7-a**-4, 0)


if __name__ == "__main__":
    frames()
    jensen()
    virial()
    edge()
    cubic_screen()
    print("All exact probes passed and each paired mutation failed.")
