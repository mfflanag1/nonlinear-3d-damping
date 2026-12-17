# Independent blind hostile audit: `radial_range/` (Part I) and `fixed_angle/` (Part II)

Audit dates: 16–17 December 2026 (UTC start stamp 2026-12-17T03:47:02Z).
Auditor: Claude (Opus 5.5) in Claude Code, working from the audit prompt
`audit_prompt_radial_range_and_fixed_angle.md`, which was read in full.

**Ground rules followed.**
- Strictly read-only on `radial_range/`, `fixed_angle/`, all other packets, git state and registries.
- Every file written lives under `independent_audit_radial_fixed_20261216/`: this report plus `scratch/`.
- The certifier was re-executed only from a copy in `scratch/rerun/`. Nothing was regenerated into the witness directories.
- Diagnostics ran with `nice -n 10`, `OPENBLAS_NUM_THREADS=1`, `PYTHONDONTWRITEBYTECODE=1`, `/Users/maxf/miniforge3/bin/python3 -I -B`.
- Software: Python 3.10.14, python-flint 0.9.0, mpmath 1.3.0, SymPy 1.14.0, NumPy 2.2.6, SciPy 1.15.3.
- No publication, messages, commits or registry edits.

**Rating scale** (as requested): holds · holds (conditional on cited input) · minor slip · repairable gap · fatal gap.

---

## 1. Executive summary

### Part I: `radial_range/` (20 pp.). Analytic only; no computer-assisted inequality

**Verdict: sound as stated.** I found no fatal gap, no repairable gap and no load-bearing slip in Theorems 1, 5, 6 and 7, Proposition 8 or Corollary 9.

The explicit algebra was re-derived independently in SymPy and every identity checked holds exactly:
- the two-wave identities and (drift);
- the operator identity −avg(𝒢𝒟) = ½[𝒟,𝒢] = λ(x²−y²)h′∂_φ/(2j²);
- 𝒟B;
- (localforce), whose value at the node z = 1/√3 is (8√3/9)·λbxy(x²−y²)/j³;
- the trace identity;
- the Lemma 4 constants.

Two dependencies are real and should stay visible:
- **Theorem 7** is conditional on Forward XII, XIII and XIV, which are unrefereed project inputs. It uses the *proof internals* of Forward XIII Theorem 14, a dyadic shell bound pushed down to radius aε, not only that theorem's statement. I re-read the pinned Forward XIII proof and the extension is supported (§2a, T7-c).
- **Theorem 1** is conditional on chains (45) and on the genericity framework.

### Part II: `fixed_angle/` (14 pp.)

**Analytic soundness: sound.** The analytic transfer in Theorem 1 holds:
- Lemma 2 (time unit), Lemma 3 (cap kernel), Lemma 4 (patch collapse, Osgood transport, positive kernel D_N);
- the L² stability inequality, including the dipole cancellation and the even–odd factor ½;
- the defect transfer, and the part 2 path/Gronwall argument.

Theorem 7 (mixed turning radii) and Proposition 8 (nearly closed chains) hold. I found no gap; there is one cosmetic bookkeeping slip (m1).

**CAP soundness: sound.** `certify.py` and `bridge.py` were audited line by line. Their logic matches the paper:
- the index shift 14 and both bracket signs;
- the 57×47 exactness count;
- the trace-free degree-2 strain;
- reflection order, real Taylor remainder, endpoint conversion;
- affine cross-term sign and squared lower bound;
- the 2X + 10⁻⁶ budget.

The certificate was **independently recomputed** by my own Arb code, which shares no code with the certifier:
- pointwise evaluation of the unprojected residual on a different exact quadrature grid (Gauss–Legendre 60 in z, 50 in t, 120-point φ grid), rather than the certifier's 57×47 Parseval convolution;
- my own Legendre and field construction from the paper's stated conventions.

It reproduces every certified quantity to all printed digits:

| Quantity | Value(s) |
|---|---|
| Initial errors ‖Q_i(0) − U_i^θ‖ | 1.5650e-17, 5.2669e-17, 9.4373e-17, 1.3606e-17 |
| RMS of E_i | 3.28644e-15, 8.90799e-15, 5.40549e-15, 4.35484e-15 |
| Cross terms | 1.95699e-7, 1.27220e-12 |
| Affine lower bound | 0.000132627598843033 ± 2.5e-19 |
| Tube margin | 2.81487e-5 > 2.1e-5 |

An independent ODE integration (own field, own map) reproduces all four lifted path residuals to 6 digits and finds the longitude zeros inside both brackets.

**No CAP-invalidating bug.** One robustness nit: a Python `max()` applied to Arb balls, which is decidable here.

The `assert`-based guards are protected: `certify.py` refuses to run under `python -O`, which I verified by a mutation run. The shipped certifier was also re-executed from a copy at 172 and 244 bits, and all six logs are **byte-identical** to the shipped ones. Mutations are caught:

| Mutation | How it is caught |
|---|---|
| Bracket sign flipped | residual 0.33, assertion fails |
| Wrong reflection | jump bound 1.57, assertion fails |
| One coefficient tampered by 10⁻¹⁰ | initial check fails |

### Overall and Rung 7

Neither package contains a fatal or CAP-invalidating defect. Both are honest about their scope, and **Rung 7 remains open** (§5).

| Package | Analytic soundness | CAP soundness | Load-bearing caveats |
|---|---|---|---|
| `radial_range/` | **holds** (Thm 7 conditional on Forward XII–XIV) | n/a: no CAP; scripts are illustrative | Thm 7 uses Forward XIII *proof* internals at R = aε |
| `fixed_angle/` | **holds** | **holds** (independently recomputed) | N₀, patch widths and stellar radius are non-explicit (stated by the paper) |

---

## 2. Theorem-by-theorem audit tables

### 2a. `radial_range/paper/main.tex`

The section map follows; line numbers refer to the pinned `main.tex` (sha 606ee2f4…).

| Item | Lines |
|---|---|
| Thm 1 | 177–196, proof 532–660 |
| Lemma 3 (oscresponse) | 408 |
| Lemma 4 (bounds) | 215 |
| Lemma 5 (smooth) | 305 |
| Thm 5 (fixed) | 697–833 |
| Thm 6 (detuned) | 842–1189 |
| §7 stability | 1191–1319 |
| Thm 7 (real) | 1346–1629 |
| Prop 8 (onewind) | 1651–1748 |
| Cor 9 (sens) | 1751–1775 |

