# Independent blind referee audit: `recurrence/mode_stability_all_degrees/`

*Mode exclusion for two compact Lane–Emden stars: spectral gaps, resonant traces and large angular degrees*

- **Date:** 2026-12-17.
- **Auditor:** Claude Opus 5.5 (Claude Code), acting as the cross-model hostile referee.
- **Audited object:** `paper/main.tex` and `paper/main.pdf`, plus the Arb computer-assisted proof (CAP) in `verify/*_arb.py` and `verify/run_cap.py`.
- **Source (read-only, never written):** `.../recurrence/mode_stability_all_degrees/`.
- **Workspace:** `.../recurrence/independent_audit_mode_stability_20261217/`. All replays, mutants and independent code live under `scratch/`.
- **Toolchain:** Python 3.10.14, python-flint 0.9.0 (Arb), sympy 1.14.0, mpmath, scipy.

---

## 0. Bottom line (details in §9)

**No Fatal error and no Substantial Gap was found.**

**Every Arb certificate holds.** For k = 3/2 and k = 2 every Arb certificate that Theorem 1.1 uses was checked three ways:
- replayed bit-for-bit, at 160 bits, under `python3 -O`, and at 224 bits;
- passed 40 mutation and negative-control runs (14 radial, 26 textual);
- reproduced by an **independent Arb implementation written by the auditor**. It has its own Lane–Emden integrator and its own period quadrature, radial Schur/Sturm index, dipole count, Lemma 2.1 coverings, majorant, slope and twist coverings, and controls.

Every enclosure in the Theorem 1.1 table and the §4 inertia table is confirmed. The auditor's enclosures overlap the package's everywhere and are up to 10⁷ times tighter.

**The analysis holds.** I re-derived blind every identity and inequality used by Theorem 1.1, sympy-checking 23 core identities and all moment formulas. All are correct.

**Sharpest remaining gap:** Proposition 6.1 (the logarithmic integration by parts and dyadic summation behind the qualitative constants M and η). It is correct as far as I could check, but several uniformity claims are stated in one sentence each. This is a *Locally Repairable Gap* of exposition density, not of truth.

**Scope (acknowledged by the authors):** M and η are not explicit, so the bounded embedded region and the internal band thresholds remain open.

---

## 1. SHA-256 verification

Pinned digests, from the audit prompt:

| File | Pinned SHA-256 |
|---|---|
| `PACKAGE.sha256` | `eea25047410f7c9b5d38f9cddf7a2eda4bd287ba68604d9c188b0bc7730d9d0c` |
| `paper/main.tex` | `03e7e9bc9eadb350cf2b84d1ea36e90aef984fd30765824070aeea0088c31192` |
| `paper/main.pdf` | `7c9484a2b7444c0a54bb46b870c1c6e374840dab354dfd005b31e8b77ec2eff8` |

### 1.1 Start of audit

The check ran on the read-only source before anything else, including the snapshot copy:
- All three digests above matched.
- `shasum -a 256 -c PACKAGE.sha256` reported **22/22 OK**.

The snapshot `scratch/snapshot/` was then copied with timestamps preserved, and re-verified at 22/22 OK.

### 1.2 End of audit

The final check ran after this report was written; the raw output is in §10.

**Result: identical. All three pinned digests match and 22/22 PACKAGE entries are OK.**

**Integrity of the source:**
- No file under `mode_stability_all_degrees/` is newer than its own `PACKAGE.sha256` (mtime 2026-12-17 11:40:04 local, before the audit began).
- No `__pycache__` or `.pyc` file exists in the source.
- Git, GitHub and the registries were not touched.

---

## 2. Verdict table

**Categories:**
- **F** = Fatal.
- **SG** = Substantial Gap.
- **LRG** = Locally Repairable Gap.
- **FS** = Formula/Sign Slip.
- **ES** = Exposition/Scope.
- **✓** = verified, no defect.

**Evidence codes:**
- **B** = blind first-principles derivation.
- **Sy** = sympy identity check.
- **R** = bit-identical replay of the package CAP.
- **I** = auditor's independent Arb re-implementation.
- **M** = mutation or negative control behaved correctly.
- **N** = float numerics (blind phase).

