# Independent hostile audit: *Two reversals of a compact star* (`reversals/`) and *Particle chains and orbital planes* (`chains/`)

- **Auditor:** Claude (Opus 5.5) in a Claude Code session, 16–17 December 2026. UTC timestamps are in §5.
- **Instructions:** `audit_prompt_reversals_and_chains.md`, read in full.
- **Material read in full:**
  - `reversals/`: `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md`, `paper/main.tex` (1526 lines).
  - `chains/`: `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md`, `notes/CONTRACT.md`, `paper/main.tex` (2348 lines).
  - PDF page and equation numbers were mapped from `pdftotext` extractions kept in `scratch/`.
- **Blindness:** I hashed the authors' `verify/*.py` scripts and logs but never read or ran them. Every computation below is my own and lives in `scratch/`.
- **Isolation:** Nothing outside this directory was written. No registry, handoff, git or archive state was touched. The SHA-256 logs in §5 confirm that both packages are byte-identical at start and end.
- **Verdict scale:** `holds` / `holds (conditional on cited input)` / `minor slip` / `repairable gap` / `fatal gap`.

---

## 1. Executive summary and separate verdicts

### `reversals/`: no fatal gap and no repairable gap found

- **Prop 1, Thm 3, Lem 4, Thm 8** hold as stated, with no outside input.
- **Thm 2, Lem 5, Cor 6** hold conditionally on the quoted inputs: Forward XIII shell estimate, Forward XIV averaging, and the rings note (Inputs A/B).
- **Prop 7, Prop 9** hold under their own explicit hypotheses.

The most important result, **Theorem 8** (the unconditional 6D non-surjectivity obstruction), survives every attack:

- The composition order `M = R_0 B` with `U_M h = h∘M` is right. The wrong order `B R_0` visibly breaks the identities (test T1).
- The alternating-sign unit tests have these properties:
  - exactly `B`-odd;
  - `R_0`-even part `≤ (2/k)^{1/2}` on open chains;
  - `R_0`-even part exactly 0 on closed cycles.
- On periodic strata the supports shrink, so the compact gravitational part and any finitely many control columns vanish weakly.
- The Abel-sum range criterion is used purely on the linear unitary operator `U_M`. No `L²` Fréchet differentiability of the Vlasov–Poisson flow is assumed anywhere in (26).

Lemma 4 / Theorem 3 also check out:

- the four columns of (9);
- the `3r²κ²` term;
- the three-interval independence;
- the `ℓ^{-1/4}` large-block bound;
- the `ηN^{13/4}` / `ηN^{9/4}` contraction ledgers.

The ledgers were re-derived symbolically and numerically (T2). The cross terms that appear when the stream changes are absorbed in the Lipschitz constant while only the original operator is inverted. That is legitimate.

### `chains/`: no fatal gap; one load-bearing minor slip (Lemma 6), repaired here

**The slip.** In the proof of Lemma 6 (`main.tex` l.1027–1029), the 3-D Hölder step is justified by `(3−γ)p′ < 3`.

- With `γ = 1 − 2/p`, this holds only for **p > 5**.
- So the stated justification fails on the range 3 < p < 4 that Theorems 7, 8 and 13 actually use (l.1093, 1209, 1804).
- The **conclusion** `C r^{2−3/p}‖b‖_p` is nevertheless true. The density bound `b` depends on `|y|` only, so a shell-by-shell (one-dimensional) Hölder step works. It needs exactly `γ > 1/p ⟺ p > 3`, a condition the paper already states at l.1012.
- I verified the repair analytically and numerically (T4-B3/B4). A negative control at p = 2.5 and 2.9 shows that the shell integral really diverges below p = 3.

**Theorem 13 / Proposition 14 (highest priority)** survive a full independent re-derivation:

- **Rough remainder.** The rough `L²` launch remainder (37) is handled through the weighted-`L¹` source `G = o(η³)` and the invertibility of `pL ∓ ω` from the gaps (38). No fourth-order Taylor expansion is assumed.
- **Symbolic check of (44)** (T3a–c), by direct angular and time integration. It confirms:
  - the order-4 sine;
  - that only `n = −i` survives;
  - the factor `14λTb/j`;
  - the explicit cancellation of `c`;
  - the particular-solution relation `(C_4 − nλ)V_n = D(c a_n + (a_{n−2}+a_{n+2})/2)`. A sign-flipped control fails.
- **Factor 1/16** = `j²` ratio `2⁴`. The interval table of P, Q, S is reproduced at 50 digits, and all six entries fall inside the paper's enclosures.
- **Elimination.** After eliminating the scalar column, both squared-amplitude coefficients are strictly negative: −982.74e−6 and −3668.18e−6.
- **Robustness.** The sign persists for every `j²` ratio in (2.01, 253.9). A 15-node positive-width proxy also keeps the sign for all 25 node pairs (T3d, T3g).
- **Prop 14.** Independent zonal values (H-matrix, det −0.01484, H/D = (−1.491, −15.545)) cancel both readings exactly. The two multiplication terms in (45) cancel to machine precision (T3e).

**Theorem 5.** The `(2+ν)` Melnikov coefficient and its sign are confirmed three ways:

- the closed form;
- direct quadrature of the Poisson bracket;
- a fully nonlinear shooting computation of the section difference D(μ, θ), whose remainder is O(μ²).

Reversing the forcing rotation turns the factor into `(2−ν)`, which vanishes at ν = 2 (T4-A).

**Everything else** holds or holds conditionally:

- **Holds:** Prop 1, Thm 2, Thm 3, Thm 9, Cors 10 and 12, Lem 11, Prop 14. Thms 7–8 and 13 also hold, given the repaired Lemma 6.
- **Holds conditionally:** Cor 15, on the Forward XIV averaging input (46), in the order `M → η → ε`.

### Limits of this audit (stated up front)

- The numerical tests use **models**, not the gravitational Vlasov–Poisson flow:
  - finite permutations and area-preserving torus maps for the involution algebra;
  - two-atom / three-patch central limits of the Newton kernel for the response operators;
  - the exact rotating-sphere Hamiltonian (16) for the Melnikov computation.

  They falsify or confirm the *algebra, signs and exponents* the proofs rely on. They do not replace the analytic arguments, which were checked by hand (§2).
- I did **not** independently re-prove the cited inputs (Forward XIII, Forward XIV, the rings note). I checked only that they are used within their stated scope and with the right quantifier order.
- Only the two-point enclosures in T3d are interval arithmetic (mpmath `iv`, 50 digits). The robustness window and the positive-width proxy are ordinary floating point.

**Rung 7.** Neither manuscript claims to settle Rung 7, and I agree that it **remains open**. §5 gives the assessment.

---

## 2. Theorem-by-theorem audit tables

### 2.1 `reversals/` (*Two reversals of a compact star*, 17 pp.)