| Item | What was attacked | Rating | Evidence / notes |
|---|---|---|---|
| **Thm 1** (Failure on smooth streams, (weakrange)) | Range reduction; the weak reduced-inverse remainder; both open-set arguments with varying witnesses; Baire framework; the Euler contradiction 4F_θ = 2F_θ | **holds (conditional on cited input: chains (45))** | See the five checks below the table. |
| Lemma 3 (Phase and amplitude) | Endpoint phase √π e^{∓iπ/4}N^{−1/2}; (wave) of size N⁻³ | holds | Leading term confirmed against the exact Γ(½)(1+iN)^{−1/2}: relative error 1.0e-2, 2.5e-3, 5e-4 at N = 50, 200, 1000, i.e. O(1/N); quadosc cross-check matches (§3.4(d)). In (wave) the phases cancel and two N^{−1/2} endpoint factors plus the N^{−2} adjoint gain give N⁻³; the derivation was checked by hand. The authors' `turns.py` ratios 1.0099−0.0109i and 1.0101−0.0047i at N = 320 are consistent, but that script was not re-run here. |
| Lemma 4 (bounds) | Two-point constants; gap tail | holds | √(1−2⁻⁵)/20 = 0.049212549 > 0.049. l·p_l²/(2l+1) equals 1/16 at l = 4 and is strictly decreasing to l = 200; the exact successive ratio (l+1)²(2l+1)/(l(l+2)(2l+5)) < 1 (75/104 at l = 4) (SymPy, §3.5). |
| Lemma 5 (smooth) | Radial regularity near the reflected cutoff | holds | E is held fixed when differentiating in the turning coordinates, so p_* is never differentiated across the cutoff. |
| **Thm 5** (Fixed rational plane) | O(η³) residual; (parity), (rough); inverse of pL_l − nω; endpoint projection with no cubic bound; averaging; (order4), (localforce) | **holds** | See the checks below the table. |
| **Thm 6** (Detuned returns) | Pulled-back moving-frame equation; static division only on nonzero orders; removal of the two cubic amplitude coordinates; three dipole directions; two powers lost per order; truncation at order ~η⁻¹ | **holds** | See the checks below the table. |
| §7 (three error inequalities) | (X), (O), (B_e) and the D-inequality D′ ≤ CηD + Cη⁻²D² + 3R | holds | Parity cancellations correct. The Taylor operator remainder ([[M,G],G] terms) is individually L²-bounded. The bootstrap closes with c₀ small relative to c, giving (track) and (multi) on \|s\| ≤ c₀η⁻². |
| **Thm 7** (Finite physical returns) | Prepared inputs; the sequence version of the prepared estimate; uniform convex tangent including the vacuum; shell bound pushed to aε; signed outer work with frozen potential; the quantifier choosing one direction per N; the odd projection | **holds (conditional on cited input: Forward XII Lemma 19, Forward XIII proof of Thm 14, Forward XIV Thm 3/Prop 5)** | See items T7-a to T7-g below the table. |
| **Prop 8** (One winding) | Complex domain for r ~ η⁻² iterates; both cap orientations; trace − 2; what a splitting does and does not reject | **holds** | See the checks below the table. |
| **Cor 9** (Sensitivity) | Holomorphic interpolation and the forward-difference step | **holds** | H_τ = H₀ + τη³(H₁−H₀)/Δ is admissible for \|τ\| ≤ 2. Bounded holomorphic dependence through the contraction gives a second-derivative bound on \|τ\| ≤ 3/2. A forward difference with step e^{−c/(2η²)} gives \|f′\| ≤ Ce^{−c/(2η²)}; integrating over [0, Δ/η³] gives the claim with half the exponent. |

**Theorem 1 checks.**
- **Reduction.** J₊ = 1 − C₄(C₄+λ)⁻¹ and J₋ = −1 + C₄(C₄−λ)⁻¹. The multiplication terms of ℳ cancel, and the forcing reduces to −D(x²−y²)/2 ∝ xy(x²−y²)/j². Hahn–Banach duality gives the stated sup = ∞ equivalence.
- **(wave).** The coefficient signs agree for yΔx − xΔy because the eigenvalues are ±λ. The M > 4, k > M + 4 bookkeeping is consistent, and the moment-corrected tests are valid.
- **Baire setting.** The tuned family is a relatively open subset of a codimension-2 constraint graph (spin and eigenvalue sum) in a Fréchet space, hence a Baire space.
- **Bad sets.** Each is closed (convergence of θ_N and A_{i,N} along subsequences), and has empty interior by the (vary) perturbation with witnesses allowed to vary. Their countable union is meagre.
- **Euler contradiction.** ∂_xF = 2A₁x + A₂y and ∂_yF = A₂x + 2A₃y give x∂_xF + y∂_yF = 2F, against degree 4.

**Theorem 5 checks.**
- **Residual.** It is O(η³) because A vanishes on odd degrees: A(q_b) = 0, A(B) = 0 since h = gg′ is odd, and A(U₂) = 0.
- **(drift).** The identities B_s = −[Y,F]_j and −avg(𝒢𝒟) = ½[𝒟,𝒢] = λ(x²−y²)h′/(2j²)∂_φ were verified symbolically and, for the operator identity, by exact numerics. The commutator equals R_{[F,Ψ]_j} with [F,Ψ]_j = λ(x²−y²)h/j, which is zonal and time-independent.
- **Inverse of pL_l − nω.** Uses the gap together with \|m\| ≤ l: orders 6 need l ≥ 6, where ‖D_l‖ < λ/3.
- **Cross term.** The degree-2 cross term is zonal.
- **Sine reading.** Only Re∫e^{±iωs}W enters it, so the Im endpoint condition at τ, with the time error O(η²), suffices. No cubic bound on w_e is needed.
- **Averaging.** The average over [0, T₀] equals the period average.
- **(localforce).** 𝒟B = −2λbxy h′g(xS₊−yS₋)cos(2ωs)/j². The order-4 sine of −avg(𝒢𝒟B) equals λbxy(x²−y²)h″g²/(2j³), and h″ = 12z. Both verified in SymPy; a sign-flipped negative control fails, as it should.
- **Last terms of (order4).** They lie in (b/j)(xTH₄ + yTH₄), giving the contradiction with (weakrange).

**Theorem 6 checks.**
- **Moving frame.** The frame is φ_lab = φ + δη²s with conjugation P_η = exp(η𝒢). The second-order vector field is V₂ = (λ(x²−y²)h′/(2j²) − δ)∂_φ, with the −δ sign correct.
- **Lattice.** m ∈ 2ℤ, n ≡ m/2 (mod 2), l ≡ n+1 (mod 2) is closed under brackets. Spin is 0 since ∫bxy = 0.
- **Leading inversion.** There are no m = 0 even modes, and resonance occurs only at (2, ±1). The rank-3 rows are ∫dx², ∫dy², ∫j²d with direction d = b.
- **Static equation.** It has the form (−δ + ℋ)U with ℋ independent of δ, because the δ∂_φY contributions are resonant or zonal (the same-latitude-profile rule).
- **Estimates.** The (loss) and (cost) exponents, the Nekhoroshev-type majorant with N^{2j}, and the factorial bound with N = j all check. Truncation at N ~ c/η gives e^{−c/η}.

**Theorem 7 items.**
- **T7-a: saturation (sequence version of Forward XIV Prop 5).** This follows from the Prop 5 proof at arbitrary s_i → s via 𝓗(u) ≤ 𝓗(S(q₀)) = 𝓗(S(q(s))) and coercivity. Both conservation laws used are correct: 2𝓟 − ‖∇(U_h−U)‖²/4π, and ‖S(q)‖² − ‖∇W‖²/4π = ∫q²/p + ∫qW. Forward XIV's (stab) estimates explicitly use no uniform support after time 0, so there is no circularity with the confinement being proved.
- **T7-b: strong phase convexity.** C″(y) = c^{−1/k}y^{1/k−1}/k ≥ κ on bounded heights. On the vacuum, C(h) + (E−e₀)h ≥ κh²/2.
- **T7-c: shell bound (shell) extended to aε.** At R = aε: ε^{2/3}(aε)^{−3/8} = a^{−3/8}ε^{7/24} → 0 and ε^{2/3}L = a^{−1/16}ε^{29/48} → 0. The short and separated encounter bounds in Forward XIII do not involve ε, and the center-displacement time restriction is replaced by inversion. The inner work is ≤ CMa + CΣ(M + εR^{−1/16})R^γ ≤ CM(a + ρ^γ) + o(1) for either sign of γ − 1/16.
- **T7-d: outer signed work.** It uses a frozen smooth potential on J slow subintervals: a potential difference of C_ρε plus a modulus-of-continuity error. The limit order ε → 0, then J → ∞, then a, ρ → 0 is correct.
- **T7-e: stopping time and contradiction selection.** There is exactly one direction d_η per N, and the order of quantifiers (N, then direction, then ε) matches the statement and STATUS.
- **T7-f: odd projection modulo translations.** The first variation of the translated F_* is even, so the cost is O(\|a\|²) = o(ε).
- **T7-g: moments and symmetry of the S(f(0)) target.** Verified.

