# Independent blind adversarial audit: Track B all-time package

**Object.** `recurrence/track_b_alltime/`: "Oscillations and recoil of a Lane–Emden star" (19 pp., `paper/main.tex` 1431 lines, `verify/`).
**Date.** 17 December 2026.
**Auditor.** Claude Opus 5.5 in Claude Code. This audit is cross-model with respect to the package author.
**Protocol.**
- Blind first: I read `paper/main.tex` line by line and made my own derivations, independent numerics and counterexample searches.
- I read STATUS.md, HANDOFF.md, verify/AUDIT.md, milestone.json and verify/replay.log only after that phase was finished (§6).
- The source package was never written to. All replay, mutation and independent code ran under this directory: `scratch/snapshot/` is a `cp -Rp` copy, and `scratch/indep/` and `scratch/mutations/` hold my code.
- No git, registry, network push or external reviewer was used. One read-only web fetch of the public arXiv text of LMR (arXiv:1007.4095) checked the external hypotheses (§3.2).

---

## 1. Integrity: start and end SHA-256

| Object | Pinned digest | Start (16:22:31Z) | End (16:44:06Z) | Final, after writing this report (16:57:13Z) |
|---|---|---|---|---|
| `PACKAGE.sha256` | `8397a34023b073cca6797516d6aea6be81b1108eef13171ed18941b4e88ea675` | match | match | match |
| `paper/main.tex` | `e0a16aa700852deb8069e5ad52216fcd0fe86c5a7dcbbf8f76d1e43f7e74d578` | match | match | match |
| `paper/main.pdf` | `dd2e2e5de122729400226643707ed38cc01668c955913e4d4ac6739b097a4155` | match | match | match |
| `shasum -a 256 -c PACKAGE.sha256` | 20 entries | **20/20 OK** | **20/20 OK** | **20/20 OK** |

- All times are UTC on 2026-12-17. Logs are in `scratch/sha_start.log` and `scratch/sha_end.log`; the latter holds both end passes.
- `find track_b_alltime -newer sha_start.log` returns nothing, so no target file changed during the audit.
- The snapshot still verifies 20/20 against the same manifest, so it is byte-identical to the target.
- **Isolation scan.** A `find -newer sha_start.log` scan over `nonlinear_3d_damping/` found files modified during the audit window outside this directory:
  - `recurrence/mode_stability_all_degrees/*` and `recurrence/fable_existence/phase2`;
  - a `.git/fsmonitor--daemon` cookie.
- None of these was written by this audit, and nothing inside `track_b_alltime/` changed. They come from other concurrent sessions or processes on the machine. This audit ran no git command.

---

## 2. Verdict table (result by result)

**Categories.** F = Fatal; SG = Substantial Gap; LR = Locally Repairable Gap; FS = Formula/Sign Slip; ES = Exposition/Scope.
The "worst issue" column gives the most serious category found for that item. "—" means nothing beyond style.

