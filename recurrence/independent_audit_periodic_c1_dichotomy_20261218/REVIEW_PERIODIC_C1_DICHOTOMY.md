# Independent blind hostile-referee audit: *Periodic exterior shells at C¹*

**Target:** `recurrence/periodic_shell_c1_dichotomy/`, a 21-page analytic draft.
- `paper/main.tex` sha256 `4701d606…07cc`; `paper/main.pdf` `80ff7515…32a8`; `PACKAGE.sha256` `47d81622…d16c` (17 entries).

**Package author:** Codex GPT-6.3-Astra (per the task brief).
**Auditor:** Claude Opus 5.5 (`claude-opus-5-5`), max effort, single reviewer. This is a cross-model audit.
**Date:** 18 December 2026.

**Protocol:** strict blind.
1. Only `paper/main.tex` was opened until my notes, scripts and outputs were frozen and hashed.
2. Then STATUS/HANDOFF/verify were unblinded, and `verify/reproduce.sh` was replayed on a byte-identical snapshot.

**Hygiene:**
- Zero git, GitHub, network, registry or external-model commands.
- All scripts ran single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`).
- Every write went inside this directory. The target and every other directory were read-only and are unchanged (§10).

---

## 0. Verdict

| Class | Count | IDs |
|---|---:|---|
| **F**: Fatal | **0** | none |
| **SG**: Substantial Gap | **0** | none |
| **LRG**: Locally Repairable Gap | **0** | none |
| **FS**: Formula/Sign Slip | **0** | none. Every displayed formula, constant and sign I tested was re-derived independently |
| **ES**: Exposition/Scope | **7** | E‑1 … E‑7 (§3) |
| **Total** | **7** | |

The blind tally (frozen 2026‑12‑18T19:20:07Z) was **0 F / 0 SG / 0 LRG / 0 FS / 7 ES**. Unblinding left it unchanged. E‑7 was narrowed: the cited drafts exist at the stated hashes and are quoted verbatim.

**Bottom line.**
- **All 13 numbered results (Theorems 1, 2, 9, 11; Corollaries 3, 10; Lemmas 4–7; Propositions 8, 12, 13) are VERIFIED as stated.** Theorem 2 is verified in all four parts (a)–(d).
- The verification is at the level of rigor of a compressed analytic research draft. I re-derived every proof step by hand. I stress-tested each quantitative ingredient with 9 independent single-threaded SymPy/NumPy/SciPy scripts: 81 itemised assertions plus 3 summary checks, all passing in the frozen state.
- I found no false statement, no missing idea, and no sign or constant error.
- All seven findings are exposition or scope items. The most useful to fix:
  - E‑1: the (variation) display understates the range actually used.
  - E‑4 and E‑5: Theorem 2(d) should carry its order-dependent log-log calibration and a concave version of the inverse-log example.
- The package's scope claims are accurate and conservative. It explicitly does **not** claim exact nonlinear periodic C¹ solutions or general C¹ rigidity, and I agree that both remain open.
- The replay reproduces exactly:
  - 9/9 diagnostics pass;
  - 23/23 negative controls are rejected with the exact expected error strings;
  - the 21-page PDF is byte-identical with 0 final warnings, and my own independent rebuild is also byte-identical;
  - 17/17 hashes match.

**What "VERIFIED" means here.** Each step was re-derived by hand. Where a step is quantitative (constants, exponents, uniformity, limits), it was also tested numerically or symbolically on Kepler or prescribed-field model families. This is not a formal proof check. §9 lists the limits of the audit.

---

## 1. Result-by-result verdict table

Line numbers refer to `paper/main.tex`. Script IDs refer to `blind/scripts/` (inventory in §8).

| Result (lines) | Claim as stated | Verdict | Independent evidence (hand + scripts) | Findings |
|---|---|---|---|---|
| §2.1 chart, (twist), (phys) (115–155) | u²/2=(q−a)(b−q)D(q); det ∂(E,ℓ)/∂(a,b)=−W; θ̇=l(θ); Ω_a,Ω_b<0; \|a_p\|+\|b_p\|+\|y_p\|≤C, \|ψ_p\|≤C/d | VERIFIED | b01 C1–C8 (symbolic, generic P); b02 K0 (the paper's ψ(θ) equals the Kepler mean anomaly to 6e‑15), K4 (max\|ψ_p\|·d=6.5 as d→0) | — |
| §2.2 (cross), (variation), (crossder), (pair), (trans) (156–193) | Crossing functional formula; \|A_m\|≤C√d/\|m\|; Hölder shift bound; gradient majorant; pairing constant −16π³ | VERIFIED | (cross) b02 K1, error 4e‑13. \|A_m\| bound K2, ratio 0.147–0.175. Shift bound K3a, sup‖ΔA‖/√s=0.140; true exponent 0.87–0.93 (K3b). (crossder) K6b. 8π²·2π=16π³ in b01 C8b. Sign re-derived from V_v=−∫_r^{r₊}v | E‑1 |
| §2.3 operator K_{n,h} (194–207) | Compact, self-adjoint, K_{−n}=K_n; B=−16π³WF_E/\|Ω_b\|; reflection form of H_h | VERIFIED | By hand: ∂_pF=F_E p with p=Ṙ, then db=dy/\|Ω_b\|. b01 C9: the reflection identity holds to 1e‑10 | — |
| **Cor 3** (208–227) | One-sided criterion ∑_m∫[H_h]₊\|A_m\|²<1 ⇒ stationary; covers some non-Dini gradients | VERIFIED | By hand: pigeonhole over n; for self-adjoint K, dist(1,spec K)≤‖(1−K)u‖/‖u‖. The example has upward increments ≤Cεs^α and downward cusps. | — |
| **Lemma 4** (237–247) | At fixed y on a dyadic band: ‖Z₂‖₂≲N; ‖∇A_m‖₄≲D_*^{−1/4}‖v‖ | VERIFIED | b02 K5, K6. b02b is uniform over D_*=2⁻¹…2⁻¹⁶: sup_x∫ρ da∈[0.374,0.424]; L⁴ ratio 1.31–1.34 | — |
| **Lemma 5** (249–268) | (individual) with dyadic diameter shift; (loc) ∫_I∫G²≤C_Tε²h³ | VERIFIED | By hand: the shift y→y−3h/√j at fixed a raises b because Ω_b<0, and N=h² gives εh/(2√j). b03 L1: single peak =4h³j^{−3/2} exactly. b03 L2 and b03b: T(h)/h³=7.25→10.68, saturating near 11.7, below 8ζ(3/2)+8=28.9 | — |
| **Thm 1** + proof §3.1 (83–93, 270–327) | Compact self-adjoint approximate eigenvalue equation; relative error O_T(ε); no modulus on the moving remainder | VERIFIED | By hand, every step: below comparability, core removal, the j>h^{−1/8} branch, static numerator, functional replacement, diameter cutoff, costs (i)–(iii) recomputed per dyadic shell, harmonic sum. b03 ratios: L3 ≤1.71, L4 ≤4.25, L5a/b sup 0.67/1.14, L5c–e, L6 ≤9.81, L6b | E‑1 (line 294 uses α=½) |
| Remark after Thm 1 (329–331) | N≲a_F; N≳_T a_F²/ε; exponential upper bound on a_F | VERIFIED | b03 L8 (rectangle argument); by hand | — |
| Remark (approx) (333–335) | Signed test survives residuals η≤εN/(1+\|log N\|) | VERIFIED | The only new cost is η(1+\|log h\|)/j², which is exactly the stated threshold | — |
| **Lemma 6** + §4 equilibria (338–376) | Static fixed point in the actual field; C^j bounds uniform in (b,Δ); rigid-side example | VERIFIED | By hand: sup-metric contraction on a C^{1,1} ball, and transfer via ∂_L s≤−c. b01 C5d (d_K=3√(−2E)/M), C6 (E_b=D(b)/2, so s increases in y), C7. b07: c_Y(L) must be tuned in the actual field (L-spread 7.1e‑3 ≫ Δ), as HANDOFF says | — |
| §4.1 other sign, (J), (bw) (377–389) | J_w=½log(1/w)+O(1); positive one-sided response ~κJ_w | VERIFIED | b05 W1: J_w−½log(1/w)=−0.8948 (cusp) and −0.7988 (smooth), constant down to w=1e‑64. W1b | — |
| §5 linear oscillation (390–440) | (linear) formula; D_n spectra; (limit) κJ_w→1/λ₁; κ_± crossing; exact linear mode | VERIFIED | b04 S1: independent FFT construction of R_*z, relative error 3.4e‑16. S1b. S2 (\|sin nψ\|<n sin ψ). S3: λ₂/λ₁=0.017, one-signed eigenvector, ‖D_n‖/λ₁≤0.238. S4 (Kepler): the difference tends to 0. **b07, non-Kepler field η=0.02:** the difference goes 6.0e‑3→−5e‑5, and D₁^η−D₁⁰ is linear in η (ratios 1.96 and 3.77 vs 2 and 4) | — |
| **Lemma 7** incl. (gain) (458–496) | Inverse bounds w^{−1}; eigenvector \|e\|_{l,w}≲w^{−1}; regularity gain; Taylor forms ≲w^{−(j−1)} | VERIFIED (compressed) | By hand: multiplier sizes; the radial primitive pays one derivative; each transfer via (tune) costs ≤w^{−1}; bootstrap. The sample transfer −b_w∂_L(H/∂_L(s−Ψ)) re-derived. b05 W7 | E‑3 |
| §6.2 recursion, (power), (scalar), (small) (498–531) | b_j^*=10j−6; \|z\|+\|Ψ\|≲w^{16}; ‖z−a₀e‖=o(a₀) | VERIFIED | b05 W7 (integer bookkeeping to j=25): Q_j costs b*−4, Taylor b*−5, f_j b*−4, z_j b*−3, Ψ_j b*−2. W7b: min_j(20j−b_j^*)=16. Reversal-parity zero mean checked by hand | — |
| **Prop 8** (533–546) | Defect ≤C_{P₀,l}w^{10(P₀+1)}; ca₀≤a_F≤Ca₀ | VERIFIED | b05 W8a–c: every degree>P₀ term and the Taylor remainder (15P₀+16) have exponent ≥10(P₀+1); ‖z−a₀e‖=O(w^{26}) | — |
| **Thm 2(a)** (100) | Nonnegative C¹ equilibria →0 in C¹ with a genuine linear mode in their own field | VERIFIED | Rows §4–§5. G_b is nondecreasing and β≥0. δS has zero total mass, so the field is supported in [r₋,r₊]. Linearized distribution is C¹ along static characteristics (b_w(s) is invariant) | — |
| **Thm 2(b)** (101–106) | For each k≥2: periodic profiles, own exact Poisson field, residual O_k(a_F^k), e^{−C/ε}≤a_F≤e^{−c/ε}, non-Dini with common ϖ≤C/log(e/s) | VERIFIED (approximate profiles, as stated) | (size) ε≍κ≍1/log(1/w) and a_F≍w^{20}. b05 W2–W4: modulus ≤C/log(e/s) uniformly in w (sup constant 1.18); cusp drop exactly 1/(2log(ew/τ)), so non-Dini. Residual O(κw^{10(P₀+1)})=O(a_F^k) for P₀≥2k | — |
| **Thm 2(c)** / §7.3 (107, 587–606) | Classical VP solutions track the profiles on \|t\|≤b log(1/a_F) with errors O_{b,k}(a_F^k); shell stays C¹-small | VERIFIED | b05 W9: P₀>2k+2Cb−1 gives e(t_b)≪A^k; P₀>4Cb gives gradient error →0; energy drift A log(1/A)=o(w). Gronwall rates are independent of order (κ for e(t); O(1) star field for the flow) | E‑6 |
| **Thm 2(d)** / §7.2 (108–110, 564–585) | Any concave non-Dini μ: small C^{1,μ} size, non-Dini, any order; calibration in §7 | VERIFIED, incl. **log log(1/a_F)≍_{P₀}1/ε** (fixed-Δ(P₀) variant, order-dependent constants; with Δ→0 it is ≍1/κ, line 576) | b05 W5 on three moduli concave on all of [0,1]: Δ rule, b_w≥0, J_w−J₀/2=O(1), sup osc/μ≈1. W6a: J₀=log log(e/w). W6b: (old) with ϖ=Cε/log(e/s) forces log log(1/a_F)≳1/ε, so the construction matches that sharpness at the approximate level | E‑4, E‑5 |
| **Thm 9** (615–670) | Reflection symmetry of each p-profile about a moving center ⇒ stationary, without periodicity or Dini | VERIFIED | b06 M1–M6 (15/15 symbolic): (eo), characteristics, Lagrangian identity, R_tt=U_t+UU_r, (affine)→(affineD), rational primitive with no log, r⁻³ Laurent coefficient =L_i², dilation identities | — |
| **Cor 10** (672–675) | Single moving quadratic well excluded; asymmetry on an open set | VERIFIED | By hand: a quadratic in p with nonzero leading coefficient is even about −β/(2α) | — |
| **Thm 11** (686–720) | Quietest-phase oscillation D_min≥N e^{c_T/ε}; fixed p=0 critical point ⇒ stationary | VERIFIED | By hand: arc transport with orthogonal time-centering, √δ resonance core, absorption at δ=e^{−c'/ε}. b03 L7 gives explicit thresholds: (C,C′)=(1,1)→ε≤0.1; (5,3)→0.025; (20,10)→0.005. The package's turns.py is consistent | — |
| **Prop 12** (722–741) | If a_F≥e^{−B₀/ε}: nonzero finite-harmonic subsequential limit; positive slope differences ~ε on log-measure ≥c/ε | VERIFIED | By hand: uniform L^∞ bound on H_h from log(1/h)≤C/ε; tail norms O(1/J); weak‑* extraction; [H^∞]₊≤w*‑lim[H_h]₊ by convexity; log-measure counting | — |
| **Prop 13** (746–762) | Nonzero C¹ radial phase gradient ⇒ open regular/periodic regions; incompatible with dense Lipschitz plateaux | VERIFIED (remark conditional on P2's stated structure) | By hand: DP·J·DPᵀ=J for det DP=1, so the length element ds/\|∇f\| is preserved on regular components. The known C¹ level curve is parametrized directly, so no ODE uniqueness is needed. Joint recurrence uses an IFT rectangle | E‑7 |
| §9.2 unremoved resonances (763–) | Higher-order resonances in [ω,ω(1+CΔ)] are not removed; no exact periodic solution claimed | ACCURATE | Agrees with my own analysis of the finite inversion | — |
| Abstract (49–51) | Summary | ACCURATE | "At the two orbital turns" is a special case of Theorem 11's quietest-phase bound. No log-log claim appears in the abstract | — |

**Score:** 13/13 numbered results verified; Theorem 2 verified in 4/4 parts; both remarks verified; no result downgraded.

---

## 2. The brief's items (a)–(f), answered explicitly

Numbering: in the compiled paper the **L⁴ fold estimate is Lemma 4** and the **dyadic diameter shift is in Lemma 5**. The brief groups both under "Lemma 5".

- **(a) Theorem 1 / Corollary 3: VERIFIED.**
  - Compact self-adjoint approximate eigenvalue equation: ‖(1−K_{n,h})z_n‖ ≤ C_T εN log(2+|n|)/(1+|n|). This is square-summable, giving relative error O_T(ε).
  - The dyadic diameter shift (Lemma 5) and the L⁴ fold (Lemma 4, Young L²×L^{4/3}→L⁴ with ‖u^{−1/2}1_{u<2D_*}‖_{4/3}=3^{3/4}(2D_*)^{1/4}) are correct and uniform in D_*.
  - B = −16π³WF_E/|Ω_b|: sign and constant independently re-derived.
- **(b) Theorem 9: VERIFIED.** Only local-in-time center flows are used. Periodicity never enters.
- **(c) Theorem 11: VERIFIED.** The e^{c_T/ε} ratio comes from the √δ near-resonant core with δ=e^{−c′/ε} absorbed against εN(1+log 1/δ).
- **(d) Proposition 12: VERIFIED.** This covers the matched-exponential subsequential limit and the log-measure ≥ c/ε of positive slope differences.
- **(e) Proposition 13: VERIFIED.** It is a soft structural alternative and claims no more than that.
- **(f) Theorem 2(a)–(d): VERIFIED.**
  - Linear crossing κJ_w→1/λ₁: Kepler (b04 S4) and a genuinely L-dependent non-Kepler static field (b07).
  - Finite-order transport/Poisson inversion with w^l C^l bounds: Lemma 7, (power), Prop 8 (b05 W7–W8).
  - Two-sided e^{−C/ε}≤a_F≤e^{−c/ε}: (size) with a_F≍w^{20}.
  - Classical VP tracking on |t|≤b log(1/a_F): §7.3 (b05 W9).
  - General non-Dini modulus (b05 W5–W6). **log log(1/a_F)≍1/ε holds with order-dependent constants, in the fixed-Δ(P₀) variant only**, exactly as §7.2 (line 585) and STATUS.md say. With Δ→0 it is ≍1/κ, where κ is the C^{1,μ} size (line 576).

---

## 3. Findings (all Exposition/Scope)

**E‑1. The (variation) range understates what is used.**
- Location: lines 168–171, used at 294.
- (variation) is displayed only for 0<α<1/2. The Theorem 1 proof (line 294) uses the endpoint α=½, "the smaller of C√|x| and C/j".
- The text before the display proves that endpoint directly: the clipped angle moves by O(√(s/d)) on a support of length O(d), giving C√s in dual norm. My numerics show √s is conservative (true exponent 0.87–0.93, b02 K3b).
- Not a gap, because the bound used is proved in the paper.
- *Fix:* state (variation) for 0<α≤½, or display the √s bound separately.

**E‑2. Heavy symbol overloading.** Examples:
- B: static integral; operator ℬ; intercept B(t) (635); B₀ in Prop 12.
- b: outer turn; law b(s); shadowing multiplier b (107, 588); b_j^* (519).
- D: D(x), D_*, D_n, D(a,b), D₀ (588), 𝒟.
- F: double average in §2 vs total field in Thm 9 (619).
- U: mean potential vs center velocity (619).
- w: width vs centered momentum (619).
- A: A_m, A(t) (635), A=w^{20} (588), 𝒜.
- e: eigenvector (499), error e(t) (590), ODE constant (649).
- x: detuning (280), q-variable, initial radius (624).
- s: energy gap, reflection variable, arc length.

An expert can follow, but disambiguation is advisable.

**E‑3. Lemma 7 and §6 are very compressed.**
- Location: lines 456, 476–495, 487, 504.
- Several steps are asserted in a sentence each:
  - scaled-norm equivalence between (ψ,s,L) and physical coordinates "uniformly in the small parameters";
  - the regularity gain (gain);
  - continuity in κ "by compactness at higher orders and uniqueness";
  - the "uncut tube / cutoff only in mass" convention.
- I reconstructed each one (§4 (ii) below) and found no defect, but a reader needs more.
- *Fix:* expand each into a short paragraph. Continuity of the Lemma 6 fixed point in κ (uniform contraction) and of the simple eigenvector (Riesz projection) should be stated explicitly.

**E‑4. Theorem 2(d) does not state its calibration.**
- Location: lines 108–110 vs 572–585.
- The theorem defers the amplitude calibration to §7. §7.2 is precise:
  - Δ→0 gives κJ₀(w)→2/λ₁ and log log(1/a_F)≍1/κ (κ ≍ C^{1,μ} size; C¹ norm ≈κμ(Δ)).
  - The fixed-Δ(P₀) variant gives log log(1/a_F)≍_{P₀}1/ε, with order-dependent constants.
- A reader quoting "log log(1/a_F)~1/ε", as the audit brief does, must add the fixed-order qualifier. STATUS.md already carries it (≍_k).
- *Fix:* add the qualifier to the theorem statement.

**E‑5. The inverse-log example conflicts with the global concavity hypothesis.**
- Location: lines 110 vs 558, 576, 585.
- Theorem 2(d) assumes μ concave on [0,1]. But μ(s)=1/log(e/s) has μ″=(2−ℓ)/(s²ℓ³) with ℓ=log(e/s), so it is concave only on [0,1/e].
- The paper correctly says "near zero" and "l is concave near zero".
- *Fix:* add one line, e.g. use 2/log(e²/s) (concave on all of [0,1], μ(1)=1), or continue linearly beyond 1/e. These variants were verified in b05 W5.

**E‑6. The Gronwall factor is dropped (nit).**
- Location: line 594.
- From e(t) ≤ C∫₀^t e + C_{P₀}tD₀, Gronwall gives e(t) ≤ C_{P₀}tD₀e^{Ct}. The paper writes D₀e^{Ct}.
- Harmless under the generic-constant convention (t e^{Ct} ≤ e^{(C+1)t}), and the P₀ choice absorbs it.

**E‑7. Comparison statements depend on local unreviewed drafts.**
- Location: lines 70–75, 761, 769–770.
- The inequality (old) and the dense-plateau structure used in the remark after Prop 13 come from [P2], [P3], which are local project drafts.
- **After unblinding I checked (read-only):**
  - both files exist at exactly the SHA-256 values in verify/AUDIT.md (`5ffd33e6…`, `e466a83a…`);
  - (old) is a verbatim copy of P3's (ineq) (P3 line 34), with the same a_F and the ϖ≤2ε cap;
  - P2 line 348 states the dense locally-constant structure as described.
- The paper's own theorems do not depend on these drafts. Only the motivation (§1), the sharpness comment (§7.2) and the plateau remark do.
- I did not re-audit P2 or P3.

---

## 4. The author's three "highest-priority independent review points" (verify/AUDIT.md), adjudicated

I read these only after unblinding. All three had already been covered in the frozen blind notes. I re-read the passages afterwards.

**(i) Order of the frequency and label norms in §3: SOUND.**
- Lemma 4 controls the L²(da) norm **at fixed y**, uniformly in y. Lemma 5 (individual) is likewise an L²_a bound at each y.
- (loc) then integrates in y over an h-interval *before* the worst resonance is taken. The ∑_k peaks are periodic in y with period ω/j, and each period carries the single-peak mass 4h³j^{−3/2}.
- In the proof of Theorem 1 the three costs come from (loc) on dyadic detuning shells:
  - (i) ∫_{shell}G₂ ≤ √2 εhl;
  - (ii) the same estimate gives the stated bound directly;
  - (iii) Hölder 2-4-4 at fixed y, then ∫_{shell}G₂^{1/2} ≤ 2^{3/4}ε^{1/2}h^{1/2}l.
- I recomputed all three and they match the displayed exponents. The diameter cutoff d≥h ensures D_*≳h where the 1/D_* costs appear.

**(ii) Field regularity gain in Lemma 7: SOUND.**
- One radial derivative of the field gives the density, because ∂_r(M_enc/r²)=4πρ−2M_enc/r³. So l derivatives of ℬv need only l−1 derivatives of δS=−κβb_wR_*v.
- Derivatives that would hit b_w are transferred to L-derivatives using ∂_L s≤−c (tune), then integrated by parts. Compact β support means no boundary terms.
- Each transfer costs ≤w^{−1} in unscaled norms. The spare factor w then pays for the w^{−1} of (i).
- This gives |ℬv|_{l,w} ≲ w^{−1}‖v‖ + |v|_{l−1,w}. Bootstrapping the eigen-equation gives |e|_{l,w} ≤ C_lw^{−1}. The complement inverse follows from v=(1−Π)u+ℬv together with |Πu|_{l,w} ≲ w^{−1}‖u‖.

**(iii) Local rational function in Theorem 9: SOUND.**
- Subtracting (affineD) for L₁≠L₂ (both intercepts nonzero) gives (ar+b)F_r+3aF = cr⁻⁴+dr+e.
- Multiplying by (ar+b)² produces only r⁻², r⁻³ and r⁻⁴ terms, so the primitive has no log and F(0,·) is rational on a subinterval (b06 M5a–c).
- For small t>0, x_i(r=0) = −B_i(t)/A_i(t) ≠ 0 tends to 0 and avoids every pole of that rational function. Each representation is therefore L_i²r⁻³ plus a function analytic at 0 (b06 M5d). Agreement on an interval forces L₁²=L₂².
- Only rational functions are continued, and no physical field is continued through the star.
- The dilation step needs C²_r closeness to M/r³, i.e. ∂_rρ=O(ε). That follows from C¹ of S.

---

## 5. Replay of `verify/reproduce.sh` (on `scratch/snapshot_periodic_c1/`)

**Before running.** I read `reproduce.sh` in full. It contains no git, network or registry step. It only writes `snapshot/.replay.*`, which it deletes on exit; 0 leftovers were found afterwards. It sets the single-thread caps and disables TeX shell-escape. The environment matched the author's exactly: Python 3.10.14, NumPy 2.2.6, pdfTeX 1.40.29 (TeX Live 2026).

**Result:** `exit=0` in 5 s. Full log: `scratch/replay_reproduce.out`, sha256 `96fceafa…63d8`.

| Check | Result |
|---|---|
| integrity.py (start and end) | `PASS exact SHA-256 inventory of 17 files`, both times |
| 9 diagnostics | sign ✓, bands ✓ (max scaled integral 10.18 < 16), folds ✓ (scaled L⁴ 0.380→0.396 as width goes 0.25→3e‑5), modes ✓ (relative form error 5.7e‑5 / 3.7e‑9 / 5.0e‑15 at log 1/w=20/38/64), cusp ✓ (FD vs transferred agree to 1.6e‑10), series ✓ (inverse residual ≤3.4e‑10), order ✓ (16369 ordered partitions), affine ✓, turns ✓ |
| 23 negative controls | **23/23 rejected**, each with its exact expected `ValueError` text: `--full-layer --absolute --same-core --stack --sup --flat --anomaly --wrong-side --drop-weight --flip-transfer --lose-jac --wrong-frequency --even --finite-is-infinite --reserve --large-loss --amplitude --freeze-shift --one-speed --erase-star --advance --uncentered --no-width` |
| PDF | runner `cmp`: byte-identical, 0 final warnings or boxes |

**Independent confirmations (not relying on the runner):**
- **Own PDF rebuild.** Three pdflatex passes in `scratch/rebuild_pdf/` with the same `SOURCE_DATE_EPOCH`. The result has sha256 `80ff7515…32a8`, `cmp` byte-identical to the committed PDF. `pdfinfo` reports **21 pages** for both. The final-pass log has **0** hits for errors, warnings, over/underfull boxes, missing characters or undefined references. The pass‑1 hits are 133 reference, 5 citation and 3 rerun notices, as expected before the auxiliary files exist. `main.tex` has no `\input`, `\include`, graphics or bib dependencies.
- **`shasum -a 256 -c PACKAGE.sha256`:** target 17/17 OK; snapshot 17/17 OK.

**Cross-checks between the package diagnostics and my independent scripts:**
- bands.py peaks at 10.18 at three fixed centres. My b03b gives 10.32 when the interval position is maximised, so mine is ≥ theirs as it must be. Both are far below the hand bound 28.9.
- folds.py's flat scaled-L⁴ agrees with b02b's 1.31–1.34 uniformity.
- modes.py's Kepler limit agrees with b04 S4. b07 extends it to a non-Kepler field.
- order.py uses the same b_j^*=10j−6 and Taylor exponent 15n+16 ≥ 10(n+1) as b05 W7–W8.
- affine.py (exact rationals, prescribed force) agrees with b06 M4–M6 (symbolic, generic).
- cusp.py's sign agrees with my hand check of −b_w∂_L(H/∂_L(s−Ψ)).

**Observation (not a finding):**
- The verify scripts are model-level diagnostics. Several positive cases hold by construction: sign.py's core test integrates min{h/√m,…} over [0,h/√m], where the minimum is identically h/√m, and turns.py's width test checks √width·width^{−1/2}=1.
- The negative controls show that the runner catches the specific coded mistakes. They do not verify the analysis.
- The package says exactly this ("Those checks do not verify the proofs"; "not self-consistent VP simulations"), so there is no overclaim.

---

## 6. Blind vs unblinded comparison

- **The tally did not change on unblinding.** No package document revealed an error I had missed, and none contradicted a blind verdict.
- **STATUS.md matches the paper and my findings.**
  - Its Theorem 2(d) line ("fixed-order variant … log log(1/a_F) ≍_k 1/ε") is the qualified form I asked for in E‑4.
  - Its "two-sided law belongs to these approximate profiles" matches my scope reading of Theorem 2(b).
  - It states that the full dichotomy is open.
- **HANDOFF.md.**
  - Its stress on tuning c_Y(L) "in the actual static shell field" is consistent with b07 (L-spread 7.1e‑3 ≫ layer width).
  - Its Lemma 5 instruction ("shift downward in orbital frequency, increasing the diameter") matches my blind derivation.
- **AUDIT.md.** The development notes (a fold threshold that missed the widest window; a reversed sign in the second transverse derivative) are consistent with the final text. I verified the corrected transfer formula blind.
- **milestone.json** is an "unfiled local proposal" with review "pending" and "No registry action". This is consistent with the brief's no-registry rule. Its absolute evidence paths and hashes match the target.

---

## 7. Hostile-referee notes considered and rejected

These are points a hostile referee might raise. Each was checked and found not to be a defect.

1. *Does Lemma 5's shifted point leave Lemma 4's band?* The shift raises d by between c·h/√j and C·h/√j for every a in the band. The new diameters therefore lie in boundedly many dyadic bands.
2. *Is F_E singular near circular orbits?* F_E itself can be O(ε/d), but only WF_E (with W≍d) and ∂_pF=F_E p (with |p|≲d) enter, and both are O(ε).
3. *Theorem 9 needs R_xx and the center to be C¹?* The center is a moment ratio of a C¹ function, hence C¹. R_x is C¹ by the IFT at a w with g_w≠0, and a nonzero compactly supported profile has one.
4. *Proposition 13 with only continuous ∇f: does it need ODE uniqueness?* No. The paper parametrizes the known C¹ level curve, and area preservation alone transports ds/|∇f|.
5. *Simplicity of λ₁?* The A₁ kernel −sin ψ_x/π is one-signed, so D₁'s product kernel is positive. The Kepler ranges are nested, which gives irreducibility and hence a simple top eigenvalue (Jentzsch). Numerically λ₂/λ₁=0.017 with a one-signed eigenvector. Strict |sin nψ|<n sin ψ gives ‖D_n‖<λ₁.
6. *Does the shadowing exponent depend on order?* No. The e(t) rate is O(κ) by (size), and the flow-derivative rate is the O(1) star field. Both are fixed before P₀ is chosen.

---

## 8. Independent script inventory

All scripts are in `blind/scripts/`, with outputs in `blind/outputs/`. They were frozen in `scratch/BLIND_FREEZE.sha256` (22 files) and re-checked after unblinding: 22/22 OK.

Re-run from `blind/` with:
`OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 python3 -I scripts/<name>.py`

| Script | Scope | Final result | Correction history (all to *my test design*, never to fit the paper) |
|---|---|---|---|
| b01_chart_symbolic.py | Chart, det, angle chart, Kepler identities, twist, measure, 16π³, reflection identity | 15/15 PASS | none |
| b02_crossing_numeric.py | (cross), dual-norm bounds, (variation) endpoint, (phys), Lemma 4 | 12/12 PASS | My generic divided difference was 0/0 at θ=0. `max()` silently skipped the NaN, making K0b vacuous. Fixed with a closed-form Kepler D (itself checked symbolically) and a NaN-raising accumulator. Also fixed a sqrt-domain bug |
| b02b_lemma4_uniformity.py | Lemma 4 uniformity, D_*=2⁻¹…2⁻¹⁶ | PASS | none |
| b03_counting.py | Lemma 5 counting, Thm 1 costs, harmonic sums, Thm 11 thresholds, rectangle remark | 13/13 PASS | L7 first tested ε outside "ε sufficiently small". Re-posed as an explicit threshold ε₀ |
| b03b_loc_saturation.py | (loc) sum to h=0.00625 | saturates near 11.7 < 28.9 | none |
| b04_linear_operator.py | (linear) via FFT torus, D_n spectra, Kepler (limit) | 8/8 PASS | S2's strict `<` tied at ψ=1e‑6 by roundoff (gap ~1e‑18). Now strict on the interior, plus the induction proof |
| b05_construction_scalings.py | J_w, moduli, cusp, general μ, log-log, exponent bookkeeping, Prop 8, shadowing | 18/18 PASS | W4 had float cancellation. W5: my first μ examples were not concave on [0,1], which produced finding E‑5 |
| b06_moving_centers.py | Theorem 9 algebra end-to-end | 15/15 PASS | Replaced a sympy `series` crash with a limit-based Laurent coefficient. Replaced a vacuous M3b with a real chain-rule identity |
| b07_linear_limit_perturbed.py | (limit) in an L-dependent non-Kepler static field | PASS | Moved the energy bracket above the circular-orbit energy. Dropped the η=0.05 sweep (bracketing) and added a small-η linearity test. NumPy `trapz` deprecation lines were filtered from the stored output |

---

## 9. Limitations of this audit

1. **Single reviewer, by hand plus model numerics.**
   - Numerics use Kepler families and one prescribed non-Kepler bump (b07). No self-consistent VP solve was run, and none is claimed in the paper.
   - Constants that are "uniform in the small parameters" were tested on representative families but not re-proved with explicit constants. This covers the Lemma 6 C^j bounds, the scaled-norm equivalence and the Lemma 7 constants.
2. **Asymptotic statements can only be exhibited, not proved, numerically.** Examples are the ε₀ thresholds in Theorem 11 and the w→0 limits in (limit).
3. **[P2] and [P3] were not re-audited.** Only their hashes and the quoted statements were checked (E‑7).
4. **Open questions.** The paper's own open questions are out of scope here, and I agree they are open: higher-resonance compatibility at a fixed width, and exact periodic C¹ branches.

---

## 10. Timeline and hash ledger

Full log: `scratch/blind_timeline_c1.log`.

| Step (UTC, 2026‑12‑18) | Event |
|---|---|
| 18:25:10 | **Start pin.** PACKAGE.sha256 `47d81622ee0c55a51e783691a6a61c0baf9a5e1beba390fcfe1f586c1944d16c` (17 entries, `shasum -c` 17 OK). main.tex `4701d6061d4848640058bac25b07fd34dc2d81a535e6bde4166bb1cb262907cc`. main.pdf `80ff75151cdd77d4153dc99530bef00f85236868fddfae724ca6108d0d7b32a8`. Full 18-file manifest `4ed6ae30908a207b333302997633439fe4a5cd115f9b47f82c17e43ed2df9b56` |
| 18:25:16 | Snapshot copied; manifest identical; snapshot not opened during the blind phase |
| 18:25:20 | **Blind phase begins.** Only `paper/main.tex` opened |
| 18:56:10 | Legend lines 38–44 of the *non-target* REVIEW_ALLTIME_SHELL_V2.md consulted |
| 19:20:07 | **Blind freeze.** 22 files; `BLIND_FREEZE.sha256` sha256 `09e4634da7e5285ac6bfff09a03507deb5eb831015cb372b123dd5fb93017cf9`; target drift check clean |
| 19:20:13 | **Unblind.** STATUS.md, HANDOFF.md, milestone.json, verify/* read from the snapshot |
| 19:21:09 | **Replay**: exit 0 in 5 s (§5) |
| 19:27:00 | **End pin.** PACKAGE.sha256, main.tex and main.pdf unchanged. End full target manifest sha256 `4ed6ae30…2b56` = start. Target start==end, snapshot start==end, target==snapshot: all IDENTICAL |

The review's own sha256 is appended to the timeline log after writing.
