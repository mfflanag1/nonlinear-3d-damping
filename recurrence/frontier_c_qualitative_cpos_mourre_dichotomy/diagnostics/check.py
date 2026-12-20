"""Deterministic representations of local identities. No asymptotic inference."""
from fractions import Fraction as F
from math import cos, e, fsum, log, pi, sin, sqrt
from pathlib import Path
import subprocess
import sys

MUTANTS = ("orientation", "hamilton", "free_sign", "tent", "jacobian",
           "turn", "scale", "edge", "residence", "window", "work",
           "energy", "dilution", "shear", "lag", "overlap", "fragment", "log",
           "rank", "disk", "dressing", "threshold", "midpoint", "retard")
mutation = ""
counts = {}


class Mismatch(Exception):
    pass


def check(test, group, reason):
    if not test:
        raise Mismatch(f"{group} {reason}")
    counts[group] = counts.get(group, 0) + 1


def close(x, y, tol, group, reason):
    check(abs(x-y) <= tol * (1+abs(x)+abs(y)), group, reason)


def contours():
    # A sinusoidal radial graph followed by a shear in the angle is embedded.
    # Its angle derivative changes sign when |b| > 1.
    n = 1024
    for a, b in ((0.21, 0.25), (0.19, 1.9), (-0.27, 4.3), (0.22, -3.1)):
        for field in (0., 0.043):
            y = 1.4
            data = []
            predicted = []
            for i in range(n):
                u = 2*pi*i/n
                x, xp = y+a*sin(u), a*cos(u)
                v, vp = u+b*sin(u), 1+b*cos(u)
                # H = 4I - I^2 / 2 + field I cos(theta).
                h = 4*x-x*x/2+field*x*cos(v)
                hv = -field*x*sin(v)
                hx = 4-x+field*cos(v)
                hxp = -xp-field*sin(v)*vp
                data.append((x, v-u, vp, -hv, hx, hxp))
                orient = abs(vp) if mutation == "orientation" else vp
                predicted.append(h*(1-orient)+(y-x)*hx)
            # This representation eliminates the action primitive by parts.
            def timed(t):
                mean = fsum(z+t*w for _, z, _, _, w, _ in data)/n
                return -fsum((x+t*g-y)*(vp+t*wp)*(z+t*w-mean)
                              for x, z, vp, g, w, wp in data)/n
            dt = 1.e-5
            fd = (timed(dt)-timed(-dt))/(2*dt)
            rhs = fsum(predicted)/n
            if mutation == "hamilton":
                rhs = -rhs
            close(fd, rhs, 5.e-9, "contours", "Hamiltonian derivative")
            close(fsum(x*vp for x, _, vp, *_ in data)/n, y, 3.e-14,
                  "contours", "enclosed area")
            if not field:
                # Both nonnegative terms are a^2/4 for this family by Stokes.
                close(fd, (-1 if mutation == "free_sign" else 1)*a*a/2,
                      5.e-9, "contours", "free disk and boundary sum")
            if abs(b) > 1:
                check(min(row[2] for row in data) < 0, "contours", "fold")


def turns():
    # P(s)=2s^2-.08s^3+.002s^4. Independent secant and tent routes.
    def poly(x):
        return 2*x*x - .08*x**3 + .002*x**4

    def second(x):
        return 4-.48*x+.024*x*x

    def tent(a, c, u):
        # Two-point Gauss on each linear piece of k integrates each cubic.
        value, derivative = 0., 0.
        for left, right in ((0., u), (u, 1.)):
            for sign in (-1., 1.):
                z = (left+right + sign*(right-left)/sqrt(3))/2
                k = z/u if z < u else (1-z)/(1-u)
                kp = 1/u if z < u else -1/(1-u)
                w = second(a+(c-a)*z)*(right-left)/2
                value += k*w
                derivative -= (k + (0 if mutation == "tent" else z*kp))*w/(c-a)
        return value, derivative

    def e_l(a, c):
        twice = (poly(c)-poly(a))/(c-a)
        return twice/2, a*twice-poly(a)

    def q(a, c, u):
        x = a+(c-a)*u
        return 2-.08*(a+c+x)+.002*(a*a+c*c+x*x+a*c+a*x+c*x)

    def period(a, c):
        return pi*fsum(1/sqrt(q(a, c, (1-cos((i+.5)*pi/250))/2))
                       for i in range(250))/250

    for a, c in ((1.e-4, .27), (.15, 1.61), (.6, .92), (1.01, 1.09)):
        for u in (.006, .21, .5, .72, .997):
            x = a+(c-a)*u
            value, deriv = tent(a, c, u)
            secant = ((poly(c)-poly(x))/(c-x)-(poly(x)-poly(a))/(x-a))/(c-a)
            close(value, secant, 1.e-9, "turns", "secant versus tent")
            dt = 1.e-5
            close(deriv, (q(a, c+dt, u)-q(a, c-dt, u))/(2*dt),
                  3.e-10, "turns", "moving interior node")
        step = 3.e-6
        def column(da, dc):
            plus = e_l(a+da, c+dc)
            minus = e_l(a-da, c-dc)
            return [(x-y)/(2*step) for x, y in zip(plus, minus)]
        ea, la = column(step, 0)
        ec, lc = column(0, step)
        expected = (c-a)*q(a, c, 0)*q(a, c, 1)/2
        if mutation == "jacobian":
            expected *= 2
        close(abs(ea*lc-ec*la), expected, 1.e-8, "turns", "area")
        shift = .0001 * (-1 if mutation == "turn" else 1)
        check(period(a, c+shift) > period(a, c), "turns", "period orientation")


