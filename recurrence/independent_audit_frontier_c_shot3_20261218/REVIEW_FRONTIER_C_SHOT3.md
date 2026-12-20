# REVIEW: Frontier C, Shot 3, "Outgoing orbits and the second harmonic"

**Strict blind, hostile, cross-model audit** of `recurrence/frontier_c_outgoing_and_fgr/`. Per the brief, the author model was GPT-6.3-Astra max; the package's `milestone.json` gives the producer as "Codex". The paper has 21 pages, 12 numbered results and 51 numbered equations.

- **Auditor:** Claude Opus 5.5 (Claude Code), single session, 18–19 December 2026 (UTC).
- **Protocol:**
  - Phase A (blind): `paper/main.tex` only. I wrote notes and single-threaded scripts with negative controls, then froze and hashed them.
  - Phase B (unblind): I read STATUS, HANDOFF, AUDIT, the verify scripts and milestone.json. I replayed `verify/reproduce.sh` on an isolated snapshot, ran mutation controls and checked scope alignment.
- **All outputs** are in this directory. The target package was treated as read-only throughout; report §8 shows the start and end hashes are identical.

---

## 0. Verdict

**SOUND AS A CONDITIONAL RESEARCH DRAFT. No fatal error, no substantial gap, no formula slip.**

| F | SG | LRG | FS | ES | OBS (not defects) |
|:-:|:-:|:-:|:-:|:-:|:-:|
| **0** | **0** | **1** | **0** | **7** | 7 |

- **12/12 numbered results are correct as stated.** They rest on the hypotheses the paper declares. The outgoing branch of [first] is declared at line 145: "The above are hypotheses wherever we use the outgoing branch". The real radial gap mode with [first, §3] regularity is declared at lines 943–945. The imported dressed equation and Γ are named in §7. Theorem 4 (escaping rearrangements) and Proposition 6 (endpoint trial) do not use the outgoing branch, and Theorem 5 is a stated conditional. No claim needs weakening.
- **The single LRG** (L-1) is the trace-class property of the singular part of K_pv in §8.1, which is only sketched. Standard tools complete it, and no statement changes.
- **The seven ES items** cover how scope and conditionality are presented, notation, two wording ambiguities, one implicit one-line step, and overstated descriptions of a few tautological diagnostic "controls".
- **The package is honest about what stays open.** Rung 7 stays open. There is no common outgoing phase box and no positive late force gap. Neither the stellar trace sign nor the endpoint crossing is decided. There is no nonlinear damping or Fermi golden rule law. Theorem 4's tip starts near zero energy outside {E<E₀}, and the paper says so (line 664).
- **Replay** of `sh verify/reproduce.sh --with-inputs` on an isolated snapshot exits with rc=0:
  - inventory, receipt bindings and the 15 pinned inputs agree, and the contract text matches;
  - both diagnostic logs are byte-identical, and each comparison rejects a one-byte mutation;
  - the PDF rebuild is **byte-identical** (SHA-256 `ae2056d8…c471`), with 21 pages, 12 results, 51 equations and a clean TeX log.
- **10/10 adversarial mutations are rejected,** including fully re-bound PDF and TeX mutations. A cross-toolchain replay under Python 3.10.14 is also byte-identical.
- **The target was not mutated.** 15/15 SHA-256 digests, sizes and mtimes are identical at start (23:19:32Z) and end (00:25:17Z).

---

## 1. Finding-code rubric (the project's legend, used verbatim)

| Code | Name | Definition |
|---|---|---|
| **F** | Fatal | A stated result is false, or its proof fails in a way that cannot be repaired without changing the claim. |
| **SG** | Substantial Gap | A step is missing or invalid, and repairing it needs a genuinely new argument or a materially stronger hypothesis. |
| **LRG** | Local/Repairable Gap | A step is missing or invalid, and standard tools repair it without changing any statement. |
| **FS** | Formula Slip | A wrong constant, sign, exponent or index in a formula that does not change any stated result. |
| **ES** | Editorial/Scope Slip | A defect in notation, wording, metadata, citation or scope description that affects no mathematical content. |
| OBS | Observation | Not a defect. |

The legend was taken after the freeze, during Phase B, from an unrelated earlier review in this repository (`independent_audit_c1_integrability_20261218/REVIEW_C1_INTEGRABILITY.md`). The blind summary used provisional codes. Its "FS-1/FS-2 (scope)" items are re-coded below as ES-1 and OBS-2, because FS means *formula* slip.

---

## 2. Result-by-result verdicts (12/12)

"Blind" means the verdict reached from `main.tex` alone, before the freeze; it is recorded in `blind/notes_*.md`. Script IDs refer to `blind/logs/*.log`.