| # | Result | Location in `main.tex` | Verdict | Worst issue | Short reason |
|---|---|---|---|---|---|
| 1 | (cent) local center, LMR proximity, \|a'\|=O(δ²) | L165–186, eq.(6) | **Holds** | ES | Root by contraction near the LMR shift. a' = O(δ²) because only \|x\|>R₁ survives after subtracting total momentum, and there E−e₀ ≥ c(1+\|v\|²). |
| 2 | (cons) conservation identity | L188–194, eq.(7) | **Holds** | — | Re-derived from energy, mass and the k-power Casimir with Q'(f_*)=(e₀−E)_+. |
| 3 | Lemma 2.1 (compactness at cost scale, lsc) | L196–228, eq.(8) | **Holds** | ES | The off-B decay uses k>1 explicitly: ∫_K\|g\| ≲ d^{(k−1)/(k+1)}. The tail interpolation exponents 7/12 and 5/12 and d^{5/3} in L^{6/5} were checked. |
| 4 | (lmr), (dual) projected Hessian gap | L230–259, eqs.(9)–(10) | **Holds given LMR** | ES | External input: LMR Prop 3.6 / (3.29). The transfer from LMR's slice to ⟨Δh,b⟩=0 is one sentence; a repair is in §3.2. The 4π normalisation is consistent with LMR's Δφ=ρ. |
| 5 | Uniform cost estimate D(F)+‖U−U_*‖² ≤ Cδ² for all t | L249–259 | **Holds** | — | Contradiction at d=√D ≫ δ. Casimirs give Π_E q=0; then (cons) and (lsc) force ‖Kq‖²=2 and ‖q‖²≤2, which contradicts (dual). |
| 6 | Cor 2.2 (price) and exhaustion ⇒ o(δ) | L261–276, eq.(11) | **Holds** | — | |
| 7 | Lemma 3.1 (free flow: no nonzero eigenfrequency; Π = (E,L)-average) | L284–352 | **Holds** | LR | Analyticity and connectivity on crossing orbits are only asserted. They are true; a repair is in §3.3. |
| 8 | Linearized group L, space 𝒴, unitarity, trivial kernel | L354–376 | **Holds** | ES | Uniqueness of the interior distributional solution is sketched in one line. It is correct because the free flow preserves B. |
| 9 | Static response (12): infinitely many static solutions q_st | L378–397, eq.(12) | **Holds** | — | K q_st = V and L q_st = 0 verified. A non-zero A(E) ≥ 0 gives V ≠ 0. |
| 10 | **Prop 3.2 (uniform compact observation / operator-norm RAGE)** | L399–420, eq.(13) | **True** | ES | A correct proof of a classical result (operator-norm RAGE for compact observations). It is **not used** in the proof of Thm 1.1. It should cite the classical literature. Confirmed numerically (§4.1). |
| 11 | Nearly radial packets: field bound h(1+\|log h\|)^{1/3} | L428–466 | **Holds** | ES | Illustrative only. |
| 12 | Weak equation (14), Lipschitz invariant pairings | L470–485, eq.(14) | **Holds** | — | ∫f_*∇P = 0 and DP = 0, so d/dt∫GP = O(δ). |
| 13 | **Lemma 4.1 (sampling laws; invariance; graph)** and variance formula | L500–547 | **Holds** | LR | Measurable disintegration and the graph identification are compressed but standard. The trace-class covariance argument is complete. |
| 14 | Weak-forcing paragraph and **cos(√δ t) q_st obstruction** | L549–562 | **Correct counterexample** | — | It shows that the uniform-in-slow-time convergence of invariant pairings is necessary. Genuine VP launches satisfy that condition by row 12. |
| 15 | **Lemma 4.2 (signed correlation)** | L571–592 | **Holds** | — | D H_N = C_N B_P with a bounded real self-adjoint H_N. Valid inside degenerate eigenspaces; finite-dimensional test in §4.2. |
| 16 | Slow equation (15) | L594–605, eq.(15) | **Holds** | — | |
| 17 | §4.2 zero initial projection ⇒ V ≡ 0 (DiPerna–Lions on S²) | L607–646 | **Holds** | LR | The formula Π{P,JV} = −J⁻¹∇P·(n×∇H) was re-derived. The a.e.-sphere claim H ∈ L²_τH²(S²) is compressed. |
| 18 | **Thm 1.1 (field variance), no late support ceiling** | L85–108, eq.(2) | **Holds** | ES | Assembled from rows 1–17. It depends on LMR Thm 1.2 and Prop 3.6. |
| 19 | **Cor 4.3** (arbitrarily late and long windows) | L648–682 | **Holds** | — | The invariant law of r forces E r = 0. T is compact on unweighted L²(B). |
| 20 | Unweighted variant (Hilbert–Schmidt intertwiner) | L684–711 | **Holds** | — | A clean argument. The kernel of a non-zero ν must be an eigenvector. |
| 21 | **Thm 1.2(1)** o(√ε) on \|t\| ≤ S/√ε (§5 tag argument) | L110–119, eq.(3); L714–765 | **Holds** | ES | The price of the tagged exterior population is conserved to o(1) in slow time. The statement is in the translated frame (fixed frame only under inversion symmetry), as written. |
| 22 | Spectral test (17) | L767–784, eq.(17) | **Holds** | — | |
| 23 | Radial criterion (18): gap mode ⇔ b_* > 1 | L786–818, eq.(18) | **Holds** | — | B₀[h] ≈ 0.552 < ‖h‖² ≈ 1.051, consistent with (lmr). |
| 24 | (19) 2ω₀ > Ω₋ | L820–850, eq.(19) | **Holds** | — | Re-derived in full (§3.6). |
| 25 | **§7 CAP: radial gap mode for k ∈ (1,1+10⁻¹⁰] ∪ [1.01,1.01+10⁻¹⁰]; 2ω₀ in band** | L852–984, `verify/tables.py`, `gap.cpp`, `certify.sh` | **Holds (computer-assisted)** | ES | Rigorous modulo the stated trust base (Arb, compiler, enclosure argument), which I re-derived. gap.cpp trusts the tables. Some load-bearing guards are `assert`s. The k-windows are tiny. See §4.3–4.5. |
| 26 | **Thm 1.2(2)** spectral part, eq.(4) | L120–127 | **Holds** | ES | It follows from rows 23–25. 2ω₀ < 4π/P < 2/√3 = Ω_max. |
| 27 | **Thm 1.2(2)** persistence (5), both launch families | L127–137; L986–1089, eq.(20) | **Holds** | LR | Demodulated pairing, Jensen and the compactness minimum all check. The flow-derivative polynomial bound and the n>5/2 regularity paragraph (L1004–1021) are compressed. |
| 28 | **Prop 8.1** (conditional uniform waveform on [0,S/δ]) | L1092–1152 | **Holds as a conditional** | ES (scope) | Gronwall on d = ½−2\|b\|², with b(0)=½ and d(0)=0. Its hypothesis (no radial eigenfrequency at 2ω₀) is **unproved**, as the paper says. |
| 29 | Lemma 9.1 (large set of expanding labels) | L1161–1241, eq.(21) | **Holds** | — | Z ≤ \|v−v'\|+Z/4 ⇒ separation ≥ (2/3)(L+t)\|v−v'\|. The budgets are ∫(L+t)^{−3/2} + ∫(L+t)^{−5/4} = O(L^{−1/2}+L^{−1/4}). |
| 30 | **Thm 1.3 (recoil)** | L147–156; L1243–1306 | **Holds** | ES | Price bookkeeping: C₀ ≤ m(d_*+Cη)+o(m), the good-cloud price is ≥ (1−η)m(d_*−Cη), so the remaining exterior matter is Cηm. This gives sup\|Ma'+me\| ≤ Cηm. |
| 31 | **Prop 10.1** c/[δ(1+\|log δ\|)^{3/4}] | L1319–1393, eq.(22) | **Holds** | — | The trace bound C√(hL_d) with h = c₀L_d^{−1/2} gives δT L_d^{3/4} and δ L_d^{1/4}. |

**Totals.** Fatal **0**. Substantial Gap **0**. Locally Repairable **4** (rows 7, 13, 17, 27). Formula/Sign Slip **0 found**. Exposition/Scope as noted, including the assert-only guards in gap.cpp (§4.5).

---

## 3. Detailed proofs, counterexample analysis and repairs

### 3.1 Attack 1: Prop 3.2 and Theorem 1.1

**Prop 3.2 is true.** My independent proof:

- Let F be finite rank and positive. Conjugation α_s(X) = S(−s)XS(s) is a unitary group on the Hilbert–Schmidt class. The von Neumann mean ergodic theorem gives HS-norm, hence operator-norm, convergence of (1/T)∫₀ᵀ α_s(F)ds to E(F), the HS-orthogonal projection of F onto the commutant.
- A Hilbert–Schmidt X that commutes with S kills H_c. The eigenspaces of \|X\| for positive eigenvalues are finite-dimensional and S-invariant, so they consist of eigenvectors of S.
- On H_pp, X is block diagonal and S acts as a scalar on each block. So the fixed space is {Σ_ω P_ω X P_ω}, and E is the pinching X ↦ Σ_ω P_ω X P_ω.
- Averaging and pinching are both operator-norm contractions. Approximating K*K in norm by finite-rank F_m therefore transfers convergence to compact K*K, and Σ P_ω K*K P_ω converges in norm.
- This is a standard fact: the operator-norm, compact-observation form of the RAGE/mean-ergodic circle of results (cf. the RAGE theorem in Cycon–Froese–Kirsch–Simon, *Schrödinger Operators*, Ch. 5). The paper should present it as known, with a reference, rather than as a new resolution.
- The numerical check is in §4.1.

**Prop 3.2 is not load-bearing for Thm 1.1.** The variance formula (2) is proved through the invariant sampling law of r, at L536–547:

- The mean E r is a fixed vector of a unitary group whose kernel on 𝒴 is trivial (L372–374), so it vanishes.
- The second-moment operator Σ = E[r⊗r*] is positive, trace class and commutes with S(t). Its positive eigenspaces are finite-dimensional and invariant, so r ∈ H_pp almost surely.
- The cross terms vanish: E(KP_ωr, KP_ω'r) = tr(K*K P_ω' Σ P_ω) = 0 for ω ≠ ω'.
- The left side of (2) is a bounded continuous observation on the compact sample space, because the field values are norm-compact by Lemma 2.1.

So even a defective Prop 3.2 would not break Thm 1.1. It is not defective.

**Searching for a counterexample to "variance = point spectrum, no late support ceiling":**

- *Slowly drifting static part (the cos(√δ t) q_st scenario).*
  - Take q_st from (12) with mass zero (L393–397). The forced linear sequence q_n(t) = cos(√δ_n t) q_st has residual −√δ sin(·) q_st = o(1) in norm.
  - In slow time τ = δt the phase is τ/√δ, which is fast. So the slow weak mean is 0 while ∫₀^S ‖Kq_n‖²dτ → S‖V‖²/2 > 0, with no eigenvalue anywhere. The paper's own controls measure "power near one half".
  - This is **not** a counterexample to Thm 1.1. For an actual VP solution, every invariant pairing ∫GP (P = P(E,L), energy cutoff below 0) has derivative δ∫G{P,JU} + frame terms = O(δ) by (14), with ∫f_*∇P = −∫wP Dv = 0. Invariant pairings are therefore Lipschitz in slow time. The cosine has d/dt ∫G P = O(√δ), which is impossible.
  - The paragraph at L549–562 correctly turns this into the hypothesis "invariant pairings converge uniformly in slow time" for the weak-forcing generalisation.
- *Coherent shrinking packets / quasimodes on H_c.* By Prop 3.2 the average squared field on H_c tends to 0 uniformly over unit vectors. The nearly-radial packets (L428–466) have fields O(h(1+\|log h\|)^{1/3}) → 0. They are consistent with the theorem, not counterexamples.
- *Mass escaping to infinity with no support ceiling.*
  - The tail beyond R₁ costs O(δ²) in ∫(1+\|v\|²)F, because E−e₀ ≥ c(1+\|v\|²) there.
  - With ‖F‖_∞ bounded, the velocity split gives ‖ρ_tail‖_{5/3}^{5/3} ≲ ∫\|v\|²F_tail ≲ δ², so ‖ρ_tail‖_{5/3} ≲ δ^{6/5}.
  - Interpolation: 5/6 = θ + (1−θ)(3/5) gives θ = 7/12. Then ‖ρ_tail‖_{6/5} ≤ ‖ρ‖₁^{7/12}‖ρ‖_{5/3}^{5/12} ≲ (δ²)^{7/12}(δ^{6/5})^{5/12} = δ^{5/3}.
  - The normalised tail field is O(δ^{2/3}) → 0. No late support ceiling is needed. I found no counterexample.
- *The weighted/unweighted bridge at the stellar edge.* Off B, f_* = 0 and the cost dominates ∫F^{1+1/k}. Hence ∫_K\|g\| ≲ \|K\|^{1/(k+1)} d^{2k/(k+1)}/d = O(d^{(k−1)/(k+1)}) → 0, using k > 1. On B, lsc gives g_lim = wq with q ∈ 𝒳 (L224–228). Only weak limits are ever divided by w. The paper's §4.3 (L684–711) correctly notes that an *unweighted* point-spectrum test is different, and supplies a separate Hilbert–Schmidt intertwiner proof for it. I checked that proof: S_g(t)k(ν) = e^{−itν}k(ν) ρ-a.e. forces k(ν) = 0 for ν ≠ 0.

**Uniform cost (L249–259).** If D/δ² were unbounded, set d = √D.

- The Casimir tests give Π_E q = 0.
- (cons)/d² gives 1 − ½‖U_g‖² → 0, so ‖Kq‖² = 2.
- (lsc) gives ½‖q‖² ≤ 1.
- (dual) gives 2 ≤ (1−γ)·2, a contradiction. Correct.

**Lemma 4.2.**

- In the joint spectral representation of −iD and −iB_P, write H_N = C_N β/ν. It is real because the joint spectrum is symmetric under (ν,β) ↦ (−ν,−β), and D H_N = C_N B_P.
- Along r' = −D(r+JKr), with C_N B_P skew: d/dt ½(r,H_N r) = (C_N B_P r, r + JKr) = −(r, C_N B_P JKr).
- Invariance kills the expectation. As N → ∞, C_N → 1 − P_{ker D} = 1 − Π, and Π r = 0.
- Nothing in this uses non-degeneracy; see the test in §4.2.

**Slow equation (15).** In (q, {P, J K q}) with q = q_st + r, the terms linear in r vanish because E r = 0, and the quadratic term vanishes by Lemma 4.2. This leaves (A − (1−Π)JV, {P,JV}). Correct.

**§4.2 (zero projection).**