def exponents():
    b = F(1, 2) if mutation == "edge" else F(8, 15)
    p = F(5, 2) if mutation == "scale" else F(17, 8)
    check(2-b*(p+F(3, 2)) > 0, "powers", "weighted twist")
    check(p/(2*(p-1)) < 1, "powers", "outer tent integrability")
    check(4*b > 2, "powers", "inner disk square cost")
    check(2-3*F(2, 3) == 0, "powers", "integrated phase price")
    for k in (F(101, 100), F(3, 2), F(2), F(349, 100)):
        x = 2*k/(k+1)
        check(x*(1+1/k) == 2, "powers", "inverse profile")
        check(x+2*b > 2 and x > 1, "powers", "volume and phase cost")
    for a in (F(1, 1000), F(1, 8), F(1, 2), F(1)):
        check(1-a/(1+a) == 1/(1+a), "powers", "endpoint interpolation")
    for rho in (F(1001, 1000), F(5, 4), F(3)):
        alpha = (1/(rho+F(1, 2))+F(2, 3))/2
        check(1-alpha/2-rho*alpha < 0, "powers", "dyadic sum")


def intervals():
    # On a monotone departure r=t the borderline residence integral is dr/r.
    for n in (4, 12, 32):
        base = 2 if mutation == "residence" else 1
        shells = [log(2.)*base**j for j in range(n)]
        close(fsum(shells), log(2.**n), 1.e-13, "intervals", "shell sum")
    # j^2 = (t+1)^2. Integrate the triangular correction explicitly.
    for t in (.2, 1., 5.):
        length = 3.
        def triangular(s):
            return length*(s+1)**2/2+length**2*(s+1)/3+length**3/12
        dt = 1.e-5
        derivative = (triangular(t+dt)-triangular(t-dt))/(2*dt)
        mean = ((t+1+length)**3-(t+1)**3)/(3*length)
        coeff = 1 if mutation == "window" else -1
        close(derivative, mean + coeff*(t+1)**2, 1.e-9, "intervals", "forward sign")
    for t in (10, 1000, 10**6, 10**11):
        nu = 1/(t**(2 if mutation == "work" else 3)*log(2+t))
        check(t*t*(nu*log(e+1/nu))**(2/3) < 4,
              "intervals", "phase matching tolerance")
    # Shrinking smooth pulse area on a superexponentially sparse set of units.
    for n in range(7, 17):
        d = 2.**(-3*n)
        check((d*log(e+1/d))**(2/3) < 2.**(-n), "intervals", "sparse costs")
        check(2**n-3*n > n, "intervals", "no power-one envelope")


def identities():
    # Potential columns represent the negative sign of the Poisson pairing.
    g, r = (F(3), F(-4), F(2)), (F(2), F(1), F(-3))
    dot = lambda x, y: sum(a*b for a, b in zip(x, y))
    h = [a+b for a, b in zip(g, r)]
    kg = dot(g, g)/4
    kf = kg+dot(g, r)
    sign = 1 if mutation == "energy" else -1
    check(kf-dot(h, h)/2 == -dot(g, g)/4+sign*dot(r, r)/2,
          "identities", "projected energy")
    # Compare crossing payment with integrated mismatch on two separated pieces.
    for y in (F(1, 7), F(1, 2), F(4, 5)):
        cells = [(F(i, 10), F(i+1, 10)) for i in (0, 1, 2, 6, 7, 8, 9)]
        integral = sum(((b-y)*abs(b-y)-(a-y)*abs(a-y))/2 for a, b in cells)
        length = sum(b-a for a, b in cells)
        check(integral >= length**2/(1 if mutation == "dilution" else 4),
              "identities", "clipped rank mismatch")
    for m in (1, 3, 11):
        size = 256
        x = .25
        mean = fsum((cos(m*x)-cos(m*(x+2*pi*j/size)))**2 for j in range(size))/size
        expected = cos(m*x)**2+(.25 if mutation == "shear" else .5)
        close(mean, expected, 1.e-13, "identities", "harmonic translation")
        speed = 1.3
        t = 701.
        phase = lambda z: cos(m*t*z)
        d = pi/(m*t)*(2 if mutation == "lag" else 1)
        diff = phase(speed+d)-2*phase(speed)+phase(speed-d)
        close(diff, -4*phase(speed), 1.e-10, "identities", "second difference")


