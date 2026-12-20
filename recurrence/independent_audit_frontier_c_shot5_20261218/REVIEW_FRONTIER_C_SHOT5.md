# Independent blind hostile cross-model audit — Frontier C · Shot 5 · *Poisson feedback on resonant currents*

| | |
|---|---|
| Target | `recurrence/frontier_c_poisson_feedback/` (author: GPT-6.3-Astra max via Codex; 36 pp., 26 numbered results, 72 labeled equations) |
| Auditor | Claude Opus 5.5 (cross-model, adversarial). Strict two-phase blind protocol. |
| Audit directory | `recurrence/independent_audit_frontier_c_shot5_20261218/` (the only location written) |
| Audit window (UTC) | 2026-12-19T00:10:12Z – see §8 (local date 2026-12-18, EST) |

---

## 0. Verdict

**Mathematics: all 26 of 26 numbered results hold, with one local repair.**
- **25 results** are verified as written.
- **Lemma 9 is true as stated**, but its proof of the sampling estimate (5.4) contains a false intermediate kernel bound. The repair is short and local (**LRG-2**). Every downstream result (Prop 8 → Cor 10 → (5.10) → Thm 11/13/14 → Cor 15 → Thm 1) keeps its stated exponents.
- **All 72 labeled equations are correct.**
- **No F (fatal) and no SG (substantive gap) findings.**

**Package: everything claimed was reproduced on a clean read-only snapshot replay.**
- 15 of 15 `PACKAGE.sha256` digests, the receipt and the inventory match.
- 63 of 63 exact paired identities pass and are byte-identical.
- 42 of 42 adversarial pairs pass and are byte-identical.
- 14 of 14 neighbor input fingerprints match.
- The rebuild has 36 pages, zero warnings and box issues, and a **byte-identical PDF** (`b8eec9bb…670b`).
- Mutation controls show that the replay harness is not vacuous.

**Scope: STATUS.md, HANDOFF.md, AUDIT.md and milestone.json agree with main.tex on every hypothesis and conclusion I checked.**
- All 11 STATUS page anchors and all 16 HANDOFF line anchors are exact.
- The single exception is the LRG-2 error. It is repeated verbatim in HANDOFF step 3 ("effective width O(d³/|ξ|)").
- The same error is hard-coded in the author diagnostic `identities.py:362` ("TT star kernel mass in speed"). That check's "altered control" (3/2) is the *correct* exponent.

**Hygiene: zero mutation is proven.**
- **Target files:** 16 of 16 SHA-256 hashes and 19 of 19 stat entries (size, mtime, mode) are identical at start and end.
- **Neighbor inputs:** all 14 are unchanged.
- **Other rules:** no git command was run, no registry or shared file was touched, nothing was written to `/tmp`, and all scripts were single-threaded.

**Recommendation: ACCEPT as a conditional-results manuscript after correcting LRG-2.**
- Correct main.tex lines 830, 834 and 837–839, HANDOFF step 3, and `identities.py:362`. The corrections are in §2.
- The package's own headline remains correct: **Rung 7 remains open.** None of this audit's findings changes that status.

---

## 1. Finding-code rubric (exact)

| Code | Meaning | Effect on the claim |
|---|---|---|
| **F** | *Fatal*: a numbered result, labeled equation or headline claim is false as stated, or its proof cannot be repaired so that the stated conclusion holds. | Claim must be withdrawn or restated. |
| **SG** | *Substantive gap*: a step is missing or unjustified and no short local repair is evident. The claim may be true but is not established by the manuscript. | Claim is unproven until the gap is closed. |
| **LRG** | *Local repairable gap*: a step is false or incomplete, but a short local argument (given here) restores the **stated** result unchanged. | Claim stands. The text needs correction. |
| **FS** | *Framing/scope*: a statement or summary (main.tex, STATUS, HANDOFF, AUDIT, receipt) over- or under-states hypotheses or conclusions relative to what is proved. | Wording must change. Mathematics unaffected. |
| **ES** | *Editorial/style*: wording, notation or an over-strong hypothesis phrasing with no effect on correctness. | Optional fix. |

The verdict "VERIFIED" means:
- **Proof:** I checked the proof line by line by hand.
- **Identities, constants and scalings:** checked by independent scripts written blind, with negative controls.

---

## 2. Findings

### LRG-2 (important, local) — Lemma 9 *(Differentiated observation)*, proof of (5.4) *(sampling)*

**Where.**
- main.tex, lines 822–839. The kernel display is at **l.830**, the Schur norm at **l.834**, and the dyadic-sum claim at **l.837–839**.
- Propagated to **HANDOFF.md l.13** (step 3) and to **verify/identities.py l.362** (log line 60).

