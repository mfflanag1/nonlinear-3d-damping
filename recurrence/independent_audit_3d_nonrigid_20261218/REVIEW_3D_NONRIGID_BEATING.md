# Independent review — *Beating quadrupoles in a compact star*

**Strict blind hostile cross-model audit** of `recurrence/frontier_c_3d_nonrigid_beating/` (research draft of 18 December 2026).

| | |
|---|---|
| Package under audit | `recurrence/frontier_c_3d_nonrigid_beating/` (15 files) |
| Author | GPT-6.3-Astra max per the commission. The package metadata says "Codex, Frontier C, 3D nonrigid beating". |
| Manuscript | `paper/main.tex` (1251 lines, sha256 `531c7d65…0dcf8`) and `paper/main.pdf` (16 pp., sha256 `767e1d4e…0c168`) |
| Auditor | Claude Opus 5.5 (`claude-opus-5-5`) in Claude Code. This is a different model family from the author. |
| Audit window | 2026-12-19T01:46:35Z to 2026-12-19T02:50:01Z UTC (18 Dec 2026, local UTC−5) |
| Protocol | Two phases. Phase A (blind) used `main.tex` alone. The blind scripts were frozen and hashed. Phase B then unblinded and replayed the package. |
| All outputs | Only in `recurrence/independent_audit_3d_nonrigid_20261218/` |

---

## 1. Verdict

**ACCEPT as a correct conditional research draft. There are 0 F, 0 SG, 0 LRG and 0 FS findings, 4 ES findings and 7 observations.**

* **Theorem 1 is correct, conditional on what it imports from Release 32.** It imports eq. (2.4) and the launch clause of [train, Thm 1.2]. I checked against the pinned Release 32 source that it supplies every imported item (table in §5): the norms, the horizon, ε = δ^b, the odd zero-field ε² correction, the ε^{3/2} comparison, the exact rates λᵢ, and the launch properties. That includes the positive set being exactly 𝔅. I also checked that Release 32 never uses spectral order, so the paper's claim that "the lower eigenvalue need not be second" is justified. One defect: the theorem's hypothesis cites only (2.4) (ES-1), and its quantifier on m₁, m₂, λ₁, λ₂ reads as universal (ES-2).
* **The other numbered results are correct as stated, under their stated hypotheses.** These are Lemma 2, Lemma 3, Theorem 4, Corollary 5, Proposition 6, Theorem 7, Theorem 8, Theorem 9, Lemma 10 and Corollary 11. Every proof was re-derived by hand in the blind phase. Ten independent single-threaded scripts (186 checks, 0 failures in their frozen form) corroborate every computable identity and constant. This includes the absorption constant K₀ of Theorem 9 and Lemma 10's central limit **on actual polytropes** (k = 3/2, 5/2), with a brute-force spectral cross-check.
* **The replay passes.**
  * All hashes match (PACKAGE 14/14, INPUTS 6/6), and both diagnostic logs are byte-identical.
  * The three-pass TeX build has clean final passes (0 warnings in passes 2 and 3 and in the final log).
  * The PDF is rebuilt **byte-identically** (`cmp`) three times.
  * **11/11 adversarial mutations of the replay itself are caught** at the intended gate.
* **There is no overclaim on Rung 7.** The paper, STATUS, HANDOFF, AUDIT and milestone all leave the fixed-launch decision open. The contract quotation is verbatim. The paper offers neither a negative witness (no all-future box, no unbounded pairs on one launch, no late gap) nor convergence on an open set.
* **Hygiene is clean.** The package is unchanged: SHA-256 15/15, sizes, mtimes and the tree are all identical. No git command was run, no registry or shared file was written, and all runs were single-threaded.

The audit does **not** establish two things, and the package does not claim them either. First, Theorem 1 inherits the provisional, unreviewed status of Release 32, and through it the status of Release 29 v2 and [B]. This audit checked the Release 32 to present-paper interface, not Release 32's proofs. Second, the ω³ rate (Corollary 11) belongs to the externally driven **linear** equation and is not a loss law for the autonomous problem.

---

## 2. Finding-code rubric (verbatim campaign rubric)

| Code | Name | Definition |
|---|---|---|
| **F** | Fatal | A stated result is false, or its proof fails in a way that cannot be repaired without changing the claim. |
| **SG** | Substantial Gap | A step is missing or invalid, and repairing it needs a genuinely new argument or a materially stronger hypothesis. |
| **LRG** | Local/Repairable Gap | A step is missing or invalid, and standard tools repair it without changing any statement. |
| **FS** | Formula Slip | A wrong constant, sign, exponent or index in a formula that does not change any stated result. |
| **ES** | Editorial/Scope Slip | A defect in notation, wording, metadata, citation or scope description that affects no mathematical content. |
| OBS | Observation | Not a defect. Recorded for the reader. |

| F | SG | LRG | FS | ES | OBS |
|:-:|:-:|:-:|:-:|:-:|:-:|
| **0** | **0** | **0** | **0** | **4** (ES-1 … ES-4) | 7 (OBS-1 … OBS-7) |

---

## 3. Findings

**ES-1 — Theorem 1's hypothesis names only (2.4)** (main.tex L100: "Assume the tracking input \eqref{input} below").
* **What else the theorem uses.** Its conclusion asserts classical solutions with mass M, zero first moments, connected positivity, Cartesian C¹ launches and positive set 𝔅. That assertion and the proof both import the **launch clause** of [train, Thm 1.2] (L280–282: "We take from … the existence of nonnegative classical launches with the mass, moments, connected positivity and C¹ convergence …"; L300–301: invariant cutoffs preserve 𝔅).
* **Why this is only ES.** The import is stated in the same section and repeated in HANDOFF ("restated as (2.4), together with the launch properties") and AUDIT. Nothing is hidden; the defect is the theorem's wording.
* **Fix.** "Assume the tracking input of Section 2 (the launch clause and (2.4))".