| # | Result (label, lines) | What is claimed | Independent checks (blind) | Verdict |
|---|---|---|---|---|
| 1 | **Thm 1** "All future times" (`budget`, l.172) | Decomposition f = G+T+κP is transported by one wave map. The donation charge ∫(H−E_g)₊f(t) ≤ κA_* + o_d(κ) holds uniformly in future time. Also proved: the Casimir/rearrangement price (2.6) and the radial Antonov 3/4 bound (2.8). | s02: A1–A3 X-norm identities (exterior tail included); B1–B3 exact Casimir identity under 3 random rearrangements, with a negative control on a non-equimeasurable map; C1–C2 −D²s/s = 4πρ+m/r³ symbolically; D1–D2 Picone/Jacobi on Lane–Emden half-orbits, with g=1 as negative control; E1 4πρ ≤ 3m/r³ (n = 2.5, 3, 4), with a shell as negative control; F1 400 random trials give sup ratio 0.6015 < 3/4, and dropping the m/r³ term pushes it to 1.0. | **Correct** (conditional on the imported outgoing branch, which is declared) |
| 2 | **Thm 2** "Cost of a long flight" (`flight`, l.333) | (3.1): \|ΔH\| ≤ Cδ per monotone segment. (3.2): H ≤ Cδ and \|r−r_L\| ≤ C(1+u^{2/3}+√δ u). (3.3)–(3.5): ∂_tU_f = O(δ^{2/3}) via the split s = δ^{2/3}. Reaching H ≥ −δ takes time ≥ c₀δ^{−3/2}. The ceiling E ≤ E₀−d/6 holds for time c₀d/δ. A Chebyshev mass bound holds. | s03: A1–A2 optimal split ∝ δ^{2/3}, extremal slope 0.666667, with a negative control without a height bound; B1 ∫min(r^{−1/2}, r^{−2}) = 3; C1–C2 adversarial pumping toy over 4 J values and δ = 0.02 to 0.00125: min T·δ^{3/2} ∈ [0.474, 0.552], fitted exponent −1.497. | **Correct** (conditional, declared) |
| 3 | **Thm 3** "Escape and late diameter" (`late`, l.443) | v_∞ exists. B_∞ bound. Exact long-time mean N_*² = ‖U_e‖²+2B_∞ including the escaping kinetic energy (3.6). Diameter bound 𝔇 ≥ √(4π) limsup\|N−N_*\| (3.7). | s03: D1–D2 virial constants (n = 2.5, 3, 4); E1–E2 Kepler r ṙ/t → v_∞² or 0; F1 the translation cross term is maximal at b=0 and non-increasing (core–core, core–shell, shell–shell), with a signed density as negative control; F2 Plancherel vs Newton to 1e−10; G1 contrast factor 1+e^{γπ/β}. | **Correct** (conditional, declared). OBS-3: (3.7) holds in the stronger form √(4π)(limsup N − liminf N). |
| 4 | **Thm 4** "Initially bound escape" (`control`, l.515) | Smooth canonical rearrangements of f_e, arbitrarily close in phase C¹, with exactly its Hamiltonian, mass and joint (E,J) level volumes. Instantaneous energy is strictly negative on the support, with a per-datum margin. An open set escapes. The margins tend to 0. | s04: A1–A2 ∫{{H,S},S}F = −∫F′{H,S}² and the patch sign; B1–B3 the radial gradient shift keeps J, is canonical and gives ΔK = b₁σ²; C1 the IVT sign change under either reading of "−b"; D1–D2 dK_M/dt = p_r(M−m_t)/r² and Kepler monotonicity; E1 exp(C/ℓ)·(flat-edge C¹ size) → 0, with a power edge diverging as negative control; F0–F4 the tube flow is exactly divergence-free, moves the centre by A, is the identity off the tube and preserves area to 1e−9. | **Correct and unconditional** (does not use the outgoing branch). The honesty paragraph (l.660–666) is accurate: the tip starts at H = −c′σ (l.602), outside {E<E₀}, and no fixed deep margin is claimed. |
| 5 | **Thm 5** "An alternative to relaxation…" (`ret`, l.679) | Conditional: common box, equicontinuous passive depth b_t, zero late diameter, and a nowhere-locally-constant period. Then b_t → (E_c−H)₊ and f(t) → f_e uniformly. | s05b: action interpolation (5.2) dA_s/ds = (Ω₀/Ω_s)(W−⟨W⟩_s) by finite differences at 4 phase points in a perturbed Plummer potential: max rel. err 8.5e−10. Dropping the frequency ratio fails by 1e−1 (negative control). Hand checks of phase mixing, disk superlevels, (5.3) and the dual Antonov step. | **Correct as a conditional theorem**. The hypotheses are declared unverified on the growing branch. |
| 6 | **Prop 6** "A three-parameter trial at k=1" (`trial`, l.861) | At k=1 (p=5/2) the three-parameter spatial trial strictly improves on homology. Equality in (6.4) with Σ² would already suffice, via the non-stationarity of (6.5); no edge resolvent is used. No crossing is claimed. | s05: B1–B4 turn-formula algebra in SymPy (generic 7-coefficient A); B5–B6 T(a,b) turn formula vs direct period to ≤3e−8; B7 phase volume via L = 2π²T(b−a)Q(a)Q(b); C1 T increasing in both turns; E1–E3 Beta(1,5/2) moments 2/7, 8/63, 20/441 and E[p_r²] = 6y/7; F1–F2 the stationarity u-coefficient c(4πρ+m/r³−Σ²)+6A₁′/r; G1–G2 covariance signs; G3 R_min < R_hom; G4 the (1,1,0) remark ⇔ R ≤ Σ². | **Correct**. No overclaim: the comparison with Σ² is stated as open. OBS-1 gives numerics. |
| 7 | **Thm 7** "Real formula and sign certificate" (`sign`, l.989) | At λ=2ω with no invertibility assumption: (7.3) is solvable iff c ⊥ Z = N ∩ ker T. Γ = ‖h₀‖² + ((1+D₀²)⁻¹d₀, d₀) (7.5). Sharp dual supremum (7.7). | s06: T7-1 boxed formula vs ‖TW+b_*‖² on 40 random instances including N ≠ 0, Z ≠ 0 and Z = N (max rel. err 1.8e−14); T7-2 the dual quotient never exceeds Γ and the sharp pair (v = −Im W, y = Re r) attains it; T7-3/4 solvability ⇔ c ⊥ Z and ker(P−iT*T) = Z; T7-5 an exact cancellation gives Γ = 0 with ‖b_*‖ > 0; negative controls: c ⊄ Z^⊥ is unsolvable, and dropping c from d₀ predicts radiation wrongly. | **Correct** |
| 8 | **Prop 8** "No independent linear constraint…" (`dense`, l.1064) | T has dense range (Abel/Volterra injectivity of T*). The sine formula (7.8). | s06: P8-1 ∫dt/√(t(1−t)) = π (diagonal πK(a,a)/2); P8-2 (7.8) vs the Fourier coefficient on 3 isochrone orbits to 1e−10, with a sign flip as negative control. Hand check of the Volterra second-kind step. | **Correct** |
| 9 | **Lemma 9** "Vanishing traces and moving endpoints" (`boundlem`, l.1137) | K_z → K_+, compactness, (8.2), and the ξ^{σ/2} refinement (8.3) for zero trace. Uses the comparison interval [2ξ,3ξ] when the cutoff removes the slice at 0. | s06: L9-1 Hölder subtraction ≤ (1/σ+1/(1−σ))ξ^σ, rigorous; L9-2 a surface-slice model with zero trace has a bounded ratio for σ ≤ k−1 (k = 1.3, 1.6, 2.5); L9-neg with σ > k−1 the ratio blows up as ξ^{−0.177} (predicted −0.15), so (8.1) is needed; L9-3 exponent bookkeeping. The blind case analysis (interior, diagonal, surface; s ≥ ξ or s < ξ) is exhaustive. | **Correct** |
| 10 | **Prop 10** "Bordered determinant" (`border`, l.1301) | d_y ≠ 0 ⇒ compatibility and Γ > 0. Schur form. Analytic exterior-trace tail e^B B^{n+1}/(n+1)! (8.6). | s06: P10-1 d_y = det P·(b_*+TP⁻¹c, y) (30 instances); P10-2 d_y ≠ 0 ⇒ Γ > 0; negative controls: Z ≠ 0 and a cancelling field each force d_y ≡ 0; P10-3 det(1+J) = Σ tr(∧^jJ) with the tail bound verified at every n. | **Correct**. L-1 concerns the trace-class input in §8.1. |
| 11 | **Thm 11** "Radiation, cancellation or incompatibility" (`rad`, l.1378) | Forced law (9.1). Compatible case: ‖u‖²/t → 2λΓ; if Γ = 0, O((1+t)^{1−σ}). Incompatible case: limsup t^{−(1+σ)}‖u‖² > 0. No inverse or transversality assumed. | s07: A1–A2 (D−iλ)C = {g₁,h}+φ′DB for generic E, S, φ (2 dof, SymPy), with λ = ω and a dropped correction both failing as negative controls; B1 (9.1) on a random shell-block model (err 3e−14); C1–C2 pairing ratio 2λ/(q′²+λ²+ξ²); D1–D2 u_z = ξ·Laplace[e^{iλt}u] (err 3e−10); E1–E6 bound constant 4.42 ≤ 5, Plancherel π/4 exact, ‖u‖²/t → 2L_* (6.27610 at t = 1000 vs 6.28319), with L_* instead of 2L_* rejected; F1–F2 growth exponents 1−σ and 1+σ to ±0.01. | **Correct** (conditional on the gap mode, declared) |
| 12 | **Cor 12** "Point spectrum and bounded response" (`pole`, l.1510) | (9.8): lim ‖u‖²/t² = λ² sup\|(c,V)\|²/‖u_V‖²_*. Bounded response ⇔ p ∈ ran(𝔄−λ). Z₂ = Z under k > 2 or transversality. Exceptional frequencies are a null set (Sard). | s07: G1 atom mass = sup formula (2.249359 both); G2 no atom ⇒ bounded (sup 6.0); an atom gives quadratic growth (negative control). Hand checks of [p,u_V]_* = iλ(c,V)_X, the zero-trace L² criterion and 1-D Sard. | **Correct** |