| Result | What was attacked | Verdict | Notes |
|---|---|---|---|
| **Prop 1** (double reflection ⇒ relative periodicity, p. 2) | Sign and composition of `R_β(x,v) = (Q_βx, −Q_βv)` with `Q_β = −H_β`; `f(2t_1) = f(0)` pushed forward by `Q_αQ_0` | **holds** | Composition order matches. In T1 the wrong order `B∘R_0` gives a defect of 3.85 on an `R_0`-even function; the correct order gives 2.7e−15. |
| **Thm 2** (approximate second reflections, 6D transfer, pp. 8–11) | Weak pairings (20); small Brouwer ball (map `a′ ↦ a′ − G_ε(a′)`); vanishing moments (zero mean, invariance, inversion); energy correction; dense list on stationary lifts (proper closed subspaces have empty interior); quantifier order | **holds (conditional on cited input)** | Uses Inputs A and B (Forward XIII shell estimate, Forward XIV averaging, rings note). Quantifier order for one finite list: `N → list → ε`. For the dense list: `prefix → N → ε`. The common-box time order is respected. |
| **Thm 3** (finite-N orbital-plane shooting, pp. 5–8) | Sine blocks `sin(m(T_0M_ℓ − α_0))`; control rows `2(λ_+δT − δα)`, `−2(λ_−δT − δα)` with det `4(λ_+ − λ_−) ≠ 0`; large-degree perturbation; moving-time vs fixed-time contraction; cross terms when the stream changes | **holds** | Block bound: `m ℓ^{-5/2} / (c m^{-5/4}) ≤ C ℓ^{-1/4}` for m ≤ ℓ (T2f). Moving-time Lipschitz `ηN²D_N = ηN^{13/4}` (the α-derivative costs m ≤ N). Fixed-time `ηN·D_N = ηN^{9/4}` (the ξ-derivative of the propagator carries no factor N). Cross projections `P_+F′(0)g_− = 0`. Cross terms are O(\|ξ\|\|h\|), inside the Lipschitz bound, and only the original J is inverted. *Remark:* the moving-time contraction needs only `η ≪ N^{-13/4}`. The theorem's `η = c_0N^{-4}` is stricter, which is harmless; it serves (21) and the polynomial piece count (T2f). |
| **Lem 4** (radial positivity, four columns, pp. 3–5) | `j²` spin constraint; degree-1 ground state; nonlocal polarization sign `B_ℓ ≥ (1+c)B_2` via `p_2²/p_4² = 16/9`; the four columns in (9) and the `3r²κ²` term; three-interval independence; differentiation on fixed-multiplicity strata | **holds** | Product identity `v²v′² − ¼((v²)′)² = a_1a_2W² + a_1dB(u) + a_2dB(w) + d²(JH − J′²/4)`, checked symbolically (T2a). Central limits `B(x^a) = ω²(a² − 4a + 12)x^{2a+2}`, so `33x^{-4}` and `8x^6`; `JH − J′²/4 = 8ω⁴x⁶` (T2b). The exact `⟨J⟩ − j² = 3⟨r²ṙ²⟩` and the arcsine variance `h²/2`, checked with a non-harmonic (Plummer) potential (T2d). The 4×4 evaluation matrix is nonsingular across three intervals; the controls (w = u, inner interval only) are singular (T2c). Differentiation stays within strata of fixed multiplicity, with no differentiation across eigenvalue collisions. The sine bound holds a.e. by Borel–Cantelli. |
| **Lem 5** (strong-convexity phase upgrade) | `C″ = 1/p` strong convexity on a bounded range (needs k > 1); tangent argument | **holds (conditional on cited input)** | The bound `c·limsup‖u_ε − h‖² ≤ ‖u − h‖²_E` follows. Uses Input A. |
| **Cor 6** (physical transfer) | Assembly of Thm 2 and Lem 5; dense list; quantifier order | **holds (conditional on cited input)** | Same inputs and order as Thm 2. |
| **Prop 7** (slow twist, pp. 12–13) | Kinetic sign; generating function `∂_sS_1 = −H_1`; `K = η²(H_2 + H_{1,z}S_{1,φ}) + O(η³)`; mixed-frequency cancellation | **holds** (under its stated hypothesis) | The cross term integrates to 0 over [0, 2T] because `4T(Λ_+ − Λ_−) = 2π`. Diagonal `TΣc_i²/Λ_i gg′`. The limiting sum `(λ_+⟨u⟩² + λ_−⟨w⟩²)/j²` is correct, and `H_2` is even. Readings of `(gg′)′ = 6z² − 2` are −1.625 at ±¼ and −2 at 0, a difference of 0.375. `S_1(·, 2T) = S_1(· − 2α, 0)`. Checked by hand only. |
| **Thm 8** (unconditional 6D non-surjectivity, pp. 13–14, eq. (26)) | Order of `R_0, R_α`, `B = Φ^{-1}R_αΦ`, `M = R_0B`, `U_M h = h∘M`; alternating tests on chains and cycles; weak vanishing of compact and finite-rank parts; Abel criterion; hidden differentiability | **holds** | `BMB = M^{-1}`, and the reflection words are conjugate to R or B, with null (3-dim) fixed sets. The vector `y = Σ_{i<k}(1_{M^iD} − 1_{BM^iD})` is exactly B-odd. Its `R`-even part is `½‖1_D + 1_{RD} − 1_{BM^{k−1}D} − 1_{M^kD}‖ ≤ (2/k)^{1/2}‖y‖`, and exactly 0 on a closed cycle (T1 A, B, B′). As D shrinks, y → 0 weakly, so `V − U` (compact: density → L², Poisson H¹_loc, Rellich) and finite-rank controls vanish. A positive-measure period-3 stratum confirms that the smoothing part → 0 only as D shrinks (T1-B′). Eq. (26) and the Abel criterion were checked in both directions (`2‖v‖` bound; weak-limit converse; T1-A). `(1 − U_M)U_{R_0} = −U_B(1 − U_M)` holds exactly. Only the linear transport `U_M` and the finite-time Duhamel representation are used. **No Fréchet differentiability of the nonlinear flow is assumed.** *Scope:* the domain is restricted to `L²(Ω_0)`, as stated. |
| **Prop 9** (spherical comparison with the `2πJ` primitive, pp. 15–16) | `w dr = dC − ψ dJ`; increments of `2πJ`; single-valuedness; whether a global stellar angle is needed | **holds (conditional on (27) and the common box)** | The cut function `S_cut` is single-valued, and has zero mean over circles by translation. `∂_J(JΩ − 𝖧) = JΩ_J`. Only the per-torus action-angle primitive of the spherical star is used. **No global stellar angle along intervening trajectories is required.** |

### 2.2 `chains/` (*Particle chains and orbital planes*, 26 pp.)

| Result | What was attacked | Verdict | Notes |
|---|---|---|---|
| **Prop 1** (fixed-point index obstruction, pp. 2–3) | Homotopy `P̃ + s∇g` and nonzero index | **holds** | Standard degree argument. The homotopy has no zeros on the boundary. |
| **Thm 2** (signed chain pairing, unconditional 6D, pp. 3–5) | `B = RM` pairing; self-paired cancellation; singular passage; induced gravity; mirror encounters | **holds** | `S_C` via `B = RM`. Self-paired cycles cancel, and `BC` is an M-cycle with `S_{BC} = −S_C` (T1-A: `S_C = −3.1831…`, `S_{BC} = +3.1831…`; self-paired max 7e−15). The two-sided identity (3) follows from reversibility: `∇_vf_*(Rz) = −Q_0∇_vf_*(z)`, `ρ_t∘Q_0 = ρ_{−t}`. Impulse (6): `∫(1+\|d_v\|²u²)^{-3/2}du = 2/\|d_v\|`. Packet width `b_0 = δ^{3/2}`; `‖F_L‖_2 ≲ b_0^{-1/2}`; trace (7): `(1 + \|log b_0\|)b_0^{-1/2} = O(δ^{-3/4}\|log δ\|) = o(δ^{-1})`. The occupation kernel is bounded with no nonfocusing assumption. Mirror encounters are handled by choosing non-self-paired chains, and the reflected packet has no singular encounters on the selected list (l.323–324). |
| **Thm 3** (Baire-residual short-time exclusion, pp. 5–6) | Null images; cover near coincident axes and Q = I; noninteger k | **holds** | A Lipschitz image of a ≤ 3-dim patch is null in ℝ⁴. Openness and Baire are fine. The redundant (θ, α) cover is smooth at coincident axes, and Q = Id is isolated and treated separately. Only `C¹` of `f_*` is used, so noninteger k is harmless. Integer-multiple period argument via (5) is correct. |
| **Thm 5** (splitting at fixed amplitude, pp. 8–10) | Rotating Hamiltonian (16)–(17); the `(2+ν)` factor; sign of (18); uniformity; regularity logic | **holds** | `a = 2ηx/j`, `μ = −ηλ_−y/(jλ_+)`, `ν = 2(λ_+ − λ_−)/λ_+` re-derived. `∫H_1 = ((2+ν)/a)û(ν)cos θ` by parts. `û` closed form = quadrature to 10 digits. Melnikov integral = formula at three (a, ν) pairs × three phases. The **fully nonlinear** D(μ, θ) agrees with first order, with O(μ²) remainder (T4-A5). Reversed rotation gives `(2−ν)`, i.e. 0 at ν = 2 (T4-A4/A5). *Regularity:* (i) a `C²` invariant has zero gradient and Hessian at the saddle. The diagonal entries vanish by `DFᵀHDF = H` in eigencoordinates; a nonzero off-diagonal entry would isolate the critical point, contradicting the accumulating transverse homoclinic points. Trace = `−2q̄′(1)`. (ii) A real-analytic invariant is constant, via the `C¹` λ-lemma-type crossing-arc argument (l.911–936). Only a `C¹` map is needed. Both are correct. |
| **Lem 6** (two circle averages, `L^p → C²_θ`, eq. (19), pp. 11–12) | Arcsine kernel of `F²`; kernel-difference exponent; 3-D Hölder step; uniformity at small j; direct density vs polarization | **minor slip** (load-bearing; repaired) | Arcsine kernel `2/(π√(1−t²))` confirmed (T4-B1). Kernel-difference `L^{p′}` norm `~ h^{1−2/p}`: local slopes converge to the claim from below (T4-B2). **Slip:** l.1027–1029 justify the 3-D Hölder step by `(3−γ)p′ < 3`, which holds iff p > 5 (T4-B3). It is false for all 3 < p < 4, the range used at l.1093, 1209, 1804. **Repair:** integrate over spheres `\|y\| = ρ`, giving the exact shell kernel `(2πρ/r)(\|ρ−r\|^{γ−1} − (r/2)^{γ−1})/(1−γ)` (checked against quadrature, T4-B4). Then use 1-D Hölder against `ρ²dρ`, which is finite iff `(1−γ)p′ < 1 ⟺ γ > 1/p ⟺ p > 3`. The result is exactly the stated `C r^{2−3/p}‖b‖_p`. The direct-density and polarization (`ρ_c`) pieces are handled separately and correctly: `ρ_c` is angularly Lipschitz by rotation covariance of Π. |
| **Thms 7–8** (launch exclusion; concentration at second order, pp. 12–14) | `η^{4/p}` interpolation; `η^{1+2/p}`; probe sizes | **holds** (given Lem 6 as repaired) | Interpolating the height with the `L²` norm and using (19) with 3 < p < 4 gives `η^{4/p} + η² = o(η)` and `η^{4/p} + η^{1+2/p} = o(η)`. The probe is `≍ η²` in `L²`; the spin is O(η⁴). |
| **Thm 9** (mixed degrees; signed quadratic resonance, pp. 15–16) | (31), tuning (27), lower bound `≥ cTη²` | **holds** | The order-4 sine of `−[Y,A(Y)]` for the mixed (2,4) pair is exactly `28λbxy/j`, and the equal-order pair gives 0 (T3a, symbolic). `g′h_4 − gh_4′ = −14zg²` (T3a). Eigenvalues of (27); ratio `3√5/16 ≈ 0.419 < 1` as L ↓ 1, → ∞ as L → ∞. |
| **Cor 10** (through `M/√η`) | Parity cancellation in (34); Gronwall | **holds** | `η²∫[Y,A(Y)]A(e)` cancels by antipodal parity. Gronwall on `B + √ηX` runs up to `M/√η`. |
| **Cor 12** (order-3 version) | `(m_2g′h − m_1gh′)/2 = (1−z²)^{3/2}`; coefficient; T, α | **holds** | Coefficient `−3λbxy/j` (T3a, symbolic). `T = π/(6λ)`, `α = π/3`. |
| **Lem 11** (3-population spin-balanced speed tuning) | `w_3`; operator; spectrum; order of limits | **holds** | `w_3 = (1 − 32a)L^{-4}`. Operator `(1/5)[−P_1 + aP_2 + (1 − 32a)L^{-5}P_L]`; `u − v = a − 1`, `uv = a(1 − γ²)`, `γ = 2^{-5/2}`. Finite outer radius → central limit → smoothing is the correct order. In the 15-node positive-width proxy the tuned a = 1.000000, `λ_+ = −λ_−` = 0.04685, and the spin sum is 1.8e−15 (T3g). |
| **Thm 13** (equal-speed resonance, sharp `η⁴`, pp. 19–22, eqs. (36)–(44)) | Rough remainder (37) without fourth-order Taylor; order 4 from orders 2 & 6; equal-latitude zero; endpoint imaginary parts; weighted `L¹` source; both gaps (38); extra η in (43); factor 1/16; shifted-inverse signs; post-elimination signs | **holds** (given Lem 6 as repaired; (19) is used at l.1804) | **(37):** `w = q − q_b − ηY − η²u` is `o(η²)` in `L²` and weighted `L¹`; `‖A(q_e)‖_{C²} = O(η)` via (19). The source `G = −[w_o,A(q_e)] − η²[u,A(w_e)]` is `o(η³)` in `L¹(ν)` after moving the derivative onto the harmonic. **No fourth-order Taylor expansion and no third-order expansion of the actual solution** (l.1789). **Endpoints:** `W(0)` is real (`H_0`-evenness); `pα ± ωT ∈ πℤ` for p = 2, 6; the identity `(pL∓ω)∫Re(e^{±iωs}W) = −Im[…] + ∫Im(…G)` holds numerically to 1e−10 (T3f). **Gaps:** invertibility needs `2·spr(L_ℓ) < 2λ` (p = 2, ℓ ≥ 4) and `6·spr(L_ℓ) < 2λ` (p = 6, ℓ ≥ 6), exactly (38). Two-point extremes: 0.04921 (ℓ=2), 0.01561 (ℓ=4) < 0.016, 0.00751 (ℓ=6) < 0.008. Proxy: 0.01434 < λ, 0.00666 < λ/3 (T3f, g). **Other pieces:** the adjoint inverse maps bounded tests to bounded tests (`C_ℓ: L² → L^∞` via Lem 6). The degree-2 order-2 contribution is 0 by equal latitudes. The degree-5 population is `o(η²)`, and the tilt is O(η²). **Extra η in (43):** `η·[Y, A(η³v)] = O(η⁴)`. `(gg′)′g = (6/7)h_4 − (8/7)g` (T3a). **(44):** re-derived by direct integration, with `c` cancelling and only `n = −i` surviving for T = T_0, 2T_0, 3T_0 (T3b). The particular solution makes the degree-4 projection of the cubic residual vanish identically; the sign-flipped control does not (T3c). **1/16:** `D ∝ xy/j²` with `j²` ratio `2⁴` between the two radii. **Shifted inverses:** `J_+ = λ(C_4+λ)^{-1}` pairs with `V_{−1}`, `J_− = λ(C_4−λ)^{-1}` with `V_1`. **Table:** P, Q, S reproduced at 50 digits, all inside the paper's intervals. Eliminating S gives `(−982.74, −3668.18)·10⁻⁶`, both < 0 (T3d). **Continuum:** smooth-patch convergence via finite-rank approximation is checked analytically. The positive-width proxy keeps the strict sign at all 25 node pairs (T3g). **Upper bound:** the solvability determinant `∝ −λ³(dλ_+ + dλ_−) ≠ 0` iff `dβ ≠ 0`, and d drops out of 𝓡. |
| **Prop 14** (independent zonal values; eq. (45), p. 23) | Exact cancellation of the multiplication terms; two-point solvability vs scalar obstruction; converse | **holds** | `u_H` with `H = cD` recovers the old scalar. `J_+ = 1 − C(C+λ)^{-1}` and `J_− = −1 + C(C−λ)^{-1}`, so the multiplication parts `2xHy − 2yHx` cancel pointwise and the remainder is compact (T3e: 7e−15). Two-point H-matrix `[[0.17791, −0.04448], [0.02224, −0.08895]]`, det ∈ (−0.01484, −0.01484) ⊂ (−0.016, −0.014); for A = B = 1, H/D = (−1.49102, −15.54500), residual 3.5e−18. A common `H = cD` leaves residual ≥ 9.8e−4 on the unit (A, B) circle (T3d). Converse: `u_4` has orders 0 and 4 only, the fourth cosine/zonal parts are even under `H_{π/4}`, and there is no even `η⁴` term. **The continuum range question for (45) is honestly stated as open.** |
| **Cor 15** (physical 6D transfer, `≥ cεη⁴`, pp. 24–25) | Weak lower semicontinuity; quantifier order | **holds (conditional on cited input)** | Depends on the Forward XIV averaging input (46). Weak lsc via invariant tests is correct, in the order `M → η → ε` on every compact positive slow interval. |