| # | Result | Verdict | Evidence | Note |
|---|---|---|---|---|
| 1 | **Theorem 1.1** (k=3/2, 2; gaps, edges, closed frequency sets, ℓ+ω≤M, ω≥w_ℓ+η, finite radial multiplicity) | ✓ / **ES** | all below | Holds as stated. M and η are non-explicit and the bounded embedded region is open; both are acknowledged in the abstract, after Thm 1.1 and in §8. |
| 2 | Thm 1.1 table: w₀, w₁ enclosures and edge norms 0.95 and 0.80 | ✓ | R, I, N | Auditor's values: w₀ = 0.21267201348(±5e-12) and 0.12872553263(±5e-12); w₁ = 0.0384615997820208 and 0.0109532376229812. |
| 3 | §1 conventions: σ=1 is gravity; trace form (8), field form (9); measure 8π²𝔴LT dE dL; time reversal | ✓ / **ES** | B | "Paired multiplier ν²/(ν²−ω²) when summed over both signs": the literal sum is 2ν²/(ν²−ω²), with the factor 2 absorbed by counting pairs once. Wording only. |
| 4 | §2 regularity: D₂ factorization, (advance), Jacobian ≍ b²−a², C² on the closed region, W ∈ C⁵ up to R² | ✓ | B | Central corner checked separately: (σ=a²+b², (b²−a²)²) ↦ (h, λ) is regular there (determinant 72 in the harmonic-quartic limit). |
| 5 | **Lemma 2.1** (T_λ<0, T_h<0, longest period T(0,0)), for k = 1.01, 3/2, 2 | ✓ | B, Sy, R, I, M, N | Z and (Z/H^{5/3})′ identity, unimodality logic and the k=2 split logic all verified. Single S sign change: blind zeros 4.30669, 4.85364, 5.63873. Comparison cells 74/186/38801 reproduced *exactly* by independent code. |
| 6 | (eq:g), 𝓑 = −∂_h log g₀ > 0, and 𝓑 ≥ 1/(0.32+2h) | ✓ | B, Sy, R, I, M | Independent slope cover: 898 and 490 boxes (package 892 and 490). The k=3/2 margin is real (blind min 𝓑·(0.32+2h) = 1.1008); the slope 0.29 mutant fails. |
| 7 | (eq:twist) with the z-cap at h=0 | ✓ (thin margin) | B, Sy, R, I, M, N | Independent cover: 101899 and 267727 boxes (package 101896 and 267727). Margin ≈ 1.6e-3 (k=3/2) and 2.7e-4 (k=2). See issue I-5. |
| 8 | **Lemma 2.2** (invertible frequency map, δ minimum at (0, L_c(0)), (dip)) | ✓ | B, N | Determinant formula, Δ_L>0, the δ_L<0 argument via F′+Lδg₀′ and the h-integration of 𝓑 verified. Blind min δ/(w₁√(1+h/0.16)) = 1.00023 and 1.00053. |
| 9 | §2.3 bands (all ℓ) | ✓ | B, R, I | Q<4/3 and P_c<P_*/2 at C hold (Q = 1.19667, 1.08718). All overlap inequalities checked. |
| 10 | **Proposition 3.1** (V_ω kernel, S₀, K₀[V,ψ]=∫r³ρψ′, virial identity, residual 3ω²−ρ) | ✓ | B, Sy | Exterior flux zero since ∫g = 0. The degree-one remark after the proof is also correct. |
| 11 | (eq:major) ν²/(ν²−w₀²) ≤ 1+0.12/h | ✓ | B, Sy, R, I, M, N | Mean-of-A representation, e_b monotonicity (Lyapunov derivative (5−p)…), covariance step and outer and inner checks verified. Independent e_* = 2.5653 and 2.7158. Claimed only for the benchmarks; for k=1.01 the outer condition genuinely fails (independent run), and the package skips it. |
| 12 | (eq:square) completion of the square; (eq:mom) moments | ✓ | B, Sy | The f_*, D_*, D_** algebra and the u = rψ reduction with the exterior term R\|ψ(R)\|² are verified. |
| 13 | Schur/Haynsworth criterion i₋(𝓢)=i₋(𝓛) ⇒ the form ≥ 0; Sturm count of u_H′ zeros | ✓ / **ES** | B, R, I, M | Inertia identity i₋(form) = i₋(𝓛) − i₋(𝓢) re-derived. The hypothesis sup m₀/τ < 10 is not machine-checked in the package (true, max 5.69); see I-4. |
| 14 | §4 inertia table (k=1.01 static; k=3/2 static and edge; k=2 edge) | ✓ | R, I, M | Independent Arb gives the same Sturm and Schur counts in every row and u_H′(R) inside the package balls. τ just below the Galerkin optimum fails in both codes. |
| 15 | §4.3 controls (lower): k=1.01 quotient > 1.015; k=3/2 with α=1.35 > 1.017; α·static < 1 | ✓ (tight) | B, Sy, R, I, M | Independent: 1.0156348481(±5e-11) and 1.0170971095(±3e-11). |
| 16 | §5 dipole: K₁ ≤ ∫r²m₀\|ψ\|² (ξ=0.16), ≤ 1 negative eigenvalue at 0.99, translation mode, σ=−1 by positivity | ✓ | B, Sy, R, I, M, N | Independent log-coordinate Sturm count (step 1/1024, left cut 1/32) passes at 0.99. λ₂ ≈ 0.941 and 0.730; τ = 0.94 and 0.73 fail as they should. |
| 17 | §5 ground-state identity; ℓ≥2 static norm < 1 | ✓ | B, Sy | |
| 18 | **Proposition 6.1** (compact continuous K_ℓ(ω); sup_ω‖K_ℓ‖→0 as ℓ→∞; →0 as \|ω\|→∞) | **LRG** | B | All estimates checked: (ibp) structure, boundary fluxes, (parse), (velocity), (weights) exponents 27/35, 6/35, 24/35, central-corner bound, Hölder chain giving N^{−1/4}log²N, block cost N^{−1/8}log N. Several uniformity claims are one-sentence assertions; see I-1. **Sharpest remaining gap.** |
| 19 | Deduction of η and M (after Prop 6.1) | ✓ | B | Uses norm continuity, ‖K₀(w₀)‖ ≤ 0.95 / 0.80, top dipole eigenvalue > 1 with λ₂ ≤ 0.99, and ‖K_ℓ(0)‖ < 1 for ℓ≥2. |
| 20 | §7 finiteness of the radial point spectrum | ✓ | B | Metric coercivity via ‖K₀(0)‖<1; \|ψ′\| ≲ r^{−1/2}; ∂_u f bound; both L^{1+ε} bounds, including (2−q)(1+ε)<2; Vitali. |
| 21 | App. A.1 profile and curvature claims (start enclosure, tube, tail, S polynomial, transition intervals) | ✓ | B, Sy, R, I, M | Start enclosure derived: w/r ∈ 1−r²/6+[0, pr⁴/120], v ∈ 1−r²/2+[0, pr⁴/24], both inside the stated ±r⁴ balls. 16s²y²S/(Aρ) = F(t,u,y) is an exact identity (sympy). |
| 22 | App. A.2 two-variable tests (six moments, corner monotonicity, near-diagonal hull) | ✓ | B, Sy, R, I | (−1)^i H^{(i)} ≥ 0 for i ≤ 3 holds for p ≥ 3; the same signs justify the near-diagonal endpoint hull. |
| 23 | App. A.3 index computations (Taylor/tube scheme, Neumann solution, pivots) | ✓ / **ES** | R, I, M | See I-4. |
| 24 | §8 diagnostics and toy (`diagnostic.py`, `controls.py`) | ✓ (not proof-bearing) | R | Bit-identical replay. |
| C1 | **`profile_arb.py`** | ✓ | R, I, M | Containment against the independent integrator: 0 overlap failures in 3×399×2 point pairs plus R and C; \|mid difference\| ≤ 3.6e-23. |
| C2 | **`period_arb.py`** | ✓ | R, I, M | T_R ball ±4e-4 (crude but sufficient); independent T(0,0) = 29.544015709 and 48.810715160 (±7e-10). |
| C3 | **`radial_arb.py`** | ✓ / **ES** (I-4) | R, I, M | |
| C4 | **`dipole_arb.py`** (slope and dipole) | ✓ | R, I, M | |
| C5 | **`twist_arb.py`** | ✓ (fragile, I-5) | R, I, M | |
| C6 | **`run_cap.py`** (driver logic, control margin) | ✓ | R, M | Exactly one logic path. The k=101 path runs static, lower and α·static<1 only; the benchmarks run everything. |

