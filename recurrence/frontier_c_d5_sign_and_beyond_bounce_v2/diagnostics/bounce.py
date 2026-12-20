#!/usr/bin/env python3
"""Algebraic checks and an imposed pendulum experiment, independent of the star.

Only the discrete substitutions use exact arithmetic.  The Verlet diagnostics
are approximate checks on a finite domain.  They use no outgoing-field data.
"""
from fractions import Fraction as Q
import math
import sys


class Rejected(Exception):
    pass


def require(ok, reason):
    if not ok:
        raise Rejected(reason)


def displacement(mutation):
    # Coefficient of eps^2 in (partial_t + D)b + DP + {b,P}.
    # Allow any one ray to be at bounded detuning. Other rays then have
    # beta = O(eps), so this coefficient uses just the given active beta.
    regular = Q(7, 13)
    derivatives = [Q(-5, 11), Q(3, 2), Q(11, 7)]
    total = regular + sum(derivatives)
    for active in range(len(derivatives)):
        for beta in [Q(-4, 9), Q(1), Q(13, 7)]:
            rhs = derivatives[active]
            transport = -total + beta * rhs
            clock = -beta * total
            correction = beta * (total - rhs)
            if mutation == "omit-other-rays":
                correction = beta * regular
            if mutation == "omit-regular":
                correction -= beta * regular
            if mutation == "wrong-sign":
                correction = -correction
            require(transport + total + clock + correction == 0,
                    "a nonresonant O(eps^2) source survived")


def margins(mutation):
    # Endpoint differences for affine powers in delta. At zero only strict
    # gains proportional to delta itself need a one-sided check.
    for delta in [Q(0), Q(1, 10)]:
        a = 2 - delta
        alpha = 1 - delta / 4
        length = Q(1, 2) + delta / 2
        if mutation == "old-mean":
            length = Q(3, 4)
        weak, strong = Q(7, 20), Q(17, 20)
        if mutation == "old-weight":
            strong = Q(1, 2)
        if mutation == "critical-weight":
            strong = Q(1)
        if mutation == "no-interpolation":
            exponent = Q(0)
        elif mutation == "legacy-power":
            exponent = Q(2, 5)
        else:
            exponent = Q(7, 20)
        require(min(1 + alpha - a, length - Q(1, 2),
                    3 - length - a - Q(1, 2)) >= delta / 2,
                "integrated defect or mean has insufficient gain")
        require(weak < Q(1, 2) and strong < 1,
                "a squared orbit weight is nonintegrable")
        require(min(weak + 2 * a / 3 - Q(3, 2),
                    strong + 2 * a / 3 - 2,
                    Q(9, 10) * a - Q(3, 2),
                    a + exponent / 2 - 2,
                    Q(3, 2) + 2*a/3 - Q(3, 5) - (Q(11, 5)-delta)) > 0,
                "a nonlinear source lost the required power")
        require(Q(1, 2) + exponent <= strong,
                "outer radial interpolation too singular")
        # The current error contributes eps^exponent A.
        require(a + exponent > 2, "current error too large")
        window = Q(9, 5) if mutation == "legacy-window" else Q(73, 40)
        require(window == 2 - exponent / 2 and a > window,
                "wrong window loss or insufficient absorption margin")


def ball_scaling(mutation):
    # Independent radial test in powers of eps. A constant density h inside
    # radius r0 has L2 norm proportional to h r0^(3/2), force h r0 at
    # its edge and field norm h r0^(5/2) including the exterior tail.
    # Compare the exponents, ignoring only eps-independent constants.
    for delta in (Q(1, 100), Q(1, 16), Q(1, 10)):
        radius = 2 * delta
        height = 2 - 4 * delta
        a = height + Q(3, 2)*radius
        field = height + Q(5, 2)*radius
        d = min(field, 1 + a)
        require(a == 2 - delta and d == 2 + delta, "ball dimensions")
        left = height + radius + Q(17, 20)*radius
        right = Q(13, 20)*a + Q(7, 20)*d
        require(left == right and right < 2, "ball must saturate mixed term")
        old = Q(3, 5)*a + Q(2, 5)*d
        if mutation == "old-ball-point":
            left = height + radius + Q(7, 10)*radius
            right = old
        if mutation == "old-ball-mean":
            right = old
        require(left >= min(2, right), "ball violates radial estimate")
        require(left - old == -delta/10 and
                height + radius + Q(7, 10)*radius - old == -2*delta/5,
                "incorrect exponents for the two v1 violations")


