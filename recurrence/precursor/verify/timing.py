"""Exact extrema of the late two-input phase over the unobserved time box."""
from fractions import Fraction as F

N = 1024
eta = F(1, N*N)
checks = {1: 0, -1: 0}
edge = {1: 0, -1: 0}
swapped = {1: 0, -1: 0}
margins = {1: N*2, -1: N*2}
ratios = set()

for m in range(1, 7):
    for n in sorted(set(range(m, 19)) | {101, 100*m}):
        d = 1 + F(m, n)
        ratios.add(d)
        last = d - eta
        halfwidth = eta / (10*(n+1))

        def b(index):
            return d*(1 - F(m, index))

        def phase(time, s, u):
            return n*time - p*s + q*u

        for sign in (1, -1):
            for q in range(1, N+1-(n+sign*m)):
                p = q+n+sign*m
                tested = p if sign > 0 else q
                cut = b(tested)-eta/(4*tested)
                assert b(tested) < last
                lo = max(F(1), cut)
                # The phase increases in time and u and decreases in s.
                if sign == 1:
                    dist = -phase(d+halfwidth, lo, last)/eta
                else:
                    dist = phase(d-halfwidth, last, lo)/eta
                assert dist >= F(1, 2)
                checks[sign] += 1
                margins[sign] = min(dist, margins[sign])
                # Keep the very last input. Exact resonance on the closed
                # boundary then defeats any uniform positive phase gap.
                if b(tested) < 1:
                    continue
                s, u = (b(p), d) if sign == 1 else (d, b(q))
                assert phase(d, s, u) == 0
                edge[sign] += 1
                # Restore the deletion but constrain the wrong time.
                # Solve for a resonant point of the remaining time box.
                if sign == 1:
                    u = last
                    s = (n*d + q*u)/p
                    wrong = u >= b(q)-eta/(4*q)
                    right = s < cut
                else:
                    s = last
                    u = (p*s - n*d)/q
                    wrong = s >= b(p)-eta/(4*p)
                    right = u < cut
                if 1 <= min(s, u) and max(s, u) <= last and wrong:
                    assert right and phase(d, s, u) == 0
                    swapped[sign] += 1

assert F(101, 100) in ratios and F(2) in ratios
print("cutoff", N, "ratios", len(ratios), "range", min(ratios), max(ratios))
for sign in (1, -1):
    assert min(edge[sign], swapped[sign]) > 1000
    print("branch", sign, "boxes", checks[sign], "min gap/eta", margins[sign],
          "zeros at edge", edge[sign], "zeros on wrong test", swapped[sign])
print("PASS both mixed signs, edge and wrong-time controls")