**No result is in category F, SG or FS.**

---

## 3. Independent mathematics (blind phase, then cross-checked)

The blind phase closed at **2026-12-17T17:48:31Z** (`scratch/BLIND_PHASE_CLOSED_AT.txt`). Until then only `paper/main.tex` had been read, and independent float64 numerics had been written in `scratch/independent/`. `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md` and `verify/*.py` were opened only afterwards.

### 3.1 Conventions, measure, response forms
- **Sign.** For the force −∇(U_*+Ψ), linearization gives ∇Ψ·∇_v G = −𝔴DΨ. With the e^{−iωt} convention, gravity is σ=+1.
- **Measure.** dx dv = r²dr dx̂ dv_r v_⊥dv_⊥ dβ with v_⊥ = L/r and two radial branches dr/|v_r|. This gives 8π²LT dE dL times a probability measure.
- **Angular weights.** γ_ℓj = 4π|Y_ℓj(π/2,0)|²/(2ℓ+1) by Schur orthogonality. They are positive on the allowed parity and sum to 1.
- **Response forms.**
  - Transport gives g_{nj} = −σ𝔴 iν f_{nj}/(i(ν−ω)). This yields (8) for ‖g‖²_{L²(1/𝔴)} and (9) after Poisson integration by parts.
  - Time reversal (n,j)→(−n,−j) with θ↦2π−θ preserves |f| and γ.
  - The pair sum is ν/(ν−ω)+ν/(ν+ω) = 2ν²/(ν²−ω²), positive and increasing in ω² on the gaps (the wording point in row 3).

### 3.2 Proposition 3.1
- **Kernel.** (D²+ω²)(r²/2) = |v|² + x·∇y·… With E = |v|²/2 − y this rearranges to V_ω + 2h = −(D²+ω²)r²/2, so f_n(V_ω) = (ν²−ω²)(r²)^_n/2 vanishes at every resonance.
- **Paired form.** It turns V_ω into −D²r²/2. The weighted velocity integral is 4π∫𝔴D²(r²/2)dv = py^{p−1}r²A − 3ρ = S₀ = −r^{−2}(r³ρ)′, using 4π∫𝔴v_i²dv = ρ.
- **Consequences.** K₀[V,ψ] = ∫r³ρψ′. The exterior flux vanishes because ∫g dv dx = 0 (∫(D−iω)g = −iω∫g = −σ∫𝔴DΨ = 0). Hence ∫r³(A−ω²)ψ′ = 0.
- **Residual.** −ΔV_ω − S₀ = 3ω² − ρ (sympy). This is not identically zero, so V_ω is not a field solution: the "joint trace kernel is not injective" claim is correct.

### 3.3 Lemma 2.1 (period monotonicity)
- **Divided differences.** The time integral in θ with X = √(B−λ) sinθ and g₀′ = 2G₁ shows that T increases in B−λ iff G₁(right root) > G₁(left root).
- **Identities (sympy).** Z = d⁴(G₁)_s = 6VH² − 2VdH′ − 3d²H and (Z/H^{5/3})′ = 2VdS/(3H^{8/3}).
- **Sign of S.** Vd has the sign of s−c, so a single + → − sign change of S beyond C² makes G₁ increasing on [0, c] and unimodal on [c, R²]. Hence G₁(R²) > G₁(c) suffices. The removable value is G₁(c) = −H′(c)/(3H(c)²).
- **The k=2 split.** If the right root r₊ > r_b then r₋²(y(r₋)−h) = r₊²(y(r₊)−h) < r_b²(y(r_b)−h) < r_a²(y(r_a)−h). The last step uses r_a²y_a > r_b²y_b and r_a < r_b. So r₋ < r_a, and G₁(left) < G₁(r_a²) < G₁(R²) and G₁(r_b²). The logic is complete.
- **Blind float results** (before reading code):
  - The k=2 comparison G₁(R²) > G₁(c) fails above √c ≈ 4.45, which independently rediscovers the need for the split.
  - The split margins are r_a²y(r_a) − r_b²y(r_b) = 2.74e-3 and min G₁(R²) − G₁(r_a²) = 2.49e-2.
- **𝓑 and T_h.** At fixed X, s_h = −2(s−c)/d, which gives 𝓑 = 2(d − (s−c)H(s))/d² > 0. With B_h = −2c this gives T_h < 0.