---

## 3. Independent computational checks and negative controls

**Setup:**

- **Interpreter:** `/Users/maxf/miniforge3/bin/python3 -I` (Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3, SymPy 1.14.0, mpmath 1.3.0).
- **Run from:** `scratch/`.
- **Logs:** each script writes `<name>.log` next to itself. The blocks below are spliced byte-for-byte from those files.
- **Runtimes:** T1 ≈ 26 s, T2 ≈ 1 s, T3 ≈ 96 s, T4 ≈ 13 s.

### T1 `scratch/t1_involutions.py`: Reversals Thm 8 / eq. (26), Chains Thm 2 / eq. (1)

- **(A) Exact finite model.**
  - Setup: random involutions R, B on 4000 points, with `M = R∘B`.
  - Checks:
    - `BMB = M^{-1}`, and `f∘M = f∘B` for R-even f;
    - self-paired cycle cancellation and `S_{BC} = −S_C`;
    - telescoping of (26) on closed and open chains;
    - the alternating vectors (exactly B-odd; R-even fraction `= 1/√(2k)` when the 2k+2 sets are disjoint, and 0 on closed cycles);
    - the commutation `(1−U_M)U_R = −U_B(1−U_M)`;
    - the Abel sums, bounded by `2‖v‖` on the range of `1−U_M`;
    - the `R_0`-even solution for B-odd sources in the range.
- **(B) Area-preserving torus.**
  - Setup: a standard map Φ with `R_0(q,p) = (−q,p)` and `R_α(q,p) = (2α−q,p)`.
  - Checks: `det DB = −1`, `det DM = +1`, and the alternating-vector even fraction matches `1/√(2k)` by Monte Carlo.
- **(B′) Positive-measure period-3 stratum** of an integrable twist.
  - Closed 3-cycles give an even part of exactly 0.
  - The compact (Gaussian-smoothing) part shrinks with the support radius: 0.705 → 0.500 → 0.282.
- **Negative controls:**
  - wrong composition order `B∘R` (defect 3.50 vs 0 in (A); 3.85 vs 2.7e−15 in (B));
  - a cycle-constant source outside the range (Abel sums grow like `1/(1−z)`: 34.6 → 34641);
  - a generic B-odd source (zero on self-paired cycles, but not in the range on B-paired cycles);
  - fixed support (compact part stays O(1)).
- **Model artifact (not a counterexample):** at k = 256 in (A) the start point is R-fixed, so the measured fraction 0.054 exceeds `1/√(2k)` = 0.044. It stays within the rigorous `(2/k)^{1/2}` = 0.088. In the continuum, R-fixed sets are null.

Verbatim `scratch/t1_involutions.log`:

```text
[A] B^2=id: True  R^2=id: True
[A] B M B = M^{-1}: True
[A] R-even f:  max|f o M - f o B| = 0.0    (wrong order B o R:  3.4997041301316867 )
[A] M-cycles: 12  self-paired: 6  B-paired: 6
[A] self-paired max|S_C(K)| = 7.105427357601002e-15
[A] paired cycle len 12 : S_C = -3.183149799924  S_BC = 3.183149799924  sum = 0.0
[A] S_C via R-form sum(K(a)-K(Ra)) agrees: True
[A] closed cycle: sum defect + S_C(K) = 4.440892098500626e-16
[A] open chain telescoping error: 0.0
[A] open chain k=  4 (cycle len 1352): |y o B + y|_max=0.0e+00  |P+_R y|/|y|=0.35355  1/sqrt(2k)=0.35355  rigorous bound sqrt(2/k)=0.70711  R(start)==start: False
[A] open chain k= 16 (cycle len 1352): |y o B + y|_max=0.0e+00  |P+_R y|/|y|=0.17678  1/sqrt(2k)=0.17678  rigorous bound sqrt(2/k)=0.35355  R(start)==start: False
[A] open chain k= 64 (cycle len 1352): |y o B + y|_max=0.0e+00  |P+_R y|/|y|=0.08839  1/sqrt(2k)=0.08839  rigorous bound sqrt(2/k)=0.17678  R(start)==start: False
[A] open chain k=256 (cycle len 1352): |y o B + y|_max=0.0e+00  |P+_R y|/|y|=0.05413  1/sqrt(2k)=0.04419  rigorous bound sqrt(2/k)=0.08839  R(start)==start: True
[A] closed cycle p=12: |P+_R y|/|y| = 0.00e+00  |y o B + y|_max=0.0e+00
[A] NEG wrong order (M'=B o R) k=16: |P+_R y|/|y| = 0.1768 (no k^-1/2 pairing)
[A] (1-U_M)U_R v = -U_B(1-U_M)v : 0.0
[A] Abel sup, d=(1-U)v: [np.float64(65.585), np.float64(64.11), np.float64(63.938), np.float64(63.912)]  bound 2|v|= 127.959
[A] NEG Abel sup, cycle-constant d: [np.float64(34.6), np.float64(346.4), np.float64(3464.1), np.float64(34641.0)]  (grows like 1/(1-z))
[A] generic B-odd source: zero sum on every self-paired cycle: True ; max |sum| on B-paired cycles: 0.5923 (so not automatically in range)
[A] B-odd source built in range: cycle sums vanish: True
[A] R0-even symmetrised solution: |v_e o R - v_e|_max = 0.0  residual |(1-U_M)v_e - d|_max = 1.1102230246251565e-15

[B] torus T^2, coordinates (q,p) mod 1; R0(q,p)=(-q,p), R_al(q,p)=(2al-q,p)
[B] max|B(B z)-z| = 6.504912342561029e-16
[B] det DB in [-1. -1.]  det DM in [1. 1.]
[B] R0-even g: max|g o M - g o B| = 2.6645352591003757e-15   NEG order B o R0: 3.850957448787929
[B] open chain k= 3: max|y o B + y|=0  |P+_R0 y|/|y|=0.4101  1/sqrt(2k)=0.4082  (MC, |y|^2/(2k pi r^2)=0.993)
[B] open chain k= 8: max|y o B + y|=0  |P+_R0 y|/|y|=0.2491  1/sqrt(2k)=0.2500  (MC, |y|^2/(2k pi r^2)=0.958)
[B] open chain k=20: max|y o B + y|=0  |P+_R0 y|/|y|=0.1579  1/sqrt(2k)=0.1581  (MC, |y|^2/(2k pi r^2)=0.979)
[B'] integrable twist Phi(q,p)=(q+tau(p),p) with plateau 2tau-2al = 1/3 on p in (0.4,0.6): period-3 stratum
[B'] |M^3 c - c| = 1.8041124150158794e-16
[B'] closed 3-cycle, D radius 0.07: |P+_R0 y|/|y|=0.00e+00  |S y|/|y| (compact part)=0.7052
[B'] closed 3-cycle, D radius 0.04: |P+_R0 y|/|y|=0.00e+00  |S y|/|y| (compact part)=0.5002
[B'] closed 3-cycle, D radius 0.02: |P+_R0 y|/|y|=0.00e+00  |S y|/|y| (compact part)=0.2816
[B'] NEG: fixed support fraction keeps |S y|/|y| bounded below; only shrinking D sends it to 0 (rows above).
```