**ES-2 — Theorem 1's quantifier on m₁, m₂, λ₁, λ₂** (L111: "For fixed nonzero real m₁, m₂ and λ₁>λ₂>0, uniformly there").
* **The problem.** These symbols appear here for the first time. Read literally, the sentence is a universal quantifier, and the spread formula (1.3) is false for arbitrary values.
* **What the proof uses.** The proof uses the eigenvalues of Lemma 2 (L190–197) and mᵢ = (2/15)(uᵢ, k₀)_μ.
* **Fix.** "There are nonzero real m₁, m₂ and λ₁>λ₂>0, given by Lemma 2, such that, uniformly there, …".

**ES-3 — Symbol overload.** No mathematical content is affected, but the readability cost is real.
* **B** stands for the positive set 𝔅, a traceless matrix, B(y) = 2yU(√y), B₁(τ) and B = 1−𝒥𝒥\*.
* **d** stands for the force distance, the cutoff radius of Lemma 3, d₀ and d(τ,E).
* **m** stands for the moments mᵢ, an exponent and a planar order; M is the mass.
* **H** stands for the energy space ℍ, the average H = CV, a Hessian and the drive.
* **K** stands for the box, the Gram kernel, K(s) and K₀.
* S, T, C and η are reused in the same way.
* §§5–6 reuse **δ** as the field scale on its own clock. This one is flagged in the text and in STATUS.

**ES-4 — The package's verification wording overstates some controls.** Several "Controls rejected" items cannot fail, whatever the mathematics:
* (i) The "long-interval focusing" control is `r**3 > 100000*r**6` at r = 1/128 (`mechanics.py` L40). No flow is simulated.
* (ii) The "varying critical values" control is `values[0] != values[1]` with values (−a, a) for a = 1, 3/2 (L107–110).
* (iii) The "single-speed control" is `abs(m+0) == abs(m-0)` (L57).
* (iv) In `threshold.py`'s double-Abel test, c₁c₂ = 1/(p+1) holds by construction of the update ratios. Only the two initial values carry information.
* (v) `replay.py`'s "One-byte change rejected" compares the hash of a mutated byte string with the target hash, which cannot coincide.

AUDIT.md rightly says that the diagnostics prove nothing. Even so, the log lines read like falsification tests. The real replay gates do work: §6.3 shows my 11 mutation controls being caught. No mathematical content is affected.

**OBS-1 — Dense proof steps, no gap found.**
* Theorem 1's proof bounds one phase derivative by Cδρ^{-m} in about six lines.
* §4 (L515–527) argues smoothness of T and α in (E, J²) up to J = 0 by "smooth and even in l after the cosine substitution".

I re-derived both in outline. S3 and S9 confirm that α > 0 is continuous up to J = 0 and that K(ω) → K₀ at rate ω², which matches the claimed regularity.

**OBS-2 — The apsidal gap shrinks as k → 7/2.** The uniform gap 2π − Δ ≥ c(k) becomes very small for k near 7/2. S3 computed 2π − Δ for near-circular orbits at energy fraction 0.999:

| k | 1.2 | 1.5 | 2 | 3 | 3.4 |
|---|---|---|---|---|---|
| 2π − Δ | 1.365 | 1.040 | 0.512 | 0.0167 | 3·10⁻⁴ |

The paper claims c > 0 only for each fixed k, which is correct. The constants of §§4–7 degenerate accordingly.

**OBS-3 — Corollary 11's threshold in ω depends on H.** The quantifier order in the statement is correct (H is fixed first, L1115–1120). AUDIT.md also disclaims any uniform bound over normalized profiles. This is not a defect.

**OBS-4 — Lemma 3's proof gives slightly more than it states.** The proof gives C(1+L)d + CA(Λ^{1/4} + L_IΛ^{3/4}) with Λ = log(2/d), which is stronger than the stated C(1+L_I)(d + AΛ). The extra strength is not needed.

**OBS-5 — The title "A nonlinear equation on radial lines" can mislead.** Equation (5.2) is linear in the unknown P. "Nonlinear" refers to two things: the bracket {q, V} becomes leading order (the torque), and the characteristics are nonlinear (a particle on S²). The title is accurate but easily misread. Similarly, the abstract's "fixed interior harmonic drive" means time-harmonic.

**OBS-6 — The contract quotation omits an administrative prefix.** It leaves out the start of `CONTRACT.md` line 3: "Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md." The operative paragraph itself is reproduced verbatim in main.tex L1202–1204 (where `--` stands for the en dash) and in STATUS.md L16.

**OBS-7 — Theorem 1 rests on a provisional chain.** The chain is Release 32, a provisional draft of 18 Dec 2026, which rests on Release 29 v2 [D] §§7–9 and on [B] (all-time hypotheses, block formula (50) and the clipping estimates). This is declared in main.tex L130–136, STATUS, HANDOFF and AUDIT. §§4–7 do not depend on this chain.

---

## 4. Result-by-result verdicts