### 3.4 Lemma 2.2 and (dip)
- **Derivatives.** J_E = T and J_L = −Δ. The substitution tan t = (L/√B) tanθ gives ∂_L X. From these Δ_L = −∫XF′/(B−λ) and T_L = −L∫Xg₀′/(B−λ) (B).
- **Concavity.** F′ = −4AN + 2UG₁ and ½(F′)_s = −2A_sN − 3AG₁ + U(G₁)_s (sympy). So (twist) gives F concave and Δ_L > 0.
- **Determinant.** −2π(T_EΔ_L + T_L²)/T³ ≠ 0.
- **Cap at h=0.** Lδ ≤ √Bπ/T_circ = C²√(A(C)(A(C)+ρ(C)))/2 = 0.30479 (k=3/2) and 0.20421 (k=2).
- **Integration in h.** −∂_h log T ≥ 1/(0.32+2h) gives T(0,L)/T(h,L) ≥ √(1+h/0.16). With Δ_h ≤ 0 this yields δ(h,L) ≥ w₁√(1+h/0.16).

### 3.5 Bands
All stated overlaps were checked with the certified Q and P_c:
- Q P_c = 0.2340 < P_* = 0.5774.
- (2Q−1)P_c = 0.2725 < P_*.
- Q < 4/3 for the (−1,2)/(2,−2) overlap.
- 2Q − 3 < 0 for (2,−3).

### 3.6 Majorant (eq:major)
- **Mean representation.** M_b is the r dr-mean of A on [bz, b].
- **The e_b identity.** −∂_{log b} log M_b = e_b(z).
- **Monotonicity.** d log q/d log r = t − 1 + q. The derivative of r³((y′)²/2 + y^{p+1}/(p+1)) + r²yy′/2 is (5−p)r²y^{p+1}/(2(p+1)) (sympy). Hence ρ(ru)/ρ(r) increases in r and e_b increases in both arguments.
- **Covariance step and outer bound.** (R/b)^{e_*} − 1 ≥ e_*(R/b − 1) ≥ y(b)/0.12, using r³A(r) ≤ R³A(R) and y(b) ≤ R²A(R)(R/b − 1). Verified.
- **Inner rectangles.** These need monotonicity of M_b in θ. It follows because Y(s) = y(√s) is convex in s, so the chord slope is monotone.

### 3.7 Completion of the square, Schur complement, Sturm count
- **The square.** (eq:square) follows from (major) applied to ψ − βV, invariant-polynomial subtraction (Parseval) and Prop 3.1 for the cross term.
- **Moments.** (eq:mom) follows from h = y − |v|²/2 and the beta integral (sympy).
- **Field energy.** With u = rψ the interior energy plus the least exterior energy is ∫₀^R|u′|² (the exterior contributes Rψ(R)²). The natural condition is u′(R) = 0.
- **Inertia.** Minimizing over (a, β) gives the form 𝓠 = 𝓛 + 𝓕D₀⁻¹𝓕*. The block matrix [[𝓛, 𝓕], [𝓕*, −D₀]] gives i₋(𝓠) = i₋(𝓛) + i₊(𝓢) − m = i₋(𝓛) − i₋(𝓢), with 𝓢 invertible. So i₋(𝓢) = i₋(𝓛) and D₀ > 0 give 𝓠 ≥ 0, i.e. edge norm ≤ τ.
- **Sturm count.** A Neumann–Dirichlet subinterval has length ≥ π/(2√10) when sup m₀/τ < 10. This holds:

  | Test | m₀(y=1)/τ |
  |---|---|
  | k=3/2 edge | 4.44/0.95 = 4.67 |
  | k=2 edge | 4.55/0.80 = 5.69 |
  | k=3/2 static | 4.11 |
  | k=1.01 static | 2.61 |

### 3.8 Controls (lower)
- **Phase test.** q(h)V maps under the paired multiplier to q(−D²r²/2).
- **Moments.** ⟨h^i⟩ = y^i(k)_i/(p+1)_i, and −r^{−2}(r³ρ⟨h^i⟩)′ is the velocity integral (sympy).
- **Crossing.** Cauchy–Schwarz in the positive phase form gives (lower). α·static < 1 together with α‖K₀(w₀)‖ > 1 forces a crossing.
- **What the controls show.** The method detects genuine crossings: k = 1.01 has a radial mode in its gap, and k = 3/2 has one at α = 1.35.

### 3.9 Dipole
- **Bound.** |ν| ≥ δ ≥ w₁√(1+h/0.16) and ω ≤ w₁ give ν²/(ν²−ω²) ≤ 1 + 0.16/h. Parseval then gives K₁ ≤ ∫r²m₀|ψ|² with ξ = 0.16.
- **Log coordinates.** With x = log r and u = √r ψ, 𝒟₁ = ∫|u′|² + (9/4)|u|² (cross term exact), and the potential is r²m₀.
- **Comparison potential.** It is smaller: it uses b² and m₀(y(a)).
- **Exterior.** u(u′ + 3u/2) > 0 at the last node rules out further zeros.
- **Eigenvalues.** At ω = 0, translation −y′ has eigenvalue exactly 1 (ground-state identity, sympy). Its Rayleigh quotient increases strictly for ω > 0, so the top eigenvalue is > 1 while λ₂ ≤ 0.99, and 1 is never attained.

