"""Finite diagnostics only. Every check also has to reject a perturbed control."""
from fractions import Fraction as F

count = 0


def paired(name, value, reference, control):
    global count
    if value != reference or value == control:
        raise SystemExit(f"FAIL {name} {value} {reference} {control}")
    count += 1
    print(f"{name} = {value}   rejected {control}")


def margin(name, value, bad):
    global count
    if value <= 0 or bad > 0:
        raise SystemExit(f"FAIL {name} {value} {bad}")
    count += 1
    print(f"{name} margin {value}   rejected {bad}")

from collections import defaultdict
from itertools import accumulate, product
from math import comb, factorial, prod


# Incoming transverse label Y vs Eulerian detuning y, evaluated at rational jets.
for nu, y, v, uy, upsi, force in [
        (-2, 3, F(1, 5), F(1, 6), F(2, 3), F(7, 11)),
        (-1, -2, F(-2, 7), F(-1, 8), F(-4, 3), F(1, 2))]:
    Y = y-nu*v
    jac = 1-nu*uy
    us = -y*upsi+nu*force*uy-force
    paired("inverse graph", (us+y*upsi)/jac, -force, (us+Y*upsi)/jac)
    paired("detuning identity", Y+nu*v, F(y), Y-nu*v)
    paired("implicit slope", 1+nu*uy/jac, 1/jac, 1-nu*uy/jac)

# Exact ordered paths. Recompute the Dirac constraint in nonnegative
# durations t_i = v_i-v_{i+1}, then integrate the polynomial on a simplex.
def path(steps, omit_jacobian=False):
    n = list(accumulate(steps))
    indices = range(len(n))
    strict = [[i for i in indices if sign*n[i]>0] for sign in (-1, 1)]
    if not all(strict):
        return F(0)
    k = min(strict, key=len)[0]
    assert min(map(len, strict)) == 1
    other = [i for i in indices if i != k]
    widths = tuple(F(abs(n[k]), abs(n[k])+abs(n[i])) for i in other)
    pol = {(0,)*len(other): F(1)}
    for i in list(indices)[1:]:
        nxt = defaultdict(F)
        for exp, coeff in pol.items():
            for t, j in enumerate(other):
                mono = list(exp)
                mono[t] += 1
                nxt[tuple(mono)] += coeff*n[j]*((j<i)-(k<i))*widths[t]
        pol = nxt
    jac = F(1) if omit_jacobian else prod(widths)/abs(n[k])
    return jac*sum(coef*prod(map(factorial, exp))/factorial(sum(exp)+len(other))
                   for exp, coef in pol.items())


for n in range(1, 6):
    steps = (-1,)+(1,)*(n+1)
    ref = F(comb(2*n, n-1), 2**(n+1)*factorial(2*n+2))
    paired(f"single negative path {n}", abs(path(steps)), ref,
           abs(path(steps, True)))
paths = [(steps, path(steps)) for steps in product((-1, 1), repeat=5)
         if sum(steps) == 1 and path(steps)]
paired("five-step path count", len(paths), 5, comb(5, 2))
for steps, val in paths:
    paired("path "+"".join('+' if i>0 else '-' for i in steps), val,
           F(1, 645120 if steps[0]>0 else 64512), path(steps, True))
C = sum(val for steps, val in paths)
paired("fifth path sum", C, F(41, 645120), 5*F(1, 64512))

# v in [0,1/2], u in [v,1-v]. Moments of v^2 u^i v^j.
def moment(i, j):
    def poly(t):
        return F(1, (j+t+3)*2**(j+t+3))
    return (sum((-1)**a*comb(i+1, a)*poly(a) for a in range(i+2))-poly(i+1))/(i+1)


minus = sum((-1)**i*comb(4, i)*comb(i, j)*moment(j, i-j)
            for i in range(5) for j in range(i+1))
plus = sum((-1)**i*comb(4, i)*(moment(i, 0)+moment(0, i)) for i in range(5))
mixed = sum((-1)**i*comb(6, i)*F(1, (i+2)*2**(i+2)) for i in range(7))
paired("fundamental path", moment(0, 0), F(1, 96), F(1, 48))
paired("negative slot", minus, F(1, 6720), plus)
paired("positive slots", plus, F(67, 17920), plus/2)
paired("first overtone feedback", mixed, F(247, 14336), F(1, 8))
paired("two-channel cancellation", minus-F(8, 201)*plus, 0, minus+F(8, 201)*plus)
paired("integrated fifth-order prefactor", 4*moment(0, 0)/5, F(1, 120), 4*moment(0, 0))

# Error powers are exponents of epsilon. Strict gaps absorb fixed constants.
alpha = F(15, 16)
error = F(15, 8)
window = F(2, 5)
margin("integrated graph residual", 1+alpha-error, 1+F(3, 4)-error)
margin("phase to work", error+F(3, 2)-3, F(3, 2)+F(3, 2)-3)
paired("trace endpoint exponent", error+window/2, F(83, 40), error-window/2)
margin("short window", error+window/2-2, error+F(1, 10)-2)
power = lambda h: F(3, 2)+error*F(2, 3)-F(3, 2)*h
paired("trace divergence exponent", power(window), F(43, 20), power(F(3, 5)))
margin("long window", power(window)-2, power(F(3, 5))-2)
gamma = F(2, 7)
y = F(3, 2)*(1-gamma)
paired("material and near-axis balance", y-2*gamma-gamma/2-gamma/4,
       y-3*gamma+gamma/4, y-3*gamma)
paired("effective endpoint", y-3*gamma+gamma/4, gamma, y-3*gamma)
paired("log power in both material costs", (-F(17, 4))*4, -17, 17)
margin("test derivative slack", 5*y/6-3*gamma, 2*y/3-3*gamma)
margin("logarithmic endpoint slack", 4-(-17+2), 4-(17+2))

# Additional criterion without point spectrum at radial thresholds.
t, y, cutoff = F(1201, 1000), F(2397, 2000), F(121, 100)
paired("nonthreshold phase scale", F(3, 2)*(2-t), y, t)
margin("occupation bootstrap", cutoff-t, y-t)
margin("spatial exterior", y-t+F(1, 8)-F(8, 100)-F(3, 100),
       y-t+F(1, 8)-F(10, 100)-F(3, 100))
margin("central visits", y-t+F(4, 100)-F(3, 100), y-t-F(3, 100))
margin("quadratic exterior feedback", y-t+F(3, 100), y-t)
margin("approximation on pole complements", F(1, 4)-3*F(4, 100)-F(2, 100),
       F(1, 4)-3*F(8, 100)-F(2, 100))
def total_error(gain):
    return min(2, 1+y, 2+y-t, 1+y-F(1,2), 2+y-F(1,2)-t,
               3-t, F(5,4)+y-t, 2*cutoff-t, 2*y+gain-t)
margin("nonthreshold vector sum", total_error(F(2, 100))-cutoff,
       total_error(F(0))-cutoff)
# Uniform error and resolvable shrinking slow intervals.
eps_work = min(error+F(3,2), 2*error, 3+alpha, F(7,2))
paired("matched square remainder", eps_work, F(27,8), 2*error)
paired("fifth resolution boundary", (eps_work-3)/5, F(3,40), (eps_work-3)/4)
paired("ninth resolution boundary", (eps_work-3)/9, F(1,24), (eps_work-3)/8)
paired("normalized field precision", min(error+window/2,power(window))-2,
       F(3,40), power(window)-2)
margin("work uncertainty beyond short scale", 4-F(9,7)-F(15,7), 3-eps_work)
print(f"PASS exact {count} pairs, all controls rejected")