---

## 3. Equation census (51/51)

`blind/s01_census.py` parses `main.tex` and resolves every `\label`, `\ref`, `\eqref` and `\cite`. The `replay.py` count of 51 `equation.*` labels in the aux file agrees.

| Section | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| Numbered equations | 2 | 8 | 7 | 4 | 3 | 5 | 8 | 6 | 8 | **51** |

All 51 were re-derived by hand in Phase A (`blind/notes_01…10`). The scripts check (2.2), (2.6)–(2.8), (3.1), (3.3), (3.4), (3.6), (3.7), (4.1)–(4.4), (5.2), (6.1)–(6.5), (7.3)–(7.8), (8.2)–(8.6) and (9.1)–(9.8) directly or through their component identities. **No formula slip was found** (FS = 0). Spot checks of the numbering: `diam` (3.7), `trialq` (6.4), `dualtrial` (6.5), `bound` (7.7), `det` (8.5), `series` (8.6), `quadratic` (9.8), `minus` (4.1), `boost` (4.2), `positive` (4.3), `tube` (4.4), `rate` (9.2), `super` (9.3).

---

## 4. Findings

### L-1 (LRG): the trace-class property of the singular part of K_pv is sketched (§8.1, ll.1284–1299)

Proposition 10's determinant (8.5) and the tail bound (8.6) need K_pv to be trace class.
- **What is done.** The regular part is handled in full: the spatial lift is Hilbert–Schmidt because point evaluation has norm² ≤ 1/r.
- **What is only sketched.** For the singular part the text says: "use the norm of a rank-one tensor … expand the difference by changing one factor at a time … integrate in a and use the same transverse subtraction."
- **Why it holds.** The argument is correct in outline. For fixed a, a slice form is a rank-one tensor of two X*-functionals. Its trace norm is the product of their norms. The subtracted difference is O(\|x′\|^σ) by the X*-Hölder modulus (8.4). So the subtracted numerator divided by \|x′\| is Bochner-integrable in trace norm, and the integral is trace class.
- **What is missing.** Measurability of the operator-valued integrand, the X*-Hölder estimate in a form uniform in a, and the inequality ‖∫·‖_tr ≤ ∫‖·‖_tr are not written down.
- **Repair.** Standard. No statement changes, and Proposition 10 is unaffected.