### 3.10 Proposition 6.1
Steps verified:
- **Multiplier.** ν/(ν−ω) = 1 + (ω/m′)Y log|ζ| with Yζ = 1, and |ω/m′| ≤ C₀ in the log range.
- **Integration by parts and boundaries.** The weight 𝔴LT vanishes at L = 0 and at h = 0 (q = k−1 > 0). f_{nj} = 0 on circles for n ≠ 0; for n = 0, Y is tangent there.
- **(parse).** The j-correction is |j||ψ| ≤ rQ^{1/2}, and the radial speed is O(b).
- **(velocity).** max_{s∈[a²,b²]} (s−a²)(b²−s)/s = (b−a)² at s = ab, so |v_r| ≤ C(b−a). Also |v_⊥ − r√A(r)| ≲ b − a via A(r) = W[0,r²,r²] and |ab/r − r| ≤ b − a. The 2-D velocity integral of 1/(|v_r| + |v_⊥ − c|) is bounded.
- **(weights).** Exponents h^{−27/35} (q = 1/2), L^{−6/35} and (E−E_c)^{−24/35}. At the central corner, b^{51/35}, t^{−6/35} and (1−t)^{−13/35} are all integrable.
- **Hölder and blocks.** (∫P_N)^{1/8}(∫W_b^{8/7}P_NZ_N^{16/7})^{7/8} with ‖Z_N‖_{L^s} ≲ log N from the sublevel union bound gives N^{−1/4}log²N. Cauchy–Schwarz with (velocity) gives N^{−1/8}log N per block, and the dyadic sum tends to 0 as ℓ → ∞.
- **High frequency.** For fixed ℓ and |ω| → ∞: the low blocks have multiplier O(|ν|/|ω|) and the high blocks are uniformly small.

The assertions that are true but under-argued are listed in I-1.

### 3.11 §7 finiteness
- **Coercivity.** The metric I + σP is coercive on the radial nonzero-mode subspace by ‖K₀(0)‖ < 1, so the orthonormal sequence is weakly null.
- **Derivative bounds.** |ψ′| ≲ r^{−1/2} from r²ψ′ = 4π∫r′²δρ and Cauchy–Schwarz. The u-derivative is bounded by L^{−1/4}(z−u)^{−1/2}.
- **Both regimes.** The e < t < z regime uses the vanishing trace and the bound integrated from t. The t < e regime uses the change L → e with e′ ≳ L and (2−q)(1+ε) < 2.
- **Conclusion.** Vitali's theorem gives phase norm → 0, a contradiction.

### 3.12 Regularity at R
ρ = y^p with y ~ (R−r): W is C⁵ up to R² from the left for p = 3.5 and analytic for p = 3. This is enough for C² of T and Δ in the nodes. The vacuum continuation enters only through the closed-interval enclosures.

---

## 4. CAP code audit, module by module (package code)

**General:**
- There are **no `assert` statements**; all checks raise through `check()`, so `-O` cannot strip them, and the `-O` replay is bit-identical.
- The only `float()` is the mesh lookup in `profile_arb.raw`, followed by an explicit Arb containment check.
- `arb(0, ball)` uses `.upper()` of the ball radius (outward).
- `ctx.prec ≥ 128` is enforced.
- Every bisection has a depth limit (40) and fails on exhaustion.

**`profile_arb.py`:**
- Taylor order 16 with the degree-17 jet remainder evaluated on the a-priori tube (hull, w + [−l,l](v+[−1,1])). The tube is validated by l·sup ry^p < 1.
- Tail: concavity of w gives R ≤ r − w/v, and v(R) ≥ v − 12y^p(−w/v). Matches the text.
- `raw()` evaluates intervals at their endpoints using the monotonicity of y and v (and A).
- Clamp `max(x.lower(), 0)`: never reached on the current call paths. A mutant without it passes the full k = 150 run.
- `certify()`: Q < 4/3, A(C) < 1/12; then S > 0, then a decreasing log-derivative, then S < 0, with the transition intervals as in the appendix.
- The k = 2 split radii are ball midpoints of 4.45, 4.23 and 5.55. The cap inequality a²y(a) > lo²y(lo) is checked.

**`period_arb.py`:**
- Rectangle bounds on T_b rely on proven θ-monotonicity.
- e_* is a 16-left-endpoint lower sum (valid because e_b increases in z).
- E > 1 and R²A(R) < 0.12E are checked.
- 48 inner cells use T at the upper radius and y at the lower.

**`radial_arb.py`:**
- First cell [0, 2⁻¹⁵], then interior cells of length ≤ 1/64 with order-6 Taylor and order-7 tube remainders, then the last cell to R.
- Neumann solution u_j − u_H u_j′(R)/u_H′(R).
- Unpivoted elimination with sign-certified pivots.
- Endpoint sign changes of u_H′ are counted.
- **The sup m₀/τ < 10 hypothesis is not coded (I-4).**

**`dipole_arb.py`:**
- `slope`: corner-monotone check (−2b₀)(0.32 − W′(c)) > a₀² on a 2¹⁸ dyadic grid, with the near-diagonal hull when |s−c| < 10⁻⁵.
- `dipole`: piecewise-constant comparison potential, exact cosh/cos transfer, angle < π per step, a single sign change and the exterior condition.

**`twist_arb.py`:**
- M = 2¹⁷ grid with explicit C-row containment.
- Six moments at the two ordered corners; near-diagonal hull when |s−c| < 10⁻⁴, justified by the same H^{(i)} signs.
- A box is skipped only if U is certified < 0. U is enlarged by [0, cap] only for boxes whose upper c-index is M (the row containing C²).

**`run_cap.py`:**
- k = 101: static, lower, α·static < 1.
- k = 150: static, lower (α = 1.35), α·static < 1, edge < 1, slope, dipole, twist.
- k = 200: edge, slope, dipole, twist.

Driver coverage matches every numerical hypothesis used by the paper.

**Appendix text vs code:** all stated parameters match.
- 2⁻¹⁸ start with ±r⁴ balls, max step 1/16, order 16.
- Period cells 32768/128/48/16.
- Radial mesh 1/64.
- Slope grid 2¹⁸, twist grid 2¹⁷.
- Dipole left cut 1/16 and step 1/512.
- Cell counts 261/308/364 and 74/186/38801, box counts 101896/267727 and 892/490.

