# Independent blind hostile cross-model audit: Frontier C, Shot 2 ("Square cost and radial action")

| | |
|---|---|
| **Target** | `recurrence/frontier_c_l2_filter_bridge/` (24 pp., 17 numbered results, 67 numbered equations) |
| **Author** | GPT-6.3-Astra max, per the audit brief. `milestone.json` lists the producer as "Codex, Frontier C Shot 2, 2026-12-18". |
| **Auditor** | Claude Opus 5.5 (`claude-opus-5-5`), a different model family from the author's |
| **Protocol** | Strict two-phase blind protocol. Phase A read only `paper/main.tex`. Scripts and notes were frozen and hashed before anything else was opened. Phase B was an unblinded replay in an isolated snapshot. |
| **Audit directory** | `recurrence/independent_audit_frontier_c_shot2_20261218/`. Every output of this audit is in this directory. |
| **Dates (UTC)** | 2026-12-18T23:17:15Z start → 2026-12-19T00:51:58Z blind freeze → 00:52:04Z unblind → report |

---

## 0. Verdict

**ACCEPT as a conditional analytic research draft. 0 F · 0 SG · 0 LRG · 0 FS · 6 ES.**

* **All 17 numbered results are correct (17/17).** Each was checked against its stated hypotheses and against the imported inputs that the paper discloses: (2.1)–(2.5) and the polynomial flow bound from the fixed-launch manuscript, [angle, Lemma 11], [core, Prop 11], and [rage, Cor 4.3], the last of which the paper explicitly assumes.
  * No fatal error, substantial gap, locally repairable gap or formula/sign slip survived the blind phase plus the Phase B re-check.
  * The six findings are all exposition/scope items.
  * Two blind-phase candidates were re-examined in Phase B against the exact text and are **downgraded to editorial** (ES-1 and ES-2, §2 below).
* **Independent numerics corroborate the load-bearing constants.** 231 blind checks pass and 0 fail, across 7 single-threaded scripts with negative controls.
  * The imported Antonov constant at U_* comes out at κ(k) ≤ 0.6018 < 3/4 for 1.05 ≤ k ≤ 3.4. I measured this blind, with a converged FE discretisation cross-checked against a shooting eigenvalue.
  * Proposition 11's √δ′·h₀^{-3/2} period-derivative bound holds, with sharp δ-scaling, against a locally adversarial Lipschitz-only perturbation.
  * The exact value −480 sin 2t ∫c²ρ in (6.2) is reproduced symbolically: −360π³ sin 2t for the test density used.
* **Reproduction is exact.** `verify/reproduce.sh --with-inputs` passes in an isolated snapshot under two Python versions (3.15.0 as recorded, and 3.10.14):
  * all 15 manifest artifacts verified;
  * all 11 read-only inputs matched;
  * 44/44 algebra pairs and 24/24 adversarial pairs pass, with logs byte-identical under `cmp`;
  * 0 final-pass warnings, and a 24-page PDF byte-identical to the shipped one (SHA-256 `81a067d7…72559131`).

  Negative controls show that the byte-identity and hash checks are not vacuous.
* **Scope.** Paper, STATUS, HANDOFF, AUDIT and milestone.json agree. **There is no overclaim on the Rung 7 contract, which remains open.** Neither implication, "square cost ⇒ selection" or "smallness ⇒ square cost", is claimed in general. No open set of converging launches and no recurrent self-consistent example is claimed.
* **Zero mutation.** All 16 package files have identical SHA-256 and identical stat (size, mtime, mode) at start and end. The 11 pinned sibling inputs are unchanged. Zero git commands were run.

---

## 1. Rubric

| Code | Meaning | Count | IDs |
|---|---|---:|---|
| **F** | Fatal: a result is false, or its proof cannot be repaired | **0** | none |
| **SG** | Substantial Gap: a missing argument that needs new ideas | **0** | none |
| **LRG** | Locally Repairable Gap: a missing step with a local, standard fix | **0** | none. Blind candidates ES-1 and ES-2 were downgraded in Phase B; see §2. |
| **FS** | Formula/Sign Slip | **0** | none. Every constant, sign and exponent I re-derived matches. |
| **ES** | Exposition/Scope | **6** | ES-1 … ES-6 |

---

## 2. Findings