### ES-1 (ES): conditionality on imported inputs is not repeated in theorem statements or the abstract

- **Theorems 1–3** use the outgoing branch: (1.1), (1.2) and the past wave map from [first, §§5–7]. The paper itself calls that construction "provisional" (l.98).
- **Theorems 7–11 and Corollary 12** assume a real radial gap mode with [first, §3] regularity (l.943). They import the dressed equation (7.3) and Γ from [first, (4.1)–(4.2)], and use [first, Cor 7]. The periodic remark uses [first, Thm 6].
- **Where this is declared:** §1.1, l.145 ("The above are hypotheses wherever we use the outgoing branch"); §7, ll.943–945; STATUS ("taken as a provisional construction"); AUDIT.md.
- **Where it is missing:** the theorem statements. The abstract reads "On the growing branch of a surface instability…" and "For a gap mode of the pure star…" without the word *assumed*.
- **Effect:** none on mathematical content. A reader of a statement in isolation can miss the conditionality.
- **Suggested fix:** a one-clause "(under the inputs of §1.1)" or "(assuming a gap mode as in §7)" in the theorem headers and the abstract.

### ES-2 (ES): Theorem 3 uses E′ without its quantifier

(3.6) bounds B_∞ by Cδ(κA_*+o_d(κ))/(E′−E_g). The quantifier "for every fixed E₀<E′<0" appears only in Theorem 2.

### ES-3 (ES): heavy symbol overloading

These symbols are reused with new meanings across sections:
- c: scaling factor vs generic constant vs forcing;
- s: time vs r² vs \|x′\|;
- S: Hamiltonian generator vs the solution of (D−iω)S = h;
- A, B, C, D, L, P, T, Q and b.

The paper flags only P, T and c (and p at l.1361).

### ES-4 (ES): "Denote the quadratic coefficient by −b<0" (l.539–540) is ambiguous

It could mean the second derivative (4.1) or half of it. This is harmless: the intermediate-value step works under either reading once bL² > 2b₁ (s04 C1).

### ES-5 (ES): "For each sufficiently late member of this sequence" (Theorem 5, l.683)

"Late" refers to the index of the sequence (d → 0, κ small), not to time, which also appears in the statement. Clearer: "for all members beyond some index".

### ES-6 (ES): one-line steps left implicit in Theorem 1's proof

- The divided-difference step for (2.7) uses ‖G_t−G‖² ≤ 2 sup\|G′\|·D_G, which follows at once from (2.6) but is not stated.
- The period bound for the limiting core G_* is a forward reference ("by the divided difference formula" of §6). §6 resolves it at ll.833–835: positive lower bounds on m/r³ bound periods on compact domains.

### ES-7 (ES, package metadata): a few diagnostic "controls" are arithmetic tautologies

Examples in `verify/identities.py`:
- "atom control" `t**2 > 10*t` at t=80;
- "edge suppression", the monotone decrease of −4^j+8·2^j;
- "nonflat control" 8·2¹⁰ − 2 log 2¹⁰ > 0;
- "incorrect ballistic time" t > r₀ for t = (2/3)(8^j−1).

AUDIT.md lists these among fixtures that test "flat-edge loss" and the atom. They test nothing beyond integer arithmetic. AUDIT.md states correctly that no diagnostic enters any proof, so this affects no mathematical content. The other fixtures are meaningful: the 5 040-permutation price test, the shell virial, the Beta moments, the Poisson-to-time factor 2, and response.py's singular fixture, Schur check and dual bound.

### Observations (not defects)

- **OBS-1 (endpoint numerics; two independent implementations agree).** At k=1 the scale-free ratios are:
  - homology R_hom/Σ² = **1.0163** (blind s05: 1.0163; author response.log: 1.01632);
  - the (1,1,0) trial R/Σ² = **0.9376** (blind 0.93762; author 0.93761);
  - the grid trial (1,1,−1) R/Σ² = **0.9078** (author; my post-freeze u01 reproduces the quotient 0.091024 to 4e−6 and the same grid optimum);
  - the continuous optimum = **0.9076** (blind s05).

  The inequality the paper declines to claim (l.931–940, "We have not proved this inequality or the optimized one") therefore holds numerically with a 6–9 % margin. The paper is right not to assert it without certified bounds, which would need an upper bound on (6.4) and a lower bound on Σ² over the whole cutoff curve.