### T2 `scratch/t2_columns_ledger.py`: Reversals Lemma 4 / eq. (9)–(10), bounds (7), Thm 3 ledger, (21)

- **(a)** The four-column product identity, checked symbolically.
- **(b)** Central limits `B(x^a)`, `JH − J′²/4`, and `H/r² = 12ω²`.
- **(c)** Limiting two-evaluation problem for L = 4, 8, 16: the 4×4 evaluation matrix on three intervals is nonsingular.
  - **Negative controls:** collapsing w → u, or sampling the inner interval only, gives a singular matrix.
- **(d)** Near-circular expansion in a non-harmonic (Plummer) potential:
  - `⟨J⟩ − j² − 3⟨r²ṙ²⟩ = 0` to 1e−12;
  - `⟨r²ṙ²⟩ → (h²/2)r_0²κ²` and the arcsine variance, both as h → 0.
- **(e)** `ℓP_ℓ(0)² → 2/π`. In a model with an arcsine-occupation Newton kernel, the sup norm decays like `ℓ^{-2.9}`, consistent with the claimed `≤ ℓ^{-5/2}`.
- **(f)** Exponent ledger:
  - `m^{9/4}ℓ^{-5/2} → ℓ^{-1/4}`;
  - `ηN^{13/4}` and `ηN^{9/4}`;
  - the sizes;
  - the (21) exponent `C(3c_2N + 4√η)`;
  - the polynomial prefactor;
  - small-divisor bound: random α versus the rational `π/4`, which gives 4.7e−16 and serves as the negative control.

Verbatim `scratch/t2_columns_ledger.log`:

```text
(a) v^2 v'^2 - (1/4)((v^2)')^2 == a1a2 W^2 + a1 d B(u) + a2 d B(w) + d^2 (JH-J'^2/4): True
(b) B(x^a) = omega**2*x**(2*a + 2)*(a**2 - 4*a + 12) ; a=-3 -> 33*omega**2/x**4 ; a=2 -> 8*omega**2*x**6
    JH - J'^2/4 = 8*omega**4*x**6
    H/(r^2) at harmonic centre = 12*omega**2
(c) L=   4: gamma=3.125e-02  eig ratio=-9.756e-04  min/max singular value of 4x4 evaluation matrix = 3.023e-02
(c) L=   8: gamma=5.524e-03  eig ratio=-3.052e-05  min/max singular value of 4x4 evaluation matrix = 1.195e-01
(c) L=  16: gamma=9.766e-04  eig ratio=-9.537e-07  min/max singular value of 4x4 evaluation matrix = 4.052e-01
(c) NEG collapse w=u (L=8): min/max singular value = 0.0e+00 (Wronskian column vanishes, B(u)=B(w))
(c) NEG inner interval only (L=8): min/max singular value = 1.6e-17 (all columns ~ x^6 or 0 there)
(d) h= 0.10: <J>-j^2-3<r^2 rdot^2> = +3.00e-14;  <r^2 rdot^2>/(h^2/2)/(r0^2 kappa^2) = 0.99616;  Var(v)/(h^2/2)/v'(r0)^2 = 0.99213
(d) h= 0.03: <J>-j^2-3<r^2 rdot^2> = +3.30e-13;  <r^2 rdot^2>/(h^2/2)/(r0^2 kappa^2) = 0.99965;  Var(v)/(h^2/2)/v'(r0)^2 = 0.99929
(d) h= 0.01: <J>-j^2-3<r^2 rdot^2> = -1.42e-12;  <r^2 rdot^2>/(h^2/2)/(r0^2 kappa^2) = 0.99996;  Var(v)/(h^2/2)/v'(r0)^2 = 0.99992
(e) l=  10: l*P_l(0)^2 = 0.60562 (-> 2/pi = 0.63662)
(e) l=  40: l*P_l(0)^2 = 0.62871 (-> 2/pi = 0.63662)
(e) l= 160: l*P_l(0)^2 = 0.63463 (-> 2/pi = 0.63662)
(e) l= 640: l*P_l(0)^2 = 0.63612 (-> 2/pi = 0.63662)
(e) model ||K_l||_{inf->inf}: l=4:6.01e-03, l=8:1.16e-03, l=16:1.82e-04, l=32:2.55e-05, l=64:3.38e-06, l=128:4.43e-07 ; fitted exponent -2.90 (claim: <= -5/2 for M_l)
(f) sine-block perturbation / scalar lower bound: (m l^{-5/2}) / m^{-5/4} = m**(9/4)/l**(5/2) ; at m=l: l**(-1/4)
(f) moving-time Lipschitz eta N^2 D_N = N**(13/4)*eta  at eta=c0 N^-4: c0/N**(3/4)
(f) fixed-time Lipschitz eta N D_N = N**(9/4)*eta  at eta=c0 N^-9/4: c0
(f) sizes: moving |h|<= C* eta N D_N = N**(9/4)*eta ; fixed |h| <= C* eta D_N = N**(5/4)*eta
(f) => moving-time needs only eta << N^{-13/4}; the theorem's eta=c0 N^{-4} is stricter (used for (21) and the polynomial piece count).
(f) (21) exponent C(k+1)sqrt(eta) with k=3c2N/sqrt(eta)+3: C*(3*N*c2 + 4*sqrt(eta))  -> e^{-N}e^{that} <= e^{-N/2} iff 3 C c2 N + 4C sqrt(eta) <= N/2
(f) polynomial prefactor (k+1) at eta=c0 N^-4: 3*N**3*c2/sqrt(c0) + 4
(f) alpha=0.803968: min_(m<=2e5) |sin m alpha| m^(5/4) = 4.198e-01
(f) alpha=1.492985: min_(m<=2e5) |sin m alpha| m^(5/4) = 8.250e-02
(f) alpha=0.226445: min_(m<=2e5) |sin m alpha| m^(5/4) = 2.245e-01
(f) alpha=0.785398: min_(m<=2e5) |sin m alpha| m^(5/4) = 4.713e-16
```

### T3 `scratch/t3_quartic.py`: Chains Thm 9, Cor 12, **Thm 13 (44)**, **Prop 14 (45)** (highest priority)

- **(a) Symbolic identities.**
  - Laplace–Beltrami eigencheck for `h_4cos2φ` (ℓ=4), `zg²sin4φ` (ℓ=5), `g cos2φ` (ℓ=2);
  - `(gg′)′g` decomposition and `g′h_4 − gh_4′ = −14zg²`;
  - `−[Y,A(Y)]` closed form;
  - (31): mixed coefficient `28λbxy/j`, and 0 for equal orders;
  - Cor 12 coefficient `−3λbxy/j`.
- **(b) Eq. (44) without hand extraction.**
  - The full `−[Y,A(v)] − [v,A(Y)]` is projected on `zg²sin4φ` by exact angular integration, then integrated over `[0, mT_0]`, m = 1, 2, 3. The result equals the paper's `(14λTb/j)Σ_iX_i(iλ − C_4)V_{−i}/λ`.
  - After substituting the V-equation, it equals 𝓡 with the `c` terms cancelling.
- **(c) Particular-solution check.** With the paper's `(C_4 − nλ)V_n` relation, the degree-4 projection of the residual of (40) vanishes identically.
  - **Negative control:** flipping the forcing sign leaves a nonzero residual.
- **(d) Interval arithmetic (mpmath `iv`, 50 digits)** for the two-point P, Q, S table:
  - all six entries are reproduced inside the paper's enclosures;
  - eliminating the scalar column gives two strictly negative coefficients;
  - a brute-force minimum over `(A, B, c)` is bounded away from 0;
  - the robustness window in the `j²` ratio is (2.0149, 253.86).
  - **Negative controls:**
    - swapping the shifted inverses: the sign survives (positive), i.e. the obstruction is robust, not fragile;
    - ratio 1/4: the sign survives;
    - ratio 1 (dropping `j^{-2}`): the sign is **lost**;
    - wrong row operation: the mixed term is not removed.
- **(e) Prop 14.**
  - H-matrix, determinant enclosure, H/D for A = B = 1, exact solvability (residual 3.5e−18);
  - the resolvent identities for `J_±`;
  - exact cancellation of the multiplication terms on a random 5×5 symmetric C.
- **(f) Gaps and identities.**
  - Two-atom degree-ℓ extremes for ℓ = 2…10, and `λ = √(31/32)/20`.
  - The homogeneous identity `(pL∓ω)∫Re(e^{±iωs}W) = −Im[e^{±iωs}W]_0^τ` checked by matrix exponentials at (ℓ,p) = (4,2), (6,6).
