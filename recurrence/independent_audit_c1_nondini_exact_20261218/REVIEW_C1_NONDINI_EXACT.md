# REVIEW_C1_NONDINI_EXACT: strict blind hostile cross-model audit

| | |
|---|---|
| **Target** | `recurrence/c1_nondini_exact_shell_construction/` (16 files). Paper: *The first additional resonance of an exterior Vlasov shell: Local changes of variables and an obstruction on a single transition*, research draft dated 18 Dec 2026, 21 pp. |
| **Author model (as stated by the requester)** | GPT-6.3-Astra max. Package metadata: pdfauthor "Exterior shell project"; milestone `producer` "Codex, c1_nondini_exact_shell_construction". |
| **Auditor** | Claude Opus 5.5 (`claude-opus-5-5`), independent cross-model referee. |
| **Audit directory (only location written)** | `recurrence/independent_audit_c1_nondini_exact_20261218/` |
| **Window (UTC)** | 2026-12-18T19:57:07Z (start) → END hashes 21:10:54Z → final re-verification after this review was written (end of §6; `hashes/FINAL_RECHECK.txt`). |
| **Protocol** | Two-phase blind. Phase A read only `paper/main.tex`, then froze and hashed the blind materials. Phase B unblinded, replayed the package in a read-only snapshot, and compared scope. |

---

## 0. Verdict

**SOUND WITHIN ITS STATED SCOPE. ACCEPT AS A RESEARCH DRAFT WITH MINOR REVISION.**

| Code | Meaning | Count |
|---|---|---|
| **F** | Fatal: a claimed result is false or its proof cannot be repaired | **0** |
| **SG** | Substantial gap: a missing argument whose repair needs new ideas or changes a statement | **0** |
| **LRG** | Local or repairable gap: a step asserted with insufficient argument, repairable locally without changing statements | **1** (minor) |
| **FS** | Formula slip: wrong constant, sign, exponent or index in a displayed formula | **0** |
| **ES** | Editorial or scope slip | **5** (all minor) |

Every numbered result was retraced line by line from `main.tex` before any other package file was opened. The results are Theorem 1, Proposition 2, Lemma 3, Theorem 4(a)–(c), Lemmas 5–9, Proposition 10, Lemmas 11–12 and Corollary 13. Each was found correct as stated, within its explicit hypotheses.

- **Independent blind scripts:** 198/198 checks passed, including 34 adversarial negative controls, all rejected as required.
- **Package replay in an isolated snapshot:** integrity passed before and after, 7/7 diagnostics passed, and 35/35 altered controls were rejected for exactly the recorded reasons. Three pdfTeX passes rebuilt the 21-page PDF byte for byte (SHA-256 `51d179cf…a34a`) with 0 final-log diagnostics.
- **Replay harness:** five additional mutants of my own were each rejected at the intended gate.
- **Target:** unchanged. SHA-256 16/16 and the full stat manifest (size, mtime, ctime, mode, inode, 19 entries including directories) are identical at START and END.

The package's scope statements are accurate and match the paper, including the open K ~ w^{-1/2} gap (§4).

**What this verdict does not certify:**
- It is not a formal (machine-checked) proof. Some compressed estimates were verified by reconstruction plus numerical consistency checks, not by a fully written-out argument (LRG-1, ES-4).
- It does not establish any of the following, none of which the paper claims: uniform-in-K control, the unrestricted bare-C¹ question, or validity of the test (7.8) for arbitrary weights.
- Literature priority was not checked, and neither were the arXiv identifiers of the references (offline audit).

---

## 1. Result-by-result verdict table

Equation numbers follow the compiled numbering: (3.6) neighbourhood class, (3.7) tuning, (6.5) skew, (6.6) coercive, (7.8) test, (7.9) finite problem, (10.2) off-diagonal.