| ID | Location | Finding | Suggested fix |
|---|---|---|---|
| **ES-1** (blind candidate, downgraded) | Lemma 3 proof, l.293–297; Theorem 10 proof, l.1010 | The proof asserts "the extended difference costs C_nδ pointwise" on [−n,n] and "‖Ḃ‖_H ≤ C_mδw_m on negative times", but the only time-derivative bound written is ‖∂_tU‖_H ≤ C. **Blind phase:** flagged as a missing δ-size estimate, with a proposed repair via isotropy of f_* (‖∂_tU‖_H ≤ C‖∫v(f−f_*)dv‖₂ ≤ Cδ). **Phase B re-check:** no repair is needed. By (2.1), sup_t‖U−U_*‖_H ≤ Cδ, and both L_n and χ′* annihilate the constant U_*, so ‖L_nU(t)‖_H ≤ (1+‖K₀‖₁)^n·Cδ. For t<0, ‖Ḃ(t)‖_H ≤ Cδ∫_{u≥0}\|χ′(t−u)\|du ≤ C_mδw_m(t). | Cite (2.1) at both places. |
| **ES-2** (blind candidate, downgraded) | (2.5) l.246 ("D, Z are smooth radial potentials"); applied in the Prop 5 proof (l.436–444) and §4 | (2.5) is quoted for *smooth* potentials, but it is applied to differences and interpolants of P_t = ψ*U. For classical solutions with C¹ densities these are C^{2,α}, not C^∞. At fixed P, the left side of (2.5) is a bilinear form bounded by C(1+\|l\|)^5‖D‖_H‖Z‖_H, using the imported flow bound. It is therefore continuous on H×H, so (2.5) extends by density. The proof's phrase "the fixed smooth potentials" (l.443–444) should be read as "C², with the flow bound". | Replace "smooth" by "C² (or by density, H)" in one clause. |
| **ES-3** | Prop 13, last sentence (l.1295–1296) | "…can fail even on **self-consistent near-stellar solutions** with zero filtered cost." The realisation (proof, l.1315ff.) is C¹-close to the **harmonic-core equilibrium of [core, Prop 11]**, which is flat-core and static. It is not close to the fixed Lane–Emden f_* of the paper's setting (1<k<7/2). STATUS ("Its self-consistent realization has static force"), HANDOFF and AUDIT describe this correctly. Only the proposition's wording is ambiguous. | Write "near a harmonic-core equilibrium (outside the polytrope class of §1)". |
| **ES-4** | §2 inputs; §7.1 (7.6); Prop 13; Thm 15 | **Conditionality, disclosed and informational.** <br>• The quantitative content of Theorems 1, 2, 6, 10 and 12 and Propositions 5, 8 and 11 rests on (2.1)–(2.5) and the flow bound C(1+\|l\|)^5 imported from [fixed], which is itself "provisional" (AUDIT.md). <br>• The contraction in Prop 5 rests on 7/8 < 1 in (2.4). <br>• Thm 15 also uses [angle, Lemma 11]. Prop 13's self-consistent clause uses [core, Prop 11]. (7.6) *assumes* [rage, Cor 4.3]. <br>All of this is stated in the paper and in AUDIT.md. <br>**Independent corroboration (blind B6):** κ(k) = sup∫p\|Z−ΠZ\|²/‖Z‖²_H at U_* is 0.6018 at k=1.05, 0.5877 at k=2 and 0.5754 at k=3.4, all < 3/4. These agree with the upstream review's 0.598 (k=1.25) and 0.588 (k=2), opened only after the freeze. At k=3, mine is 0.5783 against the upstream 0.550. Mine is the larger, refinement-stable Galerkin value; both are < 3/4. | None. Keep the conditional wording. |
| **ES-5** | `verify/AUDIT.md` §4; `identities.py`; `falsify.py` | **Evidence description is stronger than the shipped checks.** <br>• AUDIT.md says the full-period normalisation of T was "checked against the oscillator". The pair `radial clock on oscillator` hard-codes `legs = 2`, so expected ≡ actual by construction and no u-integral is evaluated. <br>• `action response to varying stiffness` compares an expression with its own rearrangement. <br>• `Fourier null line eta=0` is trivially empty. <br>• In falsify.py, the three `logarithmic visits` pairs evaluate sin(π/2+πk) by construction, `continuous spectrum need not have bounded trace density` is the arithmetic 2√h/h, and `matched velocity cutoff` is a one-line Taylor bound. <br>No proof depends on these, and the package says so ("supply no proof inputs"). The period formula T = ∫₀¹Q^{-1/2}du/√(u(1−u)) **is correct**: blind B2 shows three-way agreement of r-quadrature, φ-quadrature and ODE period to ~1e-9 on Plummer orbits, and B6 T1′ matches the ∂_cQ formula to finite differences to 3.3e-10. | Relabel the tautological pairs as consistency checks, or replace the oscillator pair with an actual u-quadrature. |
| **ES-6** (nit) | STATUS.md page anchors | Multi-item links land on one of their items: "Theorems 2 and 12" → p.15 (Thm 12); "Theorem 6 and (4.9)–(4.10)" → p.9 ((4.9); Thm 6 is on p.7). The "Theorem 15" link lands on p.18 (start of §7 and its definitions of S_* and D_0); the theorem itself opens p.19. All 8 HANDOFF line anchors (L205 … L1400) are exact. | Optional. |

No other candidate was raised. In the blind notes, two auxiliary steps were marked "plausible; accepted": the flow-variation bound C(1+\|l\|)^6·y(t), and the uniform calculus of Lemma 4 on regular sets. Both are standard consequences of stated inputs; the first follows by Duhamel from the imported C(1+\|l\|)^5 bound. They are not findings.

---

## 3. Result-by-result verdicts (17/17)

Each locator gives the line in `main.tex` and the page in the PDF. "Verified" means correct relative to stated hypotheses and the disclosed imported inputs (ES-4).