**Proposition 8 checks.**
- **Iterates.** The O(η) error survives r ~ η⁻² iterates: each step costs a factor 1 + Cη² plus an additive η³.
- **Cap orientation.** The increasing image parametrization handles ι = ±1, and equal cap areas give ∫E = 0.
- **Zeros.** There are r distinct zeros on one graph.
- **tanh/Schwarz bound.** It is correct: \|tanh(w)\| < 1 iff \|Im w\| < π/4 (spot-checked).
- **Trace identity.** Θ_zE′ = tr − 2 holds given det = 1, verified symbolically.
- **Net rotation.** 8α₀ = 2π.
- **What a splitting rejects.** The paper's warning is correct: a splitting measured on the truncation alone excludes nothing, because e^{−c/η²} lies below the e^{−c/η} truncation accuracy.

### 2b. `fixed_angle/paper/main.tex` (sha fdcf69d2…)

| Item | What was attacked | Rating | Evidence / notes |
|---|---|---|---|
| **Lemma 2** (central, time unit) | Gram matrix, overlap, eigenvalues | holds | Bare l = 2 Green values at radii 1 and 2: 1/20, 1/40, 1/160. Normalized overlap 2^{−5/2}. The matrix (1/20)[[−1,−1/8],[a/4,a]] has eigenvalues ±√(31/32)/20 at a = 1 (SymPy). Only the time scaling is used downstream. |
| **Matrix (6)** | The 8, the 1/4, the j-ratio | holds | Rebuilt symbolically from −Jc_jK_l/(j(I)λ) with x_<^l/x_>^{l+1}, j-ratio 4 and c = (1,8): all four entries match (SymPy). The third patch costs O(D^{−3}) in velocity. |
| **Lemma 3** (cap, 6/sinψ) | Probability bound, splitting at \|Y\| = ½, the 2/sinψ integral, Abel passage | holds | Pr(1−\|Y\| ≤ s) ≤ (2arccos(1−s)/π)² ≤ s. F ≥ (1−\|Y\|)² + sin²ψ/2 for \|Y\| ≥ ½. Stochastic domination gives 4sinψ + 2/sinψ ≤ 6/sinψ. **Numerically** sinψ·\|∇kernel\| ≤ 0.3183 ≈ 1/π, attained as ρ → 1, ψ → 0 or π; the bound 6 is ~19× conservative. The series and expectation forms agree to 10 digits (§3.4(a)). |
| **Lemma 4** (patch collapse) | Patch averages to all velocities; L¹ angular kernel convergence; Osgood modulus; positive averaging kernel; uniformity | holds | See the checks below the table. |
| **Lemma 5** (polynomial bounds) | The CAP; see §2c | holds | Every table entry is independently re-verified or grid-corroborated (§3.1–3.3). |
| **Thm 1 part 1** (L² stability and defect transfer) | Dipole cancellation; even–odd factor ½; √6/(20ω_*); rates; affine identity; 2X budget | holds (one cosmetic slip, m1) | See the checks below the table. |
| **Lemma 6** (path witnesses) | Witness defects, signs, heights | holds | Own float evaluation of the 18-piece witnesses against an independently built field: integrated speed defect 4.2e-12 to 4.3e-12, joins plus initial ≤ 1.1e-14, against the certified enclosure < 4.39e-8. Own DOP853 integration of M³ reproduces all four witness residuals to 6 digits (§3.3). |
| **Thm 1 part 2** (paths) | (prop) at X₀ ≤ 1e-12; (speed); strain Gronwall; reflections; lift continuity; height window | holds | See the checks below the table. |
| **chains Lemma 6** (dependency) | Is only its conclusion used? | holds (conditional on cited input) | Both packets use only the conclusion sup_I‖A(q)(I,·)‖_{C²} ≤ C_p‖q‖_{L^p}, p > 3: fixed_angle in §1 for existence on fixed K, radial_range at l.690. The earlier reversals_chains audit repaired the 3-D Hölder step by a 1-D shell Hölder (p > 3) **with the same conclusion**, so neither packet is affected. Hygiene: the pinned `notes/inputs/chains.tex` l.1027–1029 still carries the unrepaired sentence (see m5). |
| **Thm 7** (Mixed turning radii) | Closed-orbit telescoping; disjoint reversed orbit; turning-point integration by parts in (mixed); countable Gevrey exhaustion; nonlinear quantifiers | **holds** | See the checks below the table. |
| **Prop 8** (nearly closed chain) | Eq. for ΛShotDef(q₀+h) on frozen paths; quadratic term; vanishing on closed chains; O(N⁻⁴) at H⁵ input | **holds** | See the checks below the table. |

**Lemma 4 checks.**
- **(collapse1).** Velocities depend on the populations only through kernels with integrable angular gradient (Lemma 3), dominated convergence gives L¹ kernel convergence, and heights are bounded. So patch averages determine all velocities, uniformly and with no angular regularity.
- **(green) corrections.** They decay like (1+l)^{−4}, which sums against the (1+l)^{3/2} gradient evaluation norm.
- **Modulus.** The second-derivative bound C/sin²ψ gives μ(h) = h(1 + log(1/h)), an Osgood modulus. The comparison bound e^{1−e^{−Ct}}(b₀+2τε)^{e^{−Ct}} was re-derived.
- **Kernel D_N.** D_N = (N+1)((1+n·n′)/2)^N is a probability kernel: ∫ = 1 exactly. It is zonal, positive and an L² contraction, and annihilates degrees > N. Its mass beyond chordal distance h is exactly (1−h²/4)^{N+1}.
- **Test-norm transfer.** It costs 3·separation + 3‖g − D_Ng‖_∞, with g = f∘Φ* having the Hölder modulus above. High-degree content of ū_i(0) not seen by X₀ is invisible in the test norm.
- **Uniformity.** It holds over launches through heights only.

**Theorem 1 part 1 checks.**
- **Derivation.** ∂_te + V·∇e = −E_i − (V − W_i(m))·∇Q_i − W_i(e)·∇Q_i.
- **Dipole term.** The zonal-dipole term ⟨e, ∂_φℋ_ii e⟩ = 0 because the diagonal block is a real self-adjoint multiplier commuting with ∂_φ.
- **Even part.** The bracket of two even functions is antipodally odd, so the even part of Q_i pairs e_even with e_odd: ‖e_odd‖‖e_even‖ ≤ ‖e‖²/2.
- **Diagonal multiplier.** Its gradient norm is maximal at l = 2: √6/(20ω_*) = 2.48868 < 2.49.
- **Rates.** 2.49(.55/2 + .04 + 1.28·.12) = 1.16681 and 2.49(.14/2 + .002 + 1.48/(32·.12)) = 1.13897, both < 1.2 (SymPy).
- **Affine identity.** E(Q^θ) = (1−θ)E⁰ + θE¹ − θ(1−θ)N(Q⁰−Q¹), re-derived.
- **Time integral.** ∫‖E‖ ≤ τ·RMS by Cauchy–Schwarz.
- **Defect transfer.** Π₂₈∘(I − H_α^*) has L² norm ≤ 2, and the test-norm part costs 2C₂₈ζ.
- **Margin.** Independently: low − 2X(τ) = 2.814874e-5 > 2e-5 + 1e-6.