| # | Result (main.tex lines) | Claim | Verdict | Decisive verification points | Evidence | Findings |
|---|---|---|---|---|---|---|
| 1 | **Theorem 1** Common local motion (82–109) | C¹ area-preserving motions (A,B independent of L), shared by an open interval of momenta at each regular patch, force stationarity; finitely many overlapping populations allowed | **VERIFIED** | Commutator of flows needs only C¹. det(Y,[X,D]) is quadratic in λ=L²: the λ² coefficient is A_p/r⁶, and the λ coefficient ·r³ is line 99, so A=αr, B=−αp+βr, β=α̇+2α², [X,D]=−2αY. (fieldid) is exact. Strict decrease of F/r and of (3F+rF_r)/r gives uniqueness across patches. Flux ∂_r(J₀−αrD₀)=0 holds, and the constant vanishes at a vacuum endpoint (the buffer strictly contains the box). Continuity gives αF/r = const, so α=β=0. | b01 25/25 (5 N) | — |
| 2 | **Proposition 2** Hyperbolic point (118–137) | Under (density) the level contains no hyperbolic periodic point, and more generally no compact connected set with disjoint returning images | **VERIFIED** | δ-neighbourhood area ≥ 2δ·diam. A Lipschitz f maps it into a strip, and area preservation then contradicts (density). Lyapunov–Perron contraction, invariant graph, monotone contracting restriction, disjoint arcs. Limitations (elliptic extrema, plateaux with atoms, general C¹ laws) are stated honestly on line 137. | b02 17/17 (3 N) | ES-2 |
| 3 | **Lemma 3** Equilibrium and chart (174–192) | Static field exists with ‖Y‖_{C^j}≲κ uniformly in w; −y_E≥c, s_L≤−c, y−1=s(d+O(κ+s)), d=3; action–angle chart | **VERIFIED** (induction sketched) | Kepler constants hold exactly. Contraction in the sup metric on a compact C^{1,1} ball. Higher derivatives use the IBP identity W_s=(∂_L[W]−W_L)/s_L; there are no boundary terms because β∈C^∞ vanishes to all orders at ∂Λ. | b03 25/25 (3 N) | **LRG-1** |
| 4 | §3.3 Exact boundaries are graphs (226–231) | Level boundaries of a classical periodic solution in (3.6) are uniformly Lipschitz graphs I=J+u, av u=0, Hölder-½ in J | **VERIFIED** | O(κ) field keeps boundaries in the tube for all t. Extended twist Hamiltonian with C²-small cutoff perturbation, then Birkhoff. Degree-one lift gives uniform Lipschitz bounds. A nonnegative Lipschitz difference with mean ΔJ is O(√ΔJ), so there are no label jumps. | analytic; b10 (lift) | ES-3, ES-4 |
| 5 | **Lemma 5** Displacement (233–244) | ‖u‖_∞≲√a_F | **VERIFIED** | Mean chart; q-period drift O(q²a_F); lift bound 2π; twist gives osc ≤ C(1/q+qa_F); take q≍a_F^{-1/2}. The ‖Z‖≲κ‖u‖ term is absorbed. | b10 6/6 (1 N): √a attained at resonance, O(a) control rejected | — |
| 6 | (crossing), (HJ), (mass) (247–263) | Crossing formula; weak conservation law; mass formula with −16π³κ and no 1/y | **VERIFIED** | Indicator identity, A₋m=A_m real, ‖A_m‖≲1/m, Hölder-½. Canonical area dx dψ with layer weight ds. Weak (HJ): the cutoff terms cancel after angular integration. | b04 12/12 (3 N) | — |
| 7 | **Lemma 6** Gap (276–287) | sup_n‖𝓑_n−κℓ_w D_{\|n\|}‖→0; λ simple, e₀≥0; sup_{j≥2}‖D_j‖<λ; uniform invertibility off e | **VERIFIED** | Moments (3.3) with the split at s₀. Positive kernel on nested ranges gives a Perron argument. \|sin jψ\|<j sinψ and ‖D_j‖=O(j⁻²). Numerics: λ=8.9077, λ₂=0.0510, max_{j≥2}‖D_j‖/λ=0.466, j²‖D_j‖ saturates ≈67 (bound 174). | b05 15/15 (2 N), x05 | — |
| 8 | §5 recursion (291–309) and **Lemma 7** Bounds (313–335) | (rec) uniquely solvable through K−1 with one real scalar condition left; \|Q_j\|≲H_j(w/s)², ‖P_j‖≲κwH_j, ‖Z_j‖≲κH_j, \|u_i\|≲H_i/s | **VERIFIED** | H_iH_{j−i}=w²H_j; products of q graphs cost H_j w^{2(q−1)}s^{−q}; particular graph H_j w²/s³ has mass ≲κH_j. Pushforward under the submersion (ψ,L)↦R (L-derivative nonzero at both turns). Joint reversal makes the multipliers real. | b07 | ES-4 |
| 9 | §5.1 (canonical), (flat), (rem), (nu) (337–369) | Exact symplectic change; ψ-independence below degree K; remainder bounds with P=a^K w^{−2(K−1)}; ν_J≤−c | **VERIFIED** | I dψ−J dθ = d(G−JG_J), single-valued. Order-K coefficient is exactly Q_K. Every (rem) exponent was checked for K=2..39 with a≤w¹²; the mass remainder is κa^K w^{1−K} ≤ κwP. | b07 28/28 | — |
| 10 | **Lemma 8** Weighted division (396–429) | ‖d_J v‖₂≲D with no derivative assumption in the level label | **VERIFIED** | f_{mn}=(n/m)v_{mn}: real, label-independent, v_{0n}=0 ⇒ (6.5). Partition sums are exact, giving Stieltjes limits (no jump terms for continuous increasing X). H(J) subtraction is killed by av_θ v=0. Both tangent-line defects are ≤−(c/2)v². IBP with d₀=0 at the edges, then Cauchy–Schwarz, gives (6.6). The RHS is O(D²). | b08 14/14 (6 N), including a genuinely singular (Cantor) label map | — |
| 11 | **Lemma 9** Comparison and traces (431–460) | (compare) with ‖d_J E‖≲w⁵D and ‖b−(1−Π)𝓟₁v‖≲κwD; (smalltrace) =o(D_*) | **VERIFIED** | σ=Cw⁶ primitive shift costs σB. W/d_J≲1/w with √σ=w³. The trace is taken at the zero J′ of ν−n/m, where U_{mn}=0 exactly. Monotone cube trace \|v\|³≤8∫v² gives D^{4/3}=o(D_*). Testing at J° instead leaves (a/w)D^{2/3}, which is not o(D_*) as D→0 for K≥4. That control is rejected, so the device is necessary. | b07, b08 | — |
| 12 | **Proposition 10** All time coefficients (470–497) | (1−𝔅)b=a^K(1−Π)q+o(D_*), B≲κP, uniformly as D↓0 | **VERIFIED** | Deletion h=w³ costs κw^{1/2}D and the E error κwD; admissible window 2<γ<4. Retained pairs give 𝔅b+a^Kq exactly (deletion vacuous there). Q_K pairs cost O(κwP), O(κw²P log 1/h). b pairs: tail CB/J₀, separated O_{J₀}(κB), freezing O(κB), frozen o(D_*). The double limit (w→0, then J₀→∞) is uniform. | b07 (window controls h=w², h=w⁴; a_F≤w⁸ control) | — |
| 13 | **Theorem 4(b)** via (jointone)/(jointtwo), §7.2 (499–506, 539–543) | For every κ in (3.7) and small w, the only classical periodic shell in (3.6) with a_F≤w¹² is S_*, with no branch assumption and no lower amplitude bound | **VERIFIED** | a=0 ⇒ B=0 ⇒ v=0 ⇒ S=S_*. For a>0, along subsequences κℓ_w→σ, b_K/(κP)→(1−σD_K)^{−1}q⁰, and the crossings at J° converge in dual norm. This contradicts (7.8). | analytic | — |
| 14 | **Lemma 11** Limit of q (520–537) | q_K/(κH_K)→q⁰ with c_j Catalan/2^{j−1} | **VERIFIED** | 𝓔_JJ/2→−d/2 and y−1~dwx, giving (cat) and (qlocal) by induction (symbolic to j=10). Limiting factor −c_K g^K x^{1−2K}; tails ∫x⁻³ and ∫x^{1−2K}. | b07 (mutated-coefficient control rejected) | — |
| 15 | **Theorem 4(a)** via §7.3 (545–559) | At the linear crossing the degree-K harmonic admits no continuous graph correction | **VERIFIED** | For continuous U the pole m=K−1 forces the numerator to vanish at J°; the √\|y−ξ\| bound makes the quotient integrable. Absorption gives ‖f‖=O(κH_K) with the same limit, while \|A_{K−1}(f)\|≲w²H_K. This contradicts (7.8). Top harmonics are independent of fundamental adjustments. | analytic | — |
| 16 | **Lemma 12** Two inner turns (564–585) | ∃L₁∈(0,L₀) with A^ξ_{K−1}(L₁;v_K)≠0 | **VERIFIED** | Geometry: A<L₀²<ρ, L_*∈(0,L₀), nested ranges. Localised I″=−(D(0,0)/4)log(1/h)+O(1). Measured slopes match −D₀₀/4 to ~1e-5 relative (K=2,3,5; L₀=0.5,0.35). | b06 26/26 (misaligned-turn control: slope→0) | — |
| 17 | §8 Concentration, density, Baire (587–596) | (7.8) holds for a fixed concentrated bump; relatively open dense; one bump for all K | **VERIFIED** | D_j→(16π³/d)v_j⊗v_j; q⁰ tends to a negative multiple of v_K; factor (1−‖v_K‖²/‖v₁‖²)^{−1}>0. Real-analytic interpolation; 𝔅⁺ is a dense G_δ in a closed subset of a Fréchet space. Numbers: ρ≥2^{−2/3}>½, A=1−√3/2>⅛, L_*²>A, (1+2Δ)^{−1/2}>⅗. | b03, b05 (test ≈0.30–0.33 of scale for K=2..8; corr→0.99998) | — |
| 18 | **Theorem 4(c)** via §9 (598–603) | Approximate periodic profiles: a_F≍a=w²⁰, defect ≤ C_Kκa^K w^{−2(K−1)}, non-Dini C¹ with modulus C_K/log(e/σ), ε≍κ | **VERIFIED** | IVT in κ; ∂S/∂J₀=−κyW gives a defect ≲κP. Cusp modulus at 4w is exactly 1/(2log(ew/σ)). 1+x+y≤(1+x)(1+y) gives the global modulus. The transverse lower bound has a divergent Dini integral. e^{−C/ε}≤a_F≤e^{−c/ε}. | b07 (moments, envelope (i), modulus ratio→1, non-Dini) | — |
| 19 | **Corollary 13** Prescribed non-Dini modulus (605–641) | Thm 4(a)–(c) along w with μ(w)≥w^{1/4}, tuning by J_μ, modulus C ε μ | **VERIFIED** | Such w accumulate at 0 (else Dini). Bracket ∈[μ/2,μ]; b_w(wx)/r_w≤x; normalised moment ∈[c_K,C_K]; ∫b_w w²/s³≤r_w; D_*≥w^{1/4}κD. (10.2): Cκ(1+log j)/j² via reflection; tail O(κB/ℓ_w). J_μ=log(1+ℓ_w), so loglog(1/a_F)≍1/ε. Controls r_w=w^{3/4} and "no reflection needed" are both rejected. | b09 30/30 (3 N), b07 | OBS-5 |
| 20 | §11 Scope (644–653) | Three limitations; no universal exclusion; no exact C¹ example | **HONEST** | n_min·√w → 1/3 = 1/d confirms K≍w^{−1/2} for the √w edge (item 1). Class restrictions and a_F≤w¹² are stated (item 2). The test is not universal (item 3). | b03 | — |

