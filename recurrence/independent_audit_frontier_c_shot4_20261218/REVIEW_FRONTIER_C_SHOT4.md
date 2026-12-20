# Independent blind cross-model audit · Frontier C · Shot 4

**Target:** `recurrence/frontier_c_fgr_and_crossing/` ("A radial gap in the pure Lane–Emden star", research draft dated 18 Dec 2026, written by GPT-6.3-Astra max; 22-page PDF, 1759-line `main.tex`, 15 numbered results, 39 labeled equations)
**Auditor:** Claude Opus 5.5 (Claude Code), a different model family from the author
**Protocol:** two-phase blind. Phase A used `paper/main.tex` only. Notes and scripts were then frozen and hashed. Phase B unblinded the package and replayed it in a read-only snapshot.
**Audit directory:** `recurrence/independent_audit_frontier_c_shot4_20261218/`. Every file this audit created is inside it.

---

## 1 · Verdict

**ACCEPT the mathematics as stated, with minor revisions (no F, no SG, no FS).**

* **Theorem 1 holds, with Lemmas 2–4, and is purely analytic.** Theorem 1 is the pure-star crossing 8/125 < ω₀² < 12/125 < 97/1000 < Σ², with max over E=E₀ of Ω² < 71/500, for 1 < k ≤ 1+10⁻⁴.
  * I re-derived every error budget by hand.
  * Every polynomial sign was confirmed in exact rational arithmetic by three independent Bernstein routes, plus Sturm root counts.
  * All 17 rows of the §5 certificate table match exactly: floor value, minimizing index and degree.
  * Both integral certificates M_j < 𝒫Z_j hold, with Z_j(1)=0.
  * The proof uses no ODE values, no sampled sign tests and no interval or floating-point enclosures.
  * An independent numerical cross-check agrees: Σ² = 0.10026, max over E₀ of Ω² = 0.12641, a Ritz upper bound ω₀² ≤ 0.08746, and y(r_o) = 0.27.
* **Propositions 5, 7, 8 and 9 and Theorem 6 hold.**
  * The virial row (c,V)_X = −‖h‖²_X/2 holds.
  * The exterior coercivity P_oo ≥ (23/588)·I holds. The same chain actually gives 0.087, and sharper numerics give 0.148.
  * The Schur reductions and the exact unresolved condition c_s − P_s(W_c)_i ∈ P_s(ker T_i) hold.
  * Three proof passages are compressed sketches. Each is locally repairable (L-1, L-2, L-3).
* **Theorem 10 and Lemmas 11–12 hold in outline.**
  * The signed work bound is C(δ^{7/9} + δ^{10/9}√log(2/δ)·T).
  * The exponent bookkeeping checks exactly. Constants are unspecified (L-4).
* **Corollary 13 holds, conditional on inputs the paper labels provisional.** Its time bound c_d κ^{-5/9}/√log(2/κ) depends on [first, Secs 5–7] and [three, Thm 1].
* **Proposition 14 holds as a sketch,** and it is explicitly not a Vlasov–Poisson solution.
* **Proposition 15 holds.**
* **Scope alignment is exact. There is no overclaim** on Rung 7 clause 6 (all-future common box), clause 7 (recurring absolute force gap) or the nonlinear FGR sign. All three are stated as open in `main.tex`, STATUS, HANDOFF, AUDIT and `milestone.json`.
* **Replay passes in full.**
  * 16/16 PACKAGE hashes, the receipt, 17/17 pinned inputs and the contract text all check.
  * The three diagnostics are byte-identical, and all of the package's negative controls fire.
  * The three-pass PDF rebuild has zero warnings and is byte-identical.
* **Zero mutation of the target.** All 17 start and end SHA-256 hashes, the directory tree, sizes and mtimes are identical (§9).

**Rung 7 remains open in both directions,** as the paper itself says.

---

## 2 · Finding-code rubric and counts

