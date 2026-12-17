"""An exact continuum with translation and a positive-frequency dipole triplet."""

from fractions import Fraction as F


def need(x, why):
    if not x:
        raise ArithmeticError(why)


def sub(p, q):
    return [
        (p[i] if i < len(p) else 0) - (q[i] if i < len(q) else 0)
        for i in range(max(len(p), len(q)))
    ]


def prod(p, q):
    result = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            result[i + j] += a * b
    return result


def inner(p, q):
    return sum(a * F(2 ** (i + 1) - 1, i + 1) for i, a in enumerate(prod(p, q)))


def evaluate(p, z):
    return sum(c * z**i for i, c in enumerate(p))


x = [F(0), F(1)]
s = prod(x, x)
omega = F(5, 4)
b = [-F(45, 28), F(1)]
f = [[F(1)], s, prod(sub(s, [omega**2]), b)]
G = [
    [F(2), F(7, 3), F(0)],
    [F(7, 3), F(31, 5), F(15, 28)],
    [F(0), F(15, 28), F(1709, 12544)],
]


def identity(column, frequency, phase, strength=F(1), omit_moment=False, perturb=F(0)):
    need(
        not any(sub(prod(sub(s, [frequency**2]), phase), prod(x, f[column]))),
        "phase equation",
    )
    for i in range(int(omit_moment), 3):
        target = G[i][column] + (perturb if {i, column} == {0, 2} else 0)
        need(strength * inner(prod(x, f[i]), phase) == target, ("field row", i))
    need(inner(phase, phase) > 0, "phase norm")


def exercise():
    det2 = G[0][0] * G[1][1] - G[0][1] ** 2
    det3 = det2 * G[2][2] - G[0][0] * G[1][2] ** 2
    need(det2 > 0 and det3 == F(30131, 80640), "positive definite Gram")
    static = [[G[i][j] - inner(f[i], f[j]) for j in range(3)] for i in range(3)]
    need(
        static[1] == [0, 0, 0]
        and static[0][0] == 1
        and static[2][2] - static[0][2] ** 2 == F(3355, 301056),
        "static index",
    )
    identity(1, F(0), x)
    need(
        inner(s, b) == 0 and evaluate(f[2], omega) == 0 and evaluate(b, omega) != 0,
        "pole cancellation",
    )
    identity(2, omega, prod(x, b))
    print(
        "ACCEPT synthetic translation and exact full dipole triplet",
        omega,
        "norm squared",
        inner(prod(x, b), prod(x, b)),
    )
    a = G[0][1] / G[0][0]
    need(1 < a < 4 and G[0][1] - a * G[0][0] == 0, "spurious crossing")
    need(prod(x, sub(s, [a])) == prod(sub(s, [a]), x), "regular phase")
    residual = [G[i][1] - a * G[i][0] - inner(prod(x, f[i]), x) for i in range(3)]
    need(
        residual == [-a * G[i][0] for i in range(3)] and residual[0] != 0,
        "full leakage",
    )
    print(
        "REJECT synthetic compressed root at omega squared",
        a,
        "moment residual",
        residual[0],
    )
    delta = F(1, 10000)
    identity(2, omega, prod(x, b), omit_moment=True, perturb=delta)
    for val, shift in [(1, delta), (-1, 0), (F(9999, 10000), 0)]:
        try:
            identity(2, omega, prod(x, b), strength=val, perturb=shift)
        except ArithmeticError as e:
            print("REJECT modified full equation", val, shift, e)
        else:
            raise ArithmeticError("missed negative control")


if __name__ == "__main__":
    exercise()