---

## 2. Findings

### LRG-1 (minor): Lemma 3 higher-derivative bounds are only sketched (lines 183–189)

**Claim.** ‖Y‖_{C^j} ≤ C_jκ uniformly in w for every j, although W is only continuous in s (the cusp law (3.2)).

**Issue.** The proof gives five sentences: "shift derivatives on the first slot of W by integration by parts in L … At most j−2 transfers … Induction gives the bounds." These bounds feed every C^l estimate of Lemma 7 (‖e‖_{C^l}, ‖Z_j‖_{C^l}, ‖P_j‖_{C^l}), and through it (rem), Lemma 9 and Proposition 10.

**Assessment.** I reconstructed the induction, and it closes for four reasons:
- β∈C^∞ is supported in Λ with all derivatives vanishing at ∂Λ, so there are no boundary terms.
- s_L≤−c, so the division in W_s=(∂_L[W]−W_L)/s_L is uniform.
- W vanishes at s=w and s=Δ, so the layer edges contribute nothing.
- The law is constant on the inner filled disc.

Each transfer costs derivatives of c_Y and E, which the induction hypothesis supplies. Smoothing the s-slot and passing to the limit at fixed w justifies the identities.

**Repair.** Write the induction out (half a page). No statement changes. Not a correctness issue.