- **OBS-2 (imported band width is analytic).** [first, Lemma 2] proves Σ² ≤ 8M/R³ < 1/3 = (Ω_c/2)². It uses an exact Pohozaev-type identity (M/R < 5/7), Sturm comparison (R > √(120/7)) with rational bounds on π and sinh, and the Kepler period bound. I re-derived the chain. So §10's "None of the arguments uses … numerical inequality" holds including the import. Blind numerics: Ω_c/Σ = 3.65 (k=1), 4.64, 6.04, 11.0, 23.7, 78.5, 997 (k=3.4).
- **OBS-3.** (3.7) holds in the stronger form 𝔇 ≥ √(4π)(limsup N − liminf N).
- **OBS-4.** Theorem 4's C¹-smallness exp(C/ℓ − c/ℓ²) is purely asymptotic: in my model log(exp(10/ℓ)·size) is still +7.5e3 at ℓ = 1e−3 and only negative below ℓ ≈ 2.5e−4. The paper claims only the limit.
- **OBS-5.** Theorem 2's escape-time lower bound c₀δ^{−3/2} is essentially sharp in my adversarial pumping toy (fitted exponent −1.497).
- **OBS-6.** Theorem 4's intermediate-value step asserts that the total energy change is continuous in the flow time a and that the tube changes energy by o_ℓ(1) uniformly in a. Both are standard (smooth canonical maps; Ham is continuous under C¹ changes with bounded support).
- **OBS-7.** The replay is byte-identical under Python 3.10.14 as well as the recorded 3.15.0, which is stronger reproducibility than AUDIT.md claims.

---

## 5. Independent check summary

### 5.1 Phase A blind scripts (frozen at 00:19:27Z; `blind/run_all.sh`)

