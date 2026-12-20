"""Exact finite Fourier checks for the delayed pulse calculation, no proof inputs."""
from fractions import Fraction as F


def mean_square_pair(order, m, L, M, mutant=None):
    """Exact angle and frequency averages on two periodic test circles.

    Differentiate cos(theta-(s+M)x) in x (unit twist), multiply by
    d_theta cos(m(theta+s x)) and test against cos(n(theta+t x)).
    The real Fourier signs are expanded independently of the resonance rule.
    The zero frequency mode of this product equals its two-circle integral.
    """
    s = F(order * L + (order - m) * M, m)
    t = F(order * L + (order - m + 1) * M, m - 1)
    if mutant == "lost-offset":
        t = F(m * s, m - 1)
    price = s + M
    if mutant == "reversed":
        price = -price
    if mutant == "bounded":
        price = F(1)
    found = []
    for n in range(1, order + 3):
        total = F(0)
        for k in (-1, 1):
            for a in (-1, 1):
                for b in (-1, 1):
                    angle = k + a * m + b * n
                    frequency = a * m * s + b * n * t - k * M
                    if angle == 0 and frequency == 0:
                        if mutant == "one-sided" and a < 0:
                            continue
                        total += -F(k * a * m, 8) * price
        if total:
            found.append((n, total))
    return found


def check(mutant=None):
    checks = 0
    for order in range(2, 10):
        for m in range(order, 1, -1):
            for L, M in ((40320, 11), (400003, 53)):
                measured = mean_square_pair(order, m, L, M, mutant)
                expected = [(m - 1, F(order * (L + M), 4))]
                if measured != expected:
                    raise ValueError((mutant, measured, expected))
                checks += 1
    return checks


def future(order, m, defect=None):
    # At a center at frequency m, test BOTH real signs and both modes of the old wave.
    # Zero output frequency must be projected out before the next time center is formed.
    L, M = 100003, 101
    t = F(order*L+(order-m)*M, m)
    target = [] if m==1 else [(-(m-1), F(order*L+(order-m+1)*M, m-1)),
                              (m-1, F(order*L+(order-m+1)*M, m-1))]
    observed = []
    for l in (-m,m):
        for k in (-1,1):
            n=l+k
            if not n:
                if defect=="keep-mean":
                    observed.append((0,t))
                continue
            center = (l*t-k*M)/n
            if center>t or defect=="advanced":
                observed.append((n,center))
    if sorted(observed)!=target:
        raise ValueError((order,m,defect,observed,target))


def finite_checks(defect=None):
    tests=0
    for d in range(2,35):
        for m in range(d,0,-1):
            future(d,m,defect)
            tests+=1
    # Phase closure, local derivative and lag costs relative to their budgets.
    alpha,slack=F(1,32),F(1,256)
    mu=F(3,64) if defect!="few-blocks" else alpha
    local=mu if defect!="old-derivative" else F(0)
    exponents=[mu/2-alpha, slack+alpha-mu, slack-local+mu/2,
               slack+alpha-2*mu, slack+2*alpha-F(1,8),
               slack+2*alpha-F(1,2)]
    if max(exponents)>=0:
        raise ValueError((defect,exponents))
    return tests


if __name__ == "__main__":
    print("Exact Fourier averages passed", check())
    for defect in ("lost-offset", "reversed", "bounded", "one-sided"):
        try:
            check(defect)
        except ValueError:
            print("Rejected", defect)
        else:
            raise SystemExit("negative control passed unexpectedly")
    print("Causal center and terminal checks", finite_checks())
    for defect in ("keep-mean","advanced","few-blocks","old-derivative"):
        try:
            finite_checks(defect)
        except ValueError:
            print("Rejected", defect)
        else:
            raise SystemExit("surviving negative control")
    print("PASS exact echo identities, 8 rejected changes")