| # | Result (label, locator) | Claim, in brief | Independent checks | Verdict | Findings |
|---|---|---|---|---|---|
| 1 | **Theorem 1** Paying a square cost below the orbits (`subgap`, l.132, p.2) | (SQ) plus ∫‖(1−ζ*)L_nU‖_H < ∞ with ζ̂ ⊂ (−Ω₀,Ω₀) ⇒ selection; a.e. and mass-L¹ limits of particle energies. No twist condition. | B1 (multiplier (1−ψ̂)/(1−K̂₀)^n = 1 + Schwartz once the zero neighbourhood is cut, NEG without cut ∝ ω^{2−2n}); B3 N1a (frequency gap ⇒ ψ* = Π exactly, 1e-8), N2 (frozen trace off-resonance 4.7e-10, on-resonance 0.169, NEG 2.3e-5 leak) | **Verified** | ES-4 |
| 2 | **Theorem 2** Time weight below absolute summability (`weight`, l.167, p.2) | Under (fd), ∫(1+t)^{7/9}log^b(2+t)E_n < ∞ for some b > 7/9 ⇒ selection; allows amplitude (1+t)^{-p}, p > 8/9 | B4 E1 (critical p = 8/9 exactly; p = 7/8 gives −35/36 ⇒ divergent), E2 (Cor 9 at ν = 1); B5e (dyadic ratio 0.8580 vs 2^{-2/9} = 0.8572) | **Verified** | ES-4 |
| 3 | **Lemma 3** Square estimates (`transfer`, l.278, p.4) | (2.7) with weights W; h, y → 0 under (SQ); finiteness equivalent across n and for averaged bounded-lag differences | B1: sup\|(1−χ̂)/(1−K̂₀)^n\| = 96.9, 1.07e4, 1.40e6, 3.39e10 (n = 1, 2, 3, 5), finite; weighted Young ≤ 2.24; NEG bare signals sin(t^0.8), sin(t^0.6) show cross-n equivalence needs dynamical input (2.3), which the lemma uses | **Verified** | ES-1 |
| 4 | **Lemma 4** Uniform calculus on regular sets (`regular`, l.350, p.5) | a_P = ∂_EI = T/2π; (2.10) ∂_PE^P = Π_PD, ∂_PI_P = a(D − Π_PD); label measure 16π³j dj dI | B2 N3 (dI/dE = T/2π to 5e-9), N4 ((2.10) by finite differences to 1e-9), N5 (6D Monte Carlo phase volume 10.12 ± 0.10 vs 10.23), S-identities | **Verified** | — |
| 5 | **Proposition 5** Comparison at fixed actions (`compare`, l.388, p.5) | Potential interpolation at fixed label density; bracket IBP into the flight-time norm (2.5); contraction ≥ 1/16 from 7/8 + Cδ^{1/7} ≤ 15/16; action-law convergence ⇒ unique field | B3 K1 (bracket identities), K7 (variance identity); B6 A1 (κ ≤ 0.602 < 3/4 at U_*; projection essential, NEG sup ≥ 4.55) | **Verified** | ES-2, ES-4 |
| 6 | **Theorem 6** Exact remaining correlation (`flux`, l.522, p.7) | Under (SQ): action-law convergence ⇔ signed work convergence (4.9)–(4.10); positive product of square costs on a fixed late gap | B3 K2 ((4.11) identity), K4 (reflected-kernel pairing), N3 ((4.1) drift along an ODE trajectory 4.7e-9, NEG without ΠY 1.05e-2) | **Verified** | — |
| 7 | **Lemma 7** Square error in the primitive (`normal`, l.552, p.7) | (∂_t + D_P)q_P = b_P + 𝓡; 𝓡 = 0 when η̂ avoids shifted harmonics; IBP avoids a second spatial derivative | Hand check of (4.5)–(4.7); B3 N1b (D_PG = D − Π_PD, ~1e-6) | **Verified** | — |
| 8 | **Proposition 8** Frozen packet and transport error (`block`, l.747, p.10) | Harmonic concentration (5.3); sample estimate (5.5); commutator at fixed j with velocity cutoff ∝ spatial band; band bound (5.8) | B4 Q1 (q_R·R ≈ 6.65–6.83, slope −0.993; NEG flat patch no decay), Q2, V1a (free transport band energy ∝ 1/M, slope −1.042), V1b (Plancherel worst 2.946 ≤ 2π), V1c (forced pendulum: constants 0.750/0.876/0.706, uniform in M); B3 K3 (jump factor 2) | **Verified** | — |
| 9 | **Corollary 9** Variable concentration (`alpha`, l.937, p.12) | A = 3 + ν/2; γ = A/(A+ν); p = 2(A+ν)/(2A+ν); ν = 1 ⇒ 7/9, 9/8 | B4 E2 (exact rational algebra for 4 values of ν, Hölder threshold) | **Verified** | — |
| 10 | **Theorem 10** Cost within an actual crossing (`cross`, l.987, p.13) | Late fixed gap costs ≥ c(1+t−s)^{-1}; ≥ c(1+t−s)^{-γ}, γ = (6+ν)/(6+3ν) = 7/9 under (fd)/critical condition | B4 E3 (RMS T^{-8/9} and T^{-1} structure), edge-interval exponent | **Verified** | ES-1 |
| 11 | **Proposition 11** Thin set of undecided actions (`thin`, l.1065, p.14) | \|∂_cT − ∂_cT_*\| ≤ C√δ′(c−a)^{-3/2} with only C¹ closeness plus curvature; critical set ⊂ {I(I+j) ≤ Cδ^{2/3}}, volume O(δ^{2/3}) | B4 E4 (split coefficient 4, h₀ ~ δ^{1/3}, layer δ^{2/3}); B6 T1 (−(c/Ω)∂_cΩ_* ≥ 0.054–0.375; I(I+j)/h₀² two-sided with finite edge limits), T1′ (∂_cQ formula vs FD 3.3e-10), T2 (adversarial ΔB′ = εδ sin(s/δ+θ), B‴ unbounded: ratio constant across δ = 1e-2/1e-3/1e-4 in 5 geometry classes, e.g. 154/153/149, 801/802/797, 398/399/378; NEG naive bound fails ×98.9) | **Verified** | ES-4 (B_*‴ < 0 from star) |
| 12 | **Theorem 12** Critical intervals are necessary (`intervals`, l.1174, p.15) | Cumulative difference of limiting laws supported in critical sections (5.16)–(5.17); union over limiting potentials | Hand check (Fubini/primitive logic; union not reduced to one potential); author pair "action primitive and upper tail" confirmed | **Verified** | — |
| 13 | **Proposition 13** Nonzero work from an invisible coefficient (`hidden`, l.1284, p.17) | Γ transported, zero density, zero orbit mean; ∫Γ∇D·∇_vΠ_PZ = −480 sin 2t ∫c²ρ; frozen quadratic bound fails; J_φ ∉ L² on static self-consistent examples | B3 O1–O6: 𝓛 = Σcurl², 𝓛(abc) = 40c, 𝓛(a²c) = 0, 𝓛(12acE) = 240c, zero density, transport (1.8e-15), **exact** ∫c²ρ = 3π³/4, sine coefficient −360π³ = −480∫c²ρ, cosine 0 | **Verified** | ES-3, ES-4 |
| 14 | **Proposition 14** A single driven history (`passive`, l.1353, p.18) | Prescribed external drive: finite square cost, recurrent action change; passive | B3 O7 (H̄ = Ec, {W,H̄} = 3E²(a−b), +180π³ sign chain), N4 (averaging deviation 2.0e-6; separation 0.1673 vs 2λ\|X̄\| = 0.1674; drive in L² not L¹) | **Verified** | — |
| 15 | **Theorem 15** All-time bound on a low-frequency average (`floor`, l.1420, p.19) | ‖P_t − U_* − D₀‖_H ≤ Cδ^{3/2} + C_{m₀}δw_{m₀}; y ≤ Cδ^{5/3} + C_{m₀}δw_{m₀}; no decay for fixed δ | B4 E5 (L = δ^{-1/2} gives 2δ^{3/2}; speed 5/3; exterior mass o(δ) iff k > 1); B5c (§9 signal meets (2.3) with δ-independent constant → 410.1 for δ = 1e-2 … 1e-100; NEG d₁ = δ ⇒ C ~ δ^{-1/7}), B5d (floor constants saturate at 1496, 243.5); B6 A1 (‖S_*(0)‖ ≤ 3/4 via κ < 3/4) | **Verified** | ES-4 |
| 16 | **Proposition 16** Missing lower bound in a filtered virial (`virial`, l.1569, p.20) | (SQ) ⇔ lower bound on the primitive of ‖P_t‖²_H + 4𝓔; conservation alone gives none | B3 K6 (Plummer 3π/32), K7 (variance identity); B5h (virial matching 4𝓔 = −1 − d₁², V̇ = d₂²a²/2) | **Verified** | — |
| 17 | **Proposition 17** Free radiation and the remaining source (`source`, l.1638, p.21) | Free term bounded analytically (density cost O(\|m\|^{-3})); with (8.4) inverse, remaining square estimate ⇔ bound on (8.2) | B6 L1/L2 (Lane–Emden tables; B_*″ > 0, B_*‴ < 0 incl. Kepler exterior; B‴(0) = −n/10); B4 K1 (Kato model §8.2) | **Verified** | — |