**Theorem 1 part 2 checks.**
- **(prop) at X₀ ≤ 1e-12.** X(τ) ≤ 2.8259e-12.
- **(speed).** v_* ≤ 4.1802e-9 < 1.2e-8. The cap L¹ is arcsin ξ and the complement L² is log(2/ξ).
- **Stretch.** Strain ≤ S gives distance growth ≤ S·distance, by first variation along a minimizing geodesic. Over six traversals e^{.77·6τ} = 37.658 < 38, and the witness distance is 38(4.5e-8 + 1.2e-8/.77) = 2.302e-6 < 2.5e-6.
- **Longitude conversion.** 1/√(1−.38²) = 1.081 ≤ 1.2, so the longitude error is 2.76e-6 < 4.04e-6 and the signs persist.
- **Bracket distance.** 38(1.1·6e-6 + …) = 2.531e-4 < .00026.
- **Height windows at zeros.** θ = 0: (0.000414, 0.000966); θ = 1: (0.000344, 0.000896). Both lie inside (.00034, .001), with a tight but valid lower margin for θ = 1 (§3.4(b)).
- **Corroboration.** Independent bisection puts the zeros at z = 0.3733604835 and 0.3730323831, with height residuals −6.8955e-4 and +6.1995e-4.

**Theorem 7 checks.**
- **(cycle) telescoping.** BP_j = H₀MP_j = H₀P_{j+1}, and h is H₀-even, so the launch terms cancel cyclically. (lin) is the correct linearization.
- **Disjoint reversed orbit.** M^jB are orientation-reversing circle involutions, since BMB = M⁻¹, so each has exactly two fixed points. Avoiding the 2r points gives {P_j} ∩ {BP_k} = ∅, hence ΛG = r > 0 at the chosen action.
- **(gain).** ‖T‖ ≤ C(1+l)^{−3/2} and evaluation ≤ C(1+l)^{−1}, so T_l^*h_lm is ≤ C(1+l)^{−5/2}‖h_lm‖ on the annulus.
- **(mixed).** Integrating by parts in the turning radius *away* from the singular endpoint, d near a and a near d, keeps the differentiated endpoint outside the support and never differentiates f_lm(t,y). The per-mode cost (1+l)^{b+2}(1+l)^{−5/2} is summable against X_{b+5} because Σ(2l+1)(1+l)^{−11} < ∞.
- **Exhaustion.** Re Φ_{N_j}(g) ≥ (3/8 − 1/16 − 1/99)a₀N_j^{−j} > a₀N_j^{−j}/16 ≥ \|Φ_{N_j}(Lh)\| for h ∈ S_j. The future tail uses ‖χ²ΛG‖₁ = a₀ because ΛG > 0 on supp χ. 𝒢 is a vector space (S_j + S_j ⊂ S_{2j}), so L𝒢 is a subspace. Disjoint rectangles give infinite codimension.
- **Nonlinear part.** With 2β(p−m) > p, which requires β > ½, (quad) and (mixed) with b > p give (a₀/2 + o(1))N^{−p} ≤ o(N^{−p}), a contradiction.

**Prop 8 checks.**
- **Exact identity.** ΛShotDef(q₀+h) = D_q + h(P₀) − h(P_r) − ∫Σ[G_t(C_tP_j) − G_t(C_tBP_j)] with G_t = v(e)·∇q′ (re-derived). It vanishes on closed chains for any shot, by (shoot) and telescoping.
- **Expansion.** The integral term equals F_qh + O(a_*²) via (quad), with point evaluation X₄ → L².
- **(necessary).** It follows by Cauchy–Schwarz together with the Lipschitz endpoint term.
- **O(N⁻⁴) bound.** Four integrations by parts cost (1+l)⁶(1+l)^{−5/2} per mode, and Σ(2l+1)(1+l)^{−3} < ∞ against X₅.

### 2c. CAP certifier verdict (`fixed_angle/verify/certify.py`, `bridge.py`)

| Check | Paper | Code | Verdict |
|---|---|---|---|
| Index shift and product | zero mode at 14, product at 28 | arrays of length 29, `j=(L+m)//2`, `res=ut.left_shift(L//2)+up*vz-uz*vp` | correct |
| Bracket sign | ℰ = ∂_t + {Q, ℋ}, {f,h} = f_φh_z − f_zh_φ | `+up*vz-uz*vp` | correct. Both signs tested: the flipped sign gives RMS 0.33/0.16 in my code (§3.2) |
| Conjugate fill, zonal | conjugates at m < 0; zonal imaginary parts 0 | `a[j]=a[L-j].conjugate()`; zonal Im asserted 0 | correct |
| Quadrature exactness | z-degree ≤ 112, t-degree ≤ 92 | 57 × 47 Gauss–Legendre via `legendre_p_root`; division by 4 | correct (113 ≥ 112, 93 ≥ 92). Independently replaced by 60 × 50 × 120 pointwise: identical numbers |
| Gradient constant | √(d_m(2l+1)L_l/2)·a | same | correct |
| Strain | √(d_m(2l+1)L_l(L_l−1))·a; degree-2 term 4√(15/8)\|a\| (trace-free Hessian) | same | correct and conservative: grid strain 0.5458 vs bound 0.7659 |
| Degree-2 sup | 257 points plus Markov Σk²\|a_k\|/256 | same | correct |
| Path joins and reflection order | forward, H_α at 3, backward, H₀ at 0, ×3 | same (`phi=2π/3−phi` at the last part) | correct. Swapping the order gives a residual of 12.4 (control) |
| Taylor remainder | s^{17}/17!, m·r(1+r)^{m−1} | same | correct |
| Metric factor | 2(p_err + 3·z_err) for \|Z\| < .9 | same | correct |
| Affine cross term | sign −θ(1−θ), squared lower bound a − b²/c, c > 0 | `bridge.py` | correct; independent a, b, c agree to 12 digits |
| Error budget | e^{1.22τ}(…) with the max of θ(1−θ) = ¼; low − 2X > 2e-5 | `bridge.py` | correct. Margin 2.81487e-5 reproduced |
| Float contamination | decimal strings parsed directly into Arb | yes; floats only in discovery scripts | correct |
| Outward rounding | ball arithmetic throughout; `abs_upper` exact | yes | correct |
| NaN / assert-only guards | strict tests via `assert` | 37 asserts in `certify.py`, 8 in `bridge.py`; `certify.py` l.13–14 `if not __debug__: raise RuntimeError("checks must be enabled")` | correct. `bridge.py` executes `certify.py` via `runpy`, so it is covered. Verified: a `-O` run raises (§3.6). NaN balls make Arb comparisons false, so `assert x < bound` fails safe |
| `max()` on balls | — | l.230 `assert max(delta)<R('1e-32')` | robustness nit (m2): balls here are disjoint (2.4e-34 vs 2.8e-33), so the outcome is decided. Prefer `all(d<…)` |
| Paper/code mismatch | JSON `initial` has an extra (5,0) row | exact zeros | benign (m4): the paper says "zero elsewhere" |

