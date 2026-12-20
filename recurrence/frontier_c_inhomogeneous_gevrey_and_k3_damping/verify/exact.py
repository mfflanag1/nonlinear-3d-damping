"""Exact finite checks for the entrance and the ordered time integrals.

These do not check any Lane-Emden or spectral hypothesis.
"""
from fractions import Fraction as Q
from math import comb, factorial, prod


def coarea():
    # e >= 0, l >= 0, y=Ae+Bl. Integrate l^j by the e first
    # and l first parametrizations. Both give beta integrals.
    cases = 0
    for k in (Q(5, 4), Q(3, 2), Q(2), Q(7, 3), Q(3), Q(10, 3)):
        for j in range(6):
            via_expand = sum((-1)**i * comb(j, i) * k / (k + i)
                             for i in range(j + 1))
            via_parts = Q(factorial(j)) / prod(k + i for i in range(1, j + 1))
            assert via_expand == via_parts
            assert via_expand != sum((-1)**i * comb(j, i) * k / (k + 1 + i)
                                     for i in range(j + 1))  # missing derivative
            cases += 1
    for n in (2, 3):
        for z in (Q(1, 7), Q(-4, 9)):
            for u in (Q(1, 3), Q(4, 7)):
                poly = sum(z**i * u**(n - i - 1) for i in range(n))
                remainder = u**n / (u - z) - poly
                assert remainder == z**n / (u - z)
                assert remainder != -z**n / (u - z)
    print("PASS coarea moments", cases, "and logarithm division, shifted power and sign rejected")


def rank_one():
    # Differentiate the two by two adjugate formula entrywise.  Contrast
    # with the resolvent product K vv^T K.  Full matrices, no eigenbasis.
    a, b, d, u, v = map(Q, (5, 1, 3, 1, 2))
    det = a * d - b**2
    det1 = -a * v**2 - d * u**2 + 2 * b * u * v
    direct = [(j * det - i * det1) / det**2 for i, j in
              [(d, -v**2), (-b, u * v), (a, -u**2)]]
    p, q = (d * u - b * v) / det, (a * v - b * u) / det
    assert direct == [p*p, p*q, q*q]
    assert direct != [p*u, p*v, q*v] and direct != [-p*p, -p*q, -q*q]
    print("PASS two-sided inverse coefficient, one-factor and opposite sign rejected")


def links(M, incoming, wide=False):
    # Solve the two resonance constraints separately in integer indices.
    low, high = (Q(1, 2), Q(2)) if wide else (Q(M, M+1), Q(M, M-1))
    out = []
    bound = int(incoming / low) + 1
    for m in range(-bound, bound+1):
        for n in (m-1, m+1):
            if n and m and 0 < Q(n, m) < 1 and low < Q(incoming, m) < high:
                out.append((m, n))
    return out


def chains():
    tests = 0
    for M in range(2, 20):
        for r in range(1, M):
            rays = []
            for p in range(M, M-r, -1):
                assert links(M, p) == [(p, p-1)]
                rays.append((p, p-1))
            # Recover the input ages from the ordered simplex, with t=1.
            ages = [Q(1)]
            for m, n in reversed(rays):
                ages.insert(0, ages[0] * n / m)
            assert all(0 < a < b for a, b in zip(ages, ages[1:]))
            assert ages[:-1] == [Q(M-r, m) for m, _ in rays]
            for q in (-4, -3, -2, 0):
                vertex = prod(Q(1, m*n) for m, n in rays)
                direct = ages[0]**q * prod(ages[:-1]) * vertex
                closed = Q(M-r)**(q+r) / (Q(M)**q * prod(m for m, _ in rays))
                adjoint = Q(1)
                for i, (m, n) in enumerate(rays, 1):
                    adjoint *= Q(n, m)**(q+i)
                assert adjoint * vertex == direct == closed * vertex
                assert direct != prod(m for m, _ in rays) * closed * vertex
                tests += 1
            assert links(M, 1) == []
        if M >= 3:
            assert len(links(M, M, True)) > 1
    assert [next(i for i in range(1, 10) if i-k-1 > 0)
            for k in (Q(6, 5), Q(2), Q(5, 2), Q(3), Q(13, 4))] == [3, 4, 4, 5, 5]
    print("PASS ordered simplex", tests, "cases, mean, widened window and missing Jacobian rejected")


if __name__ == '__main__':
    coarea()
    rank_one()
    chains()