- **(g) Positive-width proxy.**
  - Setup: three Gauss patches of relative width 3% at radii 1, 2, 30, with spin balance and exact tuning `λ_+ = −λ_−`.
  - Both spectral gaps (38) hold.
  - All 25 node pairs keep a strict common sign after elimination.

Verbatim `scratch/t3_quartic.log`:

```text
(a) h4 cos2phi: Laplace-Beltrami eigen-check (== -l(l+1)F): True
(a) z g^2 sin4phi: Laplace-Beltrami eigen-check (== -l(l+1)F): True
(a) g cos2phi: Laplace-Beltrami eigen-check (== -l(l+1)F): True
(a) (gg')' g == (6/7)h4 - (8/7)g : True
(a) g'h4 - g h4' == -14 z g^2 : True
(a) -[Y,A(Y)] == -4 lam b x y g g' sin(2 om s)/j : True
(a) mixed pair (31): order-4 sine coefficient of -[Y,A(Y)] = 28*b*lambda*x*y/j  (paper: 28 lam b x y z g^2/j -> coefficient 28 lam b x y/j)
(a) equal-order pair: same reading = 0 (quadratic cancellation)
(a) Cor 12 order-3 sine coefficient (paper: -3 lam b x y/j): -3*b*lambda*x*y/j
(b) T=1T0: integrated order-4 sine reading == (14 lam T b/j) * sum_i X_i (i lam - C4)V_(-i)/lam * <psi^2> : True
(b) T=2T0: integrated order-4 sine reading == (14 lam T b/j) * sum_i X_i (i lam - C4)V_(-i)/lam * <psi^2> : True
(b) T=3T0: integrated order-4 sine reading == (14 lam T b/j) * sum_i X_i (i lam - C4)V_(-i)/lam * <psi^2> : True
(b) after substituting the V-equation the scalar equals R = 2(xV_-1 - yV_1) + (D/2)(x^2-y^2), c cancels explicitly: True
(c) degree-4 projection of the cubic residual (cos, sin parts): [0, 0]
(c) NEG flipped forcing sign: cos-projection = 256*b*lambda*x*y*(x + y)*(c + 8*sin(lambda*s)**4 - 8*sin(lambda*s)**2 + 1)*sin(lambda*s)*cos(lambda*s)/(105*j**2)  nonzero: True
(d) sqrt(31/32) = 0.98425098425147637746062930610150098296013576525261  in enclosure: True
(d) row 1: 1e6 P in ( -1918.82, -1918.82)  1e6 Q in ( 32618.15, 32618.15)  1e6 S in ( 22240.08, 22240.09)
(d) row 2: 1e6 P in ( -1194.27, -1194.26)  1e6 Q in (   -72.48,   -72.48)  1e6 S in (  2451.66,  2451.66)
(d) paper table: row1 P(-1921,-1916) Q(32610,32626) S(22230,22251); row2 P(-1196,-1192) Q(-74,-71) S(2448,2456)
(d) eliminate scalar column: A^2 coeff in (  -982.74,  -982.74), B^2 coeff in ( -3668.19, -3668.18)  -> both strictly negative: True
(d) => R/(AB) row2 - (S2/S1) row1 = eP A^2 + eQ B^2 < 0 for all real A,B != 0: no (A,B,c) zeros both rows
(d) NEG swap the two shifted inverses: eliminated coeffs = (7282.37, 27182.20)e-6 -> same strict sign: True
(d) NEG j^2 ratio 1/4 instead of 1/16: eliminated coeffs = (-4130.03, -2132.71)e-6 -> same strict sign: True
(d) NEG j^2 ratio 1 (drop j^-2 in D): eliminated coeffs = (-16732.12, 4825.12)e-6 -> same strict sign: False
(d) robustness in the j^2-ratio (true value 16): both eliminated coefficients < 0 on (numerical root-finding + grid, not interval-certified) (2.0149, 253.860) [400-pt log grid inside: True; B^2 coeff changes sign at the lower end, A^2 coeff at the upper end]; margins x7.94 below, x15.87 above
(d) NEG wrong row operation (row2 + (S2/S1) row1): (-1405.79, 3523.22)e-6, mixed term 4903.33e-6 not removed
(d) brute-force min over unit (A,B) and c in [-20,20] of |(row1,row2)| = 9.771e-04 (>0; scale of entries ~1e-3)
(e) independent-H matrix: [[0.17791, -0.04448], [0.02224, -0.08895]]  paper ~ [[0.17791,-0.04448],[0.02224,-0.08895]]
(e) det enclosure: (-0.01484, -0.01484)  paper: between -0.016 and -0.014
(e) A=B=1: H solving R0 + N H = 0 : [-0.18785697 -0.0612046 ]  H/D0 = [ -1.49102149 -15.54499712]  (HANDOFF: about -1.491, -15.545)
(e) residual with independent H: 3.469446951953614e-18 ; with common H=c D0 the best residual is the (d) brute-force value
(e) J+ = 1 - C(C+lam)^{-1}: 1.7763568394002505e-15   J- = -1 + C(C-lam)^{-1}: 4.440892098500626e-16
(e) multiplication terms 2xHy - 2yHx cancel: |full - compact part| = 7.105427357601002e-15
(f) two inner atoms, degree 2: |extreme| = c_l^2 sqrt(1-2^(-2l-1))/(2l+1) = 0.04921
(f) two inner atoms, degree 4: |extreme| = c_l^2 sqrt(1-2^(-2l-1))/(2l+1) = 0.01561
(f) two inner atoms, degree 6: |extreme| = c_l^2 sqrt(1-2^(-2l-1))/(2l+1) = 0.00751
(f) two inner atoms, degree 8: |extreme| = c_l^2 sqrt(1-2^(-2l-1))/(2l+1) = 0.00440
(f) two inner atoms, degree 10: |extreme| = c_l^2 sqrt(1-2^(-2l-1))/(2l+1) = 0.00288
(f) lam = 0.04921, lam/3 = 0.01640
(f) (l,p)=(4,2) sign +1: |lhs-rhs| = 1.73e-10  cond(pL-+om) = 1.93
(f) (l,p)=(4,2) sign -1: |lhs-rhs| = 4.30e-10  cond(pL-+om) = 1.93
(f) (l,p)=(6,6) sign +1: |lhs-rhs| = 3.19e-10  cond(pL-+om) = 2.69
(f) (l,p)=(6,6) sign -1: |lhs-rhs| = 7.69e-10  cond(pL-+om) = 2.69
(g) tuned a = 1.000000 (two-point limit a=1); lam = 0.04685; lam_- = -0.04685; spin sum = 1.8e-15
(g) spr(C4) = 0.01434 < lam ; spr(C6) = 0.00666 < lam/3 = 0.01562
(g) all 25 (patch1 node, patch2 node) pairs: eliminated A^2,B^2 coefficients share a strict sign: True
(g)   nodes (2,7): eliminated coeffs = (-4.182e-05, -1.654e-04)
(g)   nodes (0,9): eliminated coeffs = (-2.234e-05, -1.489e-04)
(g)   nodes (4,5): eliminated coeffs = (-6.204e-05, -1.784e-04)
```

### T4 `scratch/t4_homoclinic_lp.py`: Chains Thm 5 (16)–(18) and Lemma 6 (19)

- **(A1–A2) Homoclinic loop.** `u(t)` solves the energy ODE (symbolic). The loop lies on the sphere with `H_0 = −1` and solves the vector field.
- **(A3) Melnikov integral.** Quadrature of `∫{H_0,H_1}` on the loop matches `−ν(2+ν)û(ν)sinθ/a` to 10 digits at three (a, ν) pairs and three phases, and `û` closed form = quadrature.
- **(A5) Full nonlinear split.**
  - Method: shoot the perturbed unstable and stable branches to Y = 0 at time 0 (DOP853, rtol 1e−12) and record `D(μ,θ) = H_0(unstable) − H_0(stable)` directly.
  - D/μ converges to the first-order coefficient, including its **sign**.
  - The remainder is O(μ²): halving μ divides the D/μ residual by 2 at θ = −π/3, and by 4 at θ = π/2, where the μ² term vanishes by symmetry.
  - D = 0 at θ = 0, by reversibility.
- **(A4, A5) Negative control:** reversed forcing rotation gives `(2−ν)`. At ν = 2 the first-order splitting vanishes: Melnikov −2.9e−16, nonlinear D/μ → 0 linearly in μ.
- **(B1)** `F²` height distribution: arcsine CDF error 2.2e−4 (Monte Carlo noise 7e−4). Against a uniform-area CDF the error is 0.11.
- **(B2)** `‖K(n_1,·) − K(n_2,·)‖_{L^{p′}(S²)}` by partition-of-unity polar quadrature (resolution-checked): local slopes rise monotonically toward `1 − 2/p`.
- **(B3)** Exponent table showing the **Lemma 6 slip**: `(3−γ)p′ < 3` only for p > 5, while `(1−γ)p′ < 1` exactly for p > 3.
- **(B4)** Exact shell kernel vs quadrature.
  - With `b = |ρ−1|^{-β} ∈ L^p` (β = 0.98/p), the true integral converges for p = 3.5 and 4, while the naive 3-D `L^{p′}` kernel norm diverges. So the bound holds but the stated reason does not.
  - **Negative controls** at p = 2.9 and 2.5: the true integral diverges (like `ε^{γ−β}`), showing that p > 3 is sharp for this step.

Verbatim `scratch/t4_homoclinic_lp.log`:

