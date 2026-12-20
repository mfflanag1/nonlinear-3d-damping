"""Exact checks for repeated terminal restrictions and derivative counts."""
from itertools import product
from math import factorial, prod


def restrictions(mutation=""):
    # A discrete time grid t/W = r/4. Each restricted product has one time
    # per old coefficient and the final pair has two independent times.
    # Compare summing over thresholds with the suffix minimum formula.
    # The latter counts, at each step, choices below every surviving time.
    times = (1, 2, 3, 4)
    cases = 0
    for depth in range(1, 6):
        for flags in product((0, 1), repeat=depth + 1):
            active = [k for k in range(depth + 1) if flags[k]]
            # Threshold index k means a time multiplier after k coefficients.
            old = [tuple((3 * i + 5 * r + i * r) % 11 - 3 for r in times)
                   for i in range(1, depth + 3)]
            first = 0
            for cutoffs in product(times, repeat=len(active)):
                lower = [1] * (depth + 2)
                for k, value in zip(active, cutoffs):
                    start = 0 if mutation == "rewrite old" else k
                    end = depth + 1 if mutation == "only one" else depth + 2
                    for j in range(start, end):
                        lower[j] = value if mutation == "forget" else max(lower[j], value)
                first += prod(sum(row[t - 1:]) for row, t in zip(old, lower))
            second = sum(prod(row[r - 1] for row, r in zip(old, sample))
                         * prod(min(sample[k:]) for k in active)
                         for sample in product(times, repeat=depth + 2))
            if first != second:
                raise ValueError("interval disagreement")
            cases += 1
    return cases


def counts():
    # With two outer copies, the count before step j is 2+j+(j-1).
    for depth in range(1, 257):
        if prod(2 * j + 1 for j in range(1, depth + 1)) > (3 * depth) ** depth:
            raise ValueError("pole choices")
        for e in (0, 1):
            if factorial(depth + e) ** 2 > (depth + 1) ** (2 * depth):
                raise ValueError("bump majorant")


print(restrictions(), "restriction patterns checked, including initial time weights.")
counts()
print("Pole choices and both initial bump orders checked through depth 256.")
for mutation in ("rewrite old", "only one", "forget"):
    try:
        restrictions(mutation)
    except ValueError as exc:
        if str(exc) != "interval disagreement":
            raise
    else:
        raise ValueError("control escaped " + mutation)
    print("reject", mutation)