### ES-1: Notation overloading

| Symbol | Meanings |
|---|---|
| λ | L² (Thm 1); ‖D₁‖ (Kepler eigenvalue); unstable multiplier (Prop 2); λ_w |
| D | characteristic vector field; D₀ density (Thm 1) vs D₀=0 operator (§4); D_j; D=B+P; D(t,h) (Lemma 12); D_* |
| J₀ | radial flux (Thm 1); tail index (Prop 10); label solve (§9) |
| X | vector field; X(J)=J+v; cutoff X (Lemma 11) |
| A, B | motion coefficients; crossings A_m; B=‖b‖; inner radii (Lemma 12) |
| β | β(t) and β(L) |
| σ | shift bound; limit of κℓ_w; modulus distance; Taylor parameter |
| h | deletion width; map remainder; Lemma 12 offset |
| g | remainder; time-mean shift; g(L) |
| P | period map P_{t,L}; P=a^K H_K |
| e | eigenvector; Euler's e in log(e/s) |

None of this is wrong, but it makes referee verification materially harder. Suggest a notation table, or renaming in the Thm 1 and Lemma 12 proofs.

### ES-2: Periodicity hypotheses are implicit in two statements

"Periodic" means T=2π-periodic for the period fixed in §3 (units M=T/2π=1). Other periods and subharmonic solutions are outside every statement. STATUS.md says "fixed period", but Theorem 4(b) should say "2π-periodic" explicitly.

Proposition 2 also never states that S is time-periodic. That hypothesis is what makes the "returning iterate" (the radial period map P_{t,L}, introduced only in the preceding paragraph) preserve f. It should be in the statement.

### ES-3: References

[D] and [I] are unreleased local drafts dated the same day. I checked that they provide context only: no proof step in main.tex depends on them.

Birkhoff's invariant-curve theorem, the one external theorem used (§3.3), is cited only through a secondary statement ([Ar] p. 2). A primary or standard source (Birkhoff; Herman, *Astérisque* 103; Mather) would be preferable.

The arXiv identifiers 2107.01541, 2512.07746 and 1104.4929 were not checked (offline audit).

### ES-4: Exposition density

The following steps are written at referee-shorthand density:
- §3.3: Birkhoff extension and cutoff, invariance of the boundary under the modified map;
- Lemma 5;
- Lemma 7: pushforward derivative transfer;
- the (rem) bookkeeping (lines 360–362);
- Lemma 9;
- Proposition 10: uniformity of o(D_*) after the double limit.

Each was reconstructed and checked here, symbolically and numerically for every power count. A journal version should give each a displayed estimate.

### ES-5: Package summary compression (milestone.json `summary` / `work_done`)

"Exact rearrangements with prescribed essential disc levels are stationary for force oscillations at most w^12" drops three qualifiers that STATUS.md and the paper keep:
- κ in the tuning window (3.7);
- the selected weights passing the test (7.8);
- "for all sufficiently small w".

The `scope_limits` field restores some of this. This is a metadata wording issue only.

### Observations (no action required)

- **OBS-1.** The force neighbourhood a_F≤w¹² has margin. With a_F≤w^{2s′}, the argument as written closes whenever a deletion h=w^γ with 2<γ<s′−2 exists, so s′>4 suffices (a_F≤w^{8+}). Corollary 13 with r_w≥w^{1/4} needs s′>4.75. (b07) The package's `powers.py` bookkeeping agrees (h=3, displacement 6, saved 5).
- **OBS-2.** For L₀=½, the pairing L↦A^ξ_{K−1}(L;v_K) has no sign change on Λ for K≤32 (x05). This is stronger than Lemma 12 needs. The paper deliberately avoids relying on sign (line 562).
- **OBS-3.** The √a_F exponent of Lemma 5 is attained at resonance in a twist-map model; away from resonance, oscillation is O(a). (b10)
- **OBS-4.** The shifted-zero trace in Lemma 9 is necessary, not cosmetic (b07 control). This independently matches HANDOFF.md ("Never replace ν by y before extracting the trace").
- **OBS-5.** μ(s)=1/log(e/s) is concave only on (0,1/e]. Corollary 13 (global concavity on [0,1]) therefore applies to a concave modification such as 2/log(e²/s), whose J_μ is 2log(1+ℓ_w/2). The paper's wording ("an inverse logarithm *near zero*", "concavity of 1/log(e/x) *near zero*") is accurate. The package's `modulus.py` independently uses exactly this concave law ("The +2 makes the sampled law concave").
- **OBS-6.** In Lemma 9 the paper's bound CP‖v‖/w for the Q_K shift is generous; the actual cost is ≲P‖v‖. This is harmless.

---

## 3. Independent check summary

### 3.1 Phase A blind scripts