- ∫w JV{P,JV} = ∫w{P,(JV)²/2} = 0, because {P,w(E)} = 0.
- {E, JV} is a free derivative, which Π kills. {L_i, JV} = −(x×∇V)_i. These give Π{P,JV} = −J⁻¹∇_{S²}P·(n×∇_{S²}H).
- Y = −n×∇H/J is divergence-free on each sphere, and so is HY. With A ∈ L² and Y ∈ L²H¹, the DiPerna–Lions commutator estimate holds and renormalising with β(s) = √(1+s²)−1 is legitimate.
- Zero data extended to τ < 0 gives ∫β(A) ≡ 0. Correct.

### 3.2 External input (LMR 2012) and the slice transfer

From the public arXiv text (1007.4095 v1, §1.3 and eq. (1.2), (1.24), (3.7)–(3.8)):

- Theorem 1.2 assumes F continuous, C¹ on (−∞,e₀), F' < 0 there and F = 0 for e ≥ e₀. Polytropes with 0 < k < 7/2 are explicitly covered.
- The closeness hypotheses are ‖f₀−Q‖_{L¹} ≤ η, H(f₀) ≤ H(Q)+η and ‖f₀‖_∞ ≤ ‖Q‖_∞+M. The conclusion is closeness to Q(·−z(t)) in L¹((1+\|v\|²)) for t ≥ 0.
- The Poisson normalisation is Δφ = ρ, so the paper's "apply to 4πf, divide the Hessian by 4π" (L172, L238–241) is the right conversion.
- Π in the LMR Hessian is the energy-only projection, matching the paper's Π_E in (lmr).
- I could not read the verbatim text of Prop 3.6 / (3.29). The summary obtained states coercivity modulo the three functionals ∫hΔ∂_iφ_Q. Treat that as the external dependence, exactly as the paper and its AUDIT do.

**Repair for the one-sentence slice transfer (L238–243).**

- Let γ₀ be the gap on the H-orthogonal complement of span{∂_iU_*}. For h ∈ X = {⟨Δh,b⟩ = 0}, write h = h⊥ + Σc_i∂_iU_*.
- Since ⟨Δ∂_iU_*, b_j⟩ = 4π∫∂_iρ_* x_j = −4πMδ_ij, we get c_i = ⟨Δh⊥,b_i⟩/(4πM), so \|c\| ≤ C‖h⊥‖_H.
- The Hessian vanishes on span{∂_iU_*} in both arguments. Hence Hess(h) = Hess(h⊥) ≥ γ₀‖h⊥‖² ≥ γ‖h‖², with γ = γ₀/(1+C)².
- This is what the paper's sentence asserts.

### 3.3 Lemma 3.1 (locally repairable)

The proof asserts real-analyticity of the radial and azimuthal frequencies on the crossing-orbit domain and gives only a pointer. The claim is true. Repair:

- For fixed y, g(y) = 2y(E−U_*(√y)) − J² is **affine in (E,J²)**. Analyticity in the parameters therefore needs no regularity of U_* in y away from the turning points.
- The turning roots are simple, and U_* is analytic near them: inside the star away from the surface, and in the Kepler exterior. So the implicit function theorem makes the roots analytic in (E,J²).
- The integrals ∫dy/√g, after the sine/cosine substitution at each turn and a split of the middle range where g ≥ c > 0, are analytic in (E,J²) on the open domain {e₀ < E < 0, 0 < J² < 2R²(E−e₀)}. That domain is the region under a graph, hence connected.
- A nonzero constant combination (2πj + lΔ)/T must survive the limit J → 0, then E ↑ 0. There T → ∞ (Kepler flight time) with j, l fixed, which is impossible.

The interior-turn argument (L324–335) is correct as written: T(E,0) increases strictly, and Δ → π as J → 0 by the concentrating probability.

### 3.4 Thm 1.2(1) (§5)

- With δ = √ε, the Bregman part of the cost is ≤ C\|F−f_*\|^{1+1/k} pointwise, since Q' is 1/k-Hölder. So D(f₀) − ∫(E−e₀)_+f₀ = O(ε^{1+1/k}) = o(ε), which proves (16).
- The tagged density H_n = f₀1_{E>e₀}/ε is bounded and transported. Its limiting joint law with r is invariant for (free group) × S(t).
- The free group has no non-zero point spectrum on L²(ℝ⁶) (Lemma 3.1, full space), so the tag limit is static.
- The correlation of a static tag with K r has zero Cesàro mean, by the mean ergodic theorem on 𝒴 with trivial kernel.
- So the slow derivative of ∫H_nψ(E) is o(1). The price is exhausted, and Cor 2.2 gives (3). Correct.
- The coexistence with §8 is consistent because the scales differ: launch error δ vs normalisation √δ.

### 3.5 Spectral test and radial criterion

- From −iωq = −D(q+Jh) with h = Kq: φ = q+Jh satisfies (D−iω)φ = −iωJh, as at L991. With D = iH₀ this gives φ = −ω(H₀−ω)⁻¹Jh and q = −H₀(H₀−ω)⁻¹Jh (L777). This is legitimate because ω is not a free eigenvalue (Lemma 3.1). The integrability condition in (17) is exactly q ∈ 𝒳, and Poisson gives h = J*H₀(H₀−ω)⁻¹Jh. Correct.
- Radial case: symmetrising ±jΩ gives the multiplier 1/(1−λ/(jΩ)²). The measure is 4π²dr dv_r dJ² = 4π²T dE dJ² × (phase/2π).
- I evaluated B₀ independently by orbit integrals, giving ‖(1−Π)Jh‖² ≈ 0.552 < ‖h‖² ≈ 1.051, consistent with (lmr). The monotone increase towards λ ↑ Ω₋² was also seen.
- The equivalence "gap mode ⇔ b_* > 1" and the isolation of crossings follow from compactness and min–max, as the paper says.

### 3.6 (19): 2ω₀ > Ω₋, verified in full