---

## 5. Independent Arb re-implementation (auditor's code)

**Code:** `scratch/independent/indep_arb_profile.py`, `indep_checks.py`, `indep_lemmas.py` and `cross_containment.py`. Full log: `scratch/independent/INDEPENDENT_SUITE.out` (final code state, 2026-12-17T18:19–18:21Z).

**Design differences from the package:**
- **Profile:** Picard-iterated Taylor series of order 20 on `arb_series`; a different tube; a 2⁻⁴⁰ start with self-derived bounds; step ≤ min(1/32, r/32, y/|y′|/32).
- **Period:** Taylor-integrated, with an analytic surface tail.
- **Radial:** generic linear-ODE Taylor/tube scheme of order 8, with the sup m₀/τ < 10 check coded.
- **Dipole:** step 1/1024 and left cut 1/32.
- **Lemma 2.1:** different transition brackets.
- **Majorant:** 64 cells × 160 θ-rectangles.
- **Coverings:** own moment and shape code.

| Quantity | Package (cap.log) | Auditor (independent Arb) |
|---|---|---|
| R, k=3/2 | 6.896848619376960375 ±5.5e-19 | 6.8968486193769603754545282 ±4.7e-26 |
| R, k=2 | 9.535805344244850444 ±3.6e-19 | 9.535805344244850444104743 ±5.3e-25 |
| R, k=1.01 | 5.3797123084050928662 ±7.2e-20 | 5.3797123084050928661698045 ±1.2e-26 |
| C, k=3/2 / k=2 / k=1.01 | 3.64958693635 / 4.87846046991 / 2.97717008559 (±8e-12) | 3.64958693635498878 / 4.87846046991127029 / 2.97717008558858802 |
| Q(C), k=3/2 / k=2 / k=1.01 | 1.19667233683 / 1.08718086392 / 1.32877004769 | 1.196672336830187 / 1.087180863920618 / 1.328770047689506 |
| T(0,0), k=3/2 / k=2 / k=1.01 | 29.544 ±3.9e-4 / 48.81 ±1.4e-3 / 19.987 ±2.6e-4 | 29.544015709 / 48.810715160 / 19.986964269 (±7e-10) |
| w₀, k=3/2 / k=2 | 0.21267 ±4.7e-6 / 0.12873 ±6.3e-6 | 0.21267201348 / 0.12872553263 (±5e-12), **inside (0.2126,0.2128) and (0.1286,0.1289)** |
| w₁, k=3/2 / k=2 | 0.038461599782 / 0.010953237623 | 0.0384615997820208 / 0.0109532376229812, **inside (0.03846,0.03847) and (0.01095,0.01096)** |
| Lemma 2.1 S cover (pos/dec/neg) | 261, 308, 364 cells (brackets 4.20–4.50, 4.70–5.10, 5.55–5.80) | 249/2/7 (4.25–4.40), 286/2/13 (4.80–4.95), 325/2/28 (5.60–5.70): **PASS** |
| G₁ comparison cells | 74 / 186 / 38801 | 74 / 186 / 38801: **PASS, identical counts** |
| Majorant e_*, k=3/2 / k=2 | 2.5653467664966 / 2.7158082471982 | 2.5653467664966 / 2.7158082471982, plus 64 inner cells: **PASS** |
| Majorant, k=1.01 | not run (not claimed) | outer check fails (e_* = 2.3509): consistent with the claim's scope |
| Slope (g) boxes | 892 / 490 | 898 / 490: **PASS** |
| Twist boxes | 101896 / 267727 | 101899 / 267727: **PASS** |
| Radial k=1.01 static τ=.96, m=1 | u_H′(R) = −0.368709 ±3.3e-7; index 1; Schur⁻ 1 | −0.36870890 ±5e-9; Sturm 1; D₀⁻ 0; Schur⁻ 1: **PASS** |
| Radial k=3/2 static τ=.73, m=2 | 0.061272 ±7.8e-7; 2; 2 | 0.06127184 ±6e-9; 2; 0; 2: **PASS** |
| Radial k=3/2 edge τ=.95, m=3 | 0.42693 ±5.8e-6; 2; 2 | 0.4269334 ±4e-8; 2; 0; 2: **PASS** |
| Radial k=2 edge τ=.80, m=1 | 0.33745 ±8.3e-6; 2; 2 | 0.3374493 ±3e-8; 2; 0; 2: **PASS** |
| Control k=1.01, q=1−2.2h+2.6h² | 1.0156 ±5.4e-5 > 1.015 | 1.0156348481 ±5.4e-11 > 1.015: **PASS** |
| Control k=3/2, α=1.35 | 1.0171 ±1.1e-5 > 1.017 | 1.0170971095 ±3.5e-11 > 1.017: **PASS** |
| Dipole, 0.99 | one zero; exterior OK | one zero; exterior OK (both stars): **PASS** |

**Profile containment cross-check** (`cross_containment.py`):
- y and A from both codes overlap at 3 × 399 radii.
- R and C overlap for all three stars.
- Maximum midpoint discrepancy is 3.6e-23. **0 failures.**

**Independent negative controls** (must fail, and do):

| Test | Result |
|---|---|
| Radial k=3/2 edge τ=.919 | FAIL: Schur⁻ 1 ≠ Sturm 2 |
| Radial k=2 edge τ=.676 | FAIL: Schur⁻ 1 ≠ Sturm 2 |
| Radial k=1.01 static τ=.881 | FAIL: Schur⁻ 0 ≠ Sturm 1 |
| Dipole τ=.94 (k=3/2) and τ=.73 (k=2) | FAIL: extra zero |
| k=1.01 majorant | FAIL (not claimed) |

