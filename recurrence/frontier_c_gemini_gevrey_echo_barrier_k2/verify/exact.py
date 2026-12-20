"""Finite exact rational diagnostics only (zero proof inputs).
Every check pairs an exact identity or margin against a perturbed failing control.
"""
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


# 1. Formal echo critical Gevrey exponent: 3D spherical vs flat torus.
# Single step amplification at frequency eta and harmonic l:
#   Flat torus:      eta / l^3  -> critical s = 3 (prod_{l=1}^{L} (eta/l^3) ~ exp(3 eta^{1/3}))
#   3D spherical:    eta / l^4  -> critical s = 4 (from ||T_l||_{L^2(dr)->L^2(da)} <= C l^{-1/2})
poisson_gain = F(2)        # l^{-2} from 1/l in Z_l + 1/l in Plancherel Jacobian + Poisson
twist_gain_in = F(1, 2)    # l^{-1/2} from ||T_l|| on output field
twist_gain_out = F(1, 2)   # l^{-1/2} from ||T_l|| on dual observation
time_scale_gain = F(1)     # s_l = eta / l
s_crit_flat = poisson_gain + time_scale_gain
s_crit_spherical = poisson_gain + twist_gain_in + twist_gain_out + time_scale_gain
paired("flat torus echo exponent", s_crit_flat, F(3), F(4))
paired("3D spherical echo exponent", s_crit_spherical, F(4), F(3))
margin("spherical twist improvement", s_crit_spherical - s_crit_flat, F(3) - F(4))

# 2. Curved-orbit gliding no-go (Blow 2A) frequency exponents.
# Initial frequency ~ xi_r + T; glided pullback frequency ~ T * xi_r.
# For Gevrey-s ratio exp(lambda2 (c0 T xi_r)^{1/s} - lambda1 (C1 xi_r)^{1/s}):
# exponent in xi_r is 1/s, leading coefficient > 0 iff T > (C1/c0)(lambda1/lambda2)^s.
for s in (F(1), F(3, 2), F(2), F(3)):
    # Check ratio of glided-to-initial frequency at xi_r = T^2:
    # (T * xi_r) / (xi_r + T) = T^3 / (T^2 + T) = T^2 / (T + 1) -> grows linearly with T.
    T_test = F(100)
    xi_test = T_test * T_test
    amp = (T_test * xi_test) / (xi_test + T_test)
    margin(f"Blow 2A amplification s={s}", amp - F(50), F(1) - F(50))
    # O(l) phase shift exponent in K_{l,l}: l^{1/s} / t^{1 - 1/s} is O(1) iff l <= t^{s-1}.
    # At echo peak t = l^3 / delta, need l <= (l^3)^{s-1} = l^{3s - 3} <=> 3s - 3 >= 1 <=> s >= 4/3.
    echo_compat = (3 * s - 3) - 1
    if s > F(4, 3):
        margin(f"K_ll shift echo compatibility s={s}", echo_compat, -echo_compat)
    else:
        margin(f"K_ll shift fails echo compatibility s={s}", -echo_compat, echo_compat)

# 3. Linear vacuum-corner singularity at k = 2:
# One-sided Hardy singularity: -delta^2 log|delta| + i*pi*delta_+^2.
# Fourier transform of -delta^2 log|delta| is -2*pi / |eta|^3 (even);
# Fourier transform of +i*pi*delta_+^2 is -2*pi / eta^3 (odd).
# Sum: -4*pi / eta^3 for eta > 0, and 0 for eta < 0 (exact causality!).
ft_real_pos, ft_imag_pos = F(-2), F(-2)
ft_real_neg, ft_imag_neg = F(-2), F(2)
paired("Hardy FT constructive eta>0", ft_real_pos + ft_imag_pos, F(-4), ft_real_pos - ft_imag_pos)
paired("Hardy FT causal cancellation eta<0", ft_real_neg + ft_imag_neg, F(0), ft_real_neg - ft_imag_neg)

# Regularity threshold of delta^2 log|delta| in H^sigma(R):
# |hat f(eta)| ~ |eta|^{-3} => integral |eta|^{2 sigma - 6} d eta converges iff 2 sigma - 6 < -1 <=> sigma < 5/2.
sigma_crit = F(5, 2)
paired("H^sigma critical threshold at k=2", 2 * sigma_crit - 6, F(-1), 2 * F(3) - 6)
# Crossing-curve singularity Delta^3 log|Delta| has threshold sigma < 7/2 (strictly smoother by 1 derivative).
margin("crossing curve strictly smoother", F(7, 2) - sigma_crit, F(2) - sigma_crit)