---

## 4. Answers to the audit brief, items (a)–(f)

**(a) §2: P_t versus B, and cross-order equivalence.**
- P_t = ψ*U with ψ = φ²/∫φ² ≥ 0 and band-limited. It is positive (central mass via (2.6)) and keeps temporal support below the radial band. B = χ*U is the plateau filter used only for (2.3), and Y = ψ*Ḃ because supp ψ̂ lies inside the plateau.
- The equivalence of square integrability across all n ≥ 1, and with averaged bounded-lag differences, is correct. It holds **only** through (2.3) and the Schwartz multiplier. B1's negative controls confirm that it is not a pure signal fact. *Verified.*

**(b) §3, Prop 5: interpolation at fixed labels.** The potential is interpolated while the label density is transported in action coordinates.
- The derivative is the bracket (3.3). The isotropic part integrates by parts to ∫p\|D−ΠD\|²; the residual goes into the flight-time norm (2.5), at cost Cδ^{1/7}. The label density is approximated in L²(dβ) only *after* the IBP, so no derivative of b_s survives, including at nearly circular and nearly radial labels.
- 7/8 + Cδ^{1/7} ≤ 15/16 gives a contraction of at least 1/16. Convergence of the action law then selects one field. *Verified*, modulo ES-2 wording and ES-4 inputs.

**(c) Theorem 1, Lemma 7, Theorem 6.**
- **Square cost + L¹ only on (1−ζ*)L_nF; no twist condition.** The frequency gap makes ψ* equal the exact orbit average in a frozen potential. With η̂ narrowed below Ω₀ − r_ζ, 𝓡 = 0 and D₁ = (1−ζ*)H ∈ L¹_tH.
- **Exact equivalence (4.9)–(4.10) under (SQ).** The signed work uses L_nF, paired with the reflected filtered weighted current. The interval errors vanish uniformly because the kernel has finite first moment.

