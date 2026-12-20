"""Exact cost ledger for the two longer windows. Exponents are rational throughout."""
from fractions import Fraction as F
from pathlib import Path
import sympy as s

paper = (Path(__file__).resolve().parents[1] / "paper/main.tex").read_text()
for term in (
    r"\Lambda_\rho=\rho^{-100}", r"\upsilon^{-1411}", r"\upsilon^{404}",
    r"\kappa=1/q_*=1", r"a_0=\min\{1/12000,2\beta_{\rm out}/3\}",
    r"a_1=\min(a_0,1/200)",r"b_*=a_1/2400",r"m=1000",r"\upsilon^{-87}",
    r"\alpha=b_*/4",r"r_P=\min(a_1,r_B/2)",r"c_{\rm tr}=r_P-\beta_*",
):
    assert term in paper, term

# Each item below is in powers of Lambda_rho. Norms include their localization.
coefficient = input_norm = lift = density = cutoff = inverse = weight = freq = 1
frozen = coefficient+lift
zero = frozen+max(input_norm+density,inverse)
swap = input_norm+lift+coefficient+density+freq
commutator = freq+max(input_norm,lift)
source = cutoff+density+inverse
multiplier = coefficient+weight+input_norm
endpoint = multiplier+density+input_norm
remainder = multiplier+density+max(commutator,source)
assert (zero,swap,source,multiplier,endpoint,remainder) == (4,5,3,3,5,7)
assert max(zero,swap,endpoint,remainder)<10
unit = 100
m = unit*10
assert m == 1000 and m+unit == 1100
print("PASS chart factors: zero 4, swap 5, source 3, multiplier 3, endpoint 5, remainder 7 <= 10")

# (49), powers in upsilon then in delta. The test quotients include the
# number of frequencies N^2, a frequency derivative N and omega^-2.
kappa = F(1)
n, w = 101,404
errors = (n-unit, w*kappa/2-n-unit)
cost = 3*unit+3*n+2*w
assert errors == (1,1) and cost == 1411
scale = F(1,4000)
box_rate = min(scale/3, F(1,2)-scale*2*unit, min(errors)*scale, F(1,2)-cost*scale)
assert box_rate == F(1,12000)
assert F(2,3)+F(1,3)/2 == F(5,6)    # interpolation with L^2
assert F(7,12)+F(5,12)*F(3,5) == F(5,6)  # interpolation with L^(5/3)
assert 2*F(5,6)-1 == F(2,3)
print("PASS (49) truncations 1,1, test 1411, interior rate", box_rate, "before exterior minimum")
print("PASS L^1 weights 2/3 and 7/12, normalized tail 2/3")

# (50)--(52), powers in upsilon. Use the worse of N and eta^-1.
q, n, normal = 16,1,3
action = q+6
assert q>12/kappa and action>normal
pure = [q*kappa/4-2*n, action-2*n-q,normal-n,action-n-q-max(n,normal)]
assert pure == [2,4,2,2]
assert normal-n-q-max(n,normal)<0  # equal radii would fail
boundary = max(n,normal)+q
forcing = boundary+2*n+3*action
assert (boundary,forcing)==(19,87)
scale = F(1,200)
time_terms = [F(1,2)-scale*boundary, 1-scale*forcing, F(1,2)-3*scale,
              F(2,3)-scale*n, n*scale, min(pure)*scale, scale, F(2,3), F(1)]
assert min(time_terms) == scale
print("PASS (50)-(52) strip/swap/commutator 2,4,2,2; endpoint 19; source 87; minimum 1/200")

# All a1 in (0,1/12000] are allowed. Check the slopes of the homogeneous
# margins and the smaller values of the affine margins at the upper endpoint.
cut_ratio = F(1,2400)
alpha_ratio = cut_ratio/4
assert 1-(m+unit)*cut_ratio > F(1,2)
assert cut_ratio/3>alpha_ratio>0
assert scale > 2*cut_ratio*box_rate
assert F(1,2) > ((m+unit)*cut_ratio+alpha_ratio)*box_rate
assert 1-(m+unit)*F(1,1000) < 0
print("PASS b_*=a1/2400, test loss 1100, logarithmic slack b_*/12, alpha=b_*/4")
print("REJECTED b_*=a1/1000 after including the smoothed test")

# §8 and §9.5: prove a simultaneous choice using positive symbolic parameters.
t, lam, beta, eps, k = s.symbols("t lambda beta epsilon k", positive=True)
assert s.sqrt(t**6)/t == t**2
assert (beta-lam-lam).subs(lam,beta/2) == 0
assert (1-84*lam).subs(lam,s.Rational(1,168)) == s.Rational(1,2)
assert s.simplify(2*k/(k+1)-1-(k-1)/(k+1)) == 0
assert s.cancel((1-eps*(k+1)).subs(eps,1/(2*(k+1)))) == s.Rational(1,2)
# With b0=alpha/3, beta_*=min(b0,rP)/2, the smaller accumulated power
# is rP-beta_* since rP <= 1/8 <= 1/2. Keep the k-dependent minima symbolic.
rp, bstar = s.symbols("rP beta_star", positive=True)
blocks = -1-bstar+s.Rational(1,2)
assert s.simplify(blocks+s.Rational(1,2)+rp-(rp-bstar)) == 0
assert (rp-bstar).subs(bstar,rp/2).is_positive
assert (rp-bstar).subs(bstar,rp) == 0
print("PASS §8 cutoff, exterior, clipping and orthogonal phase accumulation rP-beta_*")
print("REJECTED beta_*=rP as a strictly positive tracking rate")