- Split q = e + p into velocity-even and velocity-odd parts. Then −iωe = −Dp and −iωp = −D(e+JKe), so ω²p = −D(Dp + JKDp).
- Pairing gives ω²‖p‖² = ‖Dp‖² − ‖KDp‖²_H.
- Gradient projection and ∫wv_iv_j dv = ρ_*δ_ij give ‖KDp‖² ≤ ∫4πρ_*w\|p\|².
- With s = x·v: −D²s/s = 4πρ_* + M/r³. The ground-state (Hardy) identity on half-orbits gives ‖Dp‖² ≥ ∫w(4πρ_*+M/r³)\|p\|².
- Oddness gives ‖Dp‖² ≥ Ω₋²‖p‖².
- Using ¾ of the Hardy bound and ¼ of the oddness bound: ω²‖p‖² ≥ ∫w(¾M/r³ − ¼·4πρ_*)\|p\|² + ¼Ω₋²‖p‖².
- The integrand is positive because 3M/r³ = 4πρ̄(r) > 4πρ_*(r) for a strictly decreasing density. Hence 4ω₀² > Ω₋².

### 3.7 §8 and Prop 8.1

**Persistence (5).**

- \|d/dt(e^{iωt}b_δ)\| ≤ Cδ. The lifted term cancels through ∫wU q̄ = ∫G h̄. The remainder (1−χ)G has L¹ norm ≤ η⁻¹∫(E−e₀)_+F/δ = O(δ). The nonlinear term is O(δ).
- On [0, s/δ] with s = min(S,S₀), weak limits of the demodulated averages are eigenvectors wq₁ with \|(q₁,φ)\| ≥ \|b₀\|/2.
- K is compact, and Lemma 3.1 forbids Kq₁ = 0 for q₁ ≠ 0. So ‖Kq₁‖ ≥ m > 0, with m independent of s.
- Jensen gives ∫₀^S ≥ m² min(S,S₀).
- The first family, f_*∘Φ_B^{−δ} with B ⊂⊂ B, keeps the positive set, is O(δ) in C¹, has cost O(δ²) and satisfies ΠDB = 0. Correct.
- For the second family the paper does not claim O(δ) in C¹, and correctly so: w has an unbounded derivative at the cutoff for 1 < k < 2.

**Regularity paragraph (L1004–1021), locally repairable.**

- The polynomial bound (1+\|s\|)⁵ is correct: at regular points Q⁻¹D_zΦ^T has unimodular spectrum, and with unitary triangularisation and N⁶ = 0 we get ‖(Λ+N)^j‖ ≤ Σ_{i≤5} C(j,i)‖N‖^i. The constant is uniform because the periods are bounded on the compact orbit domain E ≤ e_b.
- The text should say explicitly that the extension to non-regular points is by continuity of D_zΦ^s at fixed s.
- The second-variation bound needs ∇³U_* bounded on the domain. That holds since ρ_* = θ^n ∈ C^{1,α} with n > 5/2.

**Prop 8.1, verified.**