*Verified.*

**(d) Prop 8, Cor 9, Thms 10 and 12, Prop 11.**
- **(5.3) and (5.8):** verified symbolically and numerically.
  - Free transport gains exactly M^{-1} in band energy.
  - A forced pendulum keeps a uniform constant.
  - The commutator jump at zero velocity frequency gives the factor 2.
- **Passage lower bounds:** c(1+t−s)^{-1} and c(1+t−s)^{-7/9}.
- **Weighted condition:** ∫(1+t)^{7/9}log^b E_n < ∞ with b > 7/9 admits p ∈ (8/9, 1].
- **Prop 11** localises any non-uniqueness to I(I+j) ≤ Cδ^{2/3}, adversarially confirmed with B‴ unbounded.

*Verified.*

**(e) Props 13–14.**
- The density-null harmonic-core pattern gives exactly −480 sin 2t ∫c²ρ. Its self-consistent realisation has **static force** (ES-3 wording).
- The externally driven oscillator has finite square cost and recurrent action change, and is explicitly passive.

Neither example decides the coupled question, and the paper says so. *Verified.*

**(f) Thm 15, Props 16–17.**
- **Theorem 15:** the δ^{3/2} slow-average and δ^{5/3} speed bounds are all-time amplitude bounds that keep the O(δ) launch transient. They are not decay statements.
- **(7.6):** transfers the "Paper 5A" ([rage, Cor 4.3]) variance statement only in the **joint** limit δ → 0, window → ∞. The paper says explicitly that it gives no finite single-orbit integral (B5g: T-limit δ^{4/3} → 0 only after δ → 0).
- **Prop 16:** (SQ) ⇔ a lower bound on the primitive of ‖P_t‖²_H + 4𝓔.
- **Prop 17:** the free term is bounded analytically. The nonlinear Duhamel source (8.2) and the inverse (8.4) remain **assumptions**.

*Verified; honestly scoped.*

---

## 5. Independent checks (Phase A, blind, frozen 2026-12-19T00:51:58Z)

All scripts ran single-threaded (OMP/OPENBLAS/VECLIB/MKL/NUMEXPR = 1) at `nice 10`, with `python3 -B` and every cache and TMPDIR inside `scratch/`. **Total: 231 PASS, 0 FAIL.**

| Script | PASS | Scope and key numbers |
|---|---:|---|
| `B0_structure.py` | 17 | 17 numbered results and 67 numbered equations (5/11/4/11/17/3/7/9 by section); all `\ref`/`\eqref`/`\cite` resolve; 7 scope disclaimers present; 0 overclaim-regex hits |
| `B1_filters_signals.py` | 64 | K̂₀ properties; (1−χ̂)/(1−K̂₀)^n = 1 + Schwartz (sup 96.9 … 3.39e10, finite); ψ ≥ 0; NEG (1−ψ̂)/(1−K̂₀)^n ~ ω^{2−2n}; weighted Young ≤ 2.24; packet exponents −0.750/−1.000; NEG bare signals for Lemma 3 |
| `B2_orbits_actions.py` | 30 | SymPy: 2B″ = 4πρ + m/r³, chords, Jacobian (c−a)B[a,a,c]B[a,c,c], ∂_cQ. Periods by r-quadrature, φ-quadrature and ODE agree to ~1e-9 (e.g. 5.7693168765). dI/dE = T/2π; (2.10) by finite differences; phase-volume Monte Carlo |
| `B3_brackets_oscillator.py` | 42 | Oscillator algebra and the exact (6.2) value (−360π³ = −480·3π³/4); Prop 14 sign chain; bracket and kernel identities; frequency-gap identity 1e-8; frozen trace 4.7e-10 vs 0.169 (+NEG); (4.1) on an ODE trajectory 4.7e-9 (+NEG 1.05e-2); Prop 14 averaging |
| `B4_exponents_scaling.py` | 44 | Exponent algebra (p > 8/9, Cor 9, Thm 10, Prop 11, Thm 15); q_R ~ C/R (+flat-patch NEG); exact free-transport and forced-pendulum velocity averaging; Kato model; sparse events and correlated coefficient |
| `B5_slow_drift.py` | 21 | §9 slow-drift signal against (2.3): δ-independent constant down to δ = 1e-100 (+NEG d₁ = δ blows up as δ^{-1/7}); floor sizes; weighted-cost exponents (γ < 1 finite, γ = 1 log-divergent); non-convergence of the slow part to t ~ 1.7e10; joint limit; virial |
| `B6_polytrope.py` | 13 | Lane–Emden tables (n = 3: R = 6.89684862, M = 2.01823595); B″ > 0, B‴ < 0; **Antonov κ(k) at U_*** (table below); FE vs shooting cross-check of the projection-free sup (4.7e-5); turn triangle; Prop 11 adversarial test (+NEG ×98.9) |

**Antonov constant at U_* (blind B6), converged.** Orbit grid 80²×48 → 120²×64 and FE mesh 200 → 400 nodes change the values by at most 3e-4.