**What is wrong.**
- **The paper's own stated costs.** The phase derivative is ∂_E(τ_λ(r) − τ_λ(r′)) ≍ |r − r′|·d₁⁻³ (l.824). In its next sentence the paper says that "each further E derivative costs at most C d₁⁻²" (l.826). The E-support of a speed piece v ≍ d₁ at fixed r also has length ≍ d₁².
- **Correct gain per integration by parts.** Each one gains (Λ·d₁²)⁻¹ = d₁/(|ξ||r − r′|), not d₁³/(|ξ||r − r′|).
- **Correct kernel bound.** C d₁^{2p+2}(1 + |ξ||r − r′|/**d₁**)⁻², not (1 + |ξ||r − r′|/**d₁³**)⁻² (l.830).
- **Correct Schur norm.** C·min(d₁^{p+3/2}|ξ|^{−1/2}, d₁^{p+2}), not C d₁^{p+5/2}|ξ|^{−1/2} (l.834).
- **The dyadic-sum claim fails.** The norm acquires the derivative factor (d₁⁻² + |ξ|/d₁) and is then divided by |ξ|. The claim "even after a derivative divided by |ξ| the dyadic norms sum" (l.838–839) then **fails for p = 0**: the term d₁^{−1/2}|ξ|^{−3/2} diverges as d₁ → 0.

**Evidence.**

*Blind (Phase A, frozen before unblinding):*
- **Linear-turn normal form (`s4_sampling`).** |K(10d³/ξ)|/|K(0)| = 0.9999, whereas |K(10d/ξ)|/|K(0)| ≈ 0. At fixed Λ = ξd, halving d divides the half-width by exactly 4.000 (d²/Λ), not 16. The Schur exponents are 2p+3, not 2p+5.

*Post-unblind (`phaseB/b3`, real Plummer geometry, exact flight-time phase):*
- The half-width is s_half = 23.5·d/ξ, constant to within 0.13% over d = 0.16, 0.08, 0.04.
- The ratio per halving of d is **2.00**. The paper's d³ law predicts 8, and its normalized constant drifts 920 → 3677 → 14694.
- The Schur row integral has exactly one more power of d than the height.

**Why (5.4) itself survives.**

*Numerical evidence (blind):*
- I ran the sampled operator end to end on the Plummer well at the actual resonance mΩ = ξ, for p = 0, 1 (`s4b`, `s4c`).
- ξ·‖S‖² saturates: about 1.86 for p = 0 and 0.79 for p = 1 at ξ = 2048.
- The per-doubling growth decays geometrically: 0.143, 0.085, 0.058, 0.038 for p = 0.
- The sampled and continuous-E norms agree, so there is no aliasing.

*Analytic repair:* see the next block.

**Repair (on the compact regular label set of Lemma 9, where turns are uniformly simple).**
1. Split the speed variable smoothly at v ≍ |ξ|⁻¹. The cutoff's E-derivatives cost d₁⁻², already counted.
2. **Slow region v ≲ |ξ|⁻¹.** At each label its r-length is O(|ξ|⁻²), so pointwise |∫ g v^p e^{iξτ} dr| ≤ C|ξ|^{−1−p}‖g‖₂. The sampling measure Σ_m δ(mΩ − ξ)dλ has O(1) total mass (≈|ξ| admissible m, each of mass ≈|ξ|⁻¹). The contribution is therefore C|ξ|⁻²‖g‖₂².
3. **Pieces with d₁ ≥ |ξ|⁻¹.** Use the corrected norms. Summing with the derivative factor divided by |ξ| gives |ξ|^{−1/2}·Σ(d₁^{p+3/2} + d₁^{p−1/2}|ξ|⁻¹ + d₁^{p+1/2}) ≤ C|ξ|^{−1/2}.
4. The two parts together give (5.4) with right side C|ξ|⁻¹‖g‖₂², **unchanged**. Nothing downstream uses the incorrect intermediate exponent.

**Propagation in the package.**
- HANDOFF step 3 states the false width: "effective width O(d³/|ξ|)".
- `identities.py:362` is `pair("TT star kernel mass in speed", Q(5,2), (Q(2)+3)/2, (Q(2)+1)/2)`. It hard-codes the width exponent 3. Its rejected "altered control" (2+1)/2 = 3/2 is the correct exponent, so this diagnostic certifies the error by construction. AUDIT.md itself warns that "agreement of exponents cannot establish any underlying operator estimate".
- AUDIT.md's checkpoint for (5.3)–(5.4) ("energy derivatives of the cutoff are paid at the speed scale") describes the *correct* mechanism. The displayed bound does not implement it.

**Required text changes.**
- **l.830:** use d₁ instead of d₁³.
- **l.834:** C·min(d₁^{p+3/2}|ξ|^{−1/2}, d₁^{p+2}).
- **l.837–839:** add the slow-region split above.
- **HANDOFF step 3:** O(d/|ξ|).
- **identities.py:362:** replace with a non-tautological width test, such as `phaseB/b3`. guard.py's fixed count of 63 would then need re-pinning.

### ES-1 — hypothesis of (2.5) *(conc)* stated for smooth D, Z

main.tex l.223 says "D, Z are smooth radial potentials". The estimate is applied to D = P_t − P_s, which is only C^{1,1}, and to general H-inputs.
- The Appendix A.3 proof uses only |∇D| ∈ L², ‖Z‖_H and the chain rule for H¹_loc composed with the smooth flow.
- Both sides are continuous on H × H, so the bound holds for all radial D, Z ∈ H.
- Wording only. In blind Phase A this was provisionally LRG-1; it was downgraded after reading A.3.

### Items raised blind and resolved by the Appendix (no finding)

| Item | Blind concern (chunk 1) | Resolution |
|---|---|---|
| A1 | supp f(t) ⊂ {E_* ≤ −4d} in (2.2) does not follow from one compact box at one time. | A.2 uses the **all-future** box: a particle with E_* > −3κ has d/dt(x·v) ≥ c for a time ≫ 2RV/c, so it would escape. This is consistent with the standing hypothesis ("common box is assumed throughout the forward estimates"; "Forward confinement is assumed"). |
| A2 | Time-averaged core mass ≥ c r³ cannot be obtained by an L² argument. | A.2 uses conserved radial area per j-slice, bounded exterior and interior stays, r_min = j/\|v\| ≤ r/2, and residence time ≥ c r, giving mass ≥ c r³. |
| A3 | (2.3) with δ^{1/7} and w₄. | A.4 proves it with w₈. The l-fold convolution is ≤ C l⁹ 2^{1−l} w₈ (checked numerically in s12). |
| A4 | Constants 3/4 at U_* and 7/8 perturbed in (2.4). | A.1 matches the auditor's blind reconstruction exactly. The maximal Rayleigh quotient over a 14-dim span is 0.595 for k = 1.5, 2, 3 (s10b). The negative control without the Π subtraction gives ≈ 3.9. |
| A5 | δ^{1/7}, (1+S)⁶, ‖DΦ_l‖ ≤ C(1+\|l\|)⁵ in (2.5). | A.3 and Lemma 26 prove them. The exponent balance x^{7/3} = δ^{1/3} is optimal for the scheme. The monodromy is unimodular with linear growth (s11). |

Two blind notes were withdrawn as non-findings:
- **FS-1:** Cor 15's sup bound is on force differences. "Field diameter" in the brief means the force field.
- **FS-2:** confinement is an explicit standing hypothesis.

---

## 3. Result-by-result verdicts (26 / 26)

The order and numbering are those of the compiled aux. Lemma 26 is printed as "Lemma 26" (shared counter).

| # | Result (label) | Title / claim checked | Verdict | Codes | Independent evidence |
|---|---|---|---|---|---|
| 1 | Thm 1 (weight) | Weighted selection: under (1.3) with b > 3/5, differences of limiting laws lie in critical union ∩ {I(I+j)² ≤ Cδ²}, late H-diameter ≤ Cδ^{11/6}; selection if no I-interval; passage cost c(1+t−s)^{−3/5} | VERIFIED (composite of Thm 11, 13, 14, Cor 15) | inherits LRG-2 repair | s5, s6, s7 |
| 2 | Lem 2 (transfer) | Square estimates between filters (2.7); h, y → 0 under (SQ) | VERIFIED | — | s23, s12_setup |
| 3 | Lem 3 (regular) | Uniform calculus on regular sets | VERIFIED (terse but adequate) | — | s23 |
| 4 | Prop 4 (compare) | Comparison at fixed actions (3.1)–(3.4); rate ∫p\|D−ΠD\|² ≤ 7/8‖D‖² absorbed | VERIFIED | ES-1 | s23, s10b |
| 5 | Thm 5 (flux) | An exact remaining correlation (4.1)–(4.3) | VERIFIED | — | s3 |
| 6 | Lem 6 (normal) | Square error in the primitive; (∂_t + D_P)q = b − η-avg | VERIFIED | — | s3 |
| 7 | Prop 7 (remove) | Removal of the visible current after any bounded self-adjoint spatial operator with bounded time derivative (4.8)–(4.10) | VERIFIED | — | s3 (random time-dependent B_t; NCs: no ½, non-self-adjoint B) |
| 8 | Prop 8 (block) | Moving coordinates on one block (5.1)–(5.2), time blocks R/√N | VERIFIED (given Lemma 9) | — | s5 |
| 9 | Lem 9 (tracegain) | Differentiated observation: sampling at mΩ = ξ (5.4), gain d_N = N^{−1/3}log^{1/6}(2N) | **TRUE; proof needs repair** | **LRG-2** | s4, s4b, s4c (blind); b3 (Phase B) |
| 10 | Cor 10 (tail) | Summation at the endpoint power, (5.10) C_φ(√(T E_J/R) + R^{3/2}E_J), R = T^{2/5} → 5/4 power | VERIFIED | — | s5 (Σ N^{1/4}d_N = 25.38 converges; N^{1/3} NC diverges) |
| 11 | Thm 11 (cross) | Cost within an actual crossing (5.11)–(5.13); γ = 1, γ = 3/5 under rectangle property | VERIFIED | — | s5 |
| 12 | Prop 12 (thin) | A quantitative exclusion region; stellar twist (5.14) | VERIFIED | — | s5 (real polytropes k = 1.5, 2, 3), s6 |
| 13 | Thm 13 (intervals) | Critical intervals are necessary (5.16)–(5.17) | VERIFIED | — | s6 |
| 14 | Thm 14 (layer) | C ⊂ {I(I+j)² ≤ Cδ²}, β-measure O(δ² log(2/δ)), via Abel kernel, no density derivative | VERIFIED | — | s6 (Abel constant √2·π; b₀ cancels; layer volume) |
| 15 | Cor 15 (diam) | limsup ‖U(t)−U(s)‖_H ≤ Cδ^{11/6}, ‖F(t)−F(s)‖_∞ ≤ C′δ^{11/15}; gaps > Cδ^{11/6} have γ = 3/5 | VERIFIED | — | s7 (layer integral/δ^{11/6} bounded; NC) |
| 16 | Prop 16 (core) | Twist can disappear on an open set: harmonic, mass-matched, C¹-close equilibria | VERIFIED | — | s7 (C₁, 𝒜² = π∫, exact core identity) |
| 17 | Thm 17 (family) | Connected curve of distinct self-consistent fields at fixed j-marginal, mass, energy, field norm | VERIFIED | — | s7 ((I_P)_j → −1/2; Π r⁴; E_u = 0, E_v = −2ω∫p) |
| 18 | Prop 18 (hidden) | Nonzero work from an invisible coefficient, (7.1)–(7.2) = −480 sin 2t ∫c²ρ | VERIFIED | — | s8 (exact 6D Gaussian moments) |
| 19 | Thm 19 (test) | Failure of a local pure square bound: Δ_vⁿ finite-segment drive, (7.4) | VERIFIED (finite segment, as stated) | — | s8 (L_{n,τ}t^{2n} = (2n)!(−μ₂τ²/2)ⁿ, n = 1..4) |
| 20 | Prop 20 (virial) | The missing lower bound in a filtered virial, (8.1) | VERIFIED | — | s8 |
| 21 | Prop 21 (source) | Free radiation and the remaining source, (8.2)–(8.9) | VERIFIED | — | s9 |
| 22 | Thm 22 (reset) | A delayed observation on nonzero harmonics; m = 0 and recent nonlinear terms absorbed into A_R at fixed R chosen before the launch, (9.1)–(9.4), (9.7) | VERIFIED | — | s9, s10 |
| 23 | Lem 23 (sweep) | Moving radial sets: Jacobi-matrix convergence (9.5), isolated singular times, radial-Hessian L¹ control | VERIFIED | — | s9 (Wronskian 8e−13; injectivity at singular time) |
| 24 | Cor 24 (recentop) | Small recent nonlinear operator | VERIFIED | — | s9 (length ≤ (3∫r²)^{1/3}) |
| 25 | Prop 25 (modes) | (9.3)/(8.5) ⟺ no real nonzero radial mode (9.6) in the L¹ phase class | VERIFIED | — | s10 |
| 26 | Lem 26 (poly) | Uniform period and polynomial flow bounds (A.3) | VERIFIED | — | s11 (eigenvalues on S¹; ‖Mⁿ‖ linear in n) |

**Labeled equations (72 of 72; numbers identical between my blind parser and the compiled aux):**

| § | Equations (number = label) | Verdict | Evidence |
|---|---|---|---|
| 1 | 1.1 vp · 1.2 square · 1.3 weightcond | correct (definitions/hypotheses) | s23 |
| 2 | 2.1 stable · 2.2 center · 2.3 old · 2.4 anton · 2.5 conc · 2.6 py · 2.7 transfercost · 2.8 action · 2.9 volume · 2.10 variation · 2.11 A | correct (2.1–2.5 proved in App. A) | s10, s10b, s11, s12, s12_setup, s23 |
| 3 | 3.1 comp · 3.2 kernel · 3.3 shape · 3.4 law | correct | s23, hand |
| 4 | 4.1 drift · 4.2 current · 4.3 fluxcost · 4.4 trace · 4.5 corr · 4.6 qerr · 4.7 parts · 4.8 dualflux · 4.9 dualprice · 4.10 visible | correct | s3 |
| 5 | 5.1 work · 5.2 oneband · 5.3 dual · **5.4 sampling** · 5.5 vavg · 5.6 bandpde · 5.7 band · 5.8 chartdot · 5.9 velocities · 5.10 dyad · 5.11 crossing · 5.12 locmaj · 5.13 localwork · 5.14 twist · 5.15 thinset · 5.16 critical · 5.17 cumulative · 5.18 newlayer · 5.19 abel · 5.20 oscill · 5.21 constant | correct. **(5.4) true; its proof's unlabeled display at l.830 is false (LRG-2).** | s4–s6, b3 |
| 6 | 6.1 profile | correct | s7 |
| 7 | 7.1 invisible · 7.2 hiddenvalue · 7.4 visiblelower (7.3 is numbered but unlabeled) | correct | s8 |
| 8 | 8.1 vir · 8.2 echo · 8.3 symbol · 8.4 echonecessary · 8.5 inv · 8.6 echosufficient · 8.7 free · 8.8 coeff · 8.9 volterra | correct | s8, s9 |
| 9 | 9.1 incoming · 9.2 necessaryreset · 9.3 lower · 9.4 suffreset · 9.5 jacobi · 9.6 mode · 9.7 rewrite | correct | s9, s10 |
| A | A.1 ec · A.2 tangent · A.3 monod | correct | s11 |

---

## 4. Independent checks

### 4a. Blind scripts (Phase A)
All blind scripts were written from main.tex alone, single-threaded, frozen and hashed before unblinding. They live in `blind/`.

| Script | Scope | Result |
|---|---|---|
| s12_setup | 2B″ = 4πρ + m/r³; radial period; comparison bounds; δ^{2/3} balance; Casimir integrand | 7/7 |
| s23_actions | 6×6 Jacobian (8π²j; NC 4π²j); filter multipliers; a_P = T/2π; (2.10) by finite differences on Plummer; Π_P(wH′) = 0 | 16/16 |
| s3_signed | (4.4) multiplier (NC ω − mΩ); Lemma 6 identity; (4.7) IBP; (4.10) with random time-dependent symmetric B_t (NCs) | 9/9 |
| s4_sampling | TT* kernel width (linear turn); Schur exponents; d_N algebra; W_N bounds | 10/10 |
| s4b / s4c | End-to-end sampled (5.4) on Plummer, ξ = 16 … 2048, p = 0, 1 | numeric tables (saturation) |
| s5_exponents_twist | Block algebra; Σ N^{1/4}d_N; R = T^{2/5}; b > 3/5; chords; Jacobian; Hermite–Genocchi on real polytropes | 19/19 |
| s6_layer | Prop 12 asymptotics; layer volume; Abel √2·π (NC π); (5.20) over c, λ grid; (5.21) | 14/14 |
| s7_diam_core_family | δ^{11/6} layer integral (+NC); Prop 16 Abel inversion and exact core; Thm 17 formulas; virial | 22/22 |
| s8_hidden_test_virial | (7.1) L = Σ curl²; L(abc) = 40c; −480 exact; zero density; transport; t^{2n} filter n = 1..4; virial | 20/20 |
| s9_source_reset | Symbol integral; Volterra sign; (8.8) adversarial; (9.1) multiplier (+NC); Jacobi Wronskian/isolation; Cor 24 | 9/9 |
| s10_modes_reset_antonov | iπ sgn m limit; c_R-smoothed symbol → boundary; Fubini; §10 examples; A.1 identities; Antonov ratios | 14/14 |
| s10b_antonov_rayleigh | Max Rayleigh quotient 0.595 ≤ 3/4 (k = 1.5, 2, 3); NC ≈ 3.9 | 6/6 |
| s11_appendix | ∫p v_r² = ρ; D₀ chain; energy-Casimir identity; Bregman constants; force interpolation; central slope; monodromy; (2.5) exponents; low-band factor | 20/20 |
| s12_lowband_and_inventory | ±m pairing; kernel mass ∝ λ²; l-fold convolution; inventory 26/72; refs/labels | 12/12 |

- **Total: 178 of 178 assertions pass.**
- `run_all_blind.sh` re-ran all 15 scripts before the freeze. Every log was **byte-identical** apart from timing lines.

**Disclosed test-design failures.** These were my own errors, not paper defects. All logs are retained under descriptive names.
- **s23 runs 1–2:** absolute thresholds were unsuitable for exp(−c√ω) decay.
- **s4 run 1:** the test was confounded because ξd varied between runs.
- **s4 run 2:** an `np.convolve` length bug.
- **s7 run 1:**
  - the negative-control threshold demanded 10×, while the true growth is 10^{1/2};
  - a divided-difference cancellation occurred at circular orbits.
- **s11 run 1:**
  - sympy could not simplify without positivity of e_c − E;
  - a dtype bug.

### 4b. Phase B (post-unblind)

| Check | Result |
|---|---|
| **Official replay A.** `sh verify/reproduce.sh --with-inputs` on a byte-exact snapshot (`replay/frontier_c_poisson_feedback`, = START hashes). PYTHON = python 3.15.0. The 14 inputs are mirrored at the same relative layout. | **PASS** (exit 0, 5.4 s): "Verified 15 artifacts, local receipt and full inventory" (start and end); "Matched 14 read-only inputs" (twice); 63 and 42 transcripts `cmp`-identical; "Pages: 36"; "Final TeX pass clean"; "36 pages, 26 results, 72 equations, 0 final warnings or box issues"; "Byte-identical PDF b8eec9bb…670b" |
| **14 inputs in place.** Real neighbor files hashed read-only. | 14/14 match, at start and at end |
| **Rebuild B.** Independent build with the work tree retained. | `cmp` byte-identical; pdfTeX 1.40.29 / TL 2026 / format 2026.3.22 (as build.log); CreationDate 2026-12-18T12:00Z (SOURCE_DATE_EPOCH) |
| **b1 cross-check** | 13/13: strict log scan 0 hits; aux equals blind numbering for 72/72 equations and 26/26 results; STATUS anchors 11/11; HANDOFF anchors 16/16; PACKAGE (15) and receipt (14) hashes equal START |
| **b2 harness mutations** | 6/6 mutations caught, unmodified control passes. Messages: "Changed artifact", "Unexpected inventory", "Local receipt status changed", "PDF byte mismatch", "Receipt and package disagree", "Diagnostic count" |
| **b3 TT* width, real geometry** | 5/5: width ∝ d/ξ (LRG-2 confirmed) |
| **b4 interpreter independence** | identities.py and falsify.py byte-identical under Python 3.10.14 **and** 3.15.0 with `-W error`; 63/63 and 42/42 distinct PASS lines |
| **Author diagnostics read** | Algebra and finite stencils only, as AUDIT.md states. Mapping against my independent checks: |

- **Agreement with my independent checks:** the author diagnostics agree on L(abc) = 40c, 240c and −480, ±m pairing, chords and Jacobian, virial, E_u and E_v, Abel, t^{2n} orders 1–4, 11/6 and 11/15, and 5/4 and 3/5.
- **Disagreement:** only check #60 (TT star), as described under LRG-2.

---

## 5. Scope alignment (main.tex ↔ STATUS ↔ HANDOFF ↔ AUDIT ↔ milestone)

| Claim | main.tex | STATUS | HANDOFF | AUDIT / receipt | Status |
|---|---|---|---|---|---|
| Passage exponent 3/5 (from 7/9) | Thm 1 remark; Thm 11; Cor 15 | ✓ | step 4 (R = T^{2/5}) | ✓ / ✓ | aligned |
| Layer I(I+j)² ≤ Cδ², O(δ² log(2/δ)), I(I+j) ≲ δ^{4/3}, needs only E_n → 0 | Thm 14 | row 1 | step 5 | ✓ | aligned |
| Diameter Cδ^{11/6} (H = spatial L² of field), C′δ^{11/15} (sup force), under (1.3) | Cor 15 | row 3 | — | ✓ / ✓ | aligned |
| Gap > Cδ^{11/6} ⇒ γ = 3/5 under E_n → 0; otherwise γ = 1 | Cor 15, Thm 11 | row 2 | — | — | aligned |
| Removal of ordinary current after bounded self-adjoint operator with bounded derivative | Prop 7 | row 5 | step 2 | (4.8)–(4.10) row | aligned |
| Harmonic core / equilibrium curve: not an ω-limit, not dynamical | Prop 16, Thm 17 | ✓ | step 6, Q1 | ✓ | aligned |
| Visible drive is a finite segment | Thm 19 + remark | ✓ | step 6 | ✓ | aligned |
| Delay R fixed before the launch; no uniform bound as R grows | Thm 22 + remark | ✓ | step 7, Q3 | ✓ | aligned |
| Mode exclusion in L¹ class not proved at k = 3/2, 2 | Prop 25 | ✓ | Q3 | "No spectral certificate" | aligned |
| Forward confinement assumed, not proved | Thm 1 scope; §10; A.2 | ✓ | ✓ | ✓ | aligned |
| δ² = ‖f(0) − f_*‖²_∞ + 𝒟(f(0)) | p. 1 (l.113–114) | ✓ | — | — | aligned |
| Rung 7 open; no unweighted selection; no open set of launches | §10 | ✓ | ✓ | ✓ | aligned |
| 36 pp., 26 results, 72 labeled equations | compiled | — | — | ✓ | reproduced |
| **TT* width O(d³/\|ξ\|)** | l.830/834 (false) | — | **step 3 (false)** | AUDIT row describes the correct mechanism; identities #60 encodes the false value | **LRG-2** |

Not verified (out of scope):
- HANDOFF's provenance aside "Shot 2's measured pairing (4.9) is now (4.8)". Checking it would require reading another package.
- The receipt names the producer harness ("Codex"). This is informational, not a defect.

---

## 6. Hygiene and isolation record

- **Writes.** Only inside this audit directory.
  - The replay and rebuilds ran on **copies** in `replay/`, with HOME, TMPDIR and TEXMF* pointed inside the copies.
  - Neighbor inputs were hashed read-only in place, then copied for the `--with-inputs` layout.
  - Mutation tests ran on throwaway copies in `replay/mut/`.
- **Target untouched.** See §7.
- **Commands.** No git command was run. The research-handoff registry and all shared files were untouched. No memory files were written.
- **`/tmp` unused.** Nothing in `/tmp` was produced by this audit. The session scratchpad still has its pre-audit mtime.
  - Entries modified during the window belong to the Claude Code harness (`/tmp/claude-501/…`) and to unrelated concurrent processes.
  - Those processes are Codex browser sockets, a zeb IPC entry, and `/tmp/frontier_c_shot2_release39.tar.gz` (created 01:11:20Z). No tar or gzip command was issued by this audit.
- **Threads.** Every script ran with OMP, OPENBLAS, VECLIB, MKL and NUMEXPR thread counts set to 1. reproduce.sh and build.sh also set these themselves.
- **Reading order.** main.tex was read in 12 chunks of ≤ 250 lines (lines 1–2790). Notes and scripts were written after each chunk. No other target file was opened before the freeze at 01:05:36Z.

---

## 7. Start / end hash table (zero mutation)

The target is `recurrence/frontier_c_poisson_feedback/`. SHA-256 hashes were pinned at 2026-12-19T00:10:12Z, before any file was opened, and re-verified at 01:12:54Z.

| File | SHA-256 (start = end) | |
|---|---|---|
| HANDOFF.md | `74663378a08aa192a56fffb4a16213c6de94c177b5b46c6b4275f73cbb717a5b` | SAME |
| PACKAGE.sha256 | `6b7240c9232fffe95243a58464d178df7c6afd5a3abce2da5b1f52644f488e22` | SAME |
| STATUS.md | `d3d60c5d777db0f6f18597e784300a1f05915eb7d53083f4be6610d2927b8277` | SAME |
| milestone.json | `8952a9029da4ecbe8fead18fb9e82c47030d7cff6ec91a13c6168857be3dd3c1` | SAME |
| paper/main.pdf | `b8eec9bb542339f84d08b6be07e141e13efa85d73f588436273465516c3e670b` | SAME |
| paper/main.tex | `a90800e854403baaf06f9f3574bfdb77a277a514750d600cfaa973733cc09766` | SAME |
| verify/AUDIT.md | `0a2b80f6c62c25d2aece83c1cd3454ff2df84e9f8e6b079b5f9df7ebf91101cd` | SAME |
| verify/INPUTS.sha256 | `0ad7c0ad5ede02c618ed0b364b5fc4ad70516de413dd205ec3e6e697644d9e94` | SAME |
| verify/build.log | `44e1b90f38cd878d30f0006804832c32ce289ee247eba019404903bfaa695535` | SAME |
| verify/build.sh | `7b1d88810efecd0bf6e273c56d146f7b0548039a298fb8f58b8ed05c02dc0ef3` | SAME |
| verify/falsify.log | `011205140be929bfa38c976ace3f10be27f45cce16b120be1e45c883ec16edf1` | SAME |
| verify/falsify.py | `9022fc6c4aa91a57f367102521b9841a7146ec79084bfcadbbec96f55642cef2` | SAME |
| verify/guard.py | `68050fa8a39b05b452ecbf342b6475c7071607ada299cfd861887c6d12ea9ddb` | SAME |
| verify/identities.log | `a09c913ad5475ed740bb550f56fe590392f659ab10d7bcd80abf19f6ea78ac4e` | SAME |
| verify/identities.py | `2ed04813c582a09dac63d36969d6df2ab4dd2269fc5d6991c394fbada928d256` | SAME |
| verify/reproduce.sh | `19a26f26d8cb1f73dfa0c5b494abf7a4865dc87ded4a32f175350f12390c3b86` | SAME |

- **stat listing.** 19 entries (16 files and 3 directories), recording name, size, mtime and mode. `hashes/START_STAT.txt` and `hashes/END_STAT.txt` are identical.
- **Hidden entries.** None.
- **Supporting files:**
  - `hashes/START_SHA256.txt`, `END_SHA256.txt`, `PREUNBLIND_SHA256.txt` (identical at the freeze);
  - `END_VERIFY.txt`;
  - `BLIND_FREEZE_SHA256.txt` (53 blind files; manifest SHA-256 `6a35c888…96b2`, re-verified identical at the end).

---

## 8. UTC timeline (blind / unblind)

| UTC (2026-12-19) | Event |
|---|---|
| 00:10:12Z | Audit directory created; 16 target hashes and 19 stat entries pinned before any file was opened |
| 00:10:15Z | **PHASE A (BLIND) begins.** main.tex only, in ≤ 250-line chunks |
| 00:32:13Z | Chunks 1–4 (l.1–1000) done; s12_setup, s23, s3, s4, s4b, s4c |
| 00:35:52Z / 00:38:54Z | Chunks 5–6 (l.1001–1500): s5 and s6 logs. No separate timeline line was written for these chunks; the evidence is the file mtimes. |
| 00:47:37Z | Chunks 7–9 (l.1501–2250); s7, s8, s9 |
| 00:51:49Z | Chunk 10 (l.2251–2500); s10, s10b |
| 00:56:57Z | Chunk 11 (l.2501–2750); s11; A1, A2, A4 and A5 resolved |
| 01:05:36Z | Chunk 12 (l.2751–2790); s12 inventory; full re-run byte-identical. **PHASE A FROZEN** (53 files hashed); target re-hashed (= START) |
| 01:05:44Z | **PHASE B (UNBLIND) begins.** STATUS, HANDOFF, milestone, AUDIT, verify/*.py, manifests opened |
| 01:08:18Z | 14 neighbor inputs hashed in place: 14/14 |
| 01:08:32Z – 01:08:38Z | Official snapshot replay `reproduce.sh --with-inputs`: PASS |
| 01:08:57Z | Rebuild B: byte-identical PDF |
| 01:09:31Z – 01:11:50Z | b1 (13/13), b2 (6/6 mutations and control), b3 (5/5), b4 (4/4) |
| 01:12:54Z | END hashes: 16/16 sha256, 19/19 stat, 14/14 inputs, blind tree identical |
| 01:15:07Z | Timeline correction appended (b2 count wording) |
| see `TIMELINE_UTC.log` | This review written; final post-write re-verification recorded below |

---

## 9. Artifacts in this audit directory

- `blind/`:
  - `NOTES_A.md` (blind notes for 12 chunks and the Phase A summary);
  - 15 scripts with logs, plus retained failed-run logs;
  - `run_all_blind.sh` and `rerun/`.
- `phaseB/`:
  - `b1_build_crosscheck.*`, `b2_harness_mutations.log`, `b3_ttstar_width_real_geometry.*`;
  - `b4_*` (interpreter-independence outputs).
- `replay/`:
  - the snapshot and mirrored inputs;
  - `REPLAY_A_reproduce.log`, `INPUTS_CHECK_INPLACE.txt`;
  - `B/` (rebuild with retained `.work`), `mut/` (mutation copies), `SNAPSHOT_PRE_SHA256.txt`.
- `hashes/`: start, pre-unblind, end and freeze manifests, and the verification record.
- `TIMELINE_UTC.log`: append-only.

---

## 10. Final post-write verification

Recorded in `hashes/FINAL_VERIFY.txt` at **2026-12-19T01:18:45Z**, after this review was written:

| Check | Result |
|---|---|
| Target SHA-256 (16 files) vs START | **16/16 identical** |
| Target stat (name, size, mtime, mode; 19 entries) vs START | **19/19 identical** |
| 14 neighbor inputs (in place) vs `INPUTS.sha256` | **14/14 match** |
| Blind tree vs freeze manifest | **identical (53 files)** |

**Final verdict.**
- All 26 of 26 numbered results and all 72 labeled equations hold.
- There is one local repairable gap (LRG-2: the TT* kernel width in Lemma 9's proof of (5.4)). It is propagated to HANDOFF step 3 and `identities.py:362`. There is one editorial item (ES-1). There are no F, SG or FS findings.
- The package reproduces byte-for-byte, and the target was not mutated.
- Recommendation: **accept as a conditional-results manuscript after the LRG-2 correction. Rung 7 remains open.**
