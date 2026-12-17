"""Controls for the Abel coefficient, projection, and fractional differences.
No VP simulation or numerical premise in the proofs.
"""
from fractions import Fraction as Q
from math import comb
import mpmath as mp

mp.mp.dps = 90


def radial(k):
    alpha = mp.mpf(k) + mp.mpf('2.5')
    nu = alpha + mp.mpf('0.5')
    n = int(mp.ceil(nu))
    falling = mp.fprod(alpha - j for j in range(n))
    beta = alpha + 1
    delta = mp.fsum((-1)**(27-j) * comb(27, j) * mp.power(1+j, beta)
                    for j in range(28))
    if mp.isint(alpha):
        assert falling == delta == 0
        print(k, 'integral alpha, both controls zero')
        return
    assert mp.sign(delta) == mp.sign(mp.fprod(beta - j for j in range(27)))
    d17 = mp.fsum((-1)**(17-j) * comb(17, j) * mp.power(1+j, beta) for j in range(18))
    assert mp.sign(d17) == mp.sign(mp.fprod(beta - j for j in range(17)))
    # Compare the differentiated leading kernel with the predicted limit.
    # Substitute u=s*sinh(y)^2 to remove both the square root and small scale.
    s = mp.mpf('1e-35')
    upper = mp.asinh(1 / mp.sqrt(s))
    ratio = 2 * mp.quad(lambda y: mp.cosh(y)**(2*(nu-n)), [0, upper])
    if n == nu:
        ratio /= mp.log(1/s)
        assert abs(ratio - 1) < mp.mpf('.02')
    else:
        ratio /= mp.beta(mp.mpf('.5'), n-nu)
        assert abs(ratio - 1) < mp.mpf('1e-7')
    print(k, 'Abel ratio', mp.nstr(ratio, 12), 'delta27', mp.nstr(delta, 9))


def inner(poly, legendre):
    return sum(Q(u*v, 8*(i+j+1)) for i, u in poly.items()
               for j, v in legendre.items() if (i+j) % 2 == 0)


p5 = {5:63, 3:-70, 1:15}
for j in range(5):
    assert inner({j:1}, p5) == 0
assert inner({1:1, 3:-2, 5:1}, p5) == Q(8, 693)
print('degree-five moment 8/693, lower terms zero')
for index in ['1.25', '1.5', '1.75', '2', '2.5', '3', '3.25']:
    radial(index)