| k | 1.05 | 1.2 | 1.5 | 2.0 | 2.5 | 3.0 | 3.4 |
|---|---|---|---|---|---|---|---|
| κ(k) (≤ 3/4 claimed) | 0.6018 | 0.5991 | 0.5943 | 0.5877 | 0.5825 | 0.5783 | 0.5754 |
| sup without Π_* (NEG) | 4.547 | 4.583 | 4.649 | 4.748 | 4.836 | 4.919 | 4.984 |

**Test-design corrections made before the freeze.** Every correction fixed one of *my* tests; no criterion was relaxed to make a paper claim pass.
- B2 N6: Jacobian normalisation.
- B3: delta sifting; half-line kernel jump; off-resonance frequency that violated the radius condition (a NEG control was added).
- B4 V1: a velocity-grid recurrence (itself a discrete-velocity echo), replaced by the exact s = kt formula.
- B5: Gevrey transient constants separated from the δ-scaling.
- B6: second-difference cancellation replaced by Gauss averages; Chebyshev basis replaced by log-graded P1 FE; dimensionless edge criteria.
  - T2's per-class "no growth" criterion was replaced by a sup over 8 perturbation phases, because the endpoint term is phase-dependent.
  - T1's radial-edge test was refined from a/c = 1e-3 to a/c = 1e-6 with a resolved φ-quadrature (NP 256 → 8192). The edge limit then converges ∝ a/c: 7.1e-4 at k = 3.4.

The full history is in `timeline/TIMELINE_UTC.log` and the final scripts.

---

## 6. Phase B: unblind and replay

**Phase B steps.**
- **Unblind** at 2026-12-19T00:52:04Z. Opened for the first time: STATUS.md, HANDOFF.md, verify/AUDIT.md, verify/{identities,falsify,guard}.py, reproduce.sh, build.sh, the logs, milestone.json, PACKAGE.sha256 and INPUTS.sha256.
- **Snapshot.** `cp -Rp` of the package into `replay/frontier_c_l2_filter_bridge/` (files made read-only; root left writable for `.replay.*`). The 11 pinned inputs were copied into `replay/` with the same relative layout, so that `--with-inputs` resolves inside the audit directory.
- **Pins checked before the replay.**
  - The 15 PACKAGE.sha256 entries match my START pins exactly.
  - The 11 INPUTS.sha256 entries match both in place (read-only) and as copies.

| Check | Result |
|---|---|
| Replay #1: `sh verify/reproduce.sh --with-inputs`, `PYTHON=python3.15` (3.15.0, as in build.log), pdfTeX 1.40.29 / TeX Live 2026, poppler 26.02.0 | **exit 0, 3 s.** "Verified 15 artifacts, local receipt and full inventory" (before and after); "Matched 11 read-only inputs" (before and after); **44 exact paired checks**; **24 deterministic adversarial pairs** (both logs `cmp`-identical to the shipped logs); Pages 24, letter; "Final TeX pass clean"; "24 pages, 17 results, 67 equations, 0 final warnings or box issues"; "Byte-identical PDF 81a067d7e1f79de0bd3b2312e35ee32af52d42baf5a0c467aad5c2da72559131" |
| Replay #2: same, with Python 3.10.14 | **exit 0**, identical output (version-robust) |
| Independent kept build (`build.sh` into `.work`, outputs moved to `replay_logs/independent_build/`) | `cmp` identical to the shipped `paper/main.pdf`; 24 pages; CreationDate = ModDate = 2026-12-18 12:00:00 UTC (`SOURCE_DATE_EPOCH = 1797595200`, `\pdftrailerid{}`). My own broader log scan: final pass has 0 warnings, 0 over/underfull boxes, 0 undefined references, 0 missing characters; pass 1 has 205 undefined references, the normal first-pass state; passes 2–3 clean. The only "warning"/"rerun" substrings are package banners (`infwarerr`, `rerunfilecheck`) and the line "File `main.out' has not changed" |
| NEG-1: same three passes **without** SOURCE_DATE_EPOCH | PDF **differs** (CreationDate 19:56:36 EST). The byte-identity test is non-vacuous. |
| NEG-2: tampered snapshot copies run through `guard.py package` | one trailing space in main.tex ⇒ "Changed artifact paper/main.tex" (exit 1); one altered identities.log line ⇒ "Changed artifact verify/identities.log" (exit 1); stray file ⇒ "Unexpected inventory" (exit 1) |
| milestone.json | `unfiled: true`, `review.status: pending`; evidence list binds exactly the 14 manifest files other than itself (enforced by guard) |

**Concordance of the author's checks with my blind checks.**
- **Author's 44 pairs.** They are matched by my independent blind checks: mixed curl, 40c/240c/−480, Gaussian zero density, oscillator transport, chord/turn-derivative/Jacobian, the three-cost balance and log boundary for ν ∈ {1, 1/2, 1/7}, virial identities, the circular layer ω²(c−a)²/16, and the reflected-kernel adjoint. The exceptions are the tautological pairs in ES-5.
- **Author's 24 pairs.** They are finite diagnostics, and the package labels them so. Wherever they overlap my checks (filters, sparse trains, logarithmic oscillation, velocity cutoff, Kato-type spectrum), my blind scripts reach the same conclusions independently and with explicit negative controls.

---

## 7. Scope alignment: paper ↔ STATUS ↔ HANDOFF ↔ AUDIT ↔ milestone.json

