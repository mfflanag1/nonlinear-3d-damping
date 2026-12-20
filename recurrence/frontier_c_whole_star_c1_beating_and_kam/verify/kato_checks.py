"""Finite diagnostics of the time smoothing and energy bookkeeping in kato.tex."""

from cmath import exp
from collections import defaultdict
from fractions import Fraction as F
from math import ceil, floor, fsum, pi


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def exponent_ledger():
    for m in map(F, ("7.01", "7.5", "8", "8.9", "9", "9.5", "9.99")):
        omega = (10-m)/100
        p, kappa, beta = 4*omega, 1-2*omega, 2-omega
        order, steps = ceil(7/omega), ceil(6/p)
        require(1 < 1+p < 1+kappa < beta < 2, "longitude thresholds")
        require(3 + order*(2-beta) >= 10, "graph iterations")
        require(255*5*(2+2*order) < F(26, 1000)*100*1000*(1+order),
                "fixed phase support")
        for exponent in (p, kappa):
            require((steps-F(1, 2))*exponent > 5, "descending thresholds")
        require((6-F(1, 2))*p < 5, "six medium descents must fail here")
        rho, rho_m = (2-3*omega)/2, (1+p-omega)/2
        xi_m = (5+2*p-3*omega-m)/2
        psi_m = rho_m + xi_m
        require(psi_m == (6+3*p-4*omega-m)/2, "medium forcing")
        xi_r = (8-p-9*omega-m)/2
        require(rho + psi_m - xi_r == 2*p + omega > 0, "middle observation")
        require(rho - xi_r == (m-6+p+6*omega)/2 > 0, "early exponent range")
        require(rho + xi_r == 42*omega > 0, "mixed form")
        metric_margin = 4+3*beta-m
        require(metric_margin == 97*omega > 0, "metric error integrated in time")
        require(3+4*beta-m == 1+96*omega > 0, "double low-low primitive")
        if m > 9:
            old_xi = (5+2*kappa-3*omega-m)/2
            require(rho+old_xi < 0, "one threshold must fail here")
            require(3+3*beta-m < 0, "one time primitive must fail here")
            require(5+2*beta-m < 0, "weaker graph residual must fail here")
        print(f"m={m} iterations={order} descents={steps} mixed gain={rho+xi_r} "
              f"metric margin={metric_margin} work margin={10-m}")
    require(F(2, 2) + F(8-10, 2) == 0, "endpoint control")
    require((240-42)//4 == 49 > 28, "angular absorption")
    print("Controls fail with six medium steps, at m=10, and above nine")
    print("with one threshold, one time primitive or the weaker graph residual.")


def middle_projection():
    # A two-component observation can have complete cancellation. It is
    # invalid to bound a restricted input by the unrestricted output norm.
    def observe(v):
        return (2*v[0]-3*v[1], 4*v[0]-6*v[1])
    full, restricted = observe((3, 2)), observe((3, 0))
    require(full == (0, 0) and restricted == (6, 12),
            "projection after observation control")
    print("Input restriction example: full (0,0), projected (6,12).")


def double_primitive():
    # T_2=t^4, y=1+t^2, z=t, source=t and y'=z+source on [0,1].
    # Integrate monomials directly versus two integrations by parts.
    direct = 12*(F(1, 3)+F(2, 5)+F(1, 7))
    boundary = 4*2**2 - 2*2
    source = -8*(F(1, 5)+F(1, 7))
    second = 2*(F(1, 5)+F(1, 7)) + F(4, 7)
    require(direct == boundary+source+second, "two time primitives")
    require(direct != boundary+second, "omitted source control")
    print(f"Exact double primitive {direct}, omitting source gives {boundary+second}.")


def overlap():
    # At fixed Gram longitude, p determines the input order. A high-order
    # projection may be inserted before the sum and depends on the degree band.
    epsilon, q, target = F(1, 8), 33, F(5, 8)
    nu1, nu2 = F(9, 8), F(1)
    for v, cap in ((192, None), (64, 64)):
        width = epsilon**2 * (abs(v)+2*q if cap is None else cap)
        row_bound = 1 + floor(width/nu2)
        overlaps, zero_shear, peak, omitted = 0, 0, 0, 0
        for p1 in range(-q, q+1):
            row = 0
            for p2 in range(-q+abs(p1), q-abs(p1)+1):
                order = v+2*(p1+p2)
                distance = abs(2*(p1*nu1+p2*nu2)-target)
                if cap and abs(order) > cap:
                    omitted += int(distance <= epsilon**2 * abs(order))
                    continue
                row += int(distance <= epsilon**2*abs(order))
                zero_shear += int(distance == 0)
            overlaps += row
            peak = max(peak, row)
        require(overlaps > 0 and peak <= row_bound, "overlap at fixed output")
        require(zero_shear < overlaps, "zero width is inadmissible")
        if cap:
            require(omitted > 0, "nontrivial band restriction")
        print(f"Rational shear count={overlaps} cap={cap} omitted={omitted} "
              f"peak row={peak} bound={row_bound} zero width={zero_shear}")


def fourier_check():
    # A periodic finite model. Each term has one input longitude, one phase
    # line and one shear sample. Equal temporal frequencies on the same
    # Gram longitude must be added before taking the squared norm.
    entries, bins, counts = defaultdict(list), defaultdict(complex), defaultdict(int)
    norm = 0.
    for v in (2, 4, 6):
        for p1 in range(-4, 5):
            for p2 in range(-4, 5):
                order = v + 2*(p1+p2)
                if abs(order) < 4:
                    continue
                for shear in (-1, 0, 1):
                    frequency = 2*(9*p1+8*p2)+order*shear
                    amplitude = exp(0.1j*(order + p2*shear))/(1+abs(p1)+abs(p2))
                    entries[v].append((frequency, amplitude))
                    bins[v, frequency] += amplitude
                    counts[v, frequency] += 1
                    norm += abs(amplitude)**2
    n = 512
    require(2*max(abs(freq) for _, freq in bins) < n, "grid aliasing")
    direct = fsum(abs(sum(value*exp(2j*pi*freq*j/n) for freq, value in row))**2
                  for row in entries.values() for j in range(n))/n
    grouped = fsum(abs(value)**2 for value in bins.values())
    require(abs(direct-grouped) < 1e-9, "time norm versus frequency grouping")
    require(grouped <= max(counts.values())*norm, "overlap Cauchy bound")
    require(grouped > norm+1, "discarding temporal collisions must fail")
    print(f"Numerical time square={direct:.8f} grouped={grouped:.8f} "
          f"unpaired={norm:.8f} peak multiplicity={max(counts.values())}")


def triangular():
    # Exact dyadic time splitting. A rank-two kernel permits direct comparison
    # with rectangular factorizations, followed by the remaining small triangles.
    n, leaf = 64, 4
    left = [(F(i+2, n+1), F(2-(i % 7), 9)) for i in range(n)]
    right = [(F(1+(i % 9), 8), F(n-i+2, n+3)) for i in range(n)]
    data = [F(7+(i % 13), 11) for i in range(n)]

    def pair(i, j):
        return data[j] * sum(a*b for a, b in zip(left[i], right[j]))

    direct = [sum((pair(i, j) for j in range(i)), F(0)) for i in range(n)]
    dyadic = [F(0)] * n
    width, generations = n, 0
    while width > leaf:
        seen_in, seen_out = set(), set()
        for lo in range(0, n, width):
            mid, hi = lo+width//2, lo+width
            require(seen_in.isdisjoint(range(lo, mid)) and
                    seen_out.isdisjoint(range(mid, hi)), "disjoint generations")
            seen_in.update(range(lo, mid))
            seen_out.update(range(mid, hi))
            column = [sum(data[j]*right[j][k] for j in range(lo, mid))
                      for k in range(2)]
            for i in range(mid, hi):
                dyadic[i] += sum(a*b for a, b in zip(left[i], column))
        width //= 2
        generations += 1
    missing = sum(a != b for a, b in zip(direct, dyadic))
    require(missing > 0, "control without diagonal triangles")
    for i in range(n):
        dyadic[i] += sum(pair(i, j) for j in range(i-i % leaf, i))
    require(direct == dyadic, "dyadic time-ordered operator")
    print(f"Exact time split={generations} generations over {n} samples. "
          f"Omitting leaves changes {missing} outputs.")


if __name__ == "__main__":
    exponent_ledger()
    middle_projection()
    double_primitive()
    overlap()
    fourier_check()
    triangular()
    print("All checks passed. Finite diagnostics only.")