| Code | Meaning | Count | Items |
|---|---|---:|---|
| **F** | Fatal: a numbered result is false, or its proof cannot be repaired within the paper's framework | **0** | none |
| **SG** | Substantial gap: an essential step is missing or needs a new idea or argument | **0** | none |
| **LRG** | Locally repairable gap: a step is asserted with insufficient argument but can be repaired locally with standard tools, without changing any statement | **4** | L-1 simplicity/isolation of ω₀; L-2 regularity and boundary values; L-3 Thm 6 corner factorization; L-4 Thm 10/Lem 11 compressed constants |
| **FS** | Formula/sign slip: a wrong constant, sign, exponent or formula that does not affect the conclusions | **0** | none. Every displayed formula and constant I re-derived is correct. |
| **ES** | Exposition/scope: wording, cross-references, placement of claims, implicit hypotheses, scope phrasing or evidence description | **3** | ES-1 symbol overloading; ES-2 Prop 8 polynomial wording; ES-3 uncited STATUS sentence |

The rubric expansions follow the sibling reviews `independent_audit_frontier_c_shot1_20261218` and `independent_audit_frontier_c_shot3_20261218`. I read those after the freeze, for the code definitions only.

### 2.1 Blind-to-final reconciliation

| Blind item (frozen) | Final | Reason |
|---|---|---|
| LRG-1 simplicity/isolation (ll. 400–457) | **Kept → L-1** | HANDOFF §1.5 supplies a step the manuscript omits (see L-1). This confirms the gap is real and local. |
| LRG-2 regularity + K_pv/T boundary values (ll. 562–607, 634–656) | **Kept → L-2** | Not elaborated anywhere in the package. AUDIT says "cannot establish the infinite-dimensional arguments". |
| LRG-3 Thm 6 corner factorization (ll. 738–764) | **Kept → L-3** | Not elaborated elsewhere. |
| LRG-4 Thm 10 / Lem 11 constants (ll. 1206–1242, 1411–1426) | **Kept → L-4** | Not elaborated elsewhere. |
| FS-1 (blind "framing/scope": Cor 13 and others rest on provisional inputs) | **Withdrawn (not a defect)** | In blind I misexpanded FS as "framing/scope". The dependence is labeled "provisional inputs" in `main.tex` (ll. 1102, 1463–1465), STATUS §2–3, AUDIT rows 3 and 5, and `milestone.json` `scope_limits`. |
| ES-1 symbol overloading | **Kept → ES-1** | |
| ES-2 Prop 8 Legendre wording | **Kept → ES-2** | |
| ES-3 Thm 1 "1 ≤ k" vs abstract "1 < k" | **Withdrawn** | The theorem, the sentence after it (l. 132), STATUS and milestone all state that k = 1 is the weighted linear limit outside the contract. |
| — | **New in Phase B: ES-3** | STATUS l. 57 states an uncited result (§3). |

---

## 3 · Findings in detail

**L-1 (LRG). Simplicity and isolation of ω₀ (§4.1, ll. 400–457).**