def overlap():
    # Exact finite-volume identity, including one very short terminal cell.
    for n in (1, 4, 71):
        w = [F(1, n)]*n+[F(1, 100003)]
        x = [F((j*j+3*j) % 11, 7) for j in range(n)] + [F(5)]
        total = sum(w)
        avg = sum(a*b for a, b in zip(w, x))/total
        cost = sum(a*(b-avg)**2 for a, b in zip(w, x))
        pair = sum(a*b*(u-v)**2 for a, u in zip(w, x) for b, v in zip(w, x))
        divisor = total if mutation == "overlap" else 2*total
        check(cost == pair/divisor, "overlap", "pairwise variance")
        old_mean = sum(x[:-1])/n
        weight = 1 if mutation == "fragment" else w[-1]
        check(weight*(x[-1]-old_mean)**2 <= 4*cost, "overlap", "partial unit")
    phi = lambda x: (x*log(e+1/x))**(2/3)
    for x in (1.e-20, .001, 1., 10.):
        for j in (1, 7, 40, 178):
            a = 2.**(-j)
            factor = 1 if mutation == "log" else 1+abs(log(a))
            check(phi(a*x) <= (a*factor)**(2/3)*phi(x), "overlap", "Schwartz scaling")
            check(phi(x+a) <= phi(a)+phi(x)+1.e-13, "overlap", "subadditivity")


def cutoff():
    # Symplectic I=y+a sin(u), theta=u+b I. Compare a material line
    # integral with physical area integration after inverting the map.
    def chi(v):
        return max(0., 1-(v-2)**2)**4

    def primitive(v):
        x = min(1., max(-1., v-2))
        return x-4*x**3/3+6*x**5/5-4*x**7/7+x**9/9

    n, m = 240, 96
    for a, b in ((.23, 6.), (.38, -4.5)):
        line = area = rank = 0.
        for i in range(n):
            z = .5 + (i+.5)*3/n
            for j in range(m):
                u = j*2*pi/m
                # A = I cos(theta). Angular derivative 1+ab cos(u).
                x = z+a*sin(u)
                line += chi(z)*cos(u+b*x)*(-x*a*b*cos(u)+z-x)
                # Now z=I, u=theta instead of material coordinates.
                y = z-a*sin(u-b*z)
                nonuniform = (chi(y)-chi(z))*z
                rank += cos(u)*nonuniform
                disk = primitive(z)-primitive(y)
                area += cos(u)*((0 if mutation == "rank" else nonuniform)
                                -chi(y)*(z-y)+(1 if mutation == "disk" else -1)*disk)
        scale = 3/(m*n)
        check(abs(rank*scale) > .001, "cutoff", "nonuniform angle")
        close(line*scale, area*scale, 2.e-8, "cutoff", "material versus physical field")


def escape():
    # Scalar projection block U_b = -m b. Test both sign and cancellation.
    for m in (F(1, 5), F(3, 4)):
        static, n = F(11, 17), F(-1, 7)
        b = static/(1-m)
        u = n+(-1 if mutation == "dressing" else 1)*b
        check(-m*u+b == -m*n+static, "escape", "dressed field")
    for a in (F(1, 2), F(501, 1000), F(3, 4), F(1)):
        beta = (15+6*a)/(20+14*a)
        q = F(5, 2)/(F(5, 2)+a)
        if mutation == "threshold":
            q = 1/(1+a)
        check(beta*(1+q*(1+a)) == F(3, 2), "escape", "mean field budget")
        strict = a > F(1, 2) or mutation == "midpoint"
        check((beta < F(2, 3) and beta*(1+a) > 1) == strict,
              "escape", "strict Holder gain")
    # Split earlier and later times on disjoint halves at each depth.
    for k in (2, 3, 6):
        n = 2**k
        pairs = [(i, i) for i in range(n)]
        for d in range(k):
            half = n//(2**(1+d))
            for i in range(0, n, 2*half):
                pairs.extend((s, t) for s in range(i, i+half)
                             for t in range(i+half, i+2*half))
        if mutation == "retard":
            pairs.pop()
        check(sorted(pairs) == [(s, t) for s in range(n) for t in range(s, n)],
              "escape", "retarded partition")


def run():
    contours()
    cutoff()
    escape()
    turns()
    exponents()
    intervals()
    identities()
    overlap()


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in MUTANTS:
        mutation = sys.argv[2]
        try:
            run()
        except Mismatch as error:
            print(f"REJECT {mutation} {error}")
            sys.exit(9)
        sys.exit("mutation survived")
    if len(sys.argv) != 1:
        sys.exit("unexpected arguments")
    run()
    for group, count in counts.items():
        print(f"PASS {group} {count}")
    for mutant in MUTANTS:
        process = subprocess.run([sys.executable, "-I", "-B", "-W", "error",
                                  str(Path(__file__).resolve()), "--mutate", mutant],
                                 capture_output=True, text=True, timeout=20)
        if process.returncode != 9 or process.stderr or not process.stdout.startswith(f"REJECT {mutant} "):
            sys.exit(f"negative control did not fail as expected {mutant}")
        print(process.stdout.strip())
    print(f"PASS {sum(counts.values())} comparisons and {len(MUTANTS)} failing controls")