**CAP verdict: sound.** The certificate is reproducible byte for byte from a copy (§3.6), and every claimed bound is reproduced by independent code (§3.1–3.3).

---

## 3. Independent computational and interval spot-checks (verbatim)

All scripts are in `scratch/`. None imports or copies `certify.py` or `bridge.py`, except the explicitly labeled re-execution in `scratch/rerun/`.

| Script | What it does |
|---|---|
| `ind_common.py` | Paper conventions only: exact Legendre and Y_lm polynomials (validated against SymPy for (2,2), (4,2), (6,6), (28,28), (27,4): identical and unit norm), exact field (6), the paper table |
| `pop_arb.py` | Arb checks (i)–(iii) and the tube margin |
| `pop_float.py` | Float64 cross-check and sign-flip control |
| `path_float.py` | Independent ODE for M³, witness defects, grid sanity, negative controls |
| `cap_and_arith.py` | Lemma 3 numerics, part 2 arithmetic, α-sensitivity, endpoint phase |
| `sympy_radial.py`, `sympy_opid_numeric.py` | radial_range algebra |
| `rerun/rerun.sh` | Re-execution of a certifier copy plus mutation tests |

### 3.1 `pop_arb.py` at 128 bits (verbatim `scratch/pop_arb_128.log`)

```
prec bits 128
  extra JSON initial row (5, 0) ('0.00000000000000', '0.00000000000000') (exact zero; consistent with 'zero elsewhere')
initial table strings in JSON == paper table for theta = 0
  extra JSON initial row (5, 0) ('0.00000000000000', '0.00000000000000') (exact zero; consistent with 'zero elsewhere')
initial table strings in JSON == paper table for theta = 1
(i) data theta=0: ||Q_1(0)-U_1|| = 1.5650e-17  ||Q_2(0)-U_2|| = 5.2669e-17  upper [1.56e-17 +/- 5.00e-20], [5.27e-17 +/- 3.08e-20]
    NEG CONTROL wrong table theta=1: 0.00042717, 5.2669e-17
(i) second theta=1: ||Q_1(0)-U_1|| = 9.4373e-17  ||Q_2(0)-U_2|| = 1.3606e-17  upper [9.44e-17 +/- 2.75e-20], [1.36e-17 +/- 5.68e-21]
    NEG CONTROL wrong table theta=0: 0.00042717, 1.3606e-17
(iii) a=1.75941815301e-8 b=9.44040486734e-10 c=2.17286468312e-7
      b/c = [0.004344681443 +/- 1.92e-13] ; sqrt(a-b^2/c) = [0.000132627598843033 +/- 2.53e-19] ; sqrt(min on [0,1]) = [0.000132627598843033 +/- 2.53e-19]
      endpoint defects: theta=0 0.0001326430606, theta=1 0.0004826930379
      CONTROL target alpha=pi/4: theta=0 defect 0.11178094
      CONTROL target alpha=0 (H_0): theta=0 defect 0.19360645
      CONTROL target alpha=pi/3+1e-3: theta=0 defect 0.00046642837
      POSITIVE CONTROL t=0 H_0-defect (launch is H_0-even) = 1.2504e-17; t=0 H_alpha defect = 0.22911810
      [0.0s]
(ii) data: RMS E_1 = [3.28644e-15 +/- 1.39e-21]  RMS E_2 = [8.90799e-15 +/- 9.50e-22]   [1.8s]
(ii) second: RMS E_1 = [5.40549e-15 +/- 4.26e-21]  RMS E_2 = [4.35484e-15 +/- 3.97e-21]   [3.5s]
(ii) cross: RMS N_1(Q0-Q1) = [1.95699e-7 +/- 4.15e-13]  RMS N_2(Q0-Q1) = [1.27220e-12 +/- 4.82e-18]   [4.9s]
      tube [paper F]: X(tau) <= [5.2241634e-5 +/- 3.91e-13]  low-2X = [2.8144330e-5 +/- 6.23e-14]  (> 2e-5 + 1e-6 ? True)
      tube [own RMS, +1.28e-15 comp-1 velocity]: X(tau) <= [5.2239429e-5 +/- 4.99e-13]  low-2X = [2.8148740e-5 +/- 1.54e-13]  (> 2e-5 + 1e-6 ? True)
ALL INDEPENDENT POPULATION CHECKS PASSED [4.9s]
```

The 200-bit rerun (`scratch/pop_arb_200.log`) prints identical enclosures. The displayed radii include the 6-digit display rounding, and all strict comparisons are Arb ball comparisons.

**Comparison with the shipped certificate.**

| Quantity | Certificate value(s) | Source |
|---|---|---|
| Initial L² | 1.56500e-17, 5.26693e-17, 9.43725e-17, 1.36057e-17 | check logs |
| Residuals | 3.28644e-15, 8.90799e-15, 5.40549e-15, 4.35484e-15 | check logs |
| Cross terms | 1.95699e-07, 1.27220e-12 | bridge log |
| Affine lower bound | 0.000132627598843032747… | bridge log |
| Stationary coefficient | 0.00434468144319… | bridge log |
| Tube margin | 2.81487e-05 | bridge log |

All agree.

**What the controls show.**
- The wrong table is rejected at 4.3e-4.
- The H₀-defect of the H₀-even launch vanishes to 1.25e-17 (positive control), confirming the 8Σ[Im(e^{imα}c)]² formula.
- Wrong targets give defects of order 0.1.

### 3.2 `pop_float.py` (float64, same grid; verbatim)

```
data float64 RMS residual E_1,E_2: ['3.291e-15', '8.908e-15']
data   NEG CONTROL bracket sign flipped: ['3.310e-01', '1.620e-01']
second float64 RMS residual E_1,E_2: ['5.410e-15', '4.356e-15']
second   NEG CONTROL bracket sign flipped: ['3.310e-01', '1.620e-01']
```

### 3.3 `path_float.py` (independent ODE, witness defects, grid sanity; verbatim)