| Result (main.tex line) | Claim | Blind hand check (Phase A) | Independent numerics (blind) | Phase B cross-check | Verdict |
|---|---|---|---|---|---|
| **Thm 1** (L99) | **Box:** one box K contains every particle for \|t\| ≤ c_bδ^{-1-b}log(1/δ). **Spread:** s = 2δ^{1+b}\|m₁e^{2iλ₁δt}+m₂e^{2iλ₂δt}\| + O(δ^{1+b+η}). **Gaps:** at beat-separated times, \|Δs\| ≥ cδ^{1+b} and d(F,F′) ≥ c′δ^{1+b} after independent translations and rotations. **Beats:** δ^{-b}log(1/δ) of them. | **Proof steps:** the source identity, the four L² costs, the field of the removed part, the work identity of the changing main potential, and the o(1) total drift. **Force gap:** cutoff linear and quadratic tests for \|b\| ≤ 4R_K and the mass test for \|b\| > 4R_K. **Spread:** comes from the rotating planar quadrupoles B_θ. | S1 13/13, S4 6/6, S5 11/11 | Every imported item is supplied by Release 32 (§5). Equation numbers in HANDOFF and AUDIT resolve correctly. | **CORRECT, conditional on (2.4) and the launch clause of [train].** ES-1, ES-2 |
| **Lem 2** (L190) | On a small D there are a top eigenfunction u₁ > 0 and a second positive eigenvalue whose moments satisfy m₁, m₂ ≠ 0 | **Positivity:** K > 0 on a small square, then Jentzsch. **m₂ ≠ 0:** varying both endpoints gives a Gram-determinant contradiction (K₁₁K₂₂ = K₁₂²). **Formulas:** m(u) = (2/15)(u,k₀)_μ including its sign; S₂h = 5R³δ_R. | S2 28/28; S8 8/8 (FEM, k = 3/2; details below the table) | Release 32's lem:rank gives λ₁ > λ₂ > 0, u₁ > 0 and C¹ | **CORRECT** |
| **Lem 3** (L309) | ∫_I \|F_g(X)\| ≤ C(1+L_I)(d + A log(2/d)) | Dyadic kernel majorant, pieces of length c/√Λ, and the two-time volume argument | S4: dyadic ratio ≤ 4.0; double-time integral ratio ≤ 1.842 | AUDIT's description agrees | **CORRECT** (OBS-4) |
| **§4 geometry** (L473–542) | y = r², C_s = B[a₋,a₊,y], J² = a₋a₊C_s(0), (Δ−π)/T = αJ with α > 0, ν = 2αJ, π < Δ ≤ 2π−c, Jacobian −2C_s(a₋)C_s(a₊) | All by hand | S3 62/62 for k ∈ {1.2, 1.5, 2, 3, 3.4} (details below the table) | Consistent with [drift] §8.1 | **CORRECT** (OBS-1, OBS-2) |
| **Thm 4** (L568) | Necessary limiting equation (5.2) on J ≍ √δ | Scaled measure 8π²T dE du dσ(e) d²Y/(2π), Hardy's inequality, the weak form, and the torque coming from the nonlinear bracket | S6: tangency and zero divergence with a generic cubic W; the control with a Y-dependent torque fails | AUDIT "radial layer" agrees | **CORRECT** |
| **Cor 5** (L652) | Unavoidable phase error ≳ δ^{3/2} for compact-action outer targets | Equation (5.5), the great-circle (Funk) argument, and P_{2j}(0) ≠ 0 | S7: P_{2j}(0), P_odd(0) = 0, and the multipliers P_l(0) for l = 1…5 | — | **CORRECT** |
| **Prop 6** (L699) | P_B = −N/(2K) solves (5.2) with \|Y\|^{-2} asymptote | Cofactor (Neumann) invariants | S6: exact SymPy for general symmetric traceless B; the +cof and "B instead of cof" controls fail as they should | `mechanics.py` `oscillator()` agrees | **CORRECT** |
| **Thm 7** (L736) | Critical-value condition (5.7) under C¹_τC² scaled convergence through Y = 0 | Periodic primitive b_δ, avg(B·Hb) = 0, symmetric Hessian | S6: P_B(e₁,0) = P_B(e₃,0) = 0 while ±a is required; linearisation determinant 3.92 | `mechanics.py` `critical()` agrees | **CORRECT** under its explicit strong hypotheses, which go beyond the contract topology (stated) |
| **Thm 8** (L842) | The radial mean rotates at each energy under Cartesian C¹ convergence; overlapping planar speeds are excluded | Sign of (6.1); two-speed cross term (8/15)W₁W₂cos2(ω₁−ω₂)τ | S7: (Q,Q) = (4/15)cos2Δ; the two-speed control oscillates (peak-to-peak 0.8) | — | **CORRECT** |
| **Thm 9** (L938) | For each 1 < k < 7/2: S⁺ and R⁺ exist; S⁺ = S(0) + 2ω²log(1/ω)K₀ + O(ω²); Im S⁺ = πω²(K₀+o(1)); (7.4) holds; strict positivity; no eigenfield | Derived (7.8), K₀ and the PV/log term ω²K(ω)[log((ν₀²−ω²)/ω²) + iπ]; Im R = R\*(Im S)R; no eigenfield via the a.c. spectral measure and invertibility of 1−S⁺ | S9 15/15 on real polytropes; S10 19/19 (details below the table) | `threshold.py` flat-K coefficients agree | **CORRECT** |
| **Lem 10** (L996) | X(E,0)v = −∫v dp_{E,0} | By hand | S9(a): relative error \|X+∫v dp\| = 5e-3, 5e-5, 5e-7, 5e-9 for J/J_c = 10⁻¹…10⁻⁴ (quadratic in J), at three energies, k = 3/2 and 5/2 | `threshold.py` toy orbit agrees | **CORRECT** |
| **Cor 11** (L1114) | lim ‖B^{1/2}q‖²/t = 2ω Im⟨R⁺H,H⟩ = 2πω³(⟨K₀R₀H,R₀H⟩ + o(1)) > 0 | p = B^{1/2}q, the q_z identity, Stieltjes, and Fejér mass 2π | S10 (details below the table) | `threshold.py` `response()` agrees | **CORRECT** (OBS-3) |
| Resonant-cancellation paragraph (L1169) | In a classical periodic phase solution the nonlinear bracket must cancel the self-consistent field on the (−1,2) line | Derivation verified | — | HANDOFF item 4 agrees | **CORRECT** (a remark, not a theorem) |
| Degree-four remark (L1185–1198) | Weight 5/32; possible (−3,4) small divisor near Δ = 3π/2; no full degree-4 claim | Verified | S7: 5/32 exact | `threshold.py` `weights()` agrees | **CORRECT; honest non-claim** |
| §8 contract table (L1200–1232) | 4 of 7 conditions hold on finite trains, 3 are open, and the decision is open | Text check | — | Verbatim quote; STATUS, HANDOFF, AUDIT and milestone agree (§7) | **NO OVERCLAIM** |