**Blind float64 numerics** (before reading any code) agree with all of the above:
- R, C, Q, w₀, w₁ to ≥ 10 digits.
- The S zeros fall inside the certified transition intervals.
- FEM Galerkin optimal τ: 0.8822, 0.6111, 0.9194, 0.6770. All are below the claimed 0.96, 0.73, 0.95, 0.80, and above the failing mutant values.
- Dipole λ₂ = 0.9411 and 0.7303.
- Controls 1.01563 and 1.01710.

---

## 6. Mutation testing and negative controls (package code)

### 6.1 Radial (`scratch/mutants/mut_radial.py`, logs in `scratch/mutants/logs/`)
Drives the package's own `grid`/`cell`/`inertia`.

| Run | Expected | Result |
|---|---|---|
| Baseline 101 static .96/1; 150 static .73/2; 150 edge .95/3; 200 edge .80/1 | pass | **PASS** (all four) |
| τ just above the Galerkin optimum: 101s .884, 150s .613, 150e .921, 200e .679 | pass | **PASS** |
| τ just below the Galerkin optimum: 101s .881, 150s .610, 150e .919, 200e .676 | fail | **FAIL** (index mismatch; 150e .919 fails on an uncertain pivot) |
| 150 edge with m=2 at τ=.95 (FEM m=2 optimum .9592) | fail | **FAIL** |
| 150 edge τ=.7533 (below the lower control 1.017/1.35) | fail | **FAIL** |

### 6.2 Textual mutants (`scratch/mutants/text_mutants.py`, `logs/text_mutants.out`)
Each of the 26 mutants is a one-line edit of a copy of the package.

| Mutant | Result | Interpretation |
|---|---|---|
| dipole τ .95 (k=3/2) | PASS | λ₂ ≈ 0.941: slack exists |
| dipole τ .94 (k=3/2) | FAIL ✓ | check is live and sharp |
| dipole τ .74 (k=2) | PASS | λ₂ ≈ 0.730 |
| dipole τ .73 (k=2) | FAIL ✓ | |
| dipole ξ = .30 | FAIL ✓ | index check live |
| slope 0.32 → 0.29 (k=3/2) | FAIL ✓ | |
| slope 0.29 (k=2) | PASS | k=2 has more slack (my "expected fail" was wrong; not a package issue) |
| majorant c .12 → .10 (k=3/2) | FAIL ✓ | |
| majorant c .10 (k=2) | PASS | slack |
| majorant c .06 (k=2) | FAIL ✓ | |
| S positive-end 5.65 (k=2) | FAIL ✓ | fails exactly at the zero 5.63873 |
| S negative-start 5.62 (k=2) | FAIL ✓ | |
| S positive-end 4.86 (k=3/2) | FAIL ✓ | fails at 4.853636 |
| no split (k=2) | FAIL ✓ | fails at √c ≈ 4.5165: the split is necessary |
| split cap 4.23 → 4.40 | FAIL ✓ | |
| Q < 4/3 → Q < 1.08 | FAIL ✓ | Q = 1.0872 |
| twist cap ×50 | FAIL ✓ | the z-cap term is active |
| twist margin −2e-3 (k=3/2) | FAIL ✓ | margin is in (1e-3, 2e-3) |
| twist margin −1e-3 (k=3/2) | PASS | |
| twist margin −3e-4 (k=2) | FAIL ✓ | margin < 3e-4 |
| twist without the U<0 skip | PASS | inequality holds even where skipped (8.7M boxes) |
| no origin clamp | PASS | clamp is dead code on current paths |
| control α 1.35 → 1.30 | FAIL ✓ | |
| control target 1.015 → 1.0165 (k=1.01) | FAIL ✓ | |
| control q → 1 (k=1.01) | FAIL ✓ | the quadratic q is needed |
| static τ .73 → .75 (k=3/2) | FAIL ✓ | "static control margin": α·static ≥ 1 |

**Conclusion:** every certificate check is live (it fails under a perturbation that should break it) and none is vacuous. The three "PASS where I guessed FAIL" cases are explained by slack, not by defects.

---

## 7. Replay summary

| Replay | Result |
|---|---|
| `sh verify/reproduce.sh` in the snapshot | EXIT 0 in ≈17 s; `cap.log`, `controls.log` and `diagnostic.log` **byte-identical** to the pinned files |
| `python3 -O verify/run_cap.py` and `python3 -O verify/controls.py` | **byte-identical** to `cap.log` and `controls.log` |
| 224-bit replay of `run_cap.py` | **byte-identical** to the pinned `cap224.log` |
| sympy identities (`independent/sympy_identities.py`, `sympy_moments_only.py`) | all 23 core identities, the ⟨hⁱ⟩ identities and all moment formulas hold for k = 3/2, 2 and 1.01 (after fixing a normalization bug in *my* harness, not the paper) |

---

## 8. Issues

**I-1 [LRG], Proposition 6.1, one-line uniformity claims.** Each item below is true by my checks but asserted rather than proved:
- (a) |∇ζ| ≳ 1 with a bounded Hessian, uniformly in (n, j, ω), on the *closed* region including both corners. It follows from Lemma 2.2 and C² regularity. I checked the central-corner coordinates are regular: a²+b² = 6(1−h) and a²b² = 3λ in the harmonic-quartic limit. The paper does not spell this out.
- (b) The n = 0 tangent vector field near the circular side and its interpolation; the "small arcs about the corners have vanishing flux … by boundedness".
- (c) The sublevel bound |{|ζ|<t}| ≲ t up to the boundary ("coordinate lines cut the domain in intervals").
- (d) The origin of D_b^{−1} in W_b.

**Repair:** two short lemmas, (i) uniform C² and gradient bounds for ζ on the closed region and (ii) integration by parts with boundary and corner fluxes. No change to the statements is needed.