```
== data (theta=0)
  witness start 0.37335448: integrated speed defect 4.254e-12, joins+initial 8.737e-15, witness residuals (4.04937e-06, -6.87747e-04)
  witness start 0.37336648: integrated speed defect 4.221e-12, joins+initial 1.092e-14, witness residuals (-4.04462e-06, -6.91348e-04)
  own ODE start z=0.37335448: P-phi+2pi = 4.04937e-06 (paper 4.04937e-06); Z-z = -6.87747e-04 (paper -6.87747e-04)
  own ODE start z=0.37336648: P-phi+2pi = -4.04462e-06 (paper -4.04462e-06); Z-z = -6.91348e-04 (paper -6.91348e-04)
  zero of longitude residual at z = 0.3733604835 (z_theta 0.37336048); height residual there -6.89549e-04
  NEG CONTROLS (lower start):
    reflection order swapped  : (np.float64(12.408415395018405), np.float64(0.07988558708024246))
    bracket sign flipped      : (np.float64(0.3445498700511713), np.float64(-0.15834627435484852))
    wrong target alpha=pi/4   : (np.float64(1.755769951325835), np.float64(0.251070257627037))
    field 1/4 factor -> 1 (H_2 only, should not matter for H_1): (np.float64(4.049367030134476e-06), np.float64(-0.0006877474884559032))
    second-component field H_2 instead of H_1: (np.float64(-0.005948412930371738), np.float64(-0.00025116764331239994))
  grid sup|Q_i| 0.6685,1.3207 (<=3); sup|grad Q_i| 0.8352,1.3323 (<=1.28,1.48); even 0.5188,0.1274 (<=.55,.14); odd>=3 0.01308,0.00036 (<=.04,.002); strain H_1 0.5458 (<.77)
== second (theta=1)
  witness start 0.37302638: integrated speed defect 4.267e-12, joins+initial 9.021e-15, witness residuals (4.04898e-06, 6.21767e-04)
  witness start 0.37303838: integrated speed defect 4.229e-12, joins+initial 7.400e-15, witness residuals (-4.04487e-06, 6.18138e-04)
  own ODE start z=0.37302638: P-phi+2pi = 4.04898e-06 (paper 4.04898e-06); Z-z = 6.21767e-04 (paper 6.21767e-04)
  own ODE start z=0.37303838: P-phi+2pi = -4.04487e-06 (paper -4.04487e-06); Z-z = 6.18138e-04 (paper 6.18138e-04)
  zero of longitude residual at z = 0.3730323831 (z_theta 0.37303238); height residual there 6.19951e-04
  NEG CONTROLS (lower start):
    reflection order swapped  : (np.float64(12.408102058077091), np.float64(0.08109013100342649))
    bracket sign flipped      : (np.float64(0.343929263164819), np.float64(-0.16028382315201853))
    wrong target alpha=pi/4   : (np.float64(1.755760122139864), np.float64(0.2516769730929548))
    field 1/4 factor -> 1 (H_2 only, should not matter for H_1): (np.float64(4.048976141923788e-06), np.float64(0.0006217668792611875))
    second-component field H_2 instead of H_1: (np.float64(-0.005957786542809096), np.float64(-0.00024716503026805947))
  grid sup|Q_i| 0.6685,1.3207 (<=3); sup|grad Q_i| 0.8313,1.3323 (<=1.28,1.48); even 0.5126,0.1274 (<=.55,.14); odd>=3 0.01297,0.00036 (<=.04,.002); strain H_1 0.5458 (<.77)
max over z in [.34,.41], phi, theta in {0,1} of d_z U_1^theta = -0.44668 (paper: < -.4)
```

Notes on the controls:
- The "1/4 → 1" line is a deliberate *null* control. It changes only ℋ₂, which the first-patch paths never see, and the output is unchanged, confirming that the paths use ℋ₁ alone.
- The grid values are float64 sanity checks, not enclosures. They sit comfortably inside every certified bound.

### 3.4 `cap_and_arith.py` (verbatim, abridged to the decisive lines)

```
    rho=1.0 psi=0.0010: sin(psi)*|grad| = 0.31831
    rho=1.0 psi=0.1000: sin(psi)*|grad| = 0.31528
    rho=1.0 psi=1.0000: sin(psi)*|grad| = 0.15710
    rho=1.0 psi=3.1406: sin(psi)*|grad| = 0.31831
(a) max over sweep of sin(psi)*|kernel gradient| = 0.3183 at (rho,psi)=(1.0, 3.1405926535897932)  (Lemma bound 6)
    series sum rho^l p_l^2 P_l = 1.0385976690 ; expectation form = 1.0385976690
    s=0.001: MC Pr(1-|Y|<=s)=0.00061  (2arccos(1-s)/pi)^2=0.00081  <= s
    s=0.1: MC Pr(1-|Y|<=s)=0.06545  (2arccos(1-s)/pi)^2=0.08245  <= s
(b) X(tau) at X0=1e-12: 2.8259e-12 (<2.83e-12); v* = 4.1802e-09 (<1.2e-8); stretch e^(.77*6tau) = 37.658 (<38)
    witness distance 38(4.5e-8+1.2e-8/.77) = 2.3022e-06 (<2.5e-6); longitude error 1.2*that = 2.763e-06 (< 4.04e-6 witness margin)
    1/sqrt(1-.38^2) = 1.0811 (<=1.2); bracket path distance 2.5310e-04 (<.00026)
    theta=0: zero height residual in (-0.000966,-0.000414); |.| in (0.000414,0.000966) within (.00034,.001)? True
    theta=1: zero height residual in (0.000344,0.000896); |.| in (0.000344,0.000896) within (.00034,.001)? True
    part 1: X(tau) <= 5.224163e-05 (<5.23e-5);  .000132 - 2X = 2.7517e-05 (paper uses 1.3262e-4 enclosure)
(c) theta=0: defect(pi/3) = 1.326431e-04; min over alpha near pi/3: 1.326431e-04 at alpha-pi/3 = -8.7587e-08
    defect(pi/3-2e-04) = 1.5995e-04
    defect(pi/3+2e-04) = 1.5999e-04
    defect(pi/3+1e-03) = 4.6643e-04
    quadosc check N=50: (0.1789908169 - 0.1754467952j) vs closed form (0.1789908169 - 0.1754467952j)
(d) N=50: ... rel diff 0.01
(d) N=200: ... rel diff 0.0025
(d) N=1000: ... rel diff 0.0005
```

**What (c) shows.** The terminal defect of the θ = 0 witness is minimized over the reflection angle at α − π/3 ≈ −9e-8, and the value there is the same 1.3264e-4. The obstruction is therefore **not** an angle mismatch that a nearby plane could absorb. This is useful context for the "fixed angle" scope, though it is not a theorem about nearby angles.

A note on (d): my first version used a non-oscillatory `mp.quad`, which was inaccurate at large N. It was replaced by the exact Γ(½)(1+iN)^{−1/2} plus a `quadosc` cross-check. This was my tooling error, not a paper issue.

### 3.5 SymPy checks for `radial_range` (verbatim `scratch/sympy_radial.log`, abridged)

```
[F,Psi]_j = 2*lambda*z*(x - y)*(x + y)*(z - 1)*(z + 1)/j
sin4 coefficient of -avg(GDB): 6*b*lambda*x*y*z*(x - y)*(x + y)*(z - 1)**2*(z + 1)**2/j**3
at z=1/sqrt3: 8*sqrt(3)/9 * lam b x y (x^2-y^2)/j^3 ;  h'(1/sqrt3) = 0
sqrt(1-2^-5)/20 = 0.049212549
successive ratio (l+2)p_{l+2}^2(2l+1)/((2l+5) l p_l^2) = (l + 1)**2*(2*l + 1)/(l*(l + 2)*(2*l + 5)) ; at l=4: 75/104
sqrt6/(20 w*) = 2.4886841
growth coefficients 1.16681, 1.13897
PASS Y_s - b dphi F = 0
PASS d_s Psi = F
PASS B_s = -[Y,F]_j  (drift, first)
PASS [F,Psi]_j zonal
PASS [F,Psi]_j time-independent
PASS -avg(GD) f = lam(x^2-y^2)h'/(2j^2) f_phi   ... (3 test functions; see note)
PASS [D,G] f constant in time, = 2*target   ... (3 test functions; see note)
PASS h' = -2 + 6 z^2
PASS h'' = 12 z
PASS DB = -2 lam b x y h' g (x S+ - y S-) cos(2 om s)/j^2
PASS order-4 sine of -avg(GDB) = lam b x y (x^2-y^2) h'' g^2/(2 j^3)  (localforce)
PASS NEG CONTROL: sign-flipped average does NOT match localforce
PASS avg_phi (xC+ - yC-)^2 = (x^2+y^2-2xy cos 2 om s)/2
PASS trace identity P_z E' - (tr-2) = -(det-1)
PASS two-point degree-2 speed sqrt(1-2^-5)/20 > 0.049
PASS l p_l^2/(2l+1) <= 1/16 for even 4<=l<=200, equality at l=4, decreasing
PASS fixed_angle: sqrt6/(20 w*) < 2.49
PASS diagonal multiplier gradient max at l=2
PASS both growth coefficients < 1.2
PASS Lemma central: eigenvalues +-sqrt(31/32)/20 at a*=1
PASS normalized overlap at radii 1,2 (l=2) = 2^{-5/2}
PASS matrix (6) entries from Green kernel, j-ratio 4, c=(1,8)
PASS tanh maps |Im w|<pi/4 into unit disk (spot points)
ALL SYMPY CHECKS PASSED
```