| Item | Paper | STATUS / HANDOFF / AUDIT / milestone | Aligned? |
|---|---|---|---|
| Rung 7 contract | 7 disclaimers (B0): "Neither the unrestricted square-cost …", "There is no proof here of an open set", "It is not a counterexample", … | STATUS: "**The original Rung 7 contract remains open, including the spherical decision**"; milestone: "Rung 7 remains open"; HANDOFF: "No general yes or no" | **Yes. No overclaim.** |
| Square cost ⇒ selection | Only under the extra L¹ (1−ζ*) condition (Thm 1), the weight (Thm 2), or (4.8) | Same, with "no twist condition" and a.e./L¹ energy limits; proof l.654–661 covers both tests | Yes |
| p > 8/9 | Thm 2 / (1.5) | "p > 8/9"; "No claim of optimality or particle-by-particle convergence" | Yes |
| δ^{2/3} layer | Prop 11; (5.17) | "a layer of phase volume O(δ^{2/3}) … does not dispose of the layer for a fixed nonzero launch" | Yes. Volume checked by hand: ∫j dj dI over I(I+j) ≲ δ^{2/3} is O(δ^{2/3}). |
| Props 13–14 | Static self-consistent case; passive driven case | "Its self-consistent realization has **static force** … That drive is external. Neither example decides the coupled question." | Yes. ES-3 concerns the proposition's own wording only. |
| Thm 15 / (7.6) | Amplitude bounds with transients; joint limit | "They do not decay to zero for fixed δ"; "It does not provide a finite time integral on one trajectory" | Yes |
| Props 16–17 | (8.1), (8.2) and (8.4) open | "Both the inverse and the source estimate remain assumptions" | Yes |
| Numerical inputs | "No numerical result is a proof input" | STATUS: "No numerical spectral premise at k = 3/2, 2 enters"; AUDIT: diagnostics supply no proof inputs | Yes. The 3/4 constant is analytic upstream; my B6 numerics corroborate it. |
| Naming in the brief | [fixed] = `rung7_fixed_launch_decision` ("Release 36"); [rage] = `track_b_alltime` ("Paper 5A") | STATUS uses "Release 36" for L_n and B, and "Paper 5A" for the variance input of (7.6) | Yes (mapping consistent) |
| Review status | — | STATUS: "Independent proof review pending"; milestone: unfiled, pending; "No enqueue, synchronization, shared edit, external review or submission" | Yes |

---

## 8. Timeline (UTC; from `timeline/TIMELINE_UTC.log`)