What holds:
* The crossing itself is fully proved: b(0) ≤ 3/4, b(√β) > 1, the top eigenvalue increases strictly, and z²‖j‖² = 𝒜(j).
* The kernel formula and its positivity are verified: Σ_l sin(lθ)sin(lθ′)/(l²−d²) = π sin(dθ_<) sin(d(π−θ_>))/(2d sin πd) (A4 #1, error 3·10⁻¹⁰).

What is compressed:
* The Perron–Frobenius step: approximating sign-changing maximizers, monotone convergence for the nonnegative kernel, and positivity on all of (0,R)².
* The analytic-Fredholm and compact-perturbation step: "local H² potential bounds and local compactness of gradients".
* A step present in HANDOFF §1.5 but absent from the paper. X contains fields whose derivatives are supported outside the star. Such fields contribute zero to the compact lift form after nonzero-harmonic projection, so they vanish on a maximizing eigenvector with positive eigenvalue. This is needed before identifying v with rv′ on (0,R).

Repair: add that sentence and a short Krein–Rutman citation. No statement changes.

**L-2 (LRG). Regularity and boundary values.** Two passages are asserted with no constants:
* The regularity paragraph (ll. 562–607): period in C^{2,α}, h in C^{4,α}, S in C^{4,α} and B in C^{3,α} near the resonant set.
* The Hölder/trace-class justification of K_pv + iT*T (ll. 634–656), for example "discard α < η^{1/8} at cost O(η^{1/16})".

Only qualitative conclusions (some α > 0) are used downstream, and standard elliptic estimates plus flow regularity repair it.

**L-3 (LRG). Theorem 6 factorization (factor), corner analysis (ll. 738–764).**
* The parity and Chebyshev-primitive structure is correct.
* Convergence of the corner series is asserted ("geometric bounds … at most exponential coefficient growth by their three-term recurrence") without estimates.

Everything downstream of (factor) checks: the Abel kernel k₁, its diagonal πk(u,u)/2, the F′ identity, the Volterra iterates z^{j−½}B(½,j)/(j−1)!, and the C^{1,η} claim for f with η > ½ (A4 #4–#6, hand derivation).

**L-4 (LRG). Theorem 10 / Lemma 11 constants.**

Asserted rather than proved:
* Lemma 11: "the slice functions … have a uniform positive Hölder exponent with constant at most polynomial in |m|".
* Theorem 10: the free-flow derivative O(1+|t|) through s₁ = 0, including the J = 0 limit (ll. 1411–1420).

Re-derived by hand and correct:
* a_E = −2a/((b−a)Q₁(a)) and b_E = 2b/((b−a)Q₁(b)).
* The fixed-period kernel bound C√s.
* The CL³ cycle count, the (folded) equation with z = nν + i/L, and the de la Vallée-Poussin filter.
* All exponents: L = δ^{−2/9}, δ^{2/3} = L^{−3}, Δ = δL² = L^{−5/2}, d^{−1/4}L^{−3/4} = L^{−1/2}, δL^{−1/2} = δ^{10/9}, δL = δ^{7/9}, and δ^{−10/9} = κ^{−5/9} (A6).

**ES-1. Symbol overloading.** Several symbols carry multiple meanings:
* d: the residual tolerance 12·10⁻⁶ (§2), −h′/(λ²−ω²) (§7), the trim (§10) and L⁻¹ (§9).
* 𝒜/A, B/ℬ, C/𝒞, L, P/𝒫, Q, R/ℛ, T and Y each carry 2–4 meanings.

The text flags only the B clash (l. 557). No error results, but it impedes refereeing.

**ES-2. Prop 8 (ll. 953–966).** "The tests 1, 2s−1, 6s²−6s+1 begin a dense polynomial family" sits next to "real orthonormal polynomials y_j in Y_λ". These are shifted Legendre polynomials, orthonormal for ds, while the y_j are orthonormal for the weighted Y_λ measure. The package's `response.py` orthonormalizes correctly; it is the wording that could mislead.

**ES-3. STATUS l. 57** states "The time-reversed incoming solutions have a common box and zero late diameter." This is not in `main.tex`. Its source is Shot 3 `main.tex` l. 93. Add the pointer. It is not an overclaim, since it is an obstruction statement.

**Observations (not defects).**
1. **The paper's constants have slack.**
   * The residual tolerance d = 12·10⁻⁶ has about 2× slack: the inequality holds down to d = 6·10⁻⁶ and fails at 5·10⁻⁶ (A8).
   * The bound 7/50 on 𝒟(F₊) is loose: sup 𝒟(F₊) = 0.12680, and the true max over E₀ of Ω² is 0.1264.
   * 23/588 is conservative.
   * Lemma 2 spends its |H−Y₊^p| ≤ ε budget exactly, but strictly, since 2/(5e) < 3/20.
2. **The logged "sampled r_o" comes from the split-basis run.** `response.log` shows "sampled r_o = 3.14213" in the split-basis run, whose own ω² = 0.089766 is about 3% above the global-basis 0.08711. My validated period quadrature gives r_o = 3.14215 at that ω²: agreement to five digits. At ω² = 0.08711, r_o = 3.191, still below the split radius 3.25. AUDIT already notes that the two bases "approximate the first field differently". Diagnostic only.
3. **Page count.** The brief says 21 pp.; the PDF has 22 pages, and the replay asserts 22.

---

## 4 · Result-by-result verdict table

| # | Result | Line / page | Verdict | Independent evidence | Findings |
|---|---|---|---|---|---|
| 1 | **Thm 1** Pure-star crossing and separation | l. 111 / p. 2 | **Holds as stated** (1<k≤1+10⁻⁴; weighted k=1) | A1, A2, A3 (17/17 rows), A8; hand budgets 3ε, 37.1ε<40ε, 41ε<50ε, 9.3ε<10ε; implications λ²∈(0.256,0.384), 4Σ²>0.388, max over E₀ of Ω²<0.142<λ²; A7 physics | L-1 |
| 2 | **Lem 2** Residual and error | l. 155 / p. 2 | **Holds** | A1 P1–P5 exact (min slack 2.36·10⁻¹¹ > 0); energy argument for r(y−Y) with decreasing secant; LE solve: R = 5.35528 < √29, actual error ≤ 27% of budget | — |
| 3 | **Lem 3** Lower comparison 𝒜(g) > (8/125)‖g‖² | l. 292 / p. 4 | **Holds** | A2 L3 (exact 2-D Bernstein in x₁, Sturm in t on [0,1]²); A3 C₀–C₄; A8 N4 (α = 12/125 fails); Beta(k,5/2) law and moments (A4 #10) | — |
| 4 | **Lem 4** Upper comparison, trial g = (x·v)(1+r²/29−u) | l. 347 / pp. 4–5 | **Holds** | Identity (4.5) incl. prefactor 29^{5/2}/2 re-derived; A2 L4a/b, Z₁(1)=0; A8 N5 (β = 11/125 fails); tilde Rayleigh quotient ≈ 0.0910 | — |
| — | **§5 table** (17 rows), (5.1) Bernstein rule, integer S_i rule | ll. 470–546 / pp. 6–7 | **Exact match** | A3: sympy substitution = paper's S_i formula coded from scratch = Sturm; package `polynomial.py` (homogeneous expansion) replayed byte-identically | — |
| — | Passage to isolated frequency, b(0) ≤ 3/4, b(√β) > 1 | ll. 394–468 / pp. 5–6 | **Holds**; simplicity sketched | A4 #1, #2; hand derivations | L-1 |
| 5 | **Prop 5** Both signs of K_pv on ker T | l. 658 / p. 9 | **Holds** | V_l = ((lΩ)²−λ²)(r²)_l/2; V_r = r(q+ρ−λ²) (A4 #8); M₂ budget; Z₂ row (A3); A8 N7; Riemann–Lebesgue positive direction | — |
| 6 | **Thm 6** Exact spatial lift W_c, TW_c = −b_* on the whole arc | l. 712 / p. 9 | **Holds** (qualitative existence) | (abel1) from (sine) re-derived; A4 #4–#6; f ∈ C^{1,η} η>½ re-derived | L-2, L-3 |
| — | Circle value (7.3) | l. 838 / p. 11 | **Holds** | A4 #3: S_p = d, 2S_rp = iωS_pp, (ω²−4λ²)S_rp = h″+Φ‴d, B₁/r₁ → h″d+Φ‴d²/2; generic-λ control fails | — |
| 7 | **Prop 7** (c,V)_X = −‖h‖²/2 and (PW,V) formula | l. 852 / p. 11 | **Holds** | A4 #7 ((D−iλ)C = {f₁,h}−wDB incl. φ″ cancellation; λ=ω control fails), #9; package virial row → −0.5038 | — |
| — | Range criterion (8.1), dual (8.2), Γ lower bound | ll. 920–950 / p. 12 | **Holds** | Fredholm alternative, ker A = ker A* = Z, (e_c,v) = −(r,y₁)−i(r,Tv) re-derived | — |
| 8 | **Prop 8** Bordered determinants | l. 952 / p. 12 | **Holds** | Row operation, left and right null vectors, Schur and Parseval re-derived | ES-2 |
| 9 | **Prop 9** y(r_o) < 1/3, P_oo ≥ (23/588)I, Schur factorization | l. 1019 / p. 13 | **Holds** | A5 (all constants; closed form 0.91279 < 565/588); D₃ row (A3); A7/U1 y(r_o) = 0.268–0.270 | — |
| 10 | **Thm 10** Signed passage work | l. 1165 / p. 15 | **Holds in outline** | Leg estimate, (ball), (folded), filter, path replacement re-derived; A6 exponents | L-4 |
| 11 | **Lem 11** Good frequencies, open dense | l. 1196 / p. 15 | **Holds (sketch)** | ‖𝒥_m‖ ≤ C|m|⁻¹a^{−1/4}, Schwarz-reflection argument | L-4 |
| 12 | **Lem 12** Two free resolvent estimates | l. 1245 / p. 16 | **Holds** | Both bounds re-derived (πL/|m|; |1−q|⁻²; C√s kernel; CL³) | — |
| 13 | **Cor 13** One box through c_d κ^{−5/9}/√log(2/κ) | l. 1490 / p. 19 | **Holds conditionally** on provisional [first], [three] (labeled) | A6 (δ^{−10/9} = κ^{−5/9}, 5/9 > 1/2); crossing argument re-derived | — |
| 14 | **Prop 14** Thin first contact on the invariant surface | l. 1551 / p. 20 | **Holds as a sketch**; "not asserted to solve VP" | Bathtub cost, Antonov second variation sign, Newton cross term | — |
| 15 | **Prop 15** Triangular excursion test | l. 1660 / p. 21 | **Holds** | A6: triangle kernel = second difference, ‖φ‖_X = 2R_b^{5/2}/√5, D_F ≥ √(5π)B_∞/(2R_b^{5/2}), scalar model 3.2638 ≥ 2, virial algebra | — |
| — | Contract audit table | l. 1703 / p. 22 | **Aligned; no overclaim** | §6 below | — |

---

## 5 · Independent check summary

### 5.1 Phase A (blind, frozen; `blind/`, manifest `hashes/BLIND_FREEZE.sha256`)

All scripts are single-threaded (OMP/OPENBLAS/VECLIB/MKL = 1) and run with `python3 -B`. No bytecode was written.

| Script | Scope | Result |
|---|---|---|
| `exactpoly.py` | Exact Sturm positivity over ℚ, exact Bernstein coefficients | helper |
| `A1_profile_exact.py` | Lemma 2 inputs: D₀≥1, Y′<0, tY≤1/8, the two residual inequalities (deg 24), Y(1) < −1/500; independent Lane–Emden solve at p = 2.5, 2.5001 | **ALL PASS** |
| `A2_orbit_trial_exact.py` | 𝒟(F₋) > 197/2000; 𝒟(F₊) < 7/50; Lemma 3 C̃ > 50ε on [0,1]² (2-D exact); G ≥ 0.36; \|B̃\| ≤ 2/5; 𝒫Z₁ − M₁ > 0; Z₁(1) = 0 | **ALL PASS**; 3 negative controls fail as required |
| `A3_table_bernstein.py` | Every §5 table row by two independent Bernstein implementations + Sturm | **17/17 rows MATCH EXACTLY**, all positive |
| `A4_symbolic_identities.py` | Sine-kernel Green sum; completion of squares; circle Taylor system; Abel iterates; F′ identity; double Abel = π; (D−iλ)C identity; V_r; D(x·v); ∫f₁rh_r = ‖h‖²/2; Beta moments | **ALL PASS**; 2 negative controls fail |
| `A5_exterior_coercivity.py` | Prop 9 constants and monotonicities | **ALL PASS** |
| `A6_exponents_constants.py` | Thm 10 / Cor 13 exponents; Prop 15 constants; scalar model; virial algebra | **ALL PASS** |
| `A7_physics_crosscheck.py` | Numerical LE profile, cutoff-orbit periods, 35-dim Ritz on g = σF(t,u,J²) (self-tests ∫wp_r²dv = ρ/4π, ⟨p_r²⟩ = 3y/(k+5/2) to 10⁻¹²) | Σ² = 0.10026 / 0.10025, max over E₀ of Ω² = 0.12641 / 0.12639, ω₀² ≤ 0.08746 / 0.08745, y(r_o) = 0.2696: **consistent** with Thm 1 and Prop 9 |
| `A8_negative_controls.py` | 7 adversarial perturbations (d → 5·10⁻⁶, perturbed N, perturbed Z₁, α = 12/125, β = 11/125, 𝒟(F₋) > 0.0993, virial constant 24/125) + 4 positive controls | **All behave as required** |

I found and fixed several harness bugs of my own during Phase A. None is a paper defect, and each fix is annotated in its script:
* A2: a negative-control threshold that was not tight.
* A4: SymPy `beta` simplification, a `heurisch` crash, and φ′(E) differentiation.
* A7: an empty-array edge case and a factor-2 angular normalization. The self-tests were added after this fix.
* A8: a non-tight control.

### 5.2 Phase B (`unblind/`)

| Check | Result |
|---|---|
| `reproduce.sh --with-inputs` in a snapshot copy with the recorded toolchain (Python 3.15.0, pdfTeX 1.40.29/TL2026, Poppler 26.02.0) | exit 0 in 5.6 s; log `unblind/replay_with_inputs.log` |
| Inventory + receipt | 16/16 PACKAGE.sha256 hashes; receipt unfiled/pending; its 10 evidence hashes are bound |
| Context inputs | 17/17 INPUTS.sha256 hashes; operative contract text (CONTRACT.md line 3) matches `main.tex` |
| Diagnostics | `polynomial`, `identities` and `response` logs byte-identical; one-byte mutation rejected for each |
| Package negative controls | All fire: changed trial, swapped multiplier, unsplit residual; missing width, wrong phase; two window omissions; pointwise substitutes; first difference; missing Schur source correction; reversed border row; reversed trace/correction; omitted virial term |
| PDF rebuild | Three passes, **0 warnings** ("Final TeX log clean"); five synthetic warning classes detected; 22 pages, 15 results, 39 equations; **byte-identical**, SHA256 `93f7db14…0774`; one-byte mutation rejected |
| Toolchain sensitivity | All three diagnostics byte-identical under Python 3.10.14 as well |
| `U1_radial_orbit_check.py` | Period quadrature = direct orbit integration (relative difference ≤ 1.2·10⁻⁹); centre limit Ω² → 4/3; r_o reconciliation (Obs. 2) |
| Cross-model agreement | Package grid ω² = 0.08711 < my Ritz upper bound 0.08746, inside (0.064, 0.096); package virial row −0.5038 → exact −½ |

---

## 6 · Scope alignment

| Claim | `main.tex` | STATUS | HANDOFF | AUDIT | milestone | Aligned? |
|---|---|---|---|---|---|---|
| Thm 1 analytic, no numerical inputs | ll. 66–67, 542–546, 1740–1741 | §1 | §1.4 | row 1 | summary | ✔ (verified exactly) |
| Rung 7 clause 6: one box for all future times | contract table "all-time spatial bound is open" | "**Open**" | §3.4 | row 5 | blockers | ✔ **no overclaim** |
| Rung 7 clause 7: recurring absolute force gap | "A fixed positive late gap remains open" | "**Open**" | §3.6 | — | blockers | ✔ **no overclaim** |
| Nonlinear FGR sign / coupled coefficient | ll. 704–706, 1002–1007, 1111–1114, 1738–1740 | "No such continuum border is certified … No nonlinear radiation law" | §2.6 | row 2; grid "floating-point observations only" | "exact radiation sign remain open" | ✔ **no overclaim** |
| Grid borders (−5.07, …) | not in paper | "no continuum error bound" | §2.4 "hypothesis to falsify" | "No reported floating-point value enters a theorem" | "Grid diagnostics are excluded from proofs" | ✔ |
| Time-reversed incoming solutions | absent | l. 57, uncited | — | — | — | ES-3 |

---

## 7 · UTC timeline

| UTC | Event |
|---|---|
| 2026-12-19T00:09:38Z | Confirmed the audit directory did not exist; target listed |
| 2026-12-19T00:09:42Z | 17 start SHA-256 hashes, directory tree, sizes and mtimes pinned (`hashes/start_*`) |
| 2026-12-19T00:09:46Z | **Phase A start.** Only `paper/main.tex` opened, in 9 chunks of ≤200 lines, with notes after each |
| 00:10–00:34Z | Blind notes NOTES_A01–A08; scripts A1–A8 written and run |
| 2026-12-19T00:34:45Z | **Blind freeze.** 26 files hashed into `hashes/BLIND_FREEZE.sha256` (manifest sha256 `392d8b76352bfde3275e4d99f655a72497175b0e248031da4cfa3cb056b09446`); `chmod a-w blind/*` |
| 2026-12-19T00:34:53Z | **Phase B start (unblind).** STATUS, HANDOFF, milestone, PACKAGE, verify/* opened |
| 2026-12-19T00:35:48Z | Snapshot tree built under `unblind/replay_tree/` |
| 2026-12-19T00:35:54Z → 00:36:00Z | `reproduce.sh --with-inputs` replay in the snapshot, exit 0 |
| 00:36–00:38Z | U1 orbit check, Python 3.10 sensitivity rerun, page-anchor and STATUS cross-checks |
| 2026-12-19T00:38:42Z | End-hash verification: identical (§9); blind freeze re-verified 26/26 |
| 2026-12-19T00:39Z | This report written |

---

## 8 · Hygiene

* **Writes.** Every file this audit created is under `independent_audit_frontier_c_shot4_20261218/`. Nothing was written into the target or any sibling directory.
  * The replay's `.replay.*` scratch and TeX caches lived inside the snapshot copy and were removed by `replay.py`.
  * The `--with-inputs` context files are byte copies inside `unblind/replay_tree/`. The originals were only read.
* **/tmp.** I wrote nothing to `/tmp` or the session scratchpad. One caveat: Claude Code's own background-task mechanism keeps a stdout capture file under `/private/tmp/claude-501/…` for the one backgrounded replay command. That command's output was redirected into `unblind/replay_with_inputs.log`.
* **Other rules followed.**
  * No git command was run.
  * The research-handoff registry was not touched. The user's instruction here overrides the CLAUDE.md handoff rule.
  * All computation was single-threaded with thread variables set to 1. Python ran with `-B` or `-I -B`, and no `__pycache__` was created anywhere.
* **Concurrent activity in siblings (not this audit).** A final scan found 110 files modified after my start pin in sibling directories:
  * `frontier_c_delayed_echo_closure` (29) and `frontier_c_harmonic_core_witness` (17);
  * the shot2 (4), shot3 (33), shot5 (24) and shot6 (3) audit directories.

  These belong to other sessions running in parallel. No command in this audit wrote outside `independent_audit_frontier_c_shot4_20261218/`; the sibling reads for `--with-inputs` were `cp` sources only. The target `frontier_c_fgr_and_crossing/` itself is unchanged (§9).

---

## 9 · Start / end hash table: zero mutation

All 17 files in `frontier_c_fgr_and_crossing/` (`hashes/start_hashes.sha256` = `hashes/end_hashes.sha256`, compared byte for byte with `cmp`):

| File | SHA-256 (start = end) |
|---|---|
| HANDOFF.md | `512b15f31cf4502285d5644882bcd4431e3bbe3f99281872d6bf87c25fe5e70d` |
| PACKAGE.sha256 | `6247ac5d29cd0952aee687c1353f245bee9b861ac7b681a3945cc32f6e3abd73` |
| STATUS.md | `e67312a4121352c9123f5baf9a366ed62f2a2818331b2d4fd25ed3356fa361df` |
| milestone.json | `5b744d7371c2f616afe417f364bd0b3e911fd215073a1e95fc2bf7ab850ad497` |
| paper/main.pdf | `93f7db14067f1a104b64d3d5efaafb41b6287f7aba4a05192d852708520b0774` |
| paper/main.tex | `b2019eeb92f2965a25947645f45d6c6586442b6d8d3d174d85a6717adfeda2ec` |
| verify/AUDIT.md | `daff4756a379b1c71c446289c31b9dada58df241e25c9bf3b94dd611e7dd5fe3` |
| verify/INPUTS.sha256 | `642e07a9890521fef3e9114106b9d8c2fe06e72cc26167e13576f2b7c355c302` |
| verify/build.sh | `deafc504abfab153e0f36c44af6a11ebacd3e2d440f4c020f763dda23ffbd368` |
| verify/identities.log | `6c665ef7cc6b729875f5e23aa0f97da1280c8bec2155b3c8a5f68451304c6536` |
| verify/identities.py | `53050ab9e622b3bf50159ddb93637199251f4efbc91f7a884d243777973f375d` |
| verify/polynomial.log | `dfb2620c25c8fcfdd56dff1b4241718ecb0813b85b25ef619f500c470d99d51f` |
| verify/polynomial.py | `615c49ca1c25f8affb0c0a04e109ed372c8801ccbccb4358abba2879c3cf275c` |
| verify/replay.py | `5ffe10b1a1bb37754ef1b02ff27cb31ce87214fe582f541f32a3b4c9b4c4b82a` |
| verify/reproduce.sh | `7a33acf9ced2335a2d2b3656e45320647d329243b706d47fbd4cc2ade647bb75` |
| verify/response.log | `1ec8ade0d11f725e52a5fdee45587c44c887ef66972efb50190bcbe2f42f279e` |
| verify/response.py | `30f4ea7801776a54cb0ef0d996b154baee8f8ee5bbabd7b4bd3035661637978a` |

Further checks on the target:
* The directory tree (`start_dirs.txt` = `end_dirs.txt`) and file sizes and mtimes (`start_mtimes.txt` = `end_mtimes.txt`) are identical.
* No dotfiles or `__pycache__` appeared in the target.
* At finish, the original tree passes `shasum -c PACKAGE.sha256` (16/16) and `shasum -c verify/INPUTS.sha256` (17/17). The 16 PACKAGE entries equal the pinned start hashes.

---

## 10 · Recommendations to the author (optional, none blocking)

1. Add the exterior-derivative sentence from HANDOFF §1.5 and a Krein–Rutman citation to §4.1 (L-1).
2. State the Hölder exponents and constants, or cite a standard source, for the regularity paragraph, the K_pv/T boundary values and Lemma 11 (L-2, L-4).
3. Give one explicit bound for the corner-series coefficients in Thm 6 (L-3).
4. Rename the four uses of d and disambiguate B/ℬ, L, P/𝒫 and T (ES-1). Reword the Legendre sentence in Prop 8 (ES-2). Cite Shot 3 for STATUS l. 57 (ES-3).

---

## 11 · Directory manifest

```
independent_audit_frontier_c_shot4_20261218/
├── REVIEW_FRONTIER_C_SHOT4.md         (this report)
├── TIMELINE_UTC.tsv
├── hashes/   start_hashes.sha256, end_hashes.sha256, start/end_dirs.txt,
│             start/end_mtimes.txt, start_time_utc.txt, BLIND_FREEZE.sha256
├── blind/    (read-only, frozen) NOTES_A01…A08, BLIND_SUMMARY.md, exactpoly.py,
│             A1…A8 *.py + *.log
└── unblind/  UNBLIND_NOTES.md, replay_with_inputs.log, U1_radial_orbit_check.py/.log,
              py310_{polynomial,identities,response}.out, pages_snapshot.txt,
              replay_tree/ (snapshot copy of the package + 17 pinned inputs)
```