**Disclosure.** In the first run (`scratch/sympy_radial_firstrun_simplify_false_negatives.log`), `sympy.simplify` returned FAIL for the operator identities on two multi-angle test functions. I did not accept either outcome on trust. `scratch/sympy_opid_numeric.py` evaluates both sides exactly at random rational points, with an exact 64-node trapezoid period average in s, and found all differences 0 to 40 digits. The sign-flipped control is off by O(1). Verbatim:

```
f=z**3*cos(3*phi) + z*sin(phi): |-avg(GD)f - target| 0.00e-171 ; |[D,G]f/2 - target| 0.00e-172 ; time-shift change of [D,G]f 0.00e-170 ; NEG +avg(GD)f vs target 7.05e+0
f=z**5*sin(6*phi): |-avg(GD)f - target| 0.00e-172 ; |[D,G]f/2 - target| 0.00e-170 ; time-shift change of [D,G]f 0.00e-170 ; NEG +avg(GD)f vs target 7.90e-2
f=z**2*cos(2*phi) + z*(1 - z**2)*sin(4*phi): |-avg(GD)f - target| 0.00e-169 ; |[D,G]f/2 - target| 0.00e-171 ; time-shift change of [D,G]f 0.00e-170 ; NEG +avg(GD)f vs target 5.19e-1
```

The identity is in any case exact by Jacobi, [R_F, R_Ψ] = R_{[Ψ,F]}, together with the zero mean of d(𝒢²)/ds. The FAILs were tooling false negatives, not a paper issue.

### 3.6 Re-execution of the shipped certifier from a copy, plus mutation tests (`scratch/rerun/`)

`certify.py`, `bridge.py`, `data/` and `second/` were copied into `scratch/rerun/` and run there with `PYTHONOPTIMIZE=0 -W error`, so nothing was written under `fixed_angle/`. The logs were compared with `cmp` against the shipped logs. The mutations are further copies. Verbatim `scratch/rerun/rerun.log`:

```
certify NEG=0 bits=172 exit=0
  identical to shipped check-172.log
certify NEG=1 bits=172 exit=0
  identical to shipped check-neg-172.log
bridge bits=172 exit=0
  identical to shipped bridge-172.log
certify NEG=0 bits=244 exit=0
  identical to shipped check-244.log
certify NEG=1 bits=244 exit=0
  identical to shipped check-neg-244.log
bridge bits=244 exit=0
  identical to shipped bridge-244.log
1
MUT bracket sign: exit=1 (nonzero expected)
population 1 space-time L2 residual 3.31015e-01
population 2 space-time L2 residual 1.62025e-01
    assert all(a<R('1e-28') for a in total)
AssertionError
MUT bracket sign under -O: exit=1
    raise RuntimeError("checks must be enabled")
RuntimeError: checks must be enabled
1
MUT reflection angle: exit=1 (nonzero expected)
reference 0.37335448 lifted angle 4.04937e-06 height -6.87747e-04 speed and jump bound 1.57080e+00
reference 0.37336648 lifted angle -4.04462e-06 height -6.91348e-04 speed and jump bound 1.57080e+00
AssertionError
tampered mode 5 4 coef 3 comp 0 1.93603651731003098e-06 -> 1.93613651731003078e-06
MUT tampered witness (+1e-10): exit=1 (nonzero expected)
AssertionError
sh rerun.sh  282.31s user 3.62s system 99% cpu 4:47.32 total
exit=0
```

Interpretation:

| Run | Result |
|---|---|
| Re-execution | All six shipped logs reproduced byte for byte at 172 and 244 bits |
| Bracket sign flipped | Rejected by the residual test (`certify.py` l.249); the flipped-sign residuals 0.331/0.162 coincide with my independent float control in §3.2 |
| The same mutation under `-O` | Refused by the `__debug__` guard |
| Reflection 2π/3 → π/2 | Rejected by the path speed-and-jump test (l.275): the jump bound becomes 1.5708 |
| One Chebyshev coefficient tampered by 10⁻¹⁰ | Rejected at the initial-error test (l.230) |

The certificate's strict tests are therefore live, not vacuous.

---

## 4. Categorized findings

### 4.1 Fatal / CAP-invalidating bugs

**None.** I found no fatal gap in either paper and no defect that invalidates any certified inequality. Every certified number was reproduced by independent code, and all controls behave correctly.

### 4.2 Repairable gaps

**None found.** Every argument the prompt singled out for attack closes as written; see §2.

### 4.3 Minor slips and robustness nits (none load-bearing)

- **m1 (fixed_angle, cosmetic bookkeeping, l.606).** F(θ) in (prop) lists the component-2 velocity allowance 1.48·10⁻¹⁵/w but omits the component-1 term 1.28·10⁻¹⁵, which arises because the maximum of the two weighted components is bounded by their sum. The omission is absorbed: with ζ ≤ 10⁻¹⁷ the true terms are ≤ 1.4e-16 ≪ 1.48e-15/w. The margin low − 2X(τ) is 2.814433e-5 with the paper's rounded constants (2·10⁻⁷, 2·10⁻¹²) and without the term. It is 2.814874e-5 with my enclosed RMS cross terms and the 1.28·10⁻¹⁵ term included (§3.1). Either way it is well above 2.1e-5. Fix: add "+1.28·10⁻¹⁵" to F(θ).
- **m2 (certify.py l.230, robustness).** `assert max(delta)<R('1e-32')` applies Python `max` to Arb balls, whose `>` is three-valued. Here the balls are disjoint (squares ≈ 2.4e-34 and 2.8e-33), so the outcome is decided. Fix: `assert all(d<R('1e-32') for d in delta)`. The use at l.96 is on exact `abs_upper()` values and is fine.
- **m3 (withdrawn during audit).** I suspected that the `assert`-only strict tests would be skipped under `python -O`. The mutation run in §3.6 shows that `certify.py` l.13–14 already refuses to run when `__debug__` is false, and that `bridge.py` inherits this through `runpy`. No issue.
- **m4 (paper/code convention, l.700–703).** The JSON `initial` arrays list an explicit (5,0) row of exact zeros that the paper table omits. This is consistent with "zero elsewhere"; one sentence in §6 would remove the surprise.
- **m5 (packet hygiene).** `fixed_angle/notes/inputs/chains.tex` (identical to `radial_range/notes/inputs/chains.tex`) still contains the unrepaired Hölder sentence of chains Lemma 6 (l.1027–1029: "(3−γ)p′<3"). The earlier reversals_chains audit corrected it to the 1-D shell Hölder (p > 3). Only the conclusion is used in both packets (§2b), so nothing breaks. A note in each HANDOFF would prevent a later reader from importing the slip.