All scripts ran single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`), with `python3 -B -I` and no bytecode. Each comparison reports PASS or FAIL, and each adversarial negative control reports NEGCTRL-OK when it fails as expected.

| Script | Covers | PASS | NEGCTRL-OK | Warnings | Selected numbers |
|---|---|---:|---:|---:|---|
| `s01_census.py` | 12 results, 51 equations, refs, cites, labels | 17 | – | 0 | per-section counts 2/8/7/4/3/5/8/6/8 |
| `s02_thm1_identities.py` | Thm 1: (2.2), (2.6)–(2.8) | 24 | 6 | 0 | Antonov sup ratio 0.6015 < 3/4; 1.0000 without m/r³ |
| `s03_thm2_thm3.py` | Thms 2–3: (3.1)–(3.7) | 21 | 2 | 0 | min T·δ^{3/2} ∈ [0.474, 0.552]; slope −1.497 |
| `s04_thm4.py` | Thm 4: (4.1)–(4.4), flat edge, tube | 22 | 1 | 0 | tube det = 1.000000000; max \|DΦ\| 33/199/384 for ℓ = 0.2/0.1/0.05 |
| `s05b_action.py` | Thm 5: (5.2) | 1 | 1 | 0 | max rel. err 8.5e−10 |
| `s05_thm5_sec6_prop6.py` | §6 turn formulas, Σ, Ω_c, Prop 6 | 22 | 0 | 0 | Ω_c/Σ ≥ 3.65 on k ∈ [1, 3.4]; R_hom/Σ² = 1.0163; R_min/Σ² = 0.9076 |
| `s06_sec7_sec8.py` | Thm 7, Prop 8, Lemma 9, Prop 10 | 22 | 8 | 0 | Γ formula err 1.8e−14 (40 instances) |
| `s07_sec9.py` | Thm 11, Cor 12, (9.1) | 17 | 4 | 0 | ‖u‖²/t = 6.27610 vs 2L_* = 6.28319 at t = 1000 |
| **Total** | | **146** | **22** | **0** | `RUN_ALL PASS` |

### 5.2 Harness defects fixed during Phase A (none was a paper error)

Every failing check was traced to my own harness before it was changed. In the list below, "→" means "fixed by".
- **s02.** The X-norm omitted the exterior tail M²/R → added. NaN guard. The turning-radius parametrization was replaced.
- **s03.**
  - A single-orbit "sharpness" test was over-strict, while the paper claims only a lower bound → minimum over orbits.
  - 3-D box truncation of the force tail → exact Plancherel vs Newton for Gaussians.
  - NumPy deprecation → explicit `axes`.
- **s04.**
  - The patch was placed outside {F′ > 0} → moved inside.
  - The flat-edge limit was tested at ℓ outside the asymptotic regime → ℓ ≤ 1e−3.
  - The finite-difference area test was noisy → analytic tangent flow with a C³ septic bump.
  - A slow numerical derivative → analytic.
- **s05.** The scan included a-values outside the occupied turn region (a > a_max) → restricted to the region.
- **s05b.**
  - The bracket endpoint sat on a circular orbit; one test point was unbound.
  - QUADPACK roundoff at turning points → fixed Gauss–Legendre nodes.
- **s06.**
  - A relative-cutoff least squares inverted numerical noise when TN = 0 (Z = N) → absolute-threshold SVD.
  - The sine-formula check spiked from roundoff in θ(r) → orbit integrated in time.
  - Two criteria were re-specified because they were wrong for the asymptotics under test, not because the results disagreed with the paper. L9-1 went from a fitted slope to the rigorous bound ∫ ≤ (1/σ+1/(1−σ))ξ^σ. L9-neg went from a factor-3 threshold to the fitted exponent (observed −0.177 vs predicted −0.15).
- **s07.** An oscillatory-quadrature warning → exact SymPy Plancherel constant. A divide warning → `errstate`.

### 5.3 Phase B replay (isolated snapshot)

- **Setup.** `unblind/snapshot/frontier_c_outgoing_and_fgr` is an exact 14-file copy, plus the 15 pinned input files at their relative paths, so `--with-inputs` runs there. Before copying, the source was re-hashed: identical to start. In the snapshot, `shasum -c` confirms PACKAGE.sha256 and INPUTS.sha256 (29/29 OK).
- **Command.** `PATH=/opt/homebrew/bin:$PATH sh verify/reproduce.sh --with-inputs`, using Python 3.15.0, pdfTeX 1.40.29 (TeX Live 2026) and Poppler 26.02.0, the recorded toolchain. rc=0, 5 s (`unblind/logs/replay_py315_with_inputs.log`).
  - "Inventory and receipt agree (14 files)". "Read-only context agrees (15 files). Contract text matches."
  - identities and response logs: **byte match**, with a one-byte mutation rejected for each.
  - Build: Pages 21, letter, 461 140 bytes, "Final TeX log clean". "PDF byte match, one-byte mutation rejected". "Five warning controls rejected. 21 pages, 12 results, 51 equations". PDF SHA256 `ae2056d8e7b665c44a3c4c0e77343fcc4e1d9ebc23d72aab0b8ce65cc33cc471`, identical to PACKAGE.sha256 and to the receipt.
  - The inventory is re-checked after the scratch directory is removed. No `.replay.*`, `__pycache__` or `.make` is left.
- **Diagnostics content.** response.log reports: singular fixtures pass; at the k=1 endpoint, homology 0.101899, radial polynomial 0.094008, grid trial 0.091024 at (1,1,−1), Σ² 0.100263, Kepler 0.113929; screens at k = 1.01 and 1.10 converge, with primal = dual and constant test ≤ dressed; the Schur border check passes. All lines carry "DIAGNOSTIC ONLY" or "No proof of the sign in the continuum".

### 5.4 Adversarial mutation controls on throwaway copies (`unblind/logs/replay_mutation_controls.log`)

| Mutation | Expected detector | Result |
|---|---|---|
| M1 one byte appended to main.tex | digest | rc=1 "digest mismatch paper/main.tex" |
| M2 extra file in verify/ | inventory | rc=1 "inventory mismatch {'verify/extra.txt'}" |
| M3 pinned input (CONTRACT.md) changed | inputs | rc=1 "upstream changed …CONTRACT.md" |
| M4 main.tex changed and re-hashed in PACKAGE only | receipt binding | rc=1 "unbound evidence" |
| M5 identities.log changed and fully re-bound (PACKAGE + milestone) | replay byte check | rc=1 "replay mismatch identities" |
| M6 PDF byte flipped and re-hashed in PACKAGE only | receipt binding | rc=1 "unbound evidence" |
| M7 milestone `review.status` set to "accepted" and re-hashed | receipt scope | rc=1 "receipt scope" |
| M8 PDF byte flipped and fully re-bound | rebuild byte check | rc=1 "replay mismatch PDF" |
| M9 semantic TeX edit ("We certainly do not") and fully re-bound | rebuild byte check | rc=1 "replay mismatch PDF" |
| M10 equation (7.8) made unnumbered and fully re-bound | result/equation audit | rc=1 "numbered result audit" |

10/10 were rejected. The mutant copies were deleted after logging, and the snapshot was re-verified as pristine.

### 5.5 Cross-toolchain and post-freeze cross-check

- `sh verify/reproduce.sh` (standalone) under **Python 3.10.14** gives rc=0, with both logs and the PDF byte-identical (`unblind/logs/replay_py310_standalone.log`).
- `unblind/scripts/u01_prop6_crosscheck.py`, written after the freeze, uses my own Lane–Emden solver in the author's units:
  - homology, (1,1,0), (1,1,−1) and Kepler agree with response.log to ≤ 5e−6 relative;
  - Σ² agrees to 9.3e−4 with a quick trapezoid period; my more accurate blind s05 matches 0.100263 exactly after the 4π unit factor;
  - the grid optimum on the author's ¼-grid is (1,1,−1).
  - Result: `CROSSCHECK AGREE`.

---

## 6. Scope alignment: main.tex vs STATUS.md, HANDOFF.md, AUDIT.md and milestone.json

| Claim | main.tex | STATUS.md | HANDOFF.md | AUDIT.md / milestone.json | Aligned? |
|---|---|---|---|---|---|
| Rung 7 open: no common outgoing box, no positive late gap | §10 table (l.1607–1640) | bold first paragraph and table rows "Open" | §1 items 4 and 6 | milestone "blockers" | **Yes** |
| Outgoing branch is a provisional import | l.98, l.145 | "taken as a provisional construction" | item 1.1 | "neighboring proof drafts are provisional"; milestone "scope_limits" | **Yes** |
| δ = C_d√κ; time ≥ c₀δ^{−3/2} to reach H ≥ −δ; E ≤ E₀−d/6 for time c₀d/δ | Thm 2 (l.333–352) | Theorems 2–3 bullet | item 1.2 | – | **Yes** (wording matches) |
| ∂_tU_f = O(δ^{2/3}) via the split s = δ^{2/3} | (3.3) | – | item 1.3 | – | **Yes** |
| Thm 4: tip near zero energy, outside {E<E₀}, not on the past asymptote, no fixed deep margin | l.602 (η = c′σ), l.660–666 | bold sentence | item 1.5 ("H = −c′σ") | Thm 4 row; milestone "vanishing initial binding margin" | **Yes** |
| Thm 5 conditional; modulus and confinement are extra hypotheses | statement, l.679–690 | Theorem 5 bullet | item 1.6 | Thm 5 row | **Yes** |
| Prop 6: improvement over homology proved; comparison with Σ² open; endpoint outside the open interval | l.861–940 | Prop 6 bullet | item 2.5 ("No floating-point comparison settles…") | "endpoint primary-gap inequality is still unproved" | **Yes** |
| Thm 7 to Cor 12 assume a gap mode; stellar sign undecided; forcing prescribed | l.943–945, §10 | bold "Neither strict positivity nor exact cancellation is proved…" | items 2.1–2.4 | "assumed pure-star gap field"; milestone "Quadratic forcing is prescribed" | **Yes** |
| σ range 0<σ<1, σ ≤ k−1 | (8.1), l.1133 | Theorem 11 bullet | – | – | **Yes** |
| 21 pages, 12 results, 51 equations | replay | – | – | AUDIT replay protocol step 4 | **Yes** (verified) |
| Review pending, unfiled, no registry change | – | "Independent mathematical review pending"; "No external model review or shared registry change" | "Review remains pending" | milestone `unfiled: true`, `review.status: pending` | **Yes** |

No material scope discrepancy. Two minor notes: ES-7 (AUDIT.md overstates a few tautological controls), and the milestone's producer string "Codex" differs from the author model named in the brief, which I cannot verify and which is not a defect of the package.

---

## 7. UTC timeline (blind and unblind)

| UTC | Event |
|---|---|
| 2026-12-18T23:19:28Z | Session start; audit dir confirmed absent |
| 2026-12-18T23:19:32Z | Audit dir created; **start hashes pinned** (15 files; manifest sha256 `d97a9577…cec2`) |
| 2026-12-18T23:19:37Z | Start size/mtime stat; **Phase A (blind) begins**: `paper/main.tex` only (1666 lines) |
| 23:20:16Z – 23:43:39Z | Incremental blind reading in 10 chunks; `notes_01…10` written after each |
| 23:44:04Z – 2026-12-19T00:15:54Z | Blind scripts s01–s07 and s05b written and debugged (harness bugs only, §5.2) |
| 00:17:21Z | `notes_11_blind_summary.md` (provisional: no F, no SG) |
| 00:18:05Z – 00:19:21Z | Clean `blind/run_all.sh`: 8/8 PASS, 0 warnings, 146 PASS + 22 NEGCTRL-OK |
| **00:19:27Z** | **BLIND FREEZE**: 29 files hashed into `hashes/blind_freeze.sha256` (manifest sha256 `3e863562…dd07`); `blind/` made read-only |
| **00:19:38Z** | **UNBLIND**: first opening of STATUS.md, HANDOFF.md, verify/AUDIT.md, verify/*.py, milestone.json |
| 00:20:39Z | Pre-copy check: source package identical to the start hashes |
| 00:20:45Z | Snapshot built; PACKAGE and INPUTS manifests 29/29 OK |
| 00:20:54Z – 00:20:59Z | `reproduce.sh --with-inputs` replay (Python 3.15.0): rc=0, PDF byte-identical |
| ~00:21Z – 00:22:01Z | 10 mutation controls: 10/10 rejected |
| 00:22:13Z | Python 3.10.14 standalone replay: rc=0, byte-identical |
| 00:22:30Z – 00:24:00Z | Read response.py, [first, Lemma 2] and its proof, the §8.1 passage, and the rubric legend |
| 00:24:56Z | Post-freeze cross-check u01: AGREE |
| 00:25:10Z | Mutant copies deleted; snapshot re-verified as pristine |
| **00:25:17Z** | **End hashes pinned**: 15/15 identical; stat identical for 18 paths |
| 00:26Z – 00:29Z | Report `REVIEW_FRONTIER_C_SHOT3.md` written |
| **00:29:45Z** | **Final re-verification** after the report: hashes and stat byte-identical to start |

The full log is in `TIMELINE_UTC.md`, and the markers are in `hashes/*_UTC.txt`.

---

## 8. Start and end hash table (zero mutation of the target)

Target directory: `recurrence/frontier_c_outgoing_and_fgr/`. Start: 2026-12-18T23:19:32Z. End: 2026-12-19T00:25:17Z. Both manifests are byte-identical (`hashes/start_hashes.sha256` = `hashes/end_hashes.sha256`, both sha256 `d97a957781d3dce93bbc79a4f4b23876ca9c114db67f1c6f84832c316d98cec2`). Size and mtime for all 18 paths (15 files, 3 directories) are identical (`hashes/start_stat.txt` = `hashes/end_stat.txt`).

| File | SHA-256 (start = end) | Status |
|---|---|---|
| HANDOFF.md | `b5d0fa34d99a9d8f71ff863d8626562baecdc8c7e8200880af4ec11d505c89cf` | identical |
| milestone.json | `055123ea4effdfaabcaef20df494d4b3dfbc0353fc046614c69335114f5094d3` | identical |
| PACKAGE.sha256 | `e0cbaf1cdf16df973698ae282e0edb2521febb9838d3465be32a8aa9dbe12a5f` | identical |
| paper/main.pdf | `ae2056d8e7b665c44a3c4c0e77343fcc4e1d9ebc23d72aab0b8ce65cc33cc471` | identical |
| paper/main.tex | `cb7a64b32d7b9b31147b7af67185ee84eea7ad8dda638576134bf15bb4b62c8e` | identical |
| STATUS.md | `f721d9c6e888dfd045026ae17549f59f422f66d3749d9bea70c0e861c32462aa` | identical |
| verify/AUDIT.md | `35689aabd81f1021da56c8ff7c134d5c55a49aefe52091fa5635cae65dc5bbcd` | identical |
| verify/build.sh | `deafc504abfab153e0f36c44af6a11ebacd3e2d440f4c020f763dda23ffbd368` | identical |
| verify/identities.log | `beaf5d5bb727caa33228248dcf43a9536f3cd5a3a53147de883f8d8c00a38ecc` | identical |
| verify/identities.py | `0eb9e51393e1a6e7fdfc53099de6bcaa9c82000826787859816a949449d93624` | identical |
| verify/INPUTS.sha256 | `c5226ec1944d090d0df28303a1652249cc6d1238c029c214ced0c384aebd27d3` | identical |
| verify/replay.py | `081534f588c34b7cbbc8ef64b12968f2ff2554c9ce45bc0067ba914c7f8c2d39` | identical |
| verify/reproduce.sh | `7a33acf9ced2335a2d2b3656e45320647d329243b706d47fbd4cc2ade647bb75` | identical |
| verify/response.log | `3782b0ff2da395d81499ab103f6384ccaefbc2d32bac664ce27111a62f1096c1` | identical |
| verify/response.py | `ad7f9c2c33641286a9d9a5d41a74d88787474c09740ecf144f08a35e7023c668` | identical |

**Final re-verification after this report was written** (2026-12-19T00:29:45Z): `hashes/final_recheck_hashes.sha256` and `hashes/final_recheck_stat.txt` are byte-identical (`cmp`) to the start manifest and the start stat.

The blind freeze manifest (`hashes/blind_freeze.sha256`, sha256 `3e8635623ced2f260198b5c9434b2fcda01d8aa265e80143b55a5627c414dd07`) covers all 29 Phase A files: 11 notes, 8 scripts, `run_all.sh` and 9 logs.

---

## 9. Isolation and hygiene statement

- **Writes.** All my file writes are inside `independent_audit_frontier_c_shot3_20261218/`. The replay, the TeX caches and Python's TMPDIR were confined to the snapshot inside this directory: `reproduce.sh` and `build.sh` set HOME, TMPDIR, TEXMFVAR and related variables to the snapshot root.
- **Nothing outside the audit directory was modified.** That includes the target, sibling packages and shared files. No research-handoff registry or memory file was touched. **No git commands** were run.
- **Blindness.** Phase A read only `paper/main.tex` from the target. Phase B also read, read-only:
  - the 15 pinned input files, which were copied for the `--with-inputs` replay;
  - `frontier_c_connected_oscillation/paper/main.tex`, for [first, Lemma 2];
  - the rubric legend in three earlier reviews of *other* packages.

  No other review of Frontier C was opened. The shot 1 and shot 2 audit directories were not read; a filename-only `grep -l` listed the shot 1 review.
- **Single-threaded.** Every script ran with `OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, and `reproduce.sh` sets its own limits as well.
- **/tmp disclosure.** My scripts wrote nothing to /tmp. However, the Claude Code tool runner keeps its own capture files for backgrounded commands under `/private/tmp/claude-501/<session>/tasks/*.output`. At least four such captures exist from this session: two commands that hit the tool timeout and were moved to the background, and two that I started in the background. My scripts' outputs were redirected into `blind/logs/`, so these captures hold only console residue. I disclose them because rule (1) forbids temporary files in /tmp. They are infrastructure files, not audit outputs, and none is inside the target.
- **Access times.** Reading files may update atime. SHA-256 digests, sizes and mtimes are unchanged.