Written and run before unblinding, then frozen. Location `blind/`, freeze manifest `blind/BLIND_FREEZE.sha256` (SHA-256 `8995b0b7092d6c4ee0cd98060964f4b7bf61c57310ba50ee9dc6001a1f345deb`).

| Script | Scope | Checks | Negative controls (all rejected) |
|---|---|---|---|
| b01_thm1_common_motion | Thm 1 algebra, flux closure, strict decrease | 25/25 | 5: L-dependent flow, wrong β, mutated identity, harmonic F breathing, single-L counterexample |
| b02_prop2_hyperbolic | Prop 2: Lyapunov–Perron, stable graph, strip areas | 17/17 | 3: mutated exponent, plateau, elliptic arc |
| b03_kepler_aperture | Lemma 3 constants; aperture/poles K=2..80; §8 numbers K≤1000; √w-edge gap | 25/25 | 3: Δ above and below thresholds, circular Λ |
| b04_crossing_mass | (crossing), (mass), 8π²L dL dp, canonical Jacobian | 12/12 | 3: 1/(2πm) kernel, eccentric anomaly, spurious 1/y |
| b05_gap_and_test | Discretised D_j, λ, gap, O(j⁻²), (7.8) for K=2..8, concentration limit | 15/15 | 2: j=1 equality, vector orthogonal to ξ-crossings |
| b06_lemma12_two_turns | Lemma 12 log(1/h) law (mpmath, 40 digits) | 26/26 | 1: misaligned turns |
| b07_scalings_induction_cusp | Lemma 7/(rem) exponents; Lemma 9/Prop 10 costs; h-window; shifted trace; c_j/(cat)/(qlocal)/(limq); cusp law; Thm 4(c) modulus | 28/28 | 7: h=w², h=w⁴, a_F≤w⁸, r_w=w^{3/4}, unshifted trace, H₂=w⁻¹, mutated 𝓔_JJ coefficient |
| b08_lemma8_skew_concavity | (6.5) Parseval identity; Stieltjes decomposition with Cantor X; concavity; cube trace | 14/14 | 6: label-dependent and complex multipliers, v_{0n}≠0, convex H, jump in X, non-monotone X |
| b09_cor13_moduli | Cor 13: accumulation, thin law, moments, J_μ, (10.2), tail, subadditivity | 30/30 | 3: Dini √s, convex "modulus", absolute (non-reflected) bound |
| b10_lemma5_sqrt_displacement | Lemma 5 mechanism (twist map) | 6/6 | 1: O(a) bound |
| **Total** | | **198/198** | **34/34 rejected** |

Environment: single-threaded (OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1), `python3 -B`, PYTHONDONTWRITEBYTECODE=1. Python 3.10.14, numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0. Full re-run with `bash blind/run_blind.sh` takes about 25 s.

Development fixes made before freezing are recorded in the transcript. All were defects in my own checks, not in the paper:
- weak initial controls replaced by explicit counterexamples (b01 N5, b05 N2);
- a hard-coded check replaced by Monte Carlo (b02);
- SymPy positivity and simplification limits (b03, b09);
- a double-precision underflow at w=1e-64 moved to mpmath (b07);
- a QAGP quadrature artifact fixed with explicit subintervals (b07, diagnosed in x07);
- the 1/log(e/s) concavity domain (b09, which became OBS-5).

### 3.2 Phase B package replay

`verify/reproduce.sh` writes its scratch directory `.replay.*` inside the package directory. It was therefore run only on a byte-identical, read-only snapshot at `phaseB/snapshot/`, never in the target.

| Item | Package claim | Replay result |
|---|---|---|
| PACKAGE.sha256 | 15 entries | 15/15 OK (`shasum -c`); snapshot = START (16/16) |
| integrity.py (before/after) | inventory + digests + milestone evidence binding | PASS / PASS |
| Diagnostics | 7 | **7/7 PASS** (motion, levels, area, cascade, powers, orbits [two-turn ratio 0.99974], modulus) |
| Altered controls | 35 rejected with exact reasons | **35/35 rejected**, each with the exact `ValueError` reason checked by the script |
| PDF | byte-identical, 21 pp., 0 final warnings | **byte-identical** (`cmp`), 21 pages, 443,387 bytes, 0 diagnostics |
| Toolchain | Python 3.15.0, pdfTeX 1.40.29 (TeX Live 2026) | identical: Homebrew Python 3.15.0, pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026) |
| Runtime | — | 3.5 s; exit 0; scratch directory removed by the script's trap |
| Portability | — | Python 3.10.14 replay also exit 0 (35/35, byte-identical PDF) |
| Snapshot after all replays | — | 16/16 SHA-256 unchanged |

**Independent LaTeX rebuild with retained logs** (`phaseB/latex_rebuild/`). This used three passes with the replay's flags and environment (SOURCE_DATE_EPOCH=1735689600, FORCE_SOURCE_DATE=1, TZ=UTC, LC_ALL=C, HOME and TEXMF* redirected).
- Output: SHA-256 `51d179cf408ac21f62a375c6fbb4ff48b22f2caaaa677eed4c0a26d9294ac34a`, identical to the shipped main.pdf; "Output written … (21 pages, 443387 bytes)".
- Final `main.log`: 0 matches of the replay's diagnostic regex. A broader `warning|badbox|Missing` scan matches only the package name `infwarerr`.
- Pass 1 has the expected undefined-citation warnings, which are resolved by pass 2.

**My adversarial controls on the replay harness** (`phaseB/scripts/replay_mutants.py`; throwaway copies inside the audit dir, deleted after use). All 5/5 were rejected at the intended gate.

