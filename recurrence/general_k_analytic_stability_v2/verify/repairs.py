"""Serial diagnostics of v2 identities and losses. No inequality is certified."""
from fractions import Fraction as Q
from hashlib import sha256
from math import atan, cos, factorial, hypot, pi, sin, sqrt, tan
from pathlib import Path
import re
import sys

paper = Path(__file__).resolve().parents[1] / "paper"
limits = (paper / "limits.tex").read_text(encoding="utf-8")


def require(value, why):
    if not value:
        raise ValueError(why)


def bridge():
    # V1 main.tex lines 178-343, including the final blank line.
    source = (paper / "main.tex").read_bytes()
    start = source.index(rb"\section{The centered group")
    stop = source.index(b"% End of the unchanged v1 centered-group argument.")
    body = source[start:stop]
    if "--change-phase" in sys.argv:
        body = body.replace(b"ij(", b"-ij(")
    digest = "41fb90a21bcf3e0044f77a7d048770e5994600f45bf007a09de39029dccfaf4c"
    require(sha256(body).hexdigest() == digest, "section two hash")
    print(f"PASS unchanged centered-group argument, {len(body)} bytes")


def center():
    # Normalize the harmonic frequency to one. Compute twice the fourth
    # moment from the turn sum and product, then difference this quadratic.
    def potential(i, j):
        s, t = 2*(2*i+j), j*j
        return 2*(Q(3, 8)*s*s - Q(t, 2))

    h11 = potential(2, 0)-2*potential(1, 0)
    h12 = potential(1, 1)-potential(1, 0)-potential(0, 1)
    h22 = potential(0, 2)-2*potential(0, 1)
    if "--bad-center" in sys.argv:
        h22 += 2
    det = h11*h22 - h12**2
    require((h11, h12, h22, det) == (24, 12, 4, -48), "center Hessian")
    for p in (Q(5, 2), Q(3), Q(9, 2), Q(5)):
        # V=1-y. Radial Laplacian gives 6 c2=1, 20 c4=-p c2.
        c2, alpha = Q(1, 6), -p*Q(1, 6)/20
        require(c2*2 == Q(1, 3) and alpha == -p/120, "central series")
        # Strip the common pi/omega_c^5 and pi/omega_c^3 factors.
        qprime = 2*alpha
        period = Q(1, 2)*(-Q(3, 2))*(2*qprime)
        angle = -Q(1, 2)*qprime
        require(period == -3*alpha and angle == -alpha, "central derivatives")
        # Strip omega_c^(-5) from both determinants.
        require((alpha/2)**2*det/2 == -2*period*angle < 0, "center sign")
    print(f"PASS harmonic-core Hessian ({h11},{h12},{h22}), determinant {det}")


def turn_matrix():
    # Independent polynomial B and three points including coalescence.
    # B(s)=-2s+s^2+2s^3, z=(u+v)/2, w=(v-u)^2/4.
    # B[u,v]=-2+2z+2(3z^2+w), uv Q(0)=(z^2-w)(1+4z).
    for z, half in ((Q(1, 3), Q(0)), (Q(5, 2), Q(1, 8)),
                    (Q(1), Q(1)), (Q(1, 4), Q(1, 100000))):
        w = half**2
        u, v = z-half, z+half
        first_z, first_w = 2+12*z, 2
        second_z = 2*z*(1+4*z)+4*(z*z-w)
        second_w = -(1+4*z)
        computed = first_z*second_w - first_w*second_z
        factor = -1 if "--drop-factor" in sys.argv else -2
        expected = factor*(1+2*(u+v+u))*(1+2*(u+v+v))
        require(computed == expected, "symmetric turn Jacobian")
    print("PASS symmetric turn Jacobian through the circle")


def orbit(u, v, theta, count):
    # Plummer B(s)=-2 sqrt(3) s/sqrt(s+3). Exact divided differences.
    x, y = sqrt(u+3), sqrt(v+3)

    def q(s):
        z = sqrt(s+3)
        return 2*sqrt(3)*(1+3*(x+y+z)/(x*y*z))/((x+y)*(x+z)*(y+z))

    energy = -sqrt(3)*(1+3/(x*y))/(x+y)
    momentum = sqrt(u*v*q(0))
    # Time integral on 0<=phi<=pi, outgoing branch. Resolve fixed theta
    # by monotone interpolation. Invert the angular fold analytically.
    def time_density(phi):
        return 1 / sqrt(q(u+(v-u)*sin(phi/2)**2))

    step = pi/count
    cumulative = [0.]
    prev = time_density(0.)
    for i in range(1, count+1):
        g = time_density(step*i)
        cumulative.append(cumulative[-1]+(g+prev)*step/2)
        prev = g
    target = 2*theta*cumulative[-1]
    i = next(i for i in range(1, count+1) if cumulative[i] >= target)
    phi = step*(i-1+(target-cumulative[i-1])/(cumulative[i]-cumulative[i-1]))
    end = atan(sqrt(v/u)*tan(phi/2))
    step = end/count
    angle = 0.
    for i in range(count):
        t = (i+.5)*step
        s = u*v/(v*cos(t)**2 + u*sin(t)**2)
        angle += step*sqrt(q(0)/q(s))
    return energy, momentum, angle