| UTC | Phase | Event |
|---|---|---|
| 2026-12-18T23:17:15Z | START | Audit directory created; SHA-256 and stat of all 16 package files pinned |
| 23:17:20Z | A | Blind reading of `paper/main.tex` begins. It was the only package file opened in Phase A. |
| 23:37:57Z | A | Reading of main.tex (1872 lines) finished; blind notes A1–A3 written |
| 23:39:58Z → 2026-12-19T00:03:16Z | A | Final runs B0 (23:39:58), B1 (23:43:48), B2 (23:46:12), B3 (23:49:49), B4 (23:56:18), B5 (00:03:16), all PASS |
| 00:18:49Z, 00:31:01Z | A | Stopped two of my own slow B6 runs (by PID); B6 rewritten |
| 00:50:47Z | A | B6 final run: ALL PASS (FE Antonov; Prop 11 adversarial) |
| **00:51:58Z** | **FREEZE** | 19 blind files hashed into `hashes/BLIND_FREEZE_SHA256.txt` (manifest SHA-256 `49c4cdc2…3ddf4e`); `blind/` set read-only |
| **00:52:04Z** | **UNBLIND** | First opening of STATUS, HANDOFF, verify/*, milestone.json, PACKAGE.sha256 |
| 00:55:39Z | B | Snapshot created; 11/11 inputs and 15/15 manifest hashes matched |
| 00:55:51Z → 00:55:54Z | B | Replay #1 (Python 3.15.0): exit 0 |
| 00:56:13Z | B | Independent kept build: `cmp` identical |
| 00:56:37Z | B | Negative controls NEG-1 and NEG-2 |
| 00:56:44Z → 00:56:47Z | B | Replay #2 (Python 3.10.14): exit 0 |
| 00:58:34Z | END | END SHA-256 and stat identical to START; blind freeze re-verified (19/19); 11 inputs unchanged |
| after report | END | Final post-report re-verification; see `hashes/FINAL_VERIFY.txt` and the last timeline lines |

---

## 9. Zero-mutation proof: start and end hashes

The START pin is `hashes/START_SHA256.txt`, taken at 23:17:15Z, before any reading. The END check is `hashes/END_SHA256.txt` at 00:58:34Z. Stat (size|mtime|mode) for all 19 entries, directories included, is identical in `hashes/START_STAT.txt` and `hashes/END_STAT.txt`. No package file has an mtime newer than the START pin.

| File (`frontier_c_l2_filter_bridge/…`) | SHA-256 at START = END | Match |
|---|---|:---:|
| HANDOFF.md | `6b9233f99afeb6e4f0fe2800eb267b131825479c2978eb97ce619e3b7fbf5d75` | ✓ |
| milestone.json | `37aeb57e1ffac9f7cab381c802838aad91c6796a29c87b7ea16ace5ce4ecc235` | ✓ |
| PACKAGE.sha256 | `915b53b2b2adb4dcb78e3ee5cadecd15a556ac79837f7339e8ec590384459dc4` | ✓ |
| paper/main.pdf | `81a067d7e1f79de0bd3b2312e35ee32af52d42baf5a0c467aad5c2da72559131` | ✓ |
| paper/main.tex | `8152619d34da04eab99d72dce460e6d0b5742b3e637eb2720024537cf3b1d1ee` | ✓ |
| STATUS.md | `8f4fe2d42b8c73fb357dc9d2a289f33594d27f4bb7aad73413e5dde1c2c1d1f8` | ✓ |
| verify/AUDIT.md | `7c2eaea3c0f91f0812ccf641cb0f3714e553b991c6b3d9f84649bd1f700b71fd` | ✓ |
| verify/build.log | `24e4cb1c48449754c5b98a90c32e717da36658bb3f9e504aa443e5bc5a2573af` | ✓ |
| verify/build.sh | `7b1d88810efecd0bf6e273c56d146f7b0548039a298fb8f58b8ed05c02dc0ef3` | ✓ |
| verify/falsify.log | `cda7b1678daa04ca1b83ee9e8ca2977507c26426113ba355e48de892ed430a5d` | ✓ |
| verify/falsify.py | `e18a1a14d72c47b68acb397e683a75c5cbb77a8831c418580399bbc3977bd516` | ✓ |
| verify/guard.py | `06027436309c6200a325c89658e9d19ab2fea810106fe55f9dbcffe89f9d3644` | ✓ |
| verify/identities.log | `f864d998835cc8097286e7db3a01556c8ad00250449235a79dd23ba2949febaf` | ✓ |
| verify/identities.py | `e17c202b8aef789c7f3e7fee30abfa7d3480faae57afa8145823e54228a58be2` | ✓ |
| verify/INPUTS.sha256 | `06bfb4ab9b5a5d0bf11310136f561a48894fce19a4b79d8e8c9a493be5327e1a` | ✓ |
| verify/reproduce.sh | `f89070040fd039f35dc47f1c833e25c4d5fb5eb6d2405bba69d5718b3bcdfe46` | ✓ |

The 11 read-only sibling inputs listed in `verify/INPUTS.sha256` were not part of my START pin, because the brief pins only the package. They were verified in place against the package's own pins at 00:55:39Z and again at 00:58:34Z: 11/11 matched both times.

---

## 10. Hygiene disclosure

* **Writes.** Every file created by this audit is inside `independent_audit_frontier_c_shot2_20261218/`. In detail:
  - scripts set TMPDIR, XDG_CACHE_HOME and MPLCONFIGDIR to `scratch/`;
  - LaTeX ran only inside the snapshot (`.replay.*` and `.work`, both removed) and inside the NEG-1 copy (removed);
  - the tamper copies were removed after recording `replay_logs/negative_controls.txt`.
* **Harness side effects outside the audit directory, not made by my scripts.** For each shell call, the Claude Code harness writes a small cwd-tracking file under `/tmp` and a stdout-capture file for background tasks under `/private/tmp/claude-501/…/tasks/`. Script output went to logs in `blind/logs/`. The capture files therefore hold only echo and `tail` lines, which are copies of lines from those logs. The harness also takes its own git-status snapshot at session start and compaction.
* **No git command** was issued by me. **No registry, memory or shared-file update** was made, as the brief requires; this overrides the default research-handoff instruction.
* **Package access was read-only:** `cat`, `sed`, `grep`, `shasum` and `stat`. The END stat and hash comparison proves no mutation.
* **Threads:** OMP/OPENBLAS/VECLIB/MKL/NUMEXPR = 1 and `nice -n 10` for all scripts and replays. Only my own processes were stopped, by PID.

---

## 11. Recommended edits for the author (all non-blocking)

1. Cite (2.1) where Lemma 3 asserts the C_nδ cost on [−n,n], and where Theorem 10 uses ‖Ḃ‖_H ≤ C_mδw_m on t<0 (ES-1).
2. In (2.5) and in Prop 5, say that C² potentials suffice, by density, given the flow bound (ES-2).
3. Prop 13: replace "self-consistent near-stellar solutions" with "self-consistent solutions near a harmonic-core equilibrium (outside the polytrope class)" (ES-3).
4. Relabel the tautological diagnostic pairs, or replace `radial clock on oscillator` with an actual u-quadrature. Adjust AUDIT.md's "checked against the oscillator" accordingly (ES-5).
5. Optional: point the STATUS link for Theorem 15 at p.19 (ES-6).

---

## 12. Audit directory manifest

```
REVIEW_FRONTIER_C_SHOT2.md          this report
blind/                              frozen (read-only) Phase A: B0–B6 scripts, logs/, NOTES_A1–A4, run_blind.sh
hashes/START_SHA256.txt, START_STAT.txt, END_SHA256.txt, END_STAT.txt, BLIND_FREEZE_SHA256.txt, FINAL_VERIFY.txt
timeline/TIMELINE_UTC.log           UTC event log
replay/                             read-only snapshot of the package plus the 11 pinned inputs (same relative layout)
replay_logs/                        reproduce_py315.out, reproduce_py310.out, independent_build/, negative_controls.txt
scratch/                            empty (tmp/cache for single-threaded runs)
```