- b(0) = (Re q, φ)_𝒳 = (Re q, q)_𝒜 = ½, because q̄ ⊥_𝒜 q.
- d(0) = 0, because 2C₀/δ² → ‖Re q‖²_𝒜 = ½.
- The decomposition r = ζ̄bq + ζb̄q̄ + y has ‖y‖² ≤ d. Price/δ² ≤ d/2 by (cons) and (lsc).
- Pure terms carry ζ^{−1}, ζ¹, ζ³, which average to 0 under the rotation-invariant ζ marginal.
- E y = 0. E[ζ²y] is a radial 2ω vector, which is 0 under the hypothesis.
- So \|b'\| ≤ Cd and d' = −4Re(b̄b') ≤ Cd. Gronwall gives d ≡ 0.
- **The hypothesis is essential and unproved.** 2ω₀ lies *inside* the band (Ω₋, 2/√3), so the exclusion is a statement about embedded radial eigenvalues.

### 3.8 §9 and §10

- **Lemma 9.1.**
  - Twice-integrated equation plus (21): \|X_t−X_t'\| ≤ (L+t)\|v−v'\| + (L+t)Z·(⅛+⅛), so Z ≤ \|v−v'\| + Z/4.
  - The active-label density is ≲ (L+t)^{−3}, which gives ∫\|u\| over active labels ≤ C(L+t)^{−3/p}‖u‖_p.
  - Budgets: ‖F_g‖₂ gives (L+t)^{−3/2}, and (L+t)‖G‖_{4/3} gives (L+t)^{1−9/4}. Both are integrable.
  - p = 3/2 would give (L+t)^{−1}, which diverges; the AUDIT falsifier agrees.
  - The Calderón–Zygmund and maximal-function sketch (L1183–1208) is standard.
- **Thm 1.3.**
  - C₀ ≤ m(d_*+Cη) + o_L(m), with d_* = ½ − e₀.
  - The good-cloud price is ≥ (1−η)m(d_*−Cη) at every time, because the cloud stays outside supp b, where the potential is O(1/L) ≤ η.
  - With δ² = m, (price) leaves ∫_{\|x\|>R₁}(1+\|v\|²)F_rest ≤ Cηm + o(m).
  - (cent) then gives sup\|Ma'+me\| ≤ Cηm + o(m), so a'·e ≤ −cm.
  - The complement barycenter velocity tends exactly to −p_∞/(M−m_g).
  - C¹ closeness holds as m → 0 with L fixed first. The order of choices is consistent (L1261–1267).
- **Prop 10.1.**
  - Log-Lipschitz force at scale δ. The two-time kernel integral is ≲ 1/max(u,δ), which gives ‖∫_I K_δ‖_{L²_z} ≤ C√(hL_d).
  - Per segment the bound is ∫\|B_f\| ≤ Cδ√(hL_d).
  - Over T/h segments: Cδ T√(L_d/h) = Cδ T L_d^{3/4} for h = c₀L_d^{−1/2}, plus Cδ L_d^{1/4} for the last segment. This yields T ≳ 1/(δL_d^{3/4}). Exponents verified.

---

## 4. Numerical / CAP tests, negative controls, mutations, replay

All scripts and logs are under `scratch/`. They were run with `python3 -I` (Python 3.10.14, numpy 2.2.6, scipy 1.15.3, python-flint 0.9.0) and Apple clang 17.

### 4.1 RAGE (`indep/rage_test.py`, `.log`)

Exact kernel of A_T = (1/T)∫₀ᵀS(−s)K*KS(s)ds for multiplication by x on L²(0,1), with K*K = \|1⟩⟨1\| (pure a.c. spectrum), N = 3000.

| T | ‖A_T‖_op | 2π/T | ‖A_T‖_HS |
|---|---|---|---|
| 10 | 0.59352 | 0.62832 | 0.6876 |
| 100 | 0.06283 | 0.06283 | 0.2457 |
| 1000 | 0.00628 | 0.00628 | 0.0791 |

The operator norm decays like 2π/T, the HS norm like √(2π/T), and the packet expectation like 1/T. Controls:

- **Negative control:** adding an eigenvalue with weight 0.3 gives ‖A_T‖ → 0.304 (limit 0.3).
- **Non-compact control:** K = 1+x gives ‖A_T‖ = 3.999 with no decay.

### 4.2 Signed correlation in a degenerate eigenspace (`indep/signed_degenerate.py`, `.log`)

- Setup: D = diag(1,1,2)⊗J, with B commuting with D and mixing the degenerate pair, and R = −JK ≥ 0. L = −D(I−R) has purely imaginary spectrum (max \|Re\| = 4.8e−17).
- Results for ⟨(q,B JK q)⟩_T: **−1.18e−2, −6.7e−4, −1.17e−4** at T = 10², 10³, 10⁴, so → 0.
- Control with a non-commuting skew B: −1.11e−2 and −1.05e−2, which does not decay.

### 4.3 Independent radial computation (`indep/radial_indep.py`, `radial_controls.py`, `constants_arb.py`)

Method:

- Own Lane–Emden solve (DOP853 with a series start) and own A(y) with the Kepler vacuum extension.
- Own stable hat-kernel representation of C_{a,b} near circularity.
- Gauss–Legendre over (a,b) and spectral Fourier coefficients.
- This uses no code from the package.

| quantity | k = 1+10⁻¹¹ | k = 1.01 | certificate |
|---|---|---|---|
| R | 5.3552755 | 5.3797123 | — |
| A(28), A(29) | 0.2756, −0.1315 | 0.3789, −0.0238 | sign checks pass |
| T_max (attained at radial edge a=0, b=R²) | **19.843148** | **19.986964** | ceilings 19.889564 / 20.035093 |
| Ω₋ = 2π/T_max | 0.316643 | 0.314364 | 2π/P = 0.314159 / 0.312908 |
| P − T_max | 0.157 | 0.093 | P − ceiling = 0.110 / 0.045 |
| ‖h‖²_H | 1.0509358531 | same | Arb: 1.0509358530746116311 ± 2e−20 < 1.05094 |
| B_j=1[(2π/P)²] | **1.20099** | **1.21794** | lower 1.0821800137 / 1.0815448043 |
| B_j≤3 | 1.31179 | 1.32904 | — |
| B₀[h] (λ=0) | 0.5517 < ‖h‖² | 0.5516 < ‖h‖² | (lmr) consistent |
| ratio B_j1/‖h‖² | 1.1428 | 1.1589 | certified 1.0297 / 1.0291 |
| Galerkin crossing ω_G (8 Gaussians, j≤6), upper estimate for ω₀ | 0.2945 | 0.2935 | ω₀ < 2π/P ✓ |
| 2ω₀ window | (0.3166, 0.589) ⊂ (Ω₋, 2/√3 = 1.1547) | (0.3144, 0.587) ⊂ band | (19) and 4π/P < 2/√3 ✓ |

- The grids converge: Ns/Nal = 64/96, 96/128 and 128/192 agree to 7 digits.
- ‖Jh‖²_𝒳 by orbit integration matches the direct value (2.26826619).
- **The certified bounds sit strictly on the correct side of my independent values in every entry.**

Arb constant checks (`constants_arb.log`, all PASS):

- 4πρ = θⁿ normalisation at k = 1, 1.01 and 1.5. The prefactor 4π²w at k = 1 equals 15/(16√2). dB(3/2,k+1)/dk < 0 on [1, 1.0100000001].
- (10⁻⁸)^{10⁻¹⁰} > 0.99999, and x^p\|log x\| ≤ 1.
- The padding budgets hold: the interpolation error is 312.5/Q, with 450 and 400 sufficient. −A'' ≤ 2/3.

**Negative controls (the certificate must not pass where nothing is claimed):**

- With the same trial at P = T_max+0.01, the ratio is 0.650 at k=1.5, 0.460 at k=2, 0.388 at k=2.5 and 0.358 at k=3. The best single Gaussian width is no better (≤ 0.404). A single-trial certificate fails, as expected.
- P below T_max (19.80, 19.84) makes the multiplier 1−(T/P)² negative on near-edge orbits, an invalid region. This is caught by gap.cpp's period comparison (§4.4, M5).
- Floating diagnostic of the threshold (package `spectral.log`): the edge quotient is 1.0027 at k=1.24, 1.000007 at 1.24253548 and 0.997 at 1.245. This suggests k_crit ≈ 1.2425, but that is **unproved**. It enters no claim, as the paper says (L884).

### 4.4 CAP code audit (`verify/gap.cpp`, read line by line) and mutation suite (`mutations/mutations.log`)

**Line audit.**

- Arithmetic is integer only (int128 where needed). `down`/`up` are exact floor/ceil.
- `invsqrt` takes a floating guess but **decides by integer comparison** k²c ≤ Q³. No floating step decides rounding.
- `lerp`/`slope` use outward balls. Interior p nodes are floored and the denominator uses both ends.
- The paddings are 450/Q for chords and 400/Q for trial values.
- The period loop:
  - discards a cell only if the lower-corner slope is < 0;
  - bounds each strip by the upper corner, using monotonicity of C in a, b, p;
  - near circularity (b−a < 1) uses C ≥ (A'(b)−A'(b+1))/2.
- The response loop:
  - keeps only full 1/40 squares with b−a ≥ 1 and d ≥ 2e−8;
  - sin argument = min(lower fraction, 1−(i+1)/N), floored on 1/50000, on the increasing half;
  - h₁ drop scaled by minwidth/width; jac = C(0)C(1)·minwidth/2; the lower T is used in 1−(T/P)²;
  - the energy weight uses 2^{−m(k₀−1)} with binding ≥ 2^{−m};
  - the final sum is floored.
- Build flags: `-O3 -ftrapv`, with no `-DNDEBUG`.

I found no unsound step.

**Mutation and tamper results.** "Expectation" is what a sound pipeline should do.

| ID | Mutation | Expectation | Result |
|---|---|---|---|
| M0 | Baseline rebuild; also an `-DNDEBUG` build | identical | edge 198895635691 / 10821800137, interior 200350930317 / 10815448043; **identical**, NDEBUG identical |
| M5/6 | Test period sweep on the edge table | fail below ceiling, pass in window, fail for large P | P=19.85 FAIL period (rc2); 19.89 PASS (1.1291); 19.90 PASS (1.1243); 21.00, 21.50, 22.00 FAIL lower (0.8705, 0.8141, **0.7709767310**, which matches the AUDIT falsifier exactly) |
| M1 | Remove all paddings | non-rigorous but should still pass, since paddings are not near-binding | PASS (10822317143), so the paddings cost only 5e−5 |
| M3 | Weight × 0.97 | FAIL | FAIL edge 1.04971, interior 1.04910 (rc3); × 0.98 still PASS. **The certificate tolerates < 3% normalisation error, so the margin is real but thin** |
| M2 | Trial c=2 or c=12 (norm recomputed) | FAIL | FAIL 0.4591 vs 0.6647; FAIL 1.0547 vs 1.6281 |
| M4 | k = 1.5 table | abort or fail | abort at the line-87 assert (rc134) |
| M11 | k = 1.5 table through the **NDEBUG** binary | — | runs past the compiled-out guard (R² > 29 is outside the table), then FAIL period (rc2). The guard is load-bearing and lives in an `assert`; see §4.5 |
| M10 | tables.py without the 2nd-order Taylor remainder | gap.cpp passes because it trusts its input; containment must detect it | gap PASS; **containment VIOLATION** (margin −321e−10 ≈ −28 widths) |
| M10b | tables.py without the exponent error ball | — | still contained (widths shrink 1424 → 386). That ball covers k-variation, not ODE error |
| M8 | A + 2e−7 everywhere | divided differences are invariant, so output is identical; containment detects | identical output; containment VIOLATION |
| M8b | A + c·y(y−29) | the checker trusts the tables | c = −5e−4: PASS with ceiling 19.6618 and lower 1.0640; c = +5e−4: FAIL period (20.1268) |

### 4.5 Table rigor (the real trust base) and code robustness

- **gap.cpp is sound only relative to the coefficient tables** (M8b, M10). The proof therefore rests on `tables.py`. I re-derived its enclosure argument:
  - the exact integral steps for m and z, with nonnegative kernels;
  - the a priori bounds \|z'\| ≤ 1/6, \|z''\| ≤ n/60 and \|z'''\| ≤ 1, using \|f''\| ≤ n(n−1)/36 + n²/60;
  - cell radii l/6, l, l;
  - the order-one Taylor model of z_+^{n₀} with a second-derivative interval;
  - the exponent ball 10⁻¹⁰ justified by x^p\|log x\| ≤ 1;
  - outward integer rounding.
- **Independent containment** (`indep/table_containment.py`, `mutations/containment.log`). Every one of the 60000 table intervals for A, A' and h̃, in both tables at both k-endpoints, contains my independently integrated float values. The minimum margin is ≥ 0 and the maximum width is 1424e−10.
  - This is corroborative, not a proof: near the centre, margins of ~1e−13 are at the float noise level of the reference.
  - It is decisive against the M10 and M8 tampers.
- **Robustness (ES).** The guards `A(28)>0>A(29)`, `A'(9)<0` and the table/parameter-shape checks (gap.cpp L81, L87, L89) are `assert`s. `certify.sh` never defines NDEBUG, so the certified run is protected, but a rebuild with `-DNDEBUG` silently drops them (M11).
  - **Repair:** replace them with unconditional checks that exit non-zero, or add `#ifdef NDEBUG #error`.
- **No silent floating-point step decides a certified inequality.**
  - In gap.cpp the only floating operation is the square-root *guess*, which is corrected by integer comparison.
  - In tables.py, all enclosures are Arb balls; the float SciPy ODE is only a cross-check.

### 4.6 Replay (`scratch/replay_snapshot.log`)

- `sh verify/reproduce.sh` ran in the snapshot and exited 0 in about 40 s.
- Toolchain: Python 3.10.14, numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, python-flint 0.9.0, Apple clang 17.0.0, pdfTeX TL2026.
- PDF sha `dd2e2e5d…` matched, and the PDF has 19 pages.
- `build.log`, `controls.log`, `spectral.log`, `certificate.log` (strict) and `crosscheck.log` all matched **byte for byte**.
- "PASS package digests" appears before and after; "PASS requested replay". No temporary directories were left behind.

---

## 5. Bottom line

**Was Prop 3.2 / Thm 1.1 broken? No.**

- Prop 3.2 is a correct proof of a classical fact, the operator-norm mean ergodic theorem for compact observations.
- It is not even load-bearing: Thm 1.1 is proved through the invariant sampling law, zero mean on a kernel-free unitary space and trace-class covariance, all of which hold.
- The most dangerous scenario, a static field modulated at an intermediate frequency cos(√δ t) q_st, is a genuine counterexample *for forced linear sequences*. The paper itself presents it as one (L558–562).
- It cannot occur for VP launches, because invariant pairings are Lipschitz in slow time (d/dt∫GP = O(δ)). The paper's weak-forcing hypothesis encodes exactly that.
- There is no late support ceiling: the escaping tail costs O(δ²) in kinetic moment and O(δ^{5/3}) in L^{6/5} density.
- Lemma 4.1, Lemma 4.2 (including degenerate eigenspaces), Cor 4.3, the unweighted variant and the static response all survive.

**Does the CAP prove gap modes? Yes, as a computer-assisted proof** for 1 < k ≤ 1+10⁻¹⁰ and 1.01 ≤ k ≤ 1.01+10⁻¹⁰.

- Criterion (18) is exact. The integer certificate is sound, and its floating-point inputs are decided by integer comparisons.
- The tables' enclosure argument checks, and independent float values lie strictly inside every table ball.
- Margins: B_lower/‖h‖² = 1.0297 / 1.0291 (true j=1 ratios ≈ 1.143 / 1.159); P − T_ceiling = 0.110 / 0.045 (true T_max = 19.843 / 19.987).
- With ω₀ < 2π/P, (19) and 4π/P < 2/√3, 2ω₀ lies inside the first radial band.
- Trust base: Arb, the compiler with asserts enabled, and the analytic enclosure in tables.py.
- Negative controls behave correctly: k = 1.5, wrong P, ×0.97 weight, other trials and tampered tables all fail.

**Survival of the remaining results.**

- **Thm 1.2(1)** survives (§5 tag argument).
- **Thm 1.2(2)** survives for both families, with exactly the stated C¹ qualifications.
- **Prop 8.1** survives *as a conditional*. Its hypothesis, no radial eigenvalue at 2ω₀ (embedded in the band), is open.
- **Thm 1.3** survives.
- **Prop 10.1** survives.

None of them has a fatal or substantial gap. The locally repairable points are:

- crossing-orbit analyticity in Lemma 3.1;
- the compressed measurability in Lemma 4.1;
- H²(S²) regularity in §4.2;
- flow-derivative regularity in §8.

There is also one exposition/robustness point in the code: the assert-only guards in gap.cpp. All of these have repairs above. I found no formula or sign slip; every identity I re-derived checks.

**Strongest defensible theorem set.** It is the manuscript's own set as stated, with these labels:

1. Thm 1.1 with Cor 4.3 and the unweighted variant, conditional only on LMR Thm 1.2 and Prop 3.6/(3.29). Their hypotheses cover 1 < k < 7/2.
2. Thm 1.2(1) for all 1 < k < 7/2.
3. Existence of a radial gap mode with 2ω₀ ∈ (Ω₋, Ω_max) on the two certified 10⁻¹⁰-windows, as a CAP.
4. Thm 1.2(2) on those windows, and for any star with a radial gap mode.
5. Prop 8.1 as a conditional.
6. Thm 1.3.
7. Prop 10.1.
8. Prop 3.2, relabelled as a classical lemma.

**Sharpest remaining gap.**

- **The primary gap** is the unproved exclusion of radial point spectrum at 2ω₀ for the certified stars. 2ω₀ is embedded in the continuous band, so this is the first integrability condition of (17) in the radial sector.
- This one statement separates the integrated lower bound (5) from the uniform waveform of Prop 8.1. It is also the gateway to any second-harmonic radiation or lifetime statement on δ⁻² scales.
- **Secondary gaps:**
  - the k-coverage (two windows of width 10⁻¹⁰; the floating threshold ≈ 1.2425 is unproved, and no k-interval Taylor certificate exists);
  - for Rung 7, the absence of any all-time statement for a fixed launch, and of any all-degree exclusion of field-carrying point spectrum at k = 3/2, 2, 5/2.

---

## 6. Post-blind comparison with STATUS.md, HANDOFF.md, verify/AUDIT.md

- **STATUS.md.** The claim table matches what I verified.
  - The scope language is accurate: "no late support ceiling"; Prop 8.1's extra exclusion "is unproved for the two certified bands"; "no interpolation between these two intervals"; the second family has only o(1) C¹ error.
  - The listed counterexample, "A cosine with physical frequency √δ multiplying a centered static solution has o(1) physical residual and positive slow variance", is exactly L559–561, and my analysis agrees with it.
  - The FP table (k_crit ≈ 1.24253548) is correctly labelled as non-rigorous.
- **HANDOFF.md.** "The RAGE uniformity objection is resolved" is correct, but understates that Prop 3.2 is classical and not needed by the nonlinear proof. The reentry priorities coincide with my sharpest gap, the 2ω₀ radial exclusion.
- **verify/AUDIT.md.**
  - The trust statement (Arb, implementation, compiler; no formal verification) is accurate.
  - Its falsifier "P = 22 → 0.7709767310, exit 3" is reproduced to all digits by my M5. My other controls (k = 1.5, wrong P, weight, trial, tamper) are new, and all behave as a sound pipeline should.
  - AUDIT says "Independent interval implementation … remains desirable". This audit supplies an independent *floating-point* implementation and table containment (corroborative), plus an analytic re-derivation of the enclosure, but not a second interval implementation.
  - AUDIT step 4 notes that assertions are enabled. It does not note that some guards *only* exist as assertions (M11).
- **Discrepancies found: none of substance.** I disagree with no claim in the package. The additions are the five locally repairable exposition points, the NDEBUG robustness issue, and the explicit LMR slice-transfer computation.

---

## 7. Files produced by this audit

`scratch/sha_start.log`, `scratch/sha_end.log`, `scratch/replay_snapshot.log`, `scratch/snapshot/` (disposable copy),
`scratch/indep/{rage_test,radial_indep,radial_controls,constants_arb,table_containment,signed_degenerate}.py` plus logs,
`scratch/mutations/` (mutant sources, tampered tables, `mutations.log`, `containment.log`), and this `REVIEW.md`.