def radial():
    rows = []
    for v in (1., 4., 16.):
        for exponent in (5, 9, 13, 17, 21):
            u = v*2.**(-2*exponent)
            theta = sqrt(u/v)/pi
            ratios = []
            for n in (128, 512):
                e, j, chi = orbit(u, v, theta, n)
                ee, jj, other = orbit(u*(1+1/64)**2, v, theta, n)
                low = min(j, jj)
                dist = hypot(e-ee, j-jj)
                delta = abs(chi-other)
                scale = 1. if "--omit-radial-scale" in sys.argv else low
                ratios.append(scale*delta/dist)
                require(0 < ratios[-1] < 2, "radial azimuth scale")
                require(low**4*delta/sqrt(dist) <= 2*low**3*sqrt(dist),
                        "weighted azimuth")
            require(abs(ratios[0]-ratios[1]) < .002, "azimuth refinement")
            rows.append(ratios[1])
    print(f"PASS {len(rows)} Plummer pairs at fixed normalized times, "
          f"J_min |delta chi|/distance in [{min(rows):.6f}, {max(rows):.6f}]")


def vacuum():
    # The actual tower in (5.3) is never evaluated. Arithmetic is at
    # the level of logarithmic exponents, plus a small propagation model.
    require(r"A_*=10^{10^{16}}" in limits and
            r"C_*=10^{3000}K_7^{20}" in limits and
            r"K_i=10^{1000\cdot16^i}" in limits, "vacuum source constants")
    logs = [1000*16**i for i in range(8)]
    require(all(100+11*i <= j for i, j in zip(logs, logs[1:])),
            "branch product budget")
    require(3030+20*logs[-1] < 10**16, "surface derivative budget")
    # Direct coefficient from the eighth derivative of (J+h)^8/4!.
    require(factorial(8)//factorial(4) == 1680, "eighth derivative")
    # For J<=2 exp(-N), J^2<=exp(-N) for N>=log 4.
    # r_*=D^-202, holomorphic on D^-200, radial lower bound at order <=8.
    power = 1500 if "--lose-overlap" in sys.argv else 1700
    require(8*202+12+1 < power and 4 <= 10**(202-200),
            "overlap propagation")
    require(r"r_*=D_*^{-202}" in limits and r"D_*^{-1700\,2^{M_*}}" in limits,
            "overlap source constants")
    for scale in (2, 3, 6):
        lower = Q(1, 10**scale)
        for step in range(4):
            if step:
                lower *= lower
            require(lower == Q(1, 10**(scale*2**step)), "disk chain")
            order, radius = 0, Q(1)
            while radius > lower/4:
                order += 1
                radius /= 4
            require(radius/3 <= lower/12, "Taylor tail")
    print("PASS inverse-branch derivative powers, radial overlap and disk propagation")


def powers():
    # Exponents only. Sum for products, maximum for additions.
    turn, inverse_q = 3, 3
    gamma = [Q(inverse_q)*(i+Q(1, 2)) for i in range(5)]
    require(gamma[1]+turn <= 8 and gamma[4] <= 14, "inverse square root")
    require(8+gamma[0] <= 10 and 10+Q(3, 2) <= 12 and
            2+12 == 14 and 14+2*Q(1, 2) == 15, "turn and azimuth powers")
    g_inv = 4+2*inverse_q
    g_half = g_inv*2+4+turn
    derivative = 14+turn+g_half+1
    require((g_inv, g_half, derivative) == (10, 27, 45), "turn derivative powers")
    require(18+8+derivative <= 72, "frequency derivative")
    # Jacobian lower bound on a dyadic piece, B^(-2) K^(-5).
    det_b = Q(5, 2)-3*Q(3, 2)
    det_k = -5
    require((3+det_b, 4+det_k) == (1, -1), "scaled determinant")
    require(-det_b-Q(1, 2)*det_k <= 5 and 72*2+5*2 == 154,
            "reciprocal determinant")
    e_inv = max(3, derivative+3+2)
    j_inv = 3+max(2, (derivative+1)+e_inv)
    require((e_inv, j_inv) == (50, 99), "global inverse")
    require(max(154, 100, 72, 15, 2) <= 160 and 30*160+Q(3, 2) < 5000,
            "geometric maximum")
    # Read the chosen powers from the manuscript itself.
    a, b = re.search(r"C_1=(\d+)\\cdot(\d+)", limits).groups()
    c1 = int(a)*int(b)
    c2 = int(re.search(r"C_2=(\d+)", limits).group(1))
    denominator = int(re.search(r"\\theta=\\frac1\{(\d+)\}", limits).group(1))
    if "--short-radius" in sys.argv:
        c1 //= 2
    if "--bad-interpolation" in sys.argv:
        denominator //= 2
    theta = Q(1, denominator)
    require(5000+1-Q(c1, 256) <= -9, "Cauchy radius")
    require(60*160 <= c2 and 0 < theta < 1, "cutoff budget")
    raw = -Q(7, 4)*(1-theta) + c2*theta
    require(raw < -1 and raw+Q(1, 2) < -Q(1, 2), "tail interpolation")
    require(raw == -Q(5, 4)+Q(7, 80000), "tail arithmetic")
    print(f"PASS B0 powers, C1={c1}, C2={c2}, theta={theta}, exponent={raw}")


if __name__ == "__main__":
    bridge()
    center()
    turn_matrix()
    radial()
    vacuum()
    powers()