Details for the cells marked "below the table":
* **Lemma 2, S8.** FEM for k = 3/2 on the rectangle E-fraction [0.30, 0.38] × J/J_c [0.20, 0.30].
  * Coercivity constant 0.558, and K > 0 on D×D.
  * λ₁ = 3.09e-4 > λ₂ = 2.68e-6.
  * m₁ = 2.278e-2 and m₂ = −2.440e-3, stable from Nr = 120 to 200.
  * The independent moment route agrees to 2.5e-5, as expected at O(h²).
  * Dropping the p₂²U\*U term changes k₀ by 51% (control).
* **§4 geometry, S3.**
  * T and Δ agree with direct orbit integration to ≤ 3e-9; the identity (Δ−π)/T = αJ holds to 1e-9.
  * α ranges over [0.022, 0.107].
  * max Δ/π = 1.298, 1.343, 1.423, 1.594, 1.660 for k = 1.2, 1.5, 2, 3, 3.4.
  * The Kepler (Δ = 2π) and harmonic (Δ = π) controls are exact.
* **Theorem 9, S9.**
  * K₀ = 8.6486e4 (k = 3/2, v = r²) and 8.8396e5 (k = 5/2).
  * K(ω)/K₀ − 1 for ω = 0.04 to 0.0025: from −1.26e-1 to −5.26e-4 (k = 3/2) and from −2.40e-1 to −1.16e-3 (k = 5/2). The decrease is ∝ ω².
  * At ω = 0.01, a brute-force Gaussian-smoothed Im S/(πω²) agrees with (7.8) to +0.96%, which is the expected smoothing bias.
  * Control: v = 0 inside the star gives K₀ = 0.
* **Theorem 9, S10 (toy model).** Im S⁺ = πω²K holds exactly. The real-part remainder divided by ω² tends to −κγ_E, so it is bounded.
* **Corollary 11, S10.**
  * Direct DOP853 integration reproduces 2ω Im R⁺ to 2e-12 (ω = 0.4) and 1.3e-9 (ω = 0.2).
  * The ratio to the ω³ law tends to 1.0002 at ω = 0.003.
  * Controls: the wrong boundary value R⁻ predicts a negative rate, and a spectral gap at the drive frequency keeps the response bounded.

---

## 5. Theorem 1's declared dependence on Release 32, checked item by item

Release 32 is `recurrence/track_b_slow_recurrence/paper/main.tex`, sha256 `9486ddd7…560f`, which matches `verify/INPUTS.sha256`. The present paper declares its imports in the paragraph "Finite tracking input from Release 32" (main.tex L271–302) and cites [train, Thms 1.1–1.2, §§3, 4, 6].

| Imported item (main.tex) | Where Release 32 supplies it | Status |
|---|---|---|
| (2.4): sup over \|t\| ≤ T_δ = c_bδ^{-1-b}log(1/δ) of the L²_z phase error (dz = dx dv, L89) plus the ℍ field error, bounded by C a δ^{η₀} with a = δ^{1+b} | Thm 1.2(1), eq. (vp) (L134–146): ‖(f_δ−f_*)/δ − wq[A(δt)]‖_{L²(dx dv)} + ‖(U−U_*)/δ − ℛA(δt)‖_ℍ ≤ Cδ^{b+η} on the same T_δ | ✓ after multiplying by δ |
| ε = δ^b | Thm 1.2(1), L137 | ✓ |
| A^ε = d₀ + εB₁ + ε²B₂ + O(ε^{3/2}), with B₁ = u₁Q_{λ₁τ} + u₂Q_{λ₂τ} (**rates exactly λᵢ**), d₀ = 𝟙_D J n₃, and Q_θ = Q cos2θ + X₂ sin2θ | eq. (ansatz) L365–371; d₀ = 𝟙_D Jz at L316; Ḃ₁ = LB₁ | ✓ Definitions identical, symbol for symbol |
| The odd ε² correction has zero field | "It is odd, so 𝒢B₂ = 0" (L380) | ✓ |
| The comparison with the actual slow solution costs O(ε^{3/2}) in label norm | Lemma comp (L390, eq. (st)); proof of Thm 1.1 (L423); (altcompare) L814; §6 closes (vp) "with η = b/2" (L833) | ✓ This gives η₀ ≤ b/2 exactly as main.tex says. Expanding q[A^ε] = d₀ + εq[B₁] + ε²B₂ + O(ε^{3/2}) leaves the error δ·O(ε^{3/2}) = a·O(δ^{b/2}). |
| The static maps into the two norms are bounded | (static), (lip) and the coercivity in R32 §2 | ✓ |
| Hypotheses are only positivity on D, bounded C¹ profiles and two distinct positive eigenvalues; **spectral order is not needed** | lem:rank (L273) gives λ₁ > λ₂ > 0, u₁ > 0 and C¹. §§3–6 use only Δ = λ₂−λ₁ ≠ 0, λᵢ ≠ 0 (in the extraction Mᵢ), bounded profiles and J bounded below on D. A grep of L443–1105 finds no use of eigenvalue order. | ✓ The claim "the lower eigenvalue need not be second" is justified, so Lemma 2's u₂ is admissible. |
| Launches are nonnegative and classical, with the same mass, zero first moments, connected positivity, Cartesian C¹ convergence, and **positive set exactly 𝔅** through invariant cutoffs | Closing clause of Thm 1.2 (L159–163); §4 "Preparation": f_δ(0) = f_* + δwψ_δ (eq. (launch), L482); "angular averaging gives exact mass, and inversion gives zero … moments" (L485); "The positive set remains 𝔅" (L487); the C¹ change tends to 0 at a power rate | ✓ |
| No bound on late support | "No bound on their later support is assumed" (L162) | ✓ main.tex L302 says the same |
| b is small | Thm 1.2: 0 < b < b₀, with b₀ < min(b_*/2, ζ/4) (L810) | ✓ "for each sufficiently small fixed b > 0" |