**I-2 [ES], non-quantitative M and η.** Theorem 1.1 is a partial stability result. The bounded embedded region (including internal band thresholds) is open, and finiteness plus a vanishing trace does not prove absence. This is stated honestly in the abstract, after Thm 1.1 and in §8.

**I-3 [ES], "paired multiplier ν²/(ν²−ω²) when summed over both signs".** The literal sum is 2ν²/(ν²−ω²). Say "averaged" or "per pair, counted once".

**I-4 [ES/CAP hygiene], sup m₀/τ < 10 not machine-checked.** The appendix's Sturm-count argument (at most one zero of u_H′ per cell) uses this hypothesis, but `radial_arb.py` does not check it. It holds with a wide margin (≤ 5.69) and is coded in my independent version. **Repair:** one `check(m0(y=1)/tau < 10)`.

**I-5 [robustness note, not a gap], thin twist margin and near-diagonal sensitivity.**
- (twist) holds with margin ≈ 1.6e-3 (k=3/2) and ≈ 2.7e-4 (k=2), located near s ≈ R², h = 0.
- Near the diagonal the divided-difference moments amplify profile errors roughly like l⁻⁴ at l ≈ 1e-4. An intermediate auditor run with y enclosures of radius ≈ 1e-20 (5× wider than the package's ≈ 2e-21) failed near s ≈ c ≈ 3.54. With the auditor's final 7e-28 enclosures the cover passes with 101899 boxes.
- The certificate is valid as run, but it would not survive a much coarser profile.
- **Suggestion:** report the minimum margin in `cap.log`, and/or use a Taylor-form near-diagonal moment branch.

**I-6 [ES, minor wording], Appendix A.1.** In "We intersect radius intervals with the nonnegative axis… So is A", the sentence order makes "So is A" ambiguous (it means A is nonincreasing). The origin clamp it describes is dead on the current call paths (§6.2).

No item is F, SG or FS.

---

## 9. Bottom-line verdict

**Do Theorem 1.1 and every Arb certificate hold for k = 3/2 and k = 2? Yes, to the standard of this audit.**

Every numerical hypothesis was replayed bit-identically, including at 224 bits and under `-O`, and was reproduced by an independent Arb implementation with different algorithms. Each hypothesis is listed with its use in §2:
- the Thm 1.1 table;
- the Lemma 2.1 coverings, including the k = 2 split;
- (g) and (twist);
- the majorant;
- the four inertia rows;
- the two crossing controls;
- the dipole index.

All negative controls fail where they must. The analytic chain was re-derived blind and holds. That chain runs from the virial identity through Lemmas 2.1–2.2, the bands, the square, the Schur/Sturm criterion and the dipole argument, then to Prop 6.1, the η/M deduction and §7.

**Single sharpest remaining gap:** Proposition 6.1, the qualitative large-degree and high-frequency cutoff. It is the only load-bearing step of Theorem 1.1 written at sketch density. Its uniform-in-(n, j, ω) gradient and Hessian bounds for ζ up to the corners, the n = 0 boundary vector field, the corner fluxes and the boundary sublevel bound are asserted in single sentences (I-1). I found no false step. It is a Locally Repairable Gap.

Beyond the proof, the research-level gap is the one the authors name: M and η are not explicit, so the bounded embedded region and the internal band thresholds remain open. The paper is a partial mode-stability result, not complete mode stability.

---

## 10. End-of-audit SHA-256 verification (raw output)

```
UTC 2026-12-17T18:28:52Z  cwd=recurrence/mode_stability_all_degrees (read-only source)
eea25047410f7c9b5d38f9cddf7a2eda4bd287ba68604d9c188b0bc7730d9d0c  PACKAGE.sha256
03e7e9bc9eadb350cf2b84d1ea36e90aef984fd30765824070aeea0088c31192  paper/main.tex
7c9484a2b7444c0a54bb46b870c1c6e374840dab354dfd005b31e8b77ec2eff8  paper/main.pdf
-- shasum -a 256 -c PACKAGE.sha256
HANDOFF.md: OK
STATUS.md: OK
milestone.local.json: OK
paper/main.pdf: OK
paper/main.tex: OK
verify/AUDIT.md: OK
verify/build_paper.sh: OK
verify/cap.log: OK
verify/cap224.log: OK
verify/controls.log: OK
verify/controls.py: OK
verify/diagnostic.log: OK
verify/diagnostic.py: OK
verify/dipole_arb.py: OK
verify/paper.log: OK
verify/period_arb.py: OK
verify/profile_arb.py: OK
verify/radial_arb.py: OK
verify/reproduce.sh: OK
verify/requirements.txt: OK
verify/run_cap.py: OK
verify/twist_arb.py: OK
OK count: 22 / 22 entries
```

All three pinned digests are unchanged and all 22 entries are OK: the source was not modified during the audit.

---

## Appendix: artifacts (all under `scratch/`)

- `BLIND_PHASE_CLOSED_AT.txt`: blind-phase timestamp and the blind float results.
- `snapshot/`: a disposable copy of the package (22/22 OK at copy time).
- `independent/blind_numerics*.py`, `twist_loc.py`, `s_zero.py`, `run_maj_delta.py`, `blind_index.py`: blind float64 numerics, FEM Galerkin τ and dipole λ₂.
- `independent/sympy_identities.py`, `sympy_moments_only.py`: symbolic identity checks.
- `independent/indep_arb_profile.py`, `indep_checks.py`, `indep_lemmas.py`, `cross_containment.py` and `INDEPENDENT_SUITE.out`: the independent Arb suite.
- `mutants/`: `mut_radial.py`, `run_radial_mutants.sh`, `text_mutants.py`, `logs/`, `work/`.
- `replay/`: `reproduce_160.out`, `verify_O/`, `verify_224/`.