```text
(A1) u(t)=2k^2/(a^2+a cosh 2kt) solves (u')^2 = a^2u^2((2-u)^2-4/a^2): True
(A2) a=2.0: max|X^2+Y^2+Z^2-1|=3.3e-16  max|H0+1|=4.4e-16  ODE residual (FD)=1.8e-05
(A2) a=2.3: max|X^2+Y^2+Z^2-1|=4.4e-16  max|H0+1|=4.4e-16  ODE residual (FD)=3.1e-05
(A3) a=2.0, nu=2.0: u^ closed=0.7252442018 numeric=0.7252442018
     theta=+1.5708: Melnikov integral=-2.9009768073  formula -nu(2+nu)u^/a sin=-2.9009768073
     theta=+1.0472: Melnikov integral=-2.5123196109  formula -nu(2+nu)u^/a sin=-2.5123196109
     theta=-0.7854: Melnikov integral=+2.0513003725  formula -nu(2+nu)u^/a sin=+2.0513003725
(A3) a=2.1, nu=1.9: u^ closed=0.8031819319 numeric=0.8031819319
     theta=+1.5708: Melnikov integral=-2.8340848168  formula -nu(2+nu)u^/a sin=-2.8340848168
     theta=+1.0472: Melnikov integral=-2.4543894478  formula -nu(2+nu)u^/a sin=-2.4543894478
     theta=-0.7854: Melnikov integral=+2.0040005924  formula -nu(2+nu)u^/a sin=+2.0040005924
(A3) a=1.9, nu=2.15: u^ closed=0.6164222117 numeric=0.6164222117
     theta=+1.5708: Melnikov integral=-2.8947511495  formula -nu(2+nu)u^/a sin=-2.8947511495
     theta=+1.0472: Melnikov integral=-2.5069280331  formula -nu(2+nu)u^/a sin=-2.5069280331
     theta=-0.7854: Melnikov integral=+2.0468981677  formula -nu(2+nu)u^/a sin=+2.0468981677
(A3) a=nu=2: kappa=1.732051, nu arccosh(2)/(2kappa)=0.7603, sin=0.6892, coefficient nu(2+nu)u^/a=2.900977
(A4) NEG reversed rotation, a=2, nu=2.0, theta=pi/2: Melnikov=-2.914e-16  (predicted -nu(2-nu)u^/a = -0.000e+00; co-rotating value -2.901e+00)
(A4) NEG reversed rotation, a=2, nu=1.9, theta=pi/2: Melnikov=-7.276e-02  (predicted -nu(2-nu)u^/a = -7.276e-02; co-rotating value -2.838e+00)
(A5) full nonlinear D(mu,theta) = H0(unstable) - H0(stable) on Y=0 at time 0 (shooting, DOP853 rtol 1e-12):
     a=2.0, nu=2.0, theta=+1.5708: mu=2e-03: D/mu=-2.900947  mu=1e-03: D/mu=-2.900969  mu=5e-04: D/mu=-2.900975  | first-order -2.900977 | residual ratio (mu halved) 4.00
     a=2.0, nu=2.0, theta=-1.0472: mu=2e-03: D/mu=+2.507097  mu=1e-03: D/mu=+2.509711  mu=5e-04: D/mu=+2.511016  | first-order +2.512320 | residual ratio (mu halved) 2.00
     a=2.0, nu=2.0, theta=+0.0000: mu=2e-03: D/mu=+0.000000  mu=1e-03: D/mu=+0.000000  mu=5e-04: D/mu=+0.000000  | first-order -0.000000 | residual ratio (mu halved) 0.00
     a=2.1, nu=1.9, theta=+1.5708: mu=2e-03: D/mu=-2.834069  mu=1e-03: D/mu=-2.834081  mu=5e-04: D/mu=-2.834084  | first-order -2.834085 | residual ratio (mu halved) 4.00
     a=2.1, nu=1.9, theta=-1.0472: mu=2e-03: D/mu=+2.450201  mu=1e-03: D/mu=+2.452297  mu=5e-04: D/mu=+2.453344  | first-order +2.454389 | residual ratio (mu halved) 2.00
     a=2.1, nu=1.9, theta=+0.0000: mu=2e-03: D/mu=+0.000000  mu=1e-03: D/mu=+0.000000  mu=5e-04: D/mu=+0.000000  | first-order -0.000000 | residual ratio (mu halved) 0.00
(A5) NEG reversed rotation a=nu=2, theta=pi/2: mu=2e-03: D/mu=-9.91e-07  mu=1e-03: D/mu=-2.48e-07  (first order vanishes: D/mu -> 0 linearly in mu)
(B1) F^2 height distribution vs arcsine CDF: max|emp-cdf| = 2.2e-04 (MC n=2e6, 1/sqrt(n)=7.1e-04); vs uniform-area CDF: 0.11
(B2) p=3.5: ||K(n1,.)-K(n2,.)||_Lp' at h=[0.08, 0.04, 0.02, 0.01, 0.005, 0.0025, 0.00125]: [0.40112, 0.30219, 0.22631, 0.16891, 0.12582, 0.09362, 0.06962]; local slopes [0.409, 0.417, 0.422, 0.425, 0.426, 0.427]  (claim 1-2/p = 0.429)
     resolution check h=0.00125: 500x800 grid 0.069620 vs 900x1600 grid 0.069620
(B2) p=5.0: ||K(n1,.)-K(n2,.)||_Lp' at h=[0.08, 0.04, 0.02, 0.01, 0.005, 0.0025, 0.00125]: [0.25661, 0.17584, 0.11904, 0.07995, 0.0534, 0.03554, 0.02359]; local slopes [0.545, 0.563, 0.574, 0.582, 0.588, 0.591]  (claim 1-2/p = 0.600)
(B2) p=8.0: ||K(n1,.)-K(n2,.)||_Lp' at h=[0.08, 0.04, 0.02, 0.01, 0.005, 0.0025, 0.00125]: [0.18825, 0.12046, 0.07575, 0.04704, 0.02894, 0.01768, 0.01074]; local slopes [0.644, 0.669, 0.687, 0.701, 0.711, 0.719]  (claim 1-2/p = 0.750)
(B3) exponent table for the step at lines 1027-1029 (gamma = 1-2/p, p' = p/(p-1)):
     p= 2.9: (3-gamma)p'=4.105 >=3 (3-D Hoelder FAILS)   (1-gamma)p'=1.053 >=1 (shell fails)   gamma>1/p: False
     p= 3.2: (3-gamma)p'=3.818 >=3 (3-D Hoelder FAILS)   (1-gamma)p'=0.909 <1 (shell Hoelder OK)   gamma>1/p: True
     p= 3.5: (3-gamma)p'=3.600 >=3 (3-D Hoelder FAILS)   (1-gamma)p'=0.800 <1 (shell Hoelder OK)   gamma>1/p: True
     p= 4.0: (3-gamma)p'=3.333 >=3 (3-D Hoelder FAILS)   (1-gamma)p'=0.667 <1 (shell Hoelder OK)   gamma>1/p: True
     p= 4.5: (3-gamma)p'=3.143 >=3 (3-D Hoelder FAILS)   (1-gamma)p'=0.571 <1 (shell Hoelder OK)   gamma>1/p: True
     p= 5.0: (3-gamma)p'=3.000 >=3 (3-D Hoelder FAILS)   (1-gamma)p'=0.500 <1 (shell Hoelder OK)   gamma>1/p: True
     p= 5.5: (3-gamma)p'=2.889 <3 (3-D Hoelder OK)   (1-gamma)p'=0.444 <1 (shell Hoelder OK)   gamma>1/p: True
     p= 6.0: (3-gamma)p'=2.800 <3 (3-D Hoelder OK)   (1-gamma)p'=0.400 <1 (shell Hoelder OK)   gamma>1/p: True
     p= 8.0: (3-gamma)p'=2.571 <3 (3-D Hoelder OK)   (1-gamma)p'=0.286 <1 (shell Hoelder OK)   gamma>1/p: True
(B4) shell kernel identity at p=3.5: rho=1.1: exact 27.11244038 quad 27.11244038; rho=0.97: exact 63.25621044 quad 63.25621044
(B4) p=3.5: b=|rho-1|^-0.280 (in L^p); truncated shell integral I_eps for eps=[0.01, 0.0001, 1e-06, 1e-08]: [35.7319, 71.2343, 89.8442, 99.2595] -> converges to 108.8477;  naive 3-D kernel L^p' norm on B_1/2 minus B_eps: [58.827, 452.92, 3272.832, 23560.108]
(B4) p=4.0: b=|rho-1|^-0.245 (in L^p); truncated shell integral I_eps for eps=[0.01, 0.0001, 1e-06, 1e-08]: [28.0284, 47.7195, 54.1798, 56.1883] -> converges to 57.0871;  naive 3-D kernel L^p' norm on B_1/2 minus B_eps: [37.94, 145.419, 476.561, 1518.319]
(B4) p=2.9: b=|rho-1|^-0.338 (in L^p); truncated shell integral I_eps for eps=[0.01, 0.0001, 1e-06, 1e-08]: [54.5332, 154.3259, 269.591, 400.5707] -> DIVERGES like eps^-0.028 (beta>gamma);  naive 3-D kernel L^p' norm on B_1/2 minus B_eps: [136.828, 3874.565, 108773.199, 3053499.855]
(B4) p=2.5: b=|rho-1|^-0.392 (in L^p); truncated shell integral I_eps for eps=[0.01, 0.0001, 1e-06, 1e-08]: [82.8985, 362.2414, 1043.5269, 2693.2808] -> DIVERGES like eps^-0.192 (beta>gamma);  naive 3-D kernel L^p' norm on B_1/2 minus B_eps: [335.763, 33605.974, 3360598.805, 336059880.517]
```

---

## 4. Categorized findings

### 4.1 Fatal gaps

**None found** in either manuscript, after attacking every item in the audit prompt's priority lists.

### 4.2 Repairable gaps

**None found.**

### 4.3 Minor slips

**M1 (`chains/`, Lemma 6 "Two circle averages", `paper/main.tex` l.1025–1030): load-bearing, repaired here.**

*The text* bounds `∫_{|y−x|≤r/2} C r^{2−γ}|y−x|^{−3+γ} b(|y|) dy` by "Hölder in three dimensions … `C r^{2−3/p}‖b‖_p` since `(3−γ)p′ < 3`", with `γ = 1 − 2/p`.

*The failure:*