**Conclusion.** The dependence is exactly as declared. Theorem 1 is a correct consequence of the launch clause plus (2.4) and the present paper's own Lemmas 2–3. Release 32 itself is provisional (OBS-7).

---

## 6. Independent check summary

### 6.1 Phase A: blind scripts (main.tex only), frozen at 2026-12-19T02:33:43Z

All scripts are single-threaded and niced. The shared module is `blind/polytrope_core.py`: a Lane–Emden solver (DOP853, rtol 1e-13), orbit quadratures (Peano kernel and Gauss–Legendre) and direct orbit integration.

| Script | Results targeted | Checks | Key evidence | Negative controls (all fail as they should) |
|---|---|:-:|---|---|
| S1 `beat_inertia` | Thm 1 inertia and beat algebra | 13/13 | Eigenvalues ±\|Z\|, 0; spread 2a\|Z\|; beat extremes \|m₁±m₂\|; gap 2min\|mᵢ\|; ∫Q nnᵀ = 2B/15; 4th moments 2tr(BB′)/15; invariance under rigid motions | A complex phase kills the gap; a single real B gives 2\|Re Z\| |
| S2 `static_identities` | §2 forms, Lemma 2 ingredients, label measure | 28/28 | S₂(h,φ) = 5R³φ(R); coercivity ODE identity; ground-state identity (≤ 4e-14); ∫dμ U(v²) = ∫4πr²ρ_w v² (≤ 1.3e-12, k = 1.2, 1.5, 2.5); Abel/Beta (8e-10) | Missing-π measure; cut-h test |
| S3 `orbit_geometry` | §4 | 62/62 | Five indices k; direct-orbit T and Δ (≤ 3e-9); (Δ−π)/T = αJ (1e-9); B″ > 0 and decreasing; Jacobian; near-circular limit 2π/√(1+rm′/m) | Kepler Δ = 2π and harmonic Δ = π, both exact |
| S4 `lemma3_kernels` | Lemma 3 | 6/6 | Monotone s·log(e+1/s); dyadic ratio ≤ 4.0; double-time integral ratio ≤ 1.842; piece count | Log growth without the cutoff |
| S5 `exponents` | Thm 1 exponent bookkeeping | 11/11 | Drift → 0 for three parameter sets; beat count ≍ δ^{-b}log(1/δ) | b ≥ κ/2 fails; the naive aT bound diverges |
| S6 `layer_prop6` | Thm 4, Prop 6, Thm 7 | 15/15 | Exact SymPy invariants K and N; X·∇P_B = 0; asymptote O(\|Y\|^{-2}); P_B(e₁,0) = P_B(e₃,0) = 0 | +cof; B instead of cof; Y-dependent torque |
| S7 `legendre_rotation` | Cor 5, Thm 8, weights | 9/9 | γ₀ = 1/4 and γ_{±2} = 3/8, exact and by Monte Carlo; 5/32; (Q,Q) = (4/15)cos2Δ | The two-speed path oscillates |
| S8 `lemma2_fem` | Lemma 2, illustrated | 8/8 | See §4 (m₁ = 2.278e-2, m₂ = −2.440e-3) | Dropping p₂²U\*U changes k₀ by 51% |
| S9 `absorption_constant` | Thm 9, Lemma 10 on real polytropes | 15/15 | See §4 (K(ω) → K₀ as ω²; brute-force Im S; quadratic Lemma 10 limit) | v = 0 inside ⇒ K₀ = 0 |
| S10 `toy_rate` | Structure of Thm 9; Cor 11 | 19/19 | Im S⁺ = πω²K; remainder/ω² → −κγ_E; ODE growth = 2ω Im R⁺ (≤ 1.3e-9); ω³ law | R⁻ gives a negative rate; a spectral gap gives a bounded response |
| **Total** | | **186/186** | | |

**First-run failures, all on my side** (documented before the freeze in `blind/NOTES_A.md` and the script comments; none indicated an error in the paper):
* S3: a 14×14 Hermite–Genocchi rule could not resolve B″ for k ≥ 3. I replaced it with a Peano-kernel quadrature in r and relaxed the tolerance from 1e-10 to 1e-9.
* S4: I had set a constant to 2 when the true ratio is about 3.
* S8: I demanded 1e-6 agreement from an identity that is only O(h²) after discretisation.
* S10: the QUADPACK principal value hits its floor at ω = 3e-4. I replaced it with the exact closed form via Ei.

The freeze manifest is `hashes/blind_freeze.sha256` (26 files; the manifest's sha256 is `1ca21e93…bd97a`). It re-verified 26/26 OK at the end, and `blind/` is read-only.

### 6.2 Phase B: clean snapshot replay (read-only originals, copies under `scratch/`)

* **Manifests.**
  * `PACKAGE.sha256`: 14/14 OK on the original (read-only `shasum -c`) and inside the replay. The replay also checked full inventory coverage and the receipt in `milestone.json`.
  * `INPUTS.sha256`: 6/6 OK in place, and again inside a snapshot that mirrors the six inputs at their relative paths.
* **Replay 1** (`sh verify/reproduce.sh --with-inputs`) and **Replay 2** (default): both exit 0 (`logs/replay_*.log`).
* **Diagnostics.** `mechanics.log` and `threshold.log` were regenerated byte-identically.
* **TeX.**
  * Engine: pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026), three passes, `-no-shell-escape`.
  * Pass 1 has 92 first-pass warnings, all expected (undefined references before the `.aux` file exists). **Passes 2 and 3 have 0, and the final `main.log` has 0 warnings.** Its only grep hits are package banner and info lines for `infwarerr` and `rerunfilecheck`.
  * The output has 16 pages, 11 numbered results (thm.1–thm.11) and 29 equations, and every page anchor is present.