### 4.4 Scope and honest limits (all already acknowledged by the authors unless marked †)

- **radial_range Thm 7** depends on three unrefereed project inputs, Forward XII Lemma 19, Forward XIII Theorem 14 *and its proof* and Forward XIV Thm 3/Prop 5, and in particular on re-running the Forward XIII block proof at radius aε. The paper states the check (l.1492–1514), and I confirmed it against the pinned `forward-xiii.tex`. Any future change to Forward XIII's proof must be re-propagated here. The result is a finite list: N visits with separation cε/√N and errors Cε e^{−c√N}. ε is not quantitative in N.
- **radial_range Thm 1** is a genericity (residual-set) statement. No individual stream is certified, and the two-point model does admit cancellation (STATUS).
- **radial_range Thm 5** treats only the fixed profile U₂ with all derivatives bounded and a neighborhood of size cη², with no uniformity over U₂.
- **radial_range numerics.** The six scripts in `radial_range/verify/` are illustrative. The paper uses no numerical input, and I did not re-run them because their `reproduce.sh` creates `recurrence/work/radial_range/`, which is outside my audit directory.
- **fixed_angle Thm 1** is a statement in the joint limit: D large, then R small, then patches narrow, then N ≥ N₀. No numerical N₀, patch width or radius is given. It is a single fixed angle α = π/3 and a single time τ = π/4. My §3.4(c) shows the defect cannot be lowered by moving α near π/3, but that is not a theorem.
- **† Table versus perturbative launch.** The certified table is a fitted launch, not the perturbative launch of radial_range Thm 6 at η = 1/√18. Its zonal dipoles (−0.383, +0.766 in u-units, c = (1,8), j-ratio 4) correspond to an effective stream ratio b₂ : b₁ ≈ −4 : 1, against −2a_* : 1 ≈ −2 : 1 for Lemma 2's stream. Its spin is nonzero unless the third-patch dipole (\|v\| < 42) is added. This is harmless for Theorem 1, which uses Lemma 2 only for the time unit. The paper says so in l.196–201, but STATUS's "Decision" sentence could be misread as excluding the Theorem 6 branch.
- **fixed_angle Thm 7** is conditional on the circle hypothesis and on joint smoothness in actions on a patch, which do not follow from a small residual (stated). It obstructs a *general* inverse; it does not exclude specially corrected shots, action-regular schemes or targets with extra compatibilities (stated).
- **fixed_angle Prop 8** gives a necessary inequality only. It has not been turned into an exclusion of the branch (stated).

---

## 5. SHA-256 integrity log (start and end) and impact on Rung 7

### 5.1 Start of audit: `scratch/sha_start.log`, 2026-12-17T03:47:02Z

`shasum -a 256 -c` gave **all 26 entries OK** for `radial_range/PACKAGE.sha256` and **all 41 entries OK** for `fixed_angle/PACKAGE.sha256`. Full per-file listing is in `scratch/sha_start.log`.

| Pinned file | SHA-256 |
|---|---|
| radial_range/PACKAGE.sha256 | 260199b7dff711e386ad038dd43065b43b13367cad18a439b1fa1fb6e1092142 |
| fixed_angle/PACKAGE.sha256 | f5f885eff61e46f5842a1a786d3377cbd5e35ae803ba961f3c9e18fff706581f |
| radial_range/paper/main.tex | 606ee2f4cca8eec8a11e0eab6d32abfd52d544751cdddb1997218eccdbf63335 |
| radial_range/STATUS.md | 6f5e6b1a7cc715c04543ccbcffbbe91a6f27387c782a0c15e93cccef0c5716f2 |
| fixed_angle/paper/main.tex | fdcf69d2e77dd7834f96a0eed14f9b1bb2dd585aed6af74375d7ee4b36f062e0 |
| fixed_angle/STATUS.md | e70d2a1476992060519776763ba987b5ffff669439a70af5a480ceafd86a3f3a |
| verify/data/paths.json | 9889e71288b78d1e05be6cffda2417b2451e2012602829dca7f00c02fa2a11b9 |
| verify/data/population.json | a1589f9c009c5b377bc1664abb10f0b59695fff5511f86d0401e135daafd20ff |
| verify/second/paths.json | fa6f485e0a2a624bbeff291fa371b6cfffb04a7150d1487539352cdd26ad48ce |
| verify/second/population.json | 8e2c4075ffffb36dffa956bf6303cc9e00496d67bc86492983875a9a41793e11 |

### 5.2 End of audit: `scratch/sha_end.log`

Timestamp 2026-12-17T04:37:49Z.

| Check | Result |
|---|---|
| `shasum -a 256 -c PACKAGE.sha256` | **26/26 OK** (`radial_range`, exit 0) and **41/41 OK** (`fixed_angle`, exit 0) |
| `fixed_angle/verify/SHA256SUMS` | 0 non-OK lines |
| `diff` of the per-entry OK lists, start vs end | identical (67 entries) |
| `diff` of the 10 manifest and key-file digests, start vs end | identical (table in §5.1) |
| `find radial_range fixed_angle -newer scratch/sha_start.log` | **no files** |
| `find … -name __pycache__` | none |
| git | HEAD `18a647b` unchanged; `git status --porcelain` shows the same four untracked top-level entries as at start (`recurrence/` included). This audit only added files inside its own untracked directory. |

**Conclusion: no audited file, witness, log, manifest or git state was modified during the audit.**

### 5.3 Impact on Rung 7

Rung 7, as recorded in the packets' STATUS files, needs one classical star with a positive force separation, modulo fresh rigid motions, on arbitrarily late pairs of observations, inside a common all-time support box. An exact second time reflection plus a genuine change of force shape would suffice.

- **radial_range.** It sharpens the reflection route on both sides. It proves:
  - the chains (45) correction is generically impossible (Thm 1);
  - a persistent fourth-order obstruction at the rational plane π/4 (Thm 5);
  - exponentially accurate detuned returns (Thm 6);
  - for each N, a genuine physical solution with N separated force changes and exponentially small return errors (Thm 7).

  Thm 7 is the strongest physical statement in the pair, but it is a *finite* list whose amplitude and separation shrink with N. **It does not settle Rung 7**, as STATUS says.
- **fixed_angle.** It removes one explicit candidate. For the certified table family at α = π/3, under the stated input closeness and in the narrow-patch limit, the exact second reflection fails with a quantified defect > 2·10⁻⁵ (CAP verified; independently recomputed here). Thm 7 shows a general linear or ½⁺-Hölder nonlinear correction scheme cannot work in angular Gevrey classes at an exact shot with a circle family. These are **negative results about one route**. They do not exclude other branches, other angles or specially corrected shots, and they give no damping theorem.
- **Net.** After this audit both packets can be cited at their stated strength, with the caveats in §4.4. Neither moves Rung 7 to a resolution in either direction. **Rung 7 remains open.**

Research-handoff note (per CLAUDE.md): this audit is a meaningful verification milestone for both packets. However, `research-handoff/registry.json` has no lane for this project: none of its 184 lanes mentions Landau damping, `nonlinear_3d_damping`, `radial_range` or `fixed_angle`. The CLAUDE.md handoff rule therefore does not apply. The audit prompt also forbade registry edits. No handoff or registry file was touched. If a lane is added later, the owner may record "independent audit 2026-12-16: radial_range holds (Thm 7 conditional on Forward XII–XIV); fixed_angle analytic and CAP hold; minor items m1, m2, m4, m5 (m3 withdrawn)".