- `(3−γ)p′ = (2p+2)/(p−1)`, which is `< 3` iff `p > 5`. Examples: p = 3.5 gives 3.600; p = 4 gives 3.333; p = 5 gives exactly 3, a log divergence (T4-B3).
- So the 3-D kernel `|·|^{γ−3}` is **not** in `L^{p′}(B_{r/2})` anywhere on the range 3 < p < 4. That is precisely the range used to derive `‖A(q_e)‖_{C²} = O(η)` and the `o(η)` bounds:
  - l.1093 (Thm 7);
  - l.1209 (Thm 8);
  - l.1804 (eq. (37) in Thm 13).
- T4-B4 shows the naive 3-D norm diverging (58.8 → 23560 as ε ↓ 1e−8 at p = 3.5).

*Why the conclusion survives:* the density bound `b` depends only on `|y|`. Integrate first over the sphere `|y| = ρ`. For `|x| = r` the exact shell kernel is

  `∫_{|y|=ρ, |y−x|<r/2} |y−x|^{γ−3} dσ(y) = (2πρ/r)·(|ρ−r|^{γ−1} − (r/2)^{γ−1})/(1−γ) ≤ C|ρ−r|^{γ−1}`

(checked against quadrature to 8 digits, T4-B4). One-dimensional Hölder against `ρ²dρ` on `|ρ−r| < r/2` then gives

  `∫ |ρ−r|^{γ−1} b(ρ) dρ ≤ C r^{γ−3/p}‖b‖_{L^p(ρ²dρ)}`, finite iff `(1−γ)p′ < 1 ⟺ γ > 1/p ⟺ p > 3`.

Multiplying by `r^{2−γ}` recovers exactly the stated `C r^{2−3/p}‖b‖_p`.

*Two observations:*

- The needed condition `γ > 1/p` is already displayed in the paper (l.1012). The text most likely intended the shell argument and mis-stated it as a 3-D Hölder step.
- The negative controls at p = 2.9 and 2.5 show that the true integral really diverges when `γ < 1/p`. The p > 3 threshold is therefore sharp for this step.

*Suggested replacement* for "Hölder in three dimensions bounds this integral by `C r^{2−3/p}‖b‖_p` since `(3−γ)p′<3`":

> "Integrating first over the spheres `|y|=ρ` gives a kernel `C|ρ−r|^{γ−1}`, and Hölder in `ρ` with the weight `ρ^2` bounds this integral by `C r^{2−3/p}‖b‖_p` since `(1−γ)p′<1`, i.e. `γ>1/p`."

*Severity:* the proof text is wrong as written in the range that is used, but the repair takes one line, uses only facts already in the paper, and changes no statement. Hence **minor slip**, but it **must be fixed before Lemma 6 is cited**.

### 4.4 Remarks (correct as written; recorded for the authors)

- **R1 (`reversals/` Thm 3).** The moving-time contraction needs only `η ≪ N^{-13/4}`, and the fixed-time one `η ≪ N^{-9/4}`. The theorem's `η = c_0N^{-4}` is stricter than either. This is harmless and is what (21) and the polynomial piece count `3c_2N³/√c_0 + 4` use (T2f).
- **R2 (`reversals/` Lem 4).** In the limiting two-evaluation problem, the second eigenvector's inner `x²` coefficient vanishes at leading order (overlap `γ = L^{-5/2}`). The squared-pair matrix `[[1, ε], [1, γ^{-2}]]` is still nonsingular, and the 4×4 evaluation matrix has relative smallest singular value 0.03–0.41 for L = 4–16 (T2c). The argument holds, but a sentence noting this would help readers.
- **R3 (`reversals/` (20)–(21)).** The combined quantity `Z = X + √ηY` controls Y only with a factor `η^{-1/2}`. Only X (the force) is needed downstream, as the paper uses it.
- **R4 (`chains/` Thm 13).** The two-point obstruction is **robust** rather than fine-tuned:
  - both eliminated coefficients stay negative for every `j²` ratio in (2.0149, 253.86), versus the true value 16;
  - swapping the two shifted inverses also leaves a same-sign (positive) pair (T3d).

  So the 1/16 factor matters only through its order of magnitude. Only dropping the `j^{-2}` weight entirely (ratio 1) destroys the sign.
- **R5 (`chains/` Thm 13 table).** The paper's enclosures (widths 3–21 units of 10⁻⁶) are conservative. My 50-digit interval enclosures (widths < 10⁻⁸) lie strictly inside every one of them (T3d).
- **R6 (`chains/` Thm 13 notation).** The double use of i, as signed index and imaginary unit, is explicitly disambiguated (l.1904–1905). No issue.

### 4.5 Scope and honest limits

1. **Rung 7 is not decided by either manuscript.** Both STATUS files say so (`reversals/STATUS.md` l.7, `chains/STATUS.md` l.5), and I agree; see §5.
2. **`reversals/` Thm 2 / Cor 6** give arbitrarily accurate *approximate* second reflections, with exact finite measurements, on a family of launches. They depend on Forward XIII, Forward XIV and the rings note. **The launch and the gap change as the accuracy increases**, so there is no single launch per tolerance with an all-time box.
3. **`reversals/` Thm 8 and `chains/` Thm 2** are unconditional, but they are *structural no-go* results. They exclude a same-norm right inverse with finitely many extra controls for the terminal defect map, and they exhibit explicit signed chain obstructions. They do **not** exclude exact second reflections produced by a source-specific or nonlinear cancellation (`reversals/HANDOFF.md` l.16).
4. **`chains/` obstructions are class-specific:**
   - Thm 3: short times, Baire-generic;
   - Thm 5: real-analytic or `C²` launches on the band `D_η` under (15);
   - Thms 7–8: small `L²` / weighted-`L¹` remainders;
   - Thm 9 / Cors 10, 12: tuned mixed-degree quadratic resonance;
   - Thm 13: scalar zonal second-order coefficient (σ_0, d). It "does not allow a general angular second-order coefficient of arbitrary size", l.1723–1724.
   
   Prop 14 shows that in the two-point model, **independent zonal values remove the `η⁴` obstruction exactly**. Bounded solvability of the continuum equation (45) on smooth patches is open, and the paper says so.
5. **Not independently re-proved here:** Forward XIII, Forward XIV, the rings note, the Forward XIV averaging input (46) behind Cor 15, and the "uniform down to the edges" clause of Lemma 6. I checked only how these are used.
6. **Numerical scope.** All tests are models of the algebra, signs and exponents (§1). Only T3d is interval arithmetic. T3g, the robustness window, and T2/T4 numerics are floating point, with resolution checks where noted.
7. **Blindness.** The authors' `verify/*.py` and logs were hashed but not read or executed, so this audit did not reuse their code paths. Their digests are unchanged at start and end (§5).

---

## 5. SHA-256 start/end integrity log and assessment for Rung 7

### 5.1 Integrity

**Start check** (at the start of the audit, `START` timestamp in the log):

- `shasum -a 256 -c PACKAGE.sha256` in each package: all 22 + 24 entries `OK`.
- The digest of each `PACKAGE.sha256` itself was recorded.
- `reversals/paper/main.tex` is byte-identical to `chains/notes/inputs/two-reversals.tex`.

**End check** (after all tests and the body of this report):

- The same `-c` verification, plus every entry's computed digest.
- The four digests pinned in the audit prompt.
- Both cross-identities.
- A search for any file under `reversals/` or `chains/` modified after the start log.

Both logs are spliced verbatim below.

Start log, verbatim `scratch/sha_start.log`:

```text
START 2026-12-17T01:38:45Z
== reversals/PACKAGE.sha256 ==
STATUS.md: OK
HANDOFF.md: OK
REPRODUCTION.log: OK
verify/AUDIT.md: OK
verify/SHA256SUMS: OK
paper/main.pdf: OK
paper/main.tex: OK
notes/BASELINE.log: OK
notes/inputs/forward-xiii.tex: OK
notes/inputs/forward-xiv.tex: OK
notes/inputs/rings.md: OK
verify/actions.py: OK
verify/pairing.py: OK
verify/response.py: OK
verify/shoot.py: OK
verify/twist.py: OK
verify/actions.log: OK
verify/pairing.log: OK
verify/response.log: OK
verify/shoot.log: OK
verify/twist.log: OK
verify/reproduce.sh: OK
afa87092f1548fc9bca4a17b93f549d464084361a4fc4bd8ae180889108871f7  PACKAGE.sha256
== chains/PACKAGE.sha256 ==
STATUS.md: OK
HANDOFF.md: OK
REPRODUCTION.log: OK
verify/AUDIT.md: OK
verify/SHA256SUMS: OK
paper/main.pdf: OK
paper/main.tex: OK
notes/BASELINE.log: OK
notes/CONTRACT.md: OK
notes/inputs/forward-xiv.tex: OK
notes/inputs/two-reversals.tex: OK
verify/chains.py: OK
verify/edge.py: OK
verify/mixed.py: OK
verify/profiles.py: OK
verify/quartic.py: OK
verify/split.py: OK
verify/chains.log: OK
verify/edge.log: OK
verify/mixed.log: OK
verify/profiles.log: OK
verify/quartic.log: OK
verify/split.log: OK
verify/reproduce.sh: OK
f852c512b3f5c75877cea40ab979319ecb9c375fccaf6374e5c437b852376902  PACKAGE.sha256
== cross ==
reversals/paper/main.tex == chains/notes/inputs/two-reversals.tex
```

End log, verbatim `scratch/sha_end.log` (produced by `scratch/sha_end.sh`):