* **PDF.** All three rebuilds (two replays and my own `build.sh` with its logs kept, in `scratch/own_build/.../.make/`) are **byte-identical** to the shipped `paper/main.pdf` by `cmp`: sha256 `767e1d4e…0c168`, 446,990 bytes. The build does not depend on its path because of `\pdftrailerid{}`, `\pdfinfoomitdate=1` and `SOURCE_DATE_EPOCH=1797595200`. This was confirmed by building at a different absolute path.
* **Cross-references** (from my `.aux`): (2.4) = input, (5.2) = kin, (5.6) = neumann, (5.7) = criticalconst, (7.4) = Kzero. These match every equation number quoted in HANDOFF and AUDIT.

### 6.3 Adversarial negative controls on the replay machinery (`phaseB/negative_controls.py` → `logs/negative_controls.log`)

Each control used a fresh copy of the original. Where needed, `PACKAGE.sha256` and `milestone.json` were re-pinned so that the gate under test, not an earlier one, is the one exercised. The mutated copies were deleted afterwards (they can be regenerated) so that no altered package text remains.

| Case | Mutation | Expected gate | Result |
|---|---|---|---|
| c0 | none (baseline) | exit 0 | ✓ exit 0 |
| c1 | flip one byte of `main.tex` | `digest mismatch paper/main.tex` | ✓ caught |
| c2 | add a stray file | `inventory difference` | ✓ caught |
| c3 | edit HANDOFF and re-pin only the manifest | `receipt digest` | ✓ caught |
| c4 | alter one line of `mechanics.log`, fully re-pinned | `byte mismatch mechanics` | ✓ caught |
| c5 | one visible glyph change in `main.tex`, fully re-pinned | `byte mismatch PDF` | ✓ caught |
| c6 | inject `\ref{no-such-label}` | TeX warning, undefined | ✓ caught by `build.sh` |
| c7 | inject an overfull `\hbox` | `Overfull` | ✓ caught |
| c8 | change the mirrored `CONTRACT.md` | `changed context …CONTRACT.md` | ✓ caught |
| c9 | alter the contract quote in STATUS.md, re-pinned | `status quotation` | ✓ caught |
| c10 | alter the contract quote in main.tex, re-pinned | `contract quotation` | ✓ caught |

**Result: 11/11.** The replay's real gates are meaningful. Only its self-reported "One-byte change rejected" lines are tautological (ES-4).

### 6.4 Package diagnostics compared with the blind results

Every statement in `mechanics.py` and `threshold.py` agrees with my blind results:

| Package diagnostic | Agrees with |
|---|---|
| Dyadic sums | S4 |
| Inertia and Gram identities | S1 |
| Cofactor invariants | S6 |
| Closed-primitive pairing | S6 |
| Weights 1/4, 3/8, 5/32 | S7 |
| Double-Abel identity | S2 |
| X → −(radial mean) | S9(a) |
| Scalar dressing | S10 |
| Flat-K log and absorptive coefficients | S10 |

The package diagnostics are toy-level, as AUDIT.md says: rational algebra and one non-stellar quartic well. They certify no stellar quantity. The blind S3, S8 and S9 supply the stellar-level corroboration on actual Lane–Emden polytropes that the package lacks.

### 6.5 Spot checks of the cited works (all read-only and hash-pinned)

| Citation | Claim in main.tex | Finding |
|---|---|---|
| [contract] `angle_time/notes/CONTRACT.md` | Verbatim operative paragraph (L1202–1204) | ✓ Verbatim. Only the administrative prefix is omitted (OBS-6). |
| [train] Release 32 | Thms 1.1–1.2, §§3, 4, 6 | ✓ See §5 |
| [drift] Release 29 v2 §8 | Orbit identities "consistent with" (L528) | ✓ §8.1 "Orbit estimates for a quadrupole" has the squared turns, the second divided difference, Δ − π ≍ J, Δ ≤ 2π − c₁ and the circular limit |
| [connected] Prop. 14 | "Two-copy loss … allows a bounded odd response and return of energy" (L1223) | ✓ Prop. 14 (global counter) is "Loss from the two measured copies". The text after it says the bound "permits ongoing exchange … supplies no rule for repeated restoration". |
| [decision] §7 | "The locking alternative … does not force such a return" (L1224) | ✓ §7, "Two frequencies on one slow trajectory", contains the locking amplitude and "A uniform alternative" |
| [quad] | "frequency exclusion … for two selected indices is a separate computer-assisted claim" (L1197) | ✓ Exclusion for k = 3/2 and 2 with cell covers |

---

## 7. Scope alignment and the Rung 7 overclaim check

The contract (verbatim): *"… one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial L² force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data."*

| Contract requirement | Paper §8 table (L1208–1218) | STATUS.md "Seven checks" (under the stated tracking input) | Audit finding |
|---|---|---|---|
| Classical 3D self-gravity, no point mass | Exact, nonspherical launches | Yes; nonspherical | ✓ True (conditional on (2.4)) |
| Fixed pure star, matched mass, no centre or momentum drift | Exact, by preparation and conservation | Yes | ✓ True (R32 L485, plus conservation) |
| Arbitrarily small Cartesian phase C¹ launch | Yes, by the tracking input | Yes | ✓ True (conditional) |
| Connected positivity, compact launch | Yes, initial positive set 𝔅 | Yes; positive set equals the stellar one | ✓ True (R32 L487) |
| One box for the sequence **and the entire future** | One box for the finite train; later support open | Open beyond the finite train | ✓ **Not claimed** |
| One launch with two sequences of times → ∞ | Only finite trains on each launch | Open; finitely many pairs per launch | ✓ **Not claimed** |
| Absolute late L² force gap after independent rigid fits | Absolute gaps on finite trains; no late lower bound | Open; gap absolute on each finite train | ✓ **Not claimed** |
| Positive route: convergence on an open set | "neither a negative witness nor convergence on an open set" (L1232) | "No open basin of convergence is identified" | ✓ **Not claimed** |

The other documents agree:

| Document | What it says |
|---|---|
| HANDOFF | "Neither direction of the fixed-launch decision is proved" |
| AUDIT | "The all-future box and a positive late diameter on one orbit are open. The positive decision also remains open." |
| `milestone.json` | `"unfiled": true`, `"review": {"status": "pending"}`, and blockers "No all-future common box and no positive late diameter on an individual launch" |
| STATUS, on Corollary 11 | "This rate does not measure loss in an unforced nonlinear solution" |
| STATUS, on §§5–6 | "Applying these tests to a train with a separate dipole scale requires a separate rescaling" |

The paper, STATUS, HANDOFF, AUDIT and milestone describe identical scope. **There is zero overclaim on Rung 7.**

---

## 8. Protocol and hygiene compliance

| Rule (from the commission) | Evidence |
|---|---|
| (1) No writes outside `independent_audit_3d_nonrigid_20261218/`; package and siblings read-only; no temporary files in /tmp | **Where writes went.** Everything was written under this directory: `blind/`, `phaseB/`, `hashes/`, `logs/`, `scratch/` and this report. **Originals.** The package's SHA-256, sizes, mtimes and file tree are identical at the end (§10). The six sibling inputs re-verified 6/6. Originals were only read, by `cat`, `sed`, `grep`, `shasum` and `cp` from source. **Temporary files.** My scripts ran with `TMPDIR` and `MPLCONFIGDIR` set to `scratch/tmp/`, which stayed empty. The package's `reproduce.sh` and `build.sh` send `HOME`, `TMPDIR` and `TEXMF*` into the snapshot's own `.replay.*` and `.make` directories. No audit command was pointed at /tmp. |
| (2) No git commands | None were issued |
| (3) No registry or shared-file updates | None. The workspace `CLAUDE.md` asks for research-handoff updates; this was deliberately not done, because the commission's rule (3) overrides it. |
| (4) Start and end SHA-256 hashes of every package file | §10, plus `hashes/start_*.txt` and `hashes/end_*.txt` |
| (5) Single-threaded, low CPU | `OMP/OPENBLAS/VECLIB/MKL_NUM_THREADS=1`, `nice -n 10`, one compute process at a time. The longest was S9, about 12 min on one core. |
| (6) Read `main.tex` incrementally | 7 chunks of at most 200 lines, with blind notes after each (`blind/NOTES_A.md`) |
| Blind discipline | Before the freeze at 02:33:43Z, nothing was opened except `main.tex`. That excludes STATUS, HANDOFF, AUDIT, `verify/*`, `milestone.json`, sibling papers and sibling reviews. The rubric wording was taken from sibling reviews only after unblinding. |

---

## 9. UTC timeline: blind, freeze, unblind, finish

| UTC | Event |
|---|---|
| 2026-12-19T01:46:35Z | Audit start. Confirmed the audit directory did not exist. Listed package file **names** only (15). |
| 2026-12-19T01:46:42Z | Created the isolated directory. Pinned start SHA-256, size, mtime and tree of all 15 package files. |
| 01:47Z – 02:05Z | **PHASE A (blind).** Read only `paper/main.tex` L1–1251 in 7 chunks, writing notes after each. |
| 02:05Z – 02:33:27Z | Phase A numerics: S1–S10 written and run single-threaded. All pass after fixing my own tolerance and quadrature issues (documented). |
| **2026-12-19T02:33:43Z** | **BLIND FREEZE.** 26 files hashed to `hashes/blind_freeze.sha256`; `blind/` set read-only. |
| **2026-12-19T02:33:52Z** | **UNBLIND.** First opening of STATUS, HANDOFF, AUDIT, `milestone.json` and `verify/*`. |
| 02:37:13Z | Original PACKAGE 14/14 and INPUTS 6/6 verified (read-only). Snapshots made under `scratch/`. |
| 02:37:26Z – 02:37:28Z | Replay 1 (`--with-inputs`, mirrored inputs): exit 0 |
| 02:37:45Z – 02:37:47Z | Replay 2 (default): exit 0 |
| 02:37:49Z | Own build with logs kept: exit 0; `cmp` identical to the shipped PDF |
| 02:39:08Z – 02:39:17Z | 11 adversarial negative controls on the replay: 11/11 |
| 02:39Z – 02:43Z | Release 32 dependence check; contract and citation spot checks; rubric definitions taken from sibling reviews |
| 02:44:06Z | Mutated negative-control copies deleted (they can be regenerated) |
| **2026-12-19T02:44:13Z** | **END HASH CHECK.** Package 15/15 identical (SHA-256, size, mtime and tree); INPUTS 6/6; blind manifest 26/26 |
| 2026-12-19T02:50:01Z | Report written; final re-verification in §12 |

The full log is in `logs/TIMELINE.md`.

---

## 10. Start and end hashes: proof of zero mutation

* **Start:** pinned at 2026-12-19T01:46:42Z, before any file content was read.
* **End:** checked at 2026-12-19T02:44:13Z and re-checked after this report was written (§12).
* **Commands:** run from the package root, `find . -type f | sort | xargs shasum -a 256` and `stat -f "%z %m %Sm %N"`. Mtimes are local time (UTC−5).

