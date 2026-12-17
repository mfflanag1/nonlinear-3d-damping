# Independent blind adversarial audit of `recurrence/track_a` (17 December 2026)

Auditor: Claude (Opus 5.5), from the prompt
`audit_prompt_track_a_20261217.md`. All work is in
`independent_audit_track_a_20261217/`. No file outside this directory was
modified. Git, GitHub and registries were not touched. `area_adjoint/` is out
of scope and was not opened.

**Protocol.** I extracted both pinned archives into `scratch/` and checked
their internal manifests. I then derived every load-bearing step of the seven
manuscripts from first principles. To stay blind, I did this **before**
opening any author verification material: `verify/AUDIT.md`, `verify/*.py`
and the logs, `repairs/README.md`, `audits/*`, `STATUS.md`, `REVIEW.md`,
`HANDOFF.md`, `MAP.md` and `notes/*`. I read the cited LMR statements in
arXiv:1007.4095v1 myself (`scratch/lmr/`). I wrote four independent scripts
with negative controls (`scratch/scripts/`), and only then replayed the
authors' scripts and read their audit material (§6).

**Headline.** I did not break equation (3) of `gap/main.tex`. I found no
Fatal issue, no Substantial Gap and no Formula/Sign Slip in any of the seven
manuscripts. Every flagged item is Exposition/Scope, or a one-line Locally
Repairable Gap. All 137 independent checks pass, and every negative control
fails exactly where it should.

---

## 1. SHA-256 checks

| Object | Pinned | Start (before extraction) | End (after all work) |
|---|---|---|---|
| `track_a/quadrupole-review.zip` | `7b7e184c…ec46fb` | match | match (§1.1) |
| `track_a/track-a-review.zip` | `f7ac90c7…4f88c` | match | match (§1.1) |
| `track_a/CHECKS.sha256` | `bf659b8d…9805` | match | match (§1.1) |
| extracted `quadrupole/CHECKS.sha256` (13 entries) | internal | 13/13 OK | 13/13 OK |
| extracted `track_a/CHECKS.sha256` (152 entries) | internal | 152/152 OK; file hashes to `bf659b8d…` | 152/152 OK (live tree also 152/152) |
| `gap/main.tex` | see note | `afcd0854981e23cf6902e84d023f45429fe50f133c89008812771466951f8753` | unchanged |
| `decision`, `carriers`, `snapshots`, `paper` `main.tex` | `becf8423…`, `b904fde5…`, `c853bb47…`, `1a583af8…` | match | unchanged |

There is a typo in the prompt. The pinned digest given for `gap/main.tex` has
63 hex digits: it drops the `3` in `…fe50f1`**`3`**`3c89…`. The actual file is
the 64-digit value above. `quadrupole/input/gap.tex` is byte-identical to it.

### 1.1 End-of-audit re-verification

Run at 2026-12-17T14:18:56Z, after all replays; see `scratch/logs/hash_end.log`.
- All three pins match, including the extracted copy of `CHECKS.sha256`.
- `gap/main.tex` is unchanged.
- The extracted manifests pass 13/13 and 152/152.
- The **live** read-only `track_a/CHECKS.sha256` also passes 152/152 against
  the source tree. This confirms the audited sources were not modified.

---

## 2. Verdict table

Classes: **F** Fatal · **SG** Substantial Gap · **LR** Locally Repairable Gap ·
**FS** Formula/Sign Slip · **E** Exposition/Scope.

Equation numbers follow the compiled PDFs (checked with `pdftotext`). In
`gap`: (1) cap, (2) main, (3) point, (4) phase, (5) gap, (6) omega, (7) mult,
(8) solve, (9) proj, (10) prod, (11) form, (12) dual, (13) adj, (14) weak,
(15) quiet. In `paper`, Theorem 12 is `th:first` and Corollary 13 is
`cor:power`.

| Manuscript | Verdict | Items (location → class) |
|---|---|---|
| **gap** (563 lines) | **Survives.** (2) and (3) hold as stated; (4), (5), (6), (10), (11), (14), (15), Lemmas 3–4 and Cor. 2 verified. | G1: l.193–196, (4) → **E/LR**, sup-norm part of LMR (3.2) is not written out. G2: l.300–323, Lemma 3 → **E**, the fifth power is crude; the true growth is linear. G3: (5), (6), Thm 1 constants → **E/Scope**, the constants are numerically tiny for larger k. |
| **quadrupole/averages** (544 lines) | **Survives.** Thm 5 (l.433–439 and proof l.440–) and (11) (l.367) verified. Lemma 2, Cor. 3, Prop. 4, (7)–(10) verified. | A1: Thm 5, l.436–438 → **Scope**. It is a conditional statement; the defect-free hypothesis is the open problem, not a gap in the proof. |
| **quadrupole/paper** (403 lines) | **Survives.** (1) (l.98), (2) (l.106), Lemmas 2–3, (4)–(7) verified. The band μ = ε^{1/18} gives C ε^{5/9} with no dropped loss. | Q1: (1)–(2) → **E**. The μ² coefficient (linear opening, Lemma 2) is slack for (2). The binding terms are μ m_s and ε^{1/6}μ^{-2}, so the gain depends on the linear flow growth (Lemma 3), not on the opening. |
| **decision** (734 lines) | **Survives.** Thms 1, 2, 5, 6, 7, Cor. 3, Lemma 4, Prop. 8 verified. | D1: l.714 → **E**. D = O(s^{10}) is a valid but crude bound; Γ > 0 needs only n + 2 < 10. |
| **carriers** (852 lines) | **Survives** as conditional theorems. Thm 1, Lemma 2, Thm 3, Lemma 4, Thm 5 and Cor. 6 verified. | C1 (coverage, not a finding): the regularity bookkeeping of the Lie-transform normal form (l.264, l.449 (eq:hom)) was only checked for plausibility. The algebraic identities and the r < k + 5/2 condition were verified. |
| **snapshots** (624 lines) | **Survives.** Thms 1, 3, 4, 5 and Prop. 2 verified. | None. |
| **paper** (1248 lines) | **Survives.** All 13 numbered results verified (list in §4.7). | None. |