---

## 10. Files in this audit directory

```
REVIEW_FRONTIER_C_SHOT3.md        this report
TIMELINE_UTC.md                   UTC event log
hashes/   START_UTC.txt  start_hashes.sha256  start_stat.txt
          BLIND_FREEZE_UTC.txt  blind_freeze.sha256  UNBLIND_UTC.txt
          END_UTC.txt  end_hashes.sha256  end_stat.txt
          FINAL_RECHECK_UTC.txt  final_recheck_hashes.sha256  final_recheck_stat.txt
blind/    (read-only since the freeze)
          notes_01 … notes_11 (.md)   s01 … s07 + s05b (.py)   run_all.sh
          logs/ s0*.log  run_all.log
unblind/  snapshot/ (pristine replay copy: package + 15 pinned inputs)
          scripts/u01_prop6_crosscheck.py
          logs/ pre_copy_hashes.sha256  snapshot_manifest_check.log
                replay_py315_with_inputs.log  replay_py310_standalone.log
                replay_mutation_controls.log  u01_prop6_crosscheck.log
```

**Bottom line.** All 12/12 results are correct as stated under the paper's declared hypotheses. There are 0 F, 0 SG and 0 FS findings, one LRG (the trace-class sketch in §8.1) and seven ES items about presentation. The package reproduces byte for byte, its scope statements agree across all documents, and the target was not changed.