| File | SHA-256 (start = end) | Start vs end | Size (B) | mtime (local) |
|---|---|:-:|--:|---|
| `HANDOFF.md` | `473b10a05fdbc7acdcd079019743f5aa82e923079394c6c67864332c428a3d99` | identical | 3393 | 2026-12-18T20:04:03 |
| `milestone.json` | `7b1184f4779f975dbdddfaa26fde633c84b47a067517dabf3e11dd01e4d98540` | identical | 5358 | 2026-12-18T20:04:47 |
| `PACKAGE.sha256` | `01c7d600823be07276151d0d752ea804bfe59aa6b09618f119f87dc27005aff2` | identical | 1162 | 2026-12-18T20:04:47 |
| `paper/main.pdf` | `767e1d4e85fcf79e30f23419d51436d520c389672cc376e027248d68731c0168` | identical | 446990 | 2026-12-18T20:01:42 |
| `paper/main.tex` | `531c7d6521fa22929d34ff9c32895c82089af70034ac8c6206e5e9ec3cb0dcf8` | identical | 60834 | 2026-12-18T19:59:14 |
| `STATUS.md` | `99041f2f3b29f54e63e0baf36bf4f20656b482a05e1fb6a79fe2011240fcd126` | identical | 4040 | 2026-12-18T20:04:03 |
| `verify/AUDIT.md` | `7489a490517a2a6445e5a6c95952b2ef29a7a20124addd3923b1902917b13f0c` | identical | 6024 | 2026-12-18T20:04:30 |
| `verify/build.sh` | `232a66a72f3c3f8e7fa7edd407e8f94e0e838f8c9af29c798df0e8cb65674ae8` | identical | 1264 | 2026-12-18T19:50:30 |
| `verify/INPUTS.sha256` | `5de55df81a295074f805848061e8e4982c30c4c6edcab216b603995c0fbee54e` | identical | 655 | 2026-12-18T19:50:30 |
| `verify/mechanics.log` | `8e3e5777d94666dbe70e5d641bda799715fe9e6b63dec4110196e267e52b9066` | identical | 570 | 2026-12-18T20:01:42 |
| `verify/mechanics.py` | `4076f02bc34ff220ecbacc2bd86c4d56233511d4ed7aa87f5414dff3e165c5e4` | identical | 4884 | 2026-12-18T20:00:59 |
| `verify/replay.py` | `06558adae3cb7e4b23574ce907405e157581e31115be9c53a4b77c86bcd72c02` | identical | 5838 | 2026-12-18T20:02:20 |
| `verify/reproduce.sh` | `a466b3ee85cacda7c1d8e11124b463823d3d755ee544783b88dbe382d1ccb744` | identical | 531 | 2026-12-18T20:02:20 |
| `verify/threshold.log` | `085abb54d0c4c8cb66fcfd29999f49f6bbfc86396be13a555fe38342ac753670` | identical | 490 | 2026-12-18T20:01:42 |
| `verify/threshold.py` | `238e1592c52cc85111d276685ff61dcc34a0504b8257af4140cc26df5a002895` | identical | 4499 | 2026-12-18T20:01:35 |

`diff` of `start_hashes` against `end_hashes`, `start_stat` against `end_stat`, and `start_tree` against `end_tree` gives **no differences**: 15/15 SHA-256 identical, all sizes and mtimes identical, and no file or directory created or removed. The package's own `PACKAGE.sha256` also verifies 14/14 on the original.

Pinned contextual inputs (`verify/INPUTS.sha256`), verified 6/6 at unblinding and at the end:

| Input | SHA-256 |
|---|---|
| `angle_time/notes/CONTRACT.md` | `f31d724937b789deb5df63529ae0b5436f79e3fc815dcb8a41f3671f468f5f45` |
| `track_b_slow_drift_v2/paper/main.tex` (Release 29 v2) | `dde346e9333d30fdeae5195df0c4ae02fd62b79ff0366898671c8dc83b153bf6` |
| `track_b_slow_recurrence/paper/main.tex` (Release 32) | `9486ddd79111ee2e5217aee5565e2df02b242dfada30b3a1e0dffac095cb560f` |
| `frontier_c_connected_oscillation/paper/main.tex` | `52ffde716d9e353bcdffbf81a6abc398fa77a53ca94693bf428adcbba5d899b0` |
| `rung7_fixed_launch_decision/paper/main.tex` | `0880b57f61e9b9e1efd92f6c5b169add5f28a19bc8b707b48ddcfe0ad608fd94` |
| `quadrupole_embedded_exclusion/paper/main.tex` | `f20b68637ac354ab5c7abca81361df94ebbc5b3b206a67b6f325609e68f7a102` |

---

## 11. Audit artifacts (all inside this directory)

| Path | Content |
|---|---|
| `blind/NOTES_A.md` | Chunk-by-chunk blind referee notes, written from `main.tex` only |
| `blind/PHASE_A_FINDINGS.md` | Provisional verdicts and findings, frozen before unblinding |
| `blind/polytrope_core.py`, `blind/s1…s10_*.py`, `blind/run_all_blind.sh` | Independent verification scripts and the runner (`sh blind/run_all_blind.sh`, about 15 min on one core) |
| `blind/out/*.log`, `blind/out/*.json` | Frozen outputs (186/186 PASS) |
| `hashes/start_*`, `hashes/end_*`, `hashes/blind_freeze.sha256` | Package start and end hashes, stat and tree; the blind freeze manifest |
| `phaseB/negative_controls.py` | The 11 adversarial replay controls |
| `logs/replay_with_inputs.log`, `logs/replay_default.log`, `logs/own_build.log`, `logs/negative_controls.log` | Phase B replay evidence |
| `logs/TIMELINE.md` | UTC timeline |
| `scratch/replay_with_inputs/`, `scratch/replay_default/`, `scratch/own_build/` | Unmodified replay snapshots. `own_build/…/.make/` keeps `main.log`, `pass1–3.txt`, `main.aux`, `pages.txt` and the rebuilt PDF. |

---

## 12. Final re-verification (after this report was written)

At **2026-12-19T02:50:01Z**, recomputed from the package root (`hashes/final_*.txt`):

| Check | Result |
|---|---|
| Package SHA-256 of all 15 files, start vs final | **identical** |
| Package size and mtime, start vs final | **identical** |
| Package file and directory tree, start vs final | **identical** (no file created or removed) |
| Package's own `PACKAGE.sha256` on the original | **14/14 OK** |
| Pinned sibling inputs (`verify/INPUTS.sha256`) | **6/6 OK** |
| Blind freeze manifest (`hashes/blind_freeze.sha256`) | **26/26 OK** (blind material unchanged since 02:33:43Z) |

**ZERO MUTATION CONFIRMED.** The audited package and all sibling inputs are byte-for-byte as they were at the start. Every output of this audit is inside `recurrence/independent_audit_3d_nonrigid_20261218/`.

**Final verdict: ACCEPT as a correct conditional research draft. F 0 / SG 0 / LRG 0 / FS 0 / ES 4 / OBS 7.**