---

## 3. Flagged items: proofs, counterexample searches and repairs

**G1 (E/LR), gap l.193–196.** Line 195 says “Thus (3.2) of [LMR] holds” right
after deriving ‖u(t)‖_H = o(1). LMR (3.2) (arXiv v1, p. 14) asks for
inf_z(‖φ−φ_Q(·−z)‖_∞ + ‖∇φ−∇φ_Q(·−z)‖_{L²}) < δ₀, which includes a **sup-norm**
proximity of the potential. The text derives only the force sup-norm bound by
kernel splitting (l.183–184).

*Repair (one line).* Bounded densities on a common ball give, for every
r₀ > 0,

|u(x)| ≤ 2π r₀² ‖ρ_t−ρ_*‖_∞ + ‖ρ_t−ρ_*‖_1 / r₀.

Since ‖ρ_t−ρ_*‖_1 = o(1), this gives ‖u‖_∞ = o(1). The authors' own
`audits/SOURCES.md` l.25 states exactly this, which I learned only after the
blind pass. The same remark applies to `paper` l.193–196 and Theorem 12.

**G2 (E), gap Lemma 3, l.300–323.** The bound ‖DΦ^s‖ ≤ C(1+|s|)^5 is correct:
a 6×6 triangular matrix with unimodular diagonal has n-th power entries of
order O(n^5). It is far from sharp. On every ordinary orbit the in-plane block
satisfies (A−I)² = 0, and the normal block is conjugate to a rotation, which
gives linear growth (quadrupole Lemma 3). T2 confirms this numerically. For
k = 1.5 and 2.5, ‖DΦ^{nT}‖/n is constant for n = 1…10 (fitted slope 1.000),
and DΦ^{nT} = QⁿPⁿ holds to 2·10⁻⁹. In `gap` the band and d are fixed, so the
power only affects constants. No action is required.

**G3 (E/Scope), size of the constants in (5), (6) and Theorem 1.** None of this
is an error; the paper explicitly disclaims uniformity in the stellar index
(l.297).
- *Degree-one frequency floor.* At e_b = e₀/2 − 0.05|e₀|, T1 gives the
  smallest |2πn ± Δ|/T as 2.6·10⁻⁴ (k = 1.5), 1.2·10⁻⁶ (k = 2.5) and
  1.6·10⁻⁸ (k = 3). It is attained in the circular limit at e_b and collapses
  like the surface density as e_b ↑ e₀/2.
- *Slice coercivity in (5), degree one.* A Rayleigh–Ritz upper bound on the
  constant is 6·10⁻² down to 1·10⁻⁴. It scales like (r_half/R_χ)³ with the
  radius of the slice cutoff χ. The explanation is that a translation cut off
  at the χ radius lies in the slice and has quotient of that size; see T4.
- *Consequence.* ω_c and the “sufficiently small launch” thresholds are
  extremely small for k ≳ 2.5. The theorems remain true. The authors' AUDIT.md
  independently reports a sampled dipole frequency below 10⁻⁷ at k = 3.25.

**A1 (Scope), averages Theorem 5 and (11).** I verified Prop. 4 and found it
honest. The defect term C_P‖ξ‖₂ liminf‖U_n−V‖ is retained (l.358–), and (11)
is asserted only under strong convergence. Theorem 5 then proves A ≡ 0 for the
defect-free slow equation. The steps are:
1. Π{L_i, JV} = −(n×∇_{S²}H)_i and Π{P, JV} = −J⁻¹∇P·(n×∇H). The sign and the
   1/J divisor were checked symbolically and by torus averages (T3, T4).
2. The pushforward of phase volume is a product with the uniform measure on S².
3. div Y = div(HY) = 0.
4. H ∈ L²_τH²(S²).
5. DiPerna–Lions renormalisation at exponents (2,2), with β = √(1+s²) − 1.
6. Extension by zero to negative times.

The defect-free hypothesis is the open problem. The final sentence of the
theorem (l.436–438) states this correctly.

**Q1 (E), quadrupole (1) and (2).** With Δ−π ≍ J^α the tube becomes
J ≤ Cμ^{1/α}, and Hardy gives μ^{1+1/α} in place of μ². The optimum of
½ + min(s, 1/6 − 2s, (1+1/α)s) is 5/9, at s = 1/18, for every α (T3).
1. Corrected conclusion: (2) does not use the linear opening at all.
2. It does use linear flow growth. Quadratic growth gives μ^{-3} in (6)
   (numerically −2.98 vs −1.97, T3) and drops the gain to ε^{1/2+1/24}.