def tangent(mutation):
    # Linearized equilibrium at y = psi = 0 for the Hamiltonian
    # y^2/2 - cos(psi), propagated for more than four full periods.
    h = Q(1, 128)
    m = ((1 - h*h/2, h), (-h + h**3/4, 1 - h*h/2))
    if mutation == "euler":
        m = ((Q(1), h), (-h, Q(1)))
    (p, q), (r, t) = m
    require(p*t - q*r == 1, "one-step tangent map loses area")
    p, q, r, t = (float(z) for z in (p, q, r, t))
    a, b, c, d = 1.0, 0.0, 0.0, 1.0
    folds = 0
    for i in range(1, 26*128 + 1):
        old = a
        a, b, c, d = p*a+q*c, p*b+q*d, r*a+t*c, r*b+t*d
        if mutation == "force-positive":
            a = abs(a)
        if a*old < 0:
            folds += 1
        require(abs(a*d-b*c-1) < 2e-10, "composed map loses area")
        require(abs(a - math.cos(i/128)) < 0.0001,
                "equilibrium variational trajectory disagrees")
    require(folds == 8, "missing or extra angular folds")
    return folds


def sample(npsi, ny, steps, mutation):
    # Integrate over [0,2pi] x [-8,8] with midpoint weights and use the
    # symmetry (psi,y) -> (-psi,-y). Keep leapfrog velocities at half steps.
    step = 1.0 / steps
    dy = 16.0 / ny
    values = [0.0] * 3
    for i in range(npsi // 2):
        initial = (i+0.5)*2*math.pi/npsi
        for j in range(ny):
            velocity = (j+0.5)*dy - 8
            x = initial
            v = velocity - step/2*math.sin(x)
            for k in range(3):
                for _ in range(4*steps):
                    x += step * (velocity if mutation == "linear" else v)
                    v -= step*math.sin(x)
                change = v + step/2*math.sin(x) - velocity
                values[k] += change * change
    raw = [value*dy/npsi for value in values]
    require(4.70 < raw[0] < 4.85 and 1.75 < raw[1] < 2.05
            and 3.30 < raw[2] < 3.60, "turnover absent in the finite sample")
    return raw


def checks(mutation=None):
    displacement(mutation)
    margins(mutation)
    ball_scaling(mutation)
    folds = tangent(mutation)
    rough = sample(24, 96, 20, mutation)
    fine = sample(40, 256, 50, mutation)
    require(max(abs(x-y) for x, y in zip(rough, fine)) < 0.10,
            "large sampled shift on refinement")
    return folds, rough, fine


def main():
    if len(sys.argv) != 1:
        raise SystemExit("usage: python3 -B diagnostics/bounce.py")
    folds, rough, fine = checks()
    print("strip correction and rational endpoint inequalities passed")
    print("ball density: 17/20 = 1/2 + 7/20, window 73/40, margin >= 3/40")
    print("v1 ball violations in eps powers: point -2 delta/5, mean -delta/10")
    print(f"angular zero crossings through time 26 = {folds}")
    print("prescribed pendulum, truncated midpoint samples at 4, 8, 12")
    for key, seq in [("24 x 96, h=1/20", rough), ("40 x 256, h=1/50", fine)]:
        print(key, " ".join(f"{value:.3f}" for value in seq))
    mutations = ("omit-other-rays", "omit-regular", "wrong-sign",
                 "old-mean", "old-weight", "critical-weight",
                 "no-interpolation", "legacy-power", "legacy-window",
                 "old-ball-point", "old-ball-mean",
                 "euler", "force-positive", "linear")
    for mutation in mutations:
        try:
            checks(mutation)
        except Rejected:
            print("rejected", mutation)
        else:
            raise RuntimeError("negative control survived: " + mutation)
    print("No autonomous or continuum coefficient inferred from the grid.")


if __name__ == "__main__":
    main()