```text
END 2026-12-17T02:44:17Z
== reversals/PACKAGE.sha256 (22 entries): computed digest, path, shasum -c status ==
71aa72d109b854825d789995d149dc327acc37c500dc3602a6681d5bc7b86a85  STATUS.md  OK
82e876e29134e173db2631324f33b250f493efb5d0d2ba6a133d14672e46886b  HANDOFF.md  OK
04084607c4d749fede77649e6b4d84992ef9a26c5e8f289f83f44d8c7cd366b1  REPRODUCTION.log  OK
d9d02235794259801e4fb79bc134d398ac8e20a892e2940ad68f5df2d56dff1e  verify/AUDIT.md  OK
84df7194bcf8ca679b55ee348d0b5679ec73c3b4c77eea280e6d9b69f67c1621  verify/SHA256SUMS  OK
685195fc7844307faee795cef223dbedab09a4e0f420cd5f0377201023590d38  paper/main.pdf  OK
e25c8d5668c55cb370d535b4b92629a9db24d906770e70e843c78fdf8732ad3b  paper/main.tex  OK
1dbe50a42844cd1ca0aee17e6edca2c93c3d8ff444f22e4e710926348fae5c0c  notes/BASELINE.log  OK
7dbc108bc0a7fd50f3d2a8f5e2feb01ac32721ec5f9a1be974d83a868fc22b66  notes/inputs/forward-xiii.tex  OK
edac2aa777ad55c3b11e192e26e06dfb745a2887dc165a0c6fbb74a072e62271  notes/inputs/forward-xiv.tex  OK
558de95b92de22acae8293520abd69078d71bb03135810f4ad91a2227ecba1b7  notes/inputs/rings.md  OK
fc7199c383cb0a5f29a79ea257c085a45ee7bf94b299e8bdc7a417839f0db401  verify/actions.py  OK
877a60e17e4e1c42e4d5b8ad250c97421f8a683af6c8518ba03354f2d444260a  verify/pairing.py  OK
4a34e6e68d7e16009baf648f33128890e4d0c91bff0c8266c7ddac12d5f97f38  verify/response.py  OK
c3dfb806a4024f31cbf2d624726d485bfddec2c66fc4c0c5a88abcb2d0d45dde  verify/shoot.py  OK
ede428812ea0e20007fd082bc91bbf3caad64edfd533ceeab25d9034a2f5e8b3  verify/twist.py  OK
53768eb0284b3b09a4bcb033f57d8bbb99257f1ea28d8ad7e745878ea8063de5  verify/actions.log  OK
f722e08df39728210d31296e7d4fc30757a5cb8040913cb31836cfdca4edca9c  verify/pairing.log  OK
6c1fa7b8e559953738e5e44044c1e06d3c38db1a6d918ae9e240ced693860be7  verify/response.log  OK
c959e683e557bbcd70f9629d0bdbc017481e16eed72f2d4107f53c212f0f9959  verify/shoot.log  OK
214411160f62eaf6e795419a7979b85a39c9597b38e3151bd84ee6629ad237c4  verify/twist.log  OK
76e83ed47c081b9e7fcfc991199c36ddb1e3782297ef03a960c2e00418680b1e  verify/reproduce.sh  OK
-- shasum -c summary: 22 OK, 0 not OK
afa87092f1548fc9bca4a17b93f549d464084361a4fc4bd8ae180889108871f7  PACKAGE.sha256 (self)  MATCHES start
== chains/PACKAGE.sha256 (24 entries): computed digest, path, shasum -c status ==
bf2b6dcbee95c730affd96cca4b4aaef2116b863f99969fb3012da6891629121  STATUS.md  OK
bb32189adcae7b32f4a2e369efa8cd3900e18af8c2a6f520ac88b971d523f987  HANDOFF.md  OK
3a96b5ee708addb7753c373763ba604024249c23ef706eba1f04ea2076d7be55  REPRODUCTION.log  OK
cec2090edc03c1d83da22f66024493c3da82d37df8f33d5522e6da1ef836cb29  verify/AUDIT.md  OK
919e84df363c2401cb7a199b130ef6767d3abd9dca376910155841ed0abd2d03  verify/SHA256SUMS  OK
9b1182f43c8c999ced5d027a710f3b5c3af6bc7db1815dcacd23f4d92998fa90  paper/main.pdf  OK
a586d188881477735042ef3e28fb1b36f1c9f106579c9ba4437d7acdbb76b47c  paper/main.tex  OK
e8bce9cdd7c7528b345f4b9e6d9f9fcce9f544f8b39c7f4ba112610cfde82b85  notes/BASELINE.log  OK
aeef217252647067160e6d6e0fab4e135c6629fe5b790cdaa0b442b793a753c8  notes/CONTRACT.md  OK
edac2aa777ad55c3b11e192e26e06dfb745a2887dc165a0c6fbb74a072e62271  notes/inputs/forward-xiv.tex  OK
e25c8d5668c55cb370d535b4b92629a9db24d906770e70e843c78fdf8732ad3b  notes/inputs/two-reversals.tex  OK
fe2a1b0527a9acffd4f06db6416faf9adb43a41e4f46fb0ee0ce2185a47d8768  verify/chains.py  OK
f96177cba3de81ba3bfefee2dad2ddd5b58419da17caa5171e6ea72e96a01284  verify/edge.py  OK
10420d943348e855b3240fcfde0c8e2c375bb7ec7c75f299d1c3f80560ef3992  verify/mixed.py  OK
102669282e4796213e07e4e5712ef73546675ab4676928c2d579369c367cd097  verify/profiles.py  OK
35bcdd70983a6881316276380087a987d0d0fb978ba2435cdb617312d1f74842  verify/quartic.py  OK
6d9114eb913d1881a9ecd2503a381c57310f00b751ffab7a26ef1c1e294d845c  verify/split.py  OK
576266e67df290c69dcf01e6d305968ca86c6fcd2ea2d9aa5d0373ae90500039  verify/chains.log  OK
12a9870cc902fbe0e0e489d7faaf5ef1fd0b1ad03eb685a96f69fe0604ad583e  verify/edge.log  OK
987d02a0c86566fab067284766e3aec86365083c3241a603feedfd5c69409421  verify/mixed.log  OK
1033a2a0863bb4accd4e36b0f4a804bad1f173a577bb0a7591c24287d245964f  verify/profiles.log  OK
abc90cbd28723a45b16197685eabfa9c9bde34752997d050f1f98ae55a6e9f45  verify/quartic.log  OK
e3e6ae19c4a69994a88c0442c9e54234afe528f881a0d2edc1aec6bd7f8a7ca3  verify/split.log  OK
6cafeeb1aa7eaeecaa11357939ec0634a50909d579dd573c02158464b5c508ec  verify/reproduce.sh  OK
-- shasum -c summary: 24 OK, 0 not OK
f852c512b3f5c75877cea40ab979319ecb9c375fccaf6374e5c437b852376902  PACKAGE.sha256 (self)  MATCHES start
== digests pinned in the audit prompt ==
reversals/paper/main.tex  pinned e25c8d5668c55cb370d535b4b92629a9db24d906770e70e843c78fdf8732ad3b  MATCH
reversals/STATUS.md  pinned 71aa72d109b854825d789995d149dc327acc37c500dc3602a6681d5bc7b86a85  MATCH
chains/paper/main.tex  pinned a586d188881477735042ef3e28fb1b36f1c9f106579c9ba4437d7acdbb76b47c  MATCH
chains/STATUS.md  pinned bf2b6dcbee95c730affd96cca4b4aaef2116b863f99969fb3012da6891629121  MATCH
== cross identities ==
reversals/paper/main.tex == chains/notes/inputs/two-reversals.tex (byte-identical)
reversals/notes/inputs/forward-xiv.tex == chains/notes/inputs/forward-xiv.tex (byte-identical)
== files under reversals/ or chains/ modified after the start log was written ==
none
```

### 5.2 What this pair establishes for Rung 7

**The Rung 7 criterion** (as fixed in `chains/STATUS.md` l.5 and the predecessor contracts):

- *A negative answer* needs, at every launch tolerance, one classical star in a common all-time box with a strictly positive force separation, modulo fresh rigid motions, on arbitrarily late pairs of observations. An exact second time reflection with a genuine change of force shape and a common support bound would suffice.
- *A positive answer* needs a precise open initial class and a selected limiting equilibrium.

**This pair does neither. Rung 7 remains open.** Subject to M1 being corrected and to the cited inputs, here is what the pair adds:

1. **The double-reflection route is consistent, and approximately realizable.** Prop 1 shows an exact second reflection would make the motion relatively periodic. Thm 2 / Cor 6 (conditional on Forward XIII / XIV and the rings note) give second reflections of arbitrary accuracy, with exact finite measurements. But the launch and the gap move with the accuracy. That is exactly the failure mode the Rung 7 criterion rules out, so no negative answer follows.
2. **Linear closure of the terminal defect is unconditionally impossible.** `reversals/` Thm 8, made physical by `chains/` Thm 2 through explicit signed chain sums, rules out any same-norm right inverse with finitely many controls. Any exact second reflection must come from a source-specific or genuinely nonlinear cancellation. I consider this the most robust new result of the pair. It is unconditional, and it survived every attack, including the composition-order, periodic-stratum and Fréchet-differentiability checks.
3. **In explicit launch classes, exact second reflections are excluded at quantified orders:**
   - short times (Thm 3);
   - analytic / `C²` launches on the low-j band, via a transverse homoclinic splitting whose sign depends on the counter-rotation (Thm 5);
   - an `η²` edge obstruction (Thms 7–8);
   - signed quadratic resonances (Thm 9, Cors 10, 12);
   - a sharp `η⁴` equal-speed obstruction for scalar zonal second-order corrections (Thm 13).
   
   These narrow the space in which a recurrent counterexample could be sought. They are not relaxation results.
4. **The next decisive question is precisely identified.** Prop 14 shows that the `η⁴` obstruction disappears in the two-point model once the zonal second-order values are independent: the cancellation of the multiplication terms in (45) is exact. Whether (45) has a bounded solution on fixed smooth action patches is therefore the concrete open problem. A bounded solution would reopen the `η⁴` route. Its absence would extend Thm 13 to general zonal corrections.

**Bottom line:**

- `reversals/`: sound, with no fatal or repairable gaps; Thm 2 / Lem 5 / Cor 6 are conditional on the cited inputs.
- `chains/`: sound, with one load-bearing minor slip (Lemma 6, repaired above).
- Together the pair sharpens the double-reflection programme. It does not settle Rung 7, in either direction.