3. Suggested repair: one sentence noting that only the μ m_s and
   ε^{1/6}μ^{-2} terms bind.

**D1 (E), decision l.714.** My own tracking of the factors gives a stronger power than D = O(s^{10}).
O(s^{10}) is a valid weaker bound. Γ > 0 follows from n + 2 = k + 7/2 < 7 < 10.

**C1 (coverage limitation).** I checked the following algebra exactly:
- I₁ = V − λS_θ = D_W S, L I₁ = D_W V, L I₂ = λ{S_θ, V};
- L{S_θ, S} = ∂_θ{V, S} + 2{S_θ, V};
- the Lie-transform cancellation B_j H₀ = −L S_j and (eq:hom) for the
  truncation.

I did **not** re-derive the count of spatial derivatives needed at each order.
It is plausible, and the authors' `lie.py` replays byte-exactly. This is
recorded as unchecked, not as a defect.

**Prompt typo.** See §1.

**Counterexample attempts that failed** (each was a serious attempt to break
the proofs):

1. *Raising the energy cap (gap (1), (6)).* For E ∈ (e₀/2, 0), circular orbits
   sit outside the star and Δ = 2π (T1 NC1). This breaks only the hypothesis
   the paper excludes, and the paper's Limitations section names it.
2. *Degree two in (3) (gap).* 2Δ − 2π → 0 linearly in J (T1 NC2). This is why
   (3) is restricted to degrees 0 and 1. The quadrupole paper handles it only
   at the band ε^{1/18}.
3. *Uniformity of Δ − π ≍ J (quadrupole Lemma 2) near the bottom of the well.*
   - Failure mode: a density with ρ''(0) = 0 makes (Δ−π)/J → 0 (T1 NC3).
   - A homogeneous core gives Δ ≡ π (T1 NC4).
   - The polytrope has ρ''(0) < 0, and the ratio has a positive limit
     (0.544 for k = 2.5).
   - Δ−π ≍ J holds uniformly; fitted exponent 1.000000 for all k.
4. *Translations in (5) and (11).* The translation lies exactly in the kernel
   of B₀ (relative 10⁻⁹). It is excluded by the slice and by angular
   projection (T4).
5. *Interchanging the rough second variation with the limit (paper Lemma 3).*
   The bottom costs C√δ, the interior uses eq:root, and the L¹ approximation
   is uniform. No failure was found.
6. *Terminal weight versus initial weight (paper Thm 1 and Thm 7).*
   - The replacement error ⟨∫(l_s−l_t)H_s, h⟩ is o(1)‖h‖² by eq:smalltest.
   - This holds because l_W is rotation-invariant, so for Thm 7 the bound
     applies to the pair (U_s, gU_t).
7. *The 7/3–7/4 interpolation (paper Lemma 6).* Both alternatives reduce
   exactly to constants (δ^{-7/4} and δ^{-1}, T3). The Vitali selection uses
   only the 5× enlargement and the 8× amplitude rule.
8. *Quantifiers in paper Thm 12 and Cor 13.* The order is η(star, d, box),
   then K, then ε(K), and the condition is an implication about the solution.
   - The uncovered tail has length < 2 and is controlled by E_*.
   - The covering intervals [L+½, 2L+1] and [b/2, b] are admissible exactly
     when 2T < τ.

---

## 4. What I re-derived, by manuscript

### 4.1 gap

- **(4) phase estimate.**
  - LMR Thm 1.2, with the population normalised by 4π, gives L¹ proximity
    to a translate.
  - The translates are bounded, and the first moment makes them o(1).
  - LMR (4.4) gives a squared field distance ≤ Cε: the energy error is O(ε)
    and the rearrangement L¹ ≤ ‖g₀‖₁.
  - |z| ≤ C√ε by testing against χx_i; removing z costs |z|‖∇²U_*‖₂.
  - Energy–Casimir: E − E_c(r_c) ≥ 0 by the cutoff law, and Q'' ≥ c on the
    bounded height range gives ‖g‖₂² ≤ Cε.
- **(5).**
  - Divide (3.29) by 4π.
  - On X_j, ℓ_i(∂_l U_*)/(4π) = −Mδ_il ⇒ ‖h_∥‖ ≤ C‖h_⊥‖, and
    ⟨Lh, h⟩ = ⟨Lh_⊥, h_⊥⟩.