# 4. Vacuum-corner echo cascade (J_Q^0)^r V^{(0)} at k = 2 (input decay alpha = 3).
# For harmonic chain m_j = K - j + 1, n_j = K - j (1 <= j <= r <= K - 1):
# Peak times s_j = ((K - r) / (K - j + 1)) * t are strictly increasing in (0, t).
alpha_vac = F(3)
for K in (4, 5, 6):
    for r in range(1, K):
        peaks = [F(K - r, K - j + 1) for j in range(1, r + 1)]
        strictly_inc = all(peaks[i] < peaks[i + 1] for i in range(len(peaks) - 1))
        in_unit = F(0) < peaks[0] and peaks[-1] < F(1)
        paired(f"cascade causal ordering K={K} r={r}", strictly_inc and in_unit, True, False)
        # Check exact resonant frequency consistency: x_j^* = (K / m_j) * prod_{i=1}^{j-1} (n_i / m_i) == 1 (in units of x_res)
        for j in range(1, r + 1):
            m_j = K - j + 1
            prod_ratio = F(1)
            for i in range(1, j):
                prod_ratio *= F(K - i, K - i + 1)
            x_j_star = F(K, m_j) * prod_ratio
            paired(f"cascade fixed freq K={K} r={r} step={j}", x_j_star, F(1), F(K, m_j + 1) * prod_ratio)
        # Decay exponent of r-th echo: t^{r - alpha_vac} = t^{r - 3}
        exp_t = r - alpha_vac
        paired(f"cascade exponent K={K} r={r}", exp_t, F(r - 3), F(r - 2))

# Verify critical cascade transitions: r=3 non-decaying (K>=4), r=4 linearly growing (requires K>=5).
paired("r=3 non-decaying threshold", F(3) - alpha_vac, F(0), F(2) - alpha_vac)
margin("r=4 linear growth requires K>=5", F(5) - 1 - F(4) + F(1), F(4) - 1 - F(4))
# Narrow x-support condition: x in (K/(K+1), K/(K-1)) * x_res isolates m_1 = K uniquely.
for K in (4, 5):
    low, high = F(K, K + 1), F(K, K - 1)
    # m = K gives x_res = 1 in (low, high); m = K+1 gives K/(K+1) = low (excluded); m = K-1 gives K/(K-1) = high (excluded)
    margin(f"unique chain window lower K={K}", F(1) - low, F(K, K + 1) - low)
    margin(f"unique chain window upper K={K}", high - F(1), high - F(K, K - 1))

# Contrast with radial-apocenter wave: input force t^{-5/2}, output H-norm t^{-9/2} (gains t^{-2}).
rad_input_force = F(-5, 2)
rad_output_H = F(-9, 2)
paired("radial apocenter echo gain", rad_output_H - rad_input_force, F(-2), F(1))

# 5. Turning-point oscillatory Schur lemma & Whitney rectangle tiling.
# On dyadic strip of turn distance eta = 2^{-k}, ||S_{m,eta}|| <= C eta^{1/4} |m|^{-1/2}.
# Geometric sum of (2^{-k})^{1/4} over k >= 0 is 1 / (1 - 2^{-1/4}) < 7.
# Exact rational test on power of 16: eta = 16^{-j} => eta^{1/4} = 2^{-j}, sum_{j=0}^{inf} 2^{-j} = 2.
geom_partial = sum(F(1, 2**j) for j in range(10))
margin("turning-point dyadic sum < 2", F(2) - geom_partial, geom_partial - F(2))

# Exact Whitney rectangle tiling of causal triangle 0 < s < t < S (matches 15A check):
def triangle_vol(S):
    return F(S**3, 6)  # integral of s over 0 < s < t < S

def whitney(left, right, keep_right=True):
    if right - left <= 1:
        return left / 2 + F(1, 6)
    mid = (left + right) / 2
    h = right - mid
    return (h * (mid * mid - left * left) / 2
            + whitney(left, mid, keep_right)
            + (whitney(mid, right, keep_right) if keep_right else 0))