| Mutant | Alteration | Expected gate | Result |
|---|---|---|---|
| M1 | one byte of main.tex, no rehash | integrity `digest mismatch paper/main.tex` | rejected ✔ |
| M2 | stray file `notes.txt` | integrity `unexpected inventory` | rejected ✔ |
| M3 | text change in main.tex, PACKAGE.sha256 + milestone evidence rehashed | PDF `cmp` (`differ`) | rejected ✔ |
| M4 | undefined `\ref` in main.tex, rehashed | final-log diagnostics | rejected ✔ |
| M5 | `orbits.py` tolerance weakened 0.05→5, rehashed | control harness `Unexpected acceptance` | rejected ✔ |

### 3.3 Assessment of the package's own diagnostics

The seven package diagnostics are small exact-rational or floating-point *fixtures*. They test sign conventions and bookkeeping in toy models: an imposed dilation jet, a three-phase level law, a travelling graph, the scalar Catalan cascade with a rank-one response, exponent arithmetic, Kepler crossings with the two-turn coefficient at K=4, and the concave inverse-log law with paired deletion.

They do not discretise the actual operators 𝓑_n and D_j, and they do not evaluate (7.8) for a concrete bump. AUDIT.md says this explicitly ("It provides no certification of a mathematical theorem").

Wherever the fixtures and my blind scripts overlap, they agree:

| Package check | My blind evidence |
|---|---|
| `orbits.py` two-turn coefficient (K=4, ratio 0.99974) | b06: K=2, 3, 5 |
| `cascade.py` Catalan model | b07 |
| `powers.py` deletion window and trace gain | b07 window and controls |
| `modulus.py` concave law | b09 / OBS-5 |
| `levels.py` two-measure identity and jump sign | b08 incl. N-B2 |

My b05 supplies what the package lacks: a direct discretisation of D_j, the gap, and nonzero (7.8) values for K=2..8.

---

## 4. Phase B comparison and scope alignment

| Topic | Paper | STATUS / HANDOFF / AUDIT / milestone | Blind audit | Alignment |
|---|---|---|---|---|
| Thm 1 hypotheses (L-independent local motions, transported sources) | §2, §11 | STATUS row 1; HANDOFF §2; AUDIT item 1 ("coefficient of L⁴ … A_p/r⁶") | b01 | ✔ consistent |
| Prop 2 scope (density condition; no elliptic/plateau claim) | 118–137 | STATUS row 4; AUDIT item 2 | b02; ES-2 (periodicity implicit) | ✔ (ES-2 not noted by package) |
| (6.5)–(6.6) on continuous increasing X; jumps break it | Lemma 8; §11(2) | HANDOFF §6; AUDIT item 5; `levels.py` jump guard | b08 incl. jump control | ✔ |
| Trace at the zero of ν−n/m | Lemma 9 | HANDOFF "Never replace ν by y…"; AUDIT item 6 | OBS-4 (necessity shown) | ✔ independent agreement |
| Two limits in §8 (narrow-bump limit in limiting operators; fixed bump as w→0) | 587–596 | AUDIT item 7 | §1 row 17 | ✔ |
| Thm 4(b) class and neighbourhood (3.6), a_F≤w¹², no lower bound on a_F | 194–218 | STATUS "Exact theorem versus approximation" | §1 row 13; OBS-1 (margin) | ✔ (milestone wording: ES-5) |
| Thm 4(c) is approximate (nonzero defect) | 219, §9 | STATUS (bold "nonzero transport defect") | §1 row 18 | ✔ |
| Cor 13: concave non-Dini μ, μ(w)≥w^{1/4}, tuning by J_μ, reflection (10.2) | §10 | STATUS; HANDOFF §10; AUDIT item 8 | b09 | ✔ |
| **Remaining gap: first index K≍w^{−1/2} for the √w edge** | §11(1); line 75 | STATUS "Key gap"; HANDOFF "Growing first index"; milestone `blockers` | b03: n_min·√w → 1/3 = 1/d (w=1e-2..1e-6: 0.50, 0.38, 0.35, 0.338, 0.335) | ✔ honest and quantitatively confirmed |
| Nonvanishing test not universal | §11(3) | STATUS row 3; HANDOFF "Free weights"; milestone `blockers` | — | ✔ |
| "No numerical value enters the proofs" | line 77 | STATUS; AUDIT | confirmed: proofs are analytic, scripts are falsifiers only | ✔ |
| Replay claims (7 diagnostics, 35 controls, 0-warning byte-identical 21-pp. PDF) | — | STATUS; AUDIT | §3.2 | ✔ reproduced exactly |
| Isolation (no registry/external review/submission) | — | STATUS; HANDOFF; milestone `review.status: pending`, "Unfiled local proposal" | integrity.py requires `pending` | ✔ |

I found no over-claim in STATUS.md, HANDOFF.md or AUDIT.md relative to the paper. The only compression is ES-5, in milestone.json's one-line summary.

The package's self-identified review priorities (AUDIT.md, last paragraph) are (6.6), the high-frequency constants, and the two limits of §8. All three were examined first-hand and found correct (rows 10–12, 17).

---

## 5. Protocol, timeline and integrity evidence

### 5.1 Blind protocol