- **(6).**
  - g'' = −(M + rM')/(2r³) (SymPy).
  - T = ∫dy/√g and Δ = J∫dy/(y√g).
  - ν is a probability measure with ∫y dν = √(ab), so Δ → π as J → 0.
  - The circular limit is 2π/√(1 + rM'/M).
  - The Prüfer rate is 1 + κw²/(w² + w'²) with κ = r²M'/J², so Δ < 2π.
  - Every orbit with E < e₀/2 enters the star.
  - All of this was confirmed numerically in T1.
- **Lemma 3.** Block structure: P = id on span(flow, rotation), and (1, Q⁻¹)
  on the quotient. DΦ^{nT} = QⁿPⁿ.
- **(7)–(9).**
  - Degree-1 frequencies are (2πn ± Δ)/T, with a gap of 4d and no zero
    frequency.
  - The symbols lie in L² together with all their derivatives.
  - (iω + D)R_ω = J − P, and P is the weighted orthogonal projection.
- **Lemma 4 / (10).**
  - Two-time Jacobian ∂_vX^h = hI + O(h³) (T2).
  - The squared bound C(η + √ε η^{-1/2}) is minimised at η ≍ ε^{1/3}; taking
    the square root gives ε^{1/6} (SymPy).
  - The fifth-power weight is summable against the kernel decay.
- **(11)–(13).**
  - B₀ is symmetric and coercive; the Neumann series has radius O(ω_c).
  - Degree is preserved by Schur/rotation covariance.
  - (iω + D)Ĥ = Jφ̂ and DĤ = (J − P − iωR_ω)φ̂.
  - κ̂₀(0) = 0 makes κ̂₀/(iω) smooth. Degree 1 needs no condition, since
    P L_ω a = 0.
- **(14) → (3), sign chain.**
  - The tested difference of the Vlasov equations gives (14) exactly.
  - The stellar term is −∫f_*b·∇_vH = ∫w D(Ju)H = −∫w Ju DH.
  - The left side is −(u, φ)_H.
  - Hence B_ω(u, L_ω a) = (u, a), so the left side becomes
    −((κ_j * 1_I P_j u)(t), a).
  - Boundary term: C_m√ε w_m. Nonlinear term: ‖b‖₂·Cε^{1/6} w_m.
  - No dependence on |I|.
  - The sign was checked forward (linearisation) and backward (adjoint, time
    evolution) in T4. The repulsive and opposite-forcing variants fail.
- **Cor. 2.**
  1. Absorption ⇒ ∫‖u‖ < ∞. The Lipschitz-in-time force gives decay, and
     precompactness gives uniform convergence.
  2. Exterior estimate: no l = 0 term, and Parseval gives CR³‖b‖²_∞.
     Bootstrap: τ > K first, then τ = ∞.
  - The temporal band restricts only the test, never the solution (l.535–537).
- **(15).**
  - Apply (3) at the midpoints. The endpoint weights tend to 0, and
    κ̂₁(0) = 1 gives P₁(W − U_*).
  - A centred stationary population within the launch class therefore cannot
    differ from the star by a pure dipole: ‖h‖ ≤ Cε^{1/6}‖h‖ ⇒ h = 0.
  - This holds under the ceiling and launch hypotheses only.

### 4.2 quadrupole/averages

- **Lemma 2.**
  - Δ > π strictly decreasing −G₀''.
  - Analyticity in J on the interior and surface-crossing intervals.
  - The rational set is null because Δ is non-constant and (E, J) has rank 2.
  - Π of an odd lift is zero.
- **(7)–(8).** Exact weak identity with the gravitational sign, including
  ∫f_*b·∇_vψ = ∫wJu Dψ; T4 confirms the 1D toy and its wrong-sign control.
- **Rest.**
  - (9) by a θ-net; (3) by a polynomial net.
  - Cor. 3 by Arzelà–Ascoli; R is compact and even.
  - Prop. 4: the Casimir constraint gives |Δm_P| ≤ Cδ².
  - Thm 5 as in A1.

### 4.3 quadrupole/paper

- **Lemma 2.**
  - d/dy(−G₀'') ≤ −c, including at r → 0 and across the surface (T1 slope
    check).
  - C(0) − C(y) ≍ y, hence Δ − π ≍ ∫y dν ≍ J.
  - The near-radial degree-2 frequency is ±(2Δ − 2π)/T, so J ≤ C₀μ.
- **(5).** Hardy gives the tube bound μ²‖h‖², so ‖DPh‖ ≤ Cμ².
- **Coercivity and Lemma 3.**
  - p₀ = q₀² makes P ≥ 0.
  - B_{μ,σ} is coercive.
  - Lemma 3: (A − I)² = 0 in plane and a rotation in the normal block, giving
    linear growth (T2: (A−I)² ≈ 2·10⁻⁹ against ‖A − I‖ = 20).
- **(6) and (1)–(2).**
  - (6) gives μ^{-2} (numerical block sum exponent −1.97, T3).
  - The residual identity reproduces (1) term by term.
  - (2): μ = ε^{1/18} ⇒ ε^{1/6}μ^{-2} = μ and μ² ≤ μ, total Cε^{5/9}.

### 4.4 decision

- **Thm 1.**
  - Polarisation d²_rot = b(q) − b(p) + 2A.
  - Virial I'' = 4E + ‖U‖² ⇒ ‖W‖² = −4E.
- **Mixing and height classes.**
  - Majorisation via the Legendre form.
  - S(b) = ∫f₀↓b↓ for the mixing class, and S(b) = H∫b₊ for the height class.
- **Thms 2 and 5.** Compact convex separation; the stationarity error is
  ≤ 2M‖ψ‖/T.
- **Height floor.**
  - (8π/15)l^{5/2} (SymPy); (eq:floor) holds with exact constants.
  - Equality is excluded by the Jeans equation.
  - The tilt satisfies J'(0) = B_W Cov_μ(y², C₁y^{2k/3}) > 0, with mean 1
    (numerically 6.6–7.1·10⁻² for k = 1.5–3; mean 1.000000).
- **Thm 6.** Y'' ≥ c·p + c·∫D²b[v,v]f once |c'|² is dropped; the
  exceptional mass vanishes.
- **Thm 7.** Mesh error ≤ Lh + 2h², and h = T⁻³ for the converse.
- **Prop. 8.** d_s and j_s are of order s^{n+2} > 0, and F_out has Legendre
  degrees 0 and 1 only.

### 4.5 carriers

- **Thm 1.** (eq:free), (eq:mean) and (eq:interp) with exponent 4/5; the
  example works for p > ½.
- **Lemma 4.**
  - Finite inverse through the section |x| = R_*/2.
  - The variable upper limit is handled by Φ^{nT(z)} with det = 1.
- **Thm 5.**
  - Velocity-ball volume C(δ + s)^{3/2}.
  - The static subtraction costs Cs, using the primitive of κ.
  - Poisson pairing ∫(ρ − ΔW/4π)φ = (1/4π)∫B·∇φ.
  - Quantifier order: neighbourhoods, then δ, then s, then η, then K.
- **Cor. 6.** Excludes a(t) = t^{-p} for 0 < p ≤ 1 under the stated
  geometry.

### 4.6 snapshots

- **Thm 1.**
  - μ(b) ≤ Lb + a, with max b log(a/b) = a/e (SymPy, plus a grid check).
  - Volterra gives d ≤ C₁ a cosh(√(C₀L) u). The numeric ratio is ≤ 0.16 with
    C₁ = 2.
  - Ψ_C(a) = O_γ(a^γ).
- **Prop. 2.** Maximum principle.
- **Thm 4.**
  - Filled cylinder by continuity.
  - Exterior r'' ≤ −c_b, and H > 2 + 2V/c_b.
  - The Brouwer step holds; the Newton shell mean straddles zero; the last
    partial block is o(1).
  - Dyadic claim for γ > 1/(1+α).
- **Thm 5.** Polarisation with ‖U_n‖² → −4E.

### 4.7 paper (signed work)

1. **Rough second variation (Lemma 3).**
   - D L_W(q)[h] = M_h(L_W(q)) and D[A_W(E_W)][h] = A'(h − M_h).
   - D²J = ‖h‖² + ∫a'(A)A'V_h = ‖h‖² − ∫a(A)V_h' with
     V_h' = ∫k'(h − M_h)² ≥ 0, which gives the upper bound ½‖h‖².
   - For the lower bound:
     - the bottom costs ≤ CV_h(m+δ) ≤ C√δ, since ∫k h² ≤ C√z‖h‖²;
     - (eq:root) holds with the split λ = ‖b‖₁/‖b‖_∞;
     - the stellar limit is the LMR form (3.7), (3.28) after normalisation;
     - the slice comes from §2.
2. **Rank-zero endpoint (eq:bottom).**
   - Spherical mean of W − m ≤ Cr², by subharmonicity and the density bound.
   - Chebyshev on a ball of radius c√z gives A ≥ cz³ and A' ≥ cz².
   - A' ≤ C√z and A/A' ≤ (2/3)z, since (e−W)^{3/2} ≤ z(e−W)^{1/2}.
   - Consequently l = 3A^{2/3}/A' ≤ C and q ≥ cz.
3. **Signed terminal weight.**
   - (eq:energy): J_{a_s}(U_s) = ∫f E_U + ½‖U‖² = ℰ(f_s), and
     DJ = −⟨D_s, h⟩.
   - (eq:pair) by integrating ∫L_t d(C_s − C_t) by parts.
   - (eq:flux): Ċ = ∫m(M_{U̇} − U̇) = −⟨H, U̇⟩.
   - Thm 1: W(s,t) − pair = ⟨∫(l_s − l_t)H_s, h⟩ = o(1)‖h‖².
   - Lemma 4 (eq:smalltest):
     - |M_h'| ≤ M_{|h|}' + 2M_{|h|}D'/D;
     - the bottom dyadic block costs a^{1/4}(1 + |log a|);
     - the interior uses (eq:root);
     - this holds in either time order.
   - Thm 2.1: Young's deletion argument for p < 2, then (eq:pvar) by
     superadditivity, then (eq:rankp).
   - Thm 7, (eq:rigid): the replacement uses l_{gU_t} = l_{U_t}.
   - Cor. 8: the one-sided version, with P_W → 0 shown by the sandwich
     argument.
4. **Bilinear Fourier cancellations (Lemma 5).**
   - The moment hierarchy (eq:mom) is correct.
   - ∂_t²(ρF) = ρ̈F + ρKρ̈ + 2ρ̇Kρ̇.
   - The paired term Π_ijB_ijρ + ρB_ijΠ_ij has symbol B(p) + B(r) with B odd,
     homogeneous of degree 1 and Lipschitz, so it is ≤ C|p + r|.
   - The current product satisfies |p||r||p/|p|² + r/|r|²| = |p + r|, exactly
     by SymPy. An even symbol fails, with sup ratio 10⁵.
   - Band bound CN^{3/2} ≤ CN².
5. **Time interpolation (Lemma 6, (eq:osc), (eq:absorb), (eq:cost)).**
   - The cubic Taylor kernel ∫w y^j = δ_{j1} gives
     a ≤ Ch⁻¹ sup‖P_N(U_r − U_s)‖ + Cδ³a.
   - Both alternatives close exactly (T3).
   - The Minkowski ratios are 2^{σ−1/4} and 2^{σ−4/7}, and Young applies with
     exponents 7/4 and 7/3.
   - The diameter bound works for |I| ≥ 1.
   - Rate: dyadic cost T^{1−7p/4}, hence ‖F_t − F_∞‖ = O(t^{−(7p/4−1)/2}).
6. **Identifying the limit.**
   - Weak-* time averages are stationary, and H_{t_j} → 0 ⇒ D = 0.
   - Then J_a(gW) = J_a(W) and (eq:taylor) give gW = W.
   - Prop. 9 (stress):
     - ∇[(2/3)(e − W)m] = −m∇W ⇒ m ∝ √(e − W) on each component;
     - Lipschitz density, then C² closeness, then connected sublevels;
     - hence D = 0.
7. **The two redistribution kernel bounds (Lemma 11).**
   - (eq:row): ∫√(e − m) D'/D ≤ C by dyadic log-ratios.
   - (eq:schurder): the first term is the polarised Hessian, the second the
     moving rank boundary.
   - Schur rows and columns: ∫K dy ≤ ∫(k' + kD'/D) using ‖H‖₁ ≤ 2aD, and
     ∫K dx ≤ ∫2√(e−m)D'/D using |H| ≤ C√(e−m).
   - (eq:move): the material derivative of E_W is v·(F + ∇W), with |H|
     replaced by Ck.
   - Thm 10:
     - (eq:strong) by adding (eq:taylor) both ways with law a_t;
     - transport difference by (eq:move);
     - rank-only change o(1)‖h‖²;
     - Poisson duality, then Gronwall;
     - reverse direction by N: L² → L², and N: L⁴(B) → L^∞, since
       |x|^{-2} ∈ L^{4/3}_loc.
8. **Quantifiers (Thm 12, Cor. 13).**
   - Before τ: |v|² ≤ 2‖U‖_∞, ρ ≤ C‖U‖^{3/2}_∞ and
     ‖U‖_∞ ≤ CM^{2/3}‖ρ‖^{1/3}_∞, so the bounds are uniform.
   - LMR, then support within radius R_d of the translate, then z = o(1).
   - (eq:blocks): Thm 10 plus averaging, valid for |t − s| ≤ 2 ≤ 3.
   - Frozen-energy telescoping gives Cη + o(1) < d.
   - Cor. 13:
     - ‖N d‖_{Y∞} ≤ C‖d‖_r for r > 3, and C‖d‖_r^{r/3} for 1 < r < 3
       (optimal split a = ‖d‖^{r/3});
     - β = p − 1 or pr/3 − 1;
     - the dyadic grouping is admissible for every stopping time.

---

## 5. Independent numerical and symbolic results

Scripts are in `scratch/scripts/` and logs in `scratch/logs/`. Each script was
run with `python3 -I`, for example `python3 -I scratch/scripts/t1_apsidal.py`.
A full rerun at the end reproduced all four logs byte-for-byte. The Lane–Emden solver (`star.py`) is written from
scratch and imports nothing from the archives. Its density matches the
Casimir law to about 10⁻⁹.

| Script | Checks | Result |
|---|---|---|
| `t1_apsidal.py` (k = 1.5, 2.5, 3; 40 energies × 48 angular momenta per k) | Δ ∈ (π, 2π − c₀); T bounded; (Δ−π)/J ∈ [0.405, 1.031]; circular limit (≤ 5·10⁻⁶); Δ → π; ODE vs quadrature (≤ 3·10⁻¹¹); Prüfer half-turn = π with θ-advance Δ/2 < π; divided difference = simplex integral (≤ 7·10⁻¹¹); d/dy(−g'') < 0 | **54 PASS / 0 FAIL** |
| `t2_returnmap.py` | Φ^T z = Qz; \|eig P\| = 1; symplectic; DΦ^{nT} = QⁿPⁿ (≤ 2·10⁻⁹); linear growth (slope 1.000); in-plane (A−I)² = 0; reflection splitting; ∂_vX^h − hI = O(h³) | **18 / 0** |
| `t3_symbolic.py` (SymPy plus numerics) | g''; ν mass and first moment; inversion identity; odd-symbol bound; interpolation exponents, ratios, Young, rate, Cor 13 split and β; gap ε^{1/6}; quadrupole 5/9 optimum and block-sum exponent; height floor and tilt; Prop 8 powers; Osgood; Ψ_C; 1/J bracket; div Y = div(HY) = 0 | **39 / 0** |
| `t4_response.py` | ∫\|G'\|dv = −dρ/dU; B₀(∂_zU) = 0 (≤ 1.5·10⁻⁹); slice coercivity > 0 (Rayleigh–Ritz, NB = 32); 1D weak identity (10⁻¹⁰); forward linearisation; backward time evolution; projected generator Π(x×∇V) = n×∇H (10⁻⁸) | **26 / 0** |

**Negative controls.** Each one must break, and each did.

| Control | Expected failure | Observed |
|---|---|---|
| Static translation | Lies in the kernel of B₀, so coercivity fails off the slice | B₀ = 0 to 10⁻⁹; 1 − max eig = −10⁻⁷ when ∂_zU is added to the basis |
| Wrong sign (“+” form, repulsive generator, opposite forcing) | No translation kernel; identity fails | value/‖h‖² = 2.0000; weak identity off by 43%; time-derivative mismatch 4× |
| Near-radial quadrupole | Degree-2 frequency closes | \|2Δ−2π\|/T = 1.4·10⁻², 10⁻³, 10⁻⁴, 10⁻⁵ as J/J_c = 10⁻¹, …, 10⁻⁴ |
| Omitted rotation | (DΦ^T)ⁿ ≠ DΦ^{nT} | relative error 0.68 at n = 2, up to 7·10³ at n = 10 |
| Missing 1/J divisor | Bracket formula fails | relative error 3.75 |
| Quadratic opening at J = 0 | Fitted slope 1, so a slope of 2 is rejected | slope 1.000000 for all k |
| Flat core (ρ''(0) = 0) | Lower bound in quadrupole Lemma 2 fails | (Δ−π)/J = 2.9·10⁻², …, 4.6·10⁻⁵ toward the bottom |
| Homogeneous core | No opening at all | Δ − π = 0 to 10⁻¹³ |
| Energy cap above e₀/2 | Exterior Kepler orbit closes the dipole gap | Δ = 2π at r_c = 2R |
| Quadratic flow growth | Gain drops below 5/9 | ε^{1/2+1/24}; block-sum exponent −2.98 |
| Even symbol | Bilinear Fourier cancellation fails | sup ratio 1.3·10⁵ |

**A pitfall I hit and repaired, in my own code.** A naive midpoint rule for Δ
in the ν-uniform variable misses a boundary layer of width ≈ √(a/b). At
J/J_c = 10⁻⁴ the error exceeded Δ − π itself.
- Fix: write Δ − π = √(ab) ∫₀^π (√(C₀/C) − 1)/y dφ, whose integrand is smooth.
- Result: spectral convergence to about 10⁻¹².
- Afterwards I found the same pitfall recorded by the authors in
  `verify/AUDIT.md` l.49.

**Replay of the authors' scripts.** Environment: macOS 25.6 (arm64); Python
3.10.14; NumPy 2.2.6; SciPy 1.15.3; SymPy 1.14.0; mpmath 1.3.0; python-flint
0.9.0; pdfTeX 1.40.29 (TeX Live 2026); Poppler 26.02.0; Apple patch 2.0. This
is identical to the project interpreter, so there are no environment
differences. Scratch went only to `scratch/extracted_*/work/`.

- `sh verify/reproduce.sh` in `extracted_quadrupole/quadrupole`:
  - byte-exact `quadrupole` and `means`;
  - averages (7 pp.), paper (5 pp.) and input/gap (7 pp.) rebuilt with clean
    logs and matching PDF text;
  - manifest verified before and after;
  - exit 0 in 8.4 s (`logs/replay_quadrupole.log`).
- `sh verify/reproduce.sh --core` in `extracted_track_a/track_a`:
  - inventory consistency and both patch directions;
  - 13/13 diagnostics byte-exact (convexity, flux, redistribute, scaling,
    ellipsoid, overlap, trigger, capacity, flight, lie, feedback, gap,
    response);
  - decision (9 pp.), gap (7), snapshots (8), carriers (11) and paper (17)
    rebuilt with matching text;
  - exit 0 in 85 s (`logs/replay_track_a_core.log`).
- Additional full default `sh verify/reproduce.sh`: everything in `--core`,
  plus:
  - **21 amended logs recomputed byte-exactly** (`amendments.py`);
  - the 9 successor texts under `repairs/` rebuilt with matching PDF text:
    chains (26 pp.), radial_range (20), fixed_angle (14), clockwork/rate (11),
    relay (18), stability (5), lift_revision/folds (25), return_cost/drift (15)
    and square/twist (16);
  - exit 0 in 5 min 59 s (`logs/replay_track_a_full.log`).

---

## 6. After the blind pass: AUDIT.md, COVERAGE.md and repairs/README.md

### 6.1 verify/AUDIT.md

- **Agreement.** It agrees with my independent findings on every point I can
  compare:
  - the 4π normalisation and the LMR (4.4) route;
  - the y = r² period and angle integrals with the ν kernel;
  - the circular limit and the exterior Kepler control;
  - the fixed-time return differential;
  - the ε^{1/3} → ε^{1/6} balance;
  - the subtractive response sign;
  - the removable κ̂₀/(iω) and the zero dipole invariant part;
  - no uniform separation in degree two;
  - finite-basis margins are not lower bounds;
  - the dipole frequency is below 10⁻⁷ at large k;
  - the paper's slice, bottom cost a^{1/4}(1 + |log a|), and terminal
    inverse derivative.
- **Its scope.** It explicitly does not claim certification (l.3, l.53), and
  I concur.
- **What I add.**
  1. An explicit (r_half/R_χ)³ explanation of the small slice-coercivity
     constant.
  2. The observation (Q1) that quadrupole (2) does not need the linear
     opening.
  3. The flat-core control, showing that ρ''(0) < 0 is what makes quadrupole
     Lemma 2 uniform.

### 6.2 audits/COVERAGE.md (spot check)

- It honestly states that the 18 historical reports predate the five new
  manuscripts, and that the new texts have author checks only (l.32).
- I checked that its claims about the present packet are accurate:
  - 72 transcript headers and 18 report entries; `evidence.py` passes them in
    replay;
  - “no independent verdict” for the new papers.
- I did **not** open the 18 historical reports or verify the coverage
  register against them. They live outside this packet, and several sit in
  directories I was told not to dilute into.

### 6.3 repairs/README.md: historical amendments

| Amendment | Mathematically re-checked by me? | Replayed? |
|---|---|---|
| Report 17 M1: chains Lemma 6 (sphere-first Hölder, γ > 1/p) | **No.** Outside the seven manuscripts. | Successor text rebuilt (26 pp.) with matching PDF text; patch round trip PASS |
| Report 18 m1–m5: radial_range / fixed_angle velocity allowance, Arb radii, zero coefficient, inherited copies | **No** | **21 amended logs recomputed byte-exactly** with python-flint 0.9.0; both texts rebuilt |
| context/notes.patch: delayed response, relay, window dependencies, stability attribution, lift, drift, XXVI | **No** | Patch reversal and reapplication with 7 + 4 pins PASS; 7 successor texts rebuilt |

These replays certify only that the recorded computations and builds
reproduce. They do not certify the mathematics of the amendments.

None of the seven audited manuscripts depends on these amendments; the README
says so at l.30, and I confirmed it by reading their proofs. Their
mathematical correctness remains unverified by this audit.

---

## 7. Bottom line

**Did I break equation (3) of `gap/main.tex`?** No. I re-derived the
time-local estimate (3), and hence (2), from (4), (5), (6), Lemmas 3–4 and
(11)–(14), with the correct gravitational sign, the correct zero-frequency
handling and no dependence on |I|. Every counterexample route failed, and
each failed only where the paper's hypotheses or stated limitations already
exclude it: raising the cap, degree two, no slice, the wrong sign. The one
written imprecision is G1, the sup-norm part of LMR (3.2), with a one-line
repair.

**Do the others survive?**
- **averages: Yes.** Thm 5 and (11) are correct as stated. (11) is claimed
  only under strong convergence, and Thm 5 is a statement about the
  defect-free slow equation.
- **quadrupole/paper: Yes.** μ = ε^{1/18} ⇒ Cε^{5/9}. The stated μ² is slack
  (Q1).
- **decision: Yes**, including Thm 6 and Prop. 8.
- **carriers: Yes** as conditional theorems. The derivative count in the
  normal form was not fully re-derived (C1).
- **snapshots: Yes**, including Thm 4.
- **paper: Yes**, all thirteen results.

**Strongest clean set of results I would defend.**
1. **gap:** Thm 1, i.e. (2) and (3), plus (15). A centred nearby equilibrium
   cannot differ from the star by a pure dipole. Cor. 2 holds as an
   implication.
2. **quadrupole/paper:** Thm 1 and the ε^{5/9} band gain (2). averages
   Lemma 2, Cor. 3 and Prop. 4 hold unconditionally under the ceiling;
   Thm 5 holds for the defect-free slow equation.
3. **paper:** Thm 1, the two-sided signed work law, holds unconditionally for
   confined solutions near the polytrope. Thms 2, 7, 10, 12, Cor. 8, Prop. 9
   and Cor. 13 hold as conditional implications.
4. **decision:** Thms 1, 2, 5, 6, 7 and Prop. 8.
5. **snapshots:** Thms 1, 4, 5.
6. **carriers:** Thm 5 and Cor. 6 in the stated thin-annulus geometry.

**Single sharpest remaining gap.** No conditional hypothesis is derived from
launch data. Concretely, nothing shows that the late field error is carried
by the slow monopole and dipole bands that (3) controls. That is the
absorption hypothesis of gap Cor. 2, β∫‖u‖ ≤ C + A([0,T]), or equivalently
summability of the pre-loss tests in paper Thm 12, snapshots Thm 4 or carriers
Thm 1.

The structural obstruction is concrete and quantitative. In degree two the
near-radial frequencies 2Δ − 2π vanish linearly in J (T1 NC2). The
quadrupole therefore can only be tested at a launch-dependent band, which
gives the fixed gain ε^{1/18} rather than control, and higher degrees are
untouched. Closing this needs either a launch-to-dynamics theorem for one of
these hypotheses, or a degree ≥ 2 replacement for (3) that tolerates the
near-radial resonance.

**Two smaller points.** The constants are real but astronomically small for
k ≳ 2.5 (G3). The defect-free hypothesis in averages Thm 5 is the same gap
seen from the slow equation.

---

### Administrative notes

- The global CLAUDE.md asks for research-handoff registry updates. The audit
  prompt forbids touching registries, so I made no registry update.
- No git operations were performed.
- Provenance hashes for my scripts and logs are in
  `scratch/AUDIT_FILES.sha256`.