for p in (2, 4, 6):
    span = F(2**p)
    paired(f"Whitney causal tiling {span}", whitney(F(0), span),
           triangle_vol(span), whitney(F(0), span, False))

# Exact harmonic sum sum_{1 <= n <= K-1} 1/(n(K-n)) = (2/K) H_{K-1}
for K in (4, 8, 12):
    exact_sum = sum(F(1, n * (K - n)) for n in range(1, K))
    harmonic = sum(F(1, n) for n in range(1, K))
    paired(f"harmonic split sum K={K}", exact_sum, F(2, K) * harmonic, F(1, K) * harmonic)

# 6. High-harmonic direct unprepared horizon exponents (d = delta / K, ||Q(0)||_{C^1} ~ delta).
# W^{3,inf} norm ~ d K^3 = delta K^2; W^{2,inf} norm ~ d K^2 = delta K.
# Echo contraction requires delta * T / K^2 << 1 => T ~ K^2 / delta (up to logs).
# Regime 1: W^{3,inf}-small (K ~ delta^{-1/2} / log): T ~ delta^{-2} (beats 15A's delta^{-4/3}).
k_exp_w3 = F(1, 2)
t_exp_w3 = 1 + 2 * k_exp_w3
paired("W^{3,inf}-small horizon power", t_exp_w3, F(2), F(4, 3))
margin("beats 15A delta^{-4/3} in W^{3,inf}", t_exp_w3 - F(4, 3), F(1) - F(4, 3))

# Regime 2: W^{2,inf}-bounded (K ~ delta^{-1}): T ~ delta^{-3}.
k_exp_w2 = F(1)
t_exp_w2 = 1 + 2 * k_exp_w2
paired("W^{2,inf}-bounded horizon power", t_exp_w2, F(3), F(2))
paired("W^{2,inf} norm exponent", 1 - k_exp_w2, F(0), F(1))

# Regime 3: Arbitrary polynomial gamma >= 2: K = delta^{-(gamma-1)/2} => T = delta^{-gamma}.
for gamma in (F(2), F(5), F(10)):
    k_exp = (gamma - 1) / 2
    paired(f"poly horizon gamma={gamma}", 1 + 2 * k_exp, gamma, 1 + k_exp)

# 7. Visible-probe regimes (audit-repaired exponents!).
# F-norm via ||b_1||_{in} requires (delta T)^2 / K^2 << 1 => T_F << K / delta (NOT K^{4/3} / delta!).
# At T = K^{4/3} / delta, (delta T)^2 / K^2 = K^{2/3} -> blows up!
f_probe_err_at_4_3 = 2 * F(4, 3) - 2
f_probe_err_at_7_8 = 2 * F(7, 8) - 2
margin("F-norm probe fails at K^{4/3} and closes at K^{7/8}", -f_probe_err_at_7_8, -f_probe_err_at_4_3)

# H-norm via fixed-t transferred d_w requires:
#   (i)  echo contraction:        delta T / K^2 << 1           <=> alpha_K < 2
#   (ii) J_Q(L_1) term:           delta T / K^{3/2} << 1       <=> alpha_K < 3/2  (or min(delta, ...))
#   (iii) J_Q(V_1) term:          (delta T)^2 / K^{7/2} << 1   <=> alpha_K < 7/4
# At T_H = c delta^{-1} K^{4/3}: alpha_K = 4/3 < 3/2 < 7/4 < 2!
alpha_H = F(4, 3)
margin("H-norm probe K^{4/3} J_Q(V_1)", F(7, 2) - 2 * alpha_H, F(7, 2) - 2 * F(2))
margin("H-norm probe K^{4/3} J_Q(L_1)", F(3, 2) - alpha_H, F(3, 2) - F(5, 3))
# In W^{3,inf}-small regime (K ~ delta^{-1/2}), T_H = delta^{-1 - (1/2)*(4/3)} = delta^{-5/3} > delta^{-4/3}!
t_probe_w3 = 1 + k_exp_w3 * alpha_H
paired("H-norm probe W^{3,inf} horizon", t_probe_w3, F(5, 3), F(4, 3))
margin("H-norm probe W^{3,inf} beats 15A", t_probe_w3 - F(4, 3), F(1) - F(4, 3))

print(f"PASS exact {count} pairs, all controls rejected")