During Phase A the **only** target file read was `paper/main.tex`, which was read in full and re-read for line references. STATUS.md, HANDOFF.md, milestone.json, PACKAGE.sha256, verify/AUDIT.md, verify/*.py, verify/reproduce.sh and paper/main.pdf were not opened until after the freeze.

The blind verdicts (`blind/BLIND_NOTES.md`) were frozen with the scripts and outputs: 26 files in `blind/BLIND_FREEZE.sha256`, set read-only. Phase B changed no blind verdict. It added only the replay results, the scope comparison, and ES-5 (package metadata, which can only be seen after unblinding).

### 5.2 UTC timeline (`logs/TIMELINE_UTC.log`)

```
2026-12-18T19:57:07Z  START: audit directory created; pinning start hashes (no target file opened yet)
2026-12-18T19:57:19Z  START hashes pinned: 16 target files SHA-256 + stat manifest; recurrence/ sibling stat manifest
2026-12-18T19:57:25Z  PHASE A (BLIND) BEGIN: reading paper/main.tex only
2026-12-18T20:31:21Z  PHASE A: finished first full read of paper/main.tex (662 lines); no other package file opened
2026-12-18T21:06:13Z  PHASE A: blind scripts b01-b10 complete (198/198 checks, 34 negative controls rejected); BLIND_NOTES.md written
2026-12-18T21:06:13Z  PHASE A FROZEN: 26 blind files -> blind/BLIND_FREEZE.sha256 (sha256 8995b0b7…5deb); files set read-only
2026-12-18T21:06:19Z  MID-AUDIT hash check: 16 target files identical to START; PHASE B (UNBLIND) BEGIN
2026-12-18T21:08:21Z  PHASE B: package docs and verify/* read; snapshot copied (= START; PACKAGE.sha256 15/15 OK); read-only
2026-12-18T21:08:33Z  PHASE B: replay START (snapshot; Python 3.15.0; pdfTeX 1.40.29)
2026-12-18T21:08:36Z  PHASE B: replay END exit=0
2026-12-18T21:10:04Z  PHASE B: independent LaTeX rebuild byte-identical; 5/5 harness mutants rejected; py3.10 replay exit=0; snapshot unchanged
2026-12-18T21:10:54Z  END hashes computed: target SHA-256 16/16 identical; target stat manifest identical; sibling manifest explained
(final re-verification entries follow in the log, after this review was written)
```

### 5.3 START/END hash table (target, SHA-256)

START was pinned at 19:57:19Z, before any target file was opened. END was computed at 21:10:54Z and re-verified after this review was written (§6).

| File | SHA-256 (START) | END |
|---|---|---|
| HANDOFF.md | `286478af9b934279cfba2a3099fdcdee20a20420c0e5b0ba5a458f5966373edf` | identical ✔ |
| PACKAGE.sha256 | `37d7d0f72fa46a88c023247dda8de5f3d6d8655159f5fa861fbddaf26804d03a` | identical ✔ |
| STATUS.md | `3fec6f392bc9fb2866bcf089099fcc6e207ae06de6caf9b3884fcb6d9c9ff085` | identical ✔ |
| milestone.json | `10041fb408ab9ad40bbc745e8fb035e3d65feadfb038c561e41afb437c79b88a` | identical ✔ |
| paper/main.pdf | `51d179cf408ac21f62a375c6fbb4ff48b22f2caaaa677eed4c0a26d9294ac34a` | identical ✔ |
| paper/main.tex | `c834469290d9ba7cd72d7f110506568d441cd4e66895097d77c4db8abe477da1` | identical ✔ |
| verify/AUDIT.md | `3696570acd197e7fc709aafeeabd2462dac7e07243e59452236e2150e6319ffe` | identical ✔ |
| verify/area.py | `9159041654b156abf640427729ca710e5cbe928fcf926cbd74c2502ba0695032` | identical ✔ |
| verify/cascade.py | `7d7bdee61581f7255bac580b871a9efd4f177e9c3868a70ea2cb2bef4350ee28` | identical ✔ |
| verify/integrity.py | `ed8d70d1e92449530e487b153a3b334388e9507eb7f828d00d85057bf9375209` | identical ✔ |
| verify/levels.py | `42350988a7047923552622f7bc0b7ac88dd347344494571ee5f6fbe71412d09e` | identical ✔ |
| verify/modulus.py | `356eb77ecb334271b45a3f1c921ceeb1e9c1cf3f031e5840d2cef511fbf49e84` | identical ✔ |
| verify/motion.py | `01b41c856e26271758c15878fcad00a9b3f1eff8d0ea90c64c129841860307a7` | identical ✔ |
| verify/orbits.py | `b3ef39cb9861bfa3c49644e5ff8c19afdd3d8aaac4f2833c9fe6fef5aaa24b65` | identical ✔ |
| verify/powers.py | `dcd9ce74db85272a5c0a1ce1c0e354ec10194ebdfbfca04a054194ad1e2c4ff9` | identical ✔ |
| verify/reproduce.sh | `a3b09488ab06e3d8588c88dcd3fab0299edfe48e70c587a54044b441d2042da9` | identical ✔ |

Further evidence:
- **Stat manifest** (`hashes/START_target_stat.txt` vs `hashes/END_target_stat.txt`): 19 entries (16 files and 3 directories) with identical size, mtime, **ctime**, mode and inode. An unchanged ctime rules out even metadata writes (chmod, xattr, touch).
- **No `.replay.*` directory** was ever created in the target.
- **Sibling directories** (`hashes/START_recurrence_siblings_stat.txt` vs `END_…`; diff in `hashes/DIFF_recurrence_siblings_stat.txt`):
  - 0 sibling paths were modified or removed, and 0 differences lie inside the target.
  - 153 new paths appeared concurrently in four *other* project directories: `independent_audit_signed_double_denom_v2_20261218` (89), `alltime_rigidity_signed_double_denom_v2` (27), `independent_audit_c1_rigidity_transport_20261218` (19) and `frontier_c_connected_oscillation` (18).
  - The `recurrence/` root entry grew by exactly those four directory entries (4864→4992 bytes; mtime 20:44:40Z).
  - None of these paths was touched by this audit. Every command here wrote only inside the audit directory, and the audit directory already existed when START was pinned.

### 5.4 Hygiene statement

- **(1) Writes.** All created files are inside `independent_audit_c1_nondini_exact_20261218/`. The target and all siblings were treated as read-only.
  - Reads of the target were by `cat`/`Read`/`cp -p`/`shasum`/`stat`, and its ctimes are unchanged.
  - The replay and the LaTeX rebuild ran only in `phaseB/` copies, with HOME, TMPDIR and TEXMF* redirected into the audit dir.
  - `phaseB/bin*/python3` are symlinks inside the audit dir, used only to select the interpreter.
  - **Disclosure:** during Phase A (20:40:20Z–21:03:01Z), eleven patch and helper commands fed Python source through zsh here-documents. These were eight `python3 -B - "$F" <<'EOF'` patches to b03, b05, b07, b08 and b09, and three `cat > blind/scripts/x0*.py <<'EOF'` writes (x05 twice, x07 once). The count comes from de-duplicating the session transcript by command text. zsh 5.9 implements here-documents as transient files under `TMPPREFIX=/tmp/zsh`, which the shell unlinks immediately. No audit artifact, output or data was ever written to or kept in /tmp, and no here-document was used after 21:03:01Z.
- **(2) Git.** No git command of any kind was run.
- **(3) Shared files.** No research-handoff registry, memory or other shared file was read for update or written.
- **(4) Hashes.** START hashes were pinned before any target file was opened. END hashes are identical (§5.3) and were re-verified after this review was written (§6).
- **(5) Threads.** Every computation was single-threaded (thread variables set to 1, serial scripts). The heaviest job, the blind suite, takes about 25 s on one core.

### 5.5 Audit directory inventory

```
REVIEW_C1_NONDINI_EXACT.md            this report
logs/TIMELINE_UTC.log                 UTC timeline
hashes/START_*.txt, END_*.txt, DIFF_recurrence_siblings_stat.txt, FINAL_RECHECK.txt
blind/                                FROZEN (read-only): BLIND_NOTES.md, BLIND_FREEZE.sha256, run_blind.sh,
                                      scripts/b01..b10, x05, x07 (.py), outputs/*.txt
phaseB/snapshot/                      read-only byte copy of the 16 target files (replayed here)
phaseB/latex_rebuild/                 independent 3-pass rebuild with retained main.log
phaseB/logs/                          replay logs (py3.15, py3.10), snapshot hash checks, 5 mutant logs
phaseB/scripts/replay_mutants.py      harness controls
phaseB/bin/, phaseB/bin310/           interpreter-selection symlinks
```

---

## 6. Final verdict

**The package is mathematically sound within its explicitly stated scope. No fatal, substantial or formula-level error was found.**

- **Theorem 1** is a clean, correct rigidity statement for locally L-independent area-preserving motions with transported sources.
- **Proposition 2** is correct, with honest limits.
- **Theorem 4(a)–(b)** (coupled obstruction at the first additional resonance K, and exact exclusion in the class (3.6) with a_F≤w¹², without branch assumptions or a lower amplitude bound) is correct for every fixed K≥2. The common bump is obtained via Baire.
- **Theorem 4(c)** and **Corollary 13** correctly produce *approximate* periodic non-Dini profiles with the stated defects and moduli.

The remaining distance to the unrestricted bare-C¹ problem is stated honestly and confirmed quantitatively. The open items are:
- the K≍w^{−1/2} growing first index for the √w edge;
- the class restriction (3.6) and a_F≤w¹²;
- the non-universality of (7.8).

**Recommended revisions:**
1. Write out the Lemma 3 induction (LRG-1).
2. Add a notation table (ES-1).
3. State 2π-periodicity in Theorem 4(b) and Proposition 2 (ES-2).
4. Cite a primary source for Birkhoff's theorem (ES-3).
5. Expand the compressed estimates listed in ES-4.
6. Restore the qualifiers in milestone.json's summary (ES-5).

The package replay reproduces exactly: 7/7 diagnostics, 35/35 controls rejected, byte-identical 21-page PDF with a clean log. The target was not mutated.

**FINAL RE-VERIFICATION, 2026-12-18T21:16:24Z, after this review was written** (`hashes/FINAL_RECHECK.txt`):
- Target SHA-256 is **IDENTICAL to START (16/16)**.
- Target stat manifest (19 entries; size, mtime, ctime, mode, inode) is **IDENTICAL**.
- Blind freeze manifest: **26/26 OK** (Phase A materials unchanged since 21:06:13Z).

Between END and FINAL, `recurrence/` kept changing only through other agents' concurrent work, with 0 paths inside the target:
- `independent_audit_c1_rigidity_transport_20261218` updated its own blind outputs;
- three new directories appeared: `frontier_c_l2_filter_bridge`, `frontier_c_outgoing_and_fgr` and `independent_audit_frontier_c_shot1_20261218`.

See `hashes/DIFF_END_to_FINAL_siblings_stat.txt`.
