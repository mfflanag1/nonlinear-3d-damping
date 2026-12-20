# Strict blind hostile cross-model audit: Frontier C · Shot 6, *A harmonic core and the crossing mantle*

| | |
|---|---|
| Target | `recurrence/frontier_c_harmonic_core_witness/` (17 files; `paper/main.tex` 1707 lines, `paper/main.pdf` 21 pp.) |
| Stated author | GPT-6.3-Astra max (the receipt's `producer` field reads "Codex, Frontier C harmonic core and crossing mantle, Shot 6") |
| Auditor | Claude Opus 5.5 (cross-model, independent) |
| Audit window (UTC) | 2026-12-19T00:40:12Z (start-hash pin) to 2026-12-19T01:26:57Z (end-hash pin); the post-write re-check is appended to `TIMELINE_UTC.tsv` (full timeline in §8) |
| Protocol | Phase A blind (only `paper/main.tex`, read in nine chunks of at most 200 lines with a note after each). Blind scripts and notes were then frozen and hashed. Phase B unblind, followed by a clean snapshot replay. |
| Workspace | Everything was written inside `recurrence/independent_audit_frontier_c_shot6_20261218/`; see §9 for the hard-rule compliance record |

---

## 0. Verdict

> **ACCEPT AS A RESEARCH DRAFT WITH MINOR EDITORIAL REVISIONS. The package's own scope statement is honest and confirmed.**
>
> **Findings: 0 F · 0 SG · 0 LRG · 0 FS · 5 ES** (plus 6 non-defect observations).
>
> - All 11 numbered results (Lemma 1 through Proposition 11) survived a hostile, line-by-line blind re-derivation and independent numerics, with 20 adversarial negative controls in Phase A.
> - No statement is false. No proof step needs a new argument.
> - Sections 6–8 (Proposition 8, Theorems 9–10, Proposition 11) are correctly presented as **conditional on provisional inputs imported from Shot 4** ([four] = `frontier_c_fgr_and_crossing`). Shot 4 is itself labelled "Research draft · Independent mathematical review pending". My numerics corroborate 6 of its 8 imported bounds; the ω² lower bound and P_oo ≥ 23/588 are unchecked (OBS-4).
> - **Inequality (8.3) remains uncertified for the continuum operator.** The paper discloses this (main.tex:1583–1584), as do STATUS.md (bold) and HANDOFF.md.
> - Contract rows 1–5 are met and rows 6–7 are open, and the paper marks this correctly. **Rung 7 remains open.** No negative witness and no convergence result is claimed.
> - **Phase B:**
>   - The author's `sh verify/reproduce.sh --with-inputs` replays cleanly in an isolated snapshot (exit 0, 6.5 s).
>   - All 16 `PACKAGE.sha256` entries and all 14 pinned inputs match.
>   - All three diagnostic logs are byte-identical.
>   - The three-pass PDF rebuild is warning-free and **byte-identical** (SHA-256 `6c66e2df…0fd6d3`), confirmed twice by independent routes.
>   - Six adversarial mutants of the replay harness are each rejected with the expected diagnostic.
>   - The target package's **end hashes equal its start hashes** (17/17 files; size, mtime and mode also identical).

---

## 1. Rubric

The audit brief names the codes but does not define them. I used the legend shared by the sibling reviews in this campaign, taking only the legend lines from non-Frontier-C audits so that no other review of this package could anchor the verdict.

| Code | Meaning |
|---|---|
| **F** | Fatal: a stated result is false, or its proof fails in a way that cannot be repaired without changing the claim. |
| **SG** | Substantial gap: a step is missing or invalid, and repairing it needs a genuinely new argument or a materially stronger hypothesis. |
| **LRG** | Local/repairable gap: a step is missing or invalid, and standard tools repair it without changing any statement. |
| **FS** | Formula slip: a wrong constant, sign, exponent or index in a formula that does not change any stated result. |
| **ES** | Editorial/scope slip: a defect in notation, wording, metadata, citation or scope description that affects no mathematical content. |
| OBS | Observation, not a defect. Recorded for the record or for reentry. |

---

## 2. Result-by-result verdicts

"Blind" means it was established before unblinding, from `main.tex` alone (frozen notes N01–N09 and scripts S01–S05). "Phase B" means it was established after the freeze.

| # | Result (main.tex line) | What was independently checked | Verdict | Findings |
|---|---|---|---|---|
| 1 | **Lemma 1** *A strict interior supply* (:154) | See [Lemma 1 detail](#lemma-1-detail) below. | **SUPPORTED** | ES-4a |
| 2 | **Theorem 2** *Strict mantle coupling* (:274), growth coefficient (3.2)=(power6) :285, Abel form (3.3) :313, scaling (3.4) :353 | See [Theorem 2 detail](#theorem-2-detail) below. | **SUPPORTED** | none |
| 3 | **Corollary 3** *Even angular observations* (:365) | **Blind:** the orbital-plane average of a degree-2 field gives −NᵀMN/2 for the oriented normal N (S01; negative control: tracelessness is required). The density case was re-derived: the exterior r⁻³ coefficient survives the plane average for small exterior pericentre (N02), which needs fixed temporal order, as stated. | **SUPPORTED** | ES-4b |
| 4 | **Theorem 4** *Small periodic fields confined to the center* (:421), with (kick6) :531 and (hol6) :592 | See [Theorem 4 detail](#theorem-4-detail) below. | **SUPPORTED** (research-draft rigour) | ES-1 |
| 5 | **Theorem 5** *Escape from every low time band* (:696) | **Blind:** in the return action S(t₀) with endpoint −JΔϑ, the terminal first-variation term p·δX = J δϑ is cancelled exactly (N04). From ζ ≤ CM₃^{1/3}δ^{2/3} and b_n ≤ Ce^{Cn}M₃^{3/4}δ, summing up to n ≤ c log(1/M₃) with Cc < 1/4 gives ≤ CM₃^{1/2}‖W‖∞ (S01 ledger). The Fejér-means equicontinuity consequence was checked. The post-theorem caveat (no equicontinuity is supplied) is present. | **SUPPORTED** | none |
| 6 | **Theorem 6** *Visible cycles in one box* (:812), with (coer6) :835, (size6) :877, (linear6) :905 | See [Theorem 6 detail](#theorem-6-detail) below. | **SUPPORTED** | none |
| 7 | **Proposition 7** *Uniform speed for the same launches* (:1005) | **Blind:** energy conservation gives ∫ρ^{5/3} ≤ CK and ‖U‖²_X ≤ C√K. The force envelope C·min(r^{−4/5}, r^{−2}) is integrable. Inward legs start where r̈ ≤ 0, so the speed bound is uniform for all t (N06). Only \|x\| ≤ C(1+t) follows, and the paper says so. | **SUPPORTED** | none |
| 8 | **Proposition 8** *A single test for strict sign* (:1137) | See [Proposition 8 detail](#proposition-8-detail) below. | **SUPPORTED** | ES-4c |
| 9 | **Theorem 9** *A necessary condition for small tunings* (:1191) | **Blind:** compactness argument (N07–N08): (slope6), with the turn Jacobian kept inside the integral, is bounded at circular degeneracy; (double6) frozen-return pair cancels the period derivative (S01 coefficient identities); (hold6) Hölder-1/2 trace vector, which resolves my N06 watch item; continuation of the simple gap mode. Scope: "We have not proved either alternative for the pure star" (:1424). | **SUPPORTED**, conditional on the [four] inputs, as disclosed | none |
| 10 | **Theorem 10** *A sufficient inequality and error budget* (:1468); (8.3)=(decisive6) :1470 | See [Theorem 10 detail](#theorem-10-detail) below. | **SUPPORTED** as an implication; **(8.3) OPEN**, as disclosed | none |
| 11 | **Proposition 11** *Quantitative implication at the pure star* (:1606); (gain6) :1610 | **Blind:** converting a certified μ > 0 into a radiation bound, with the circular-endpoint short interval separated before weighted Cauchy–Schwarz (N09). S04 confirms the §8.1 explicit margin is a valid lower bound on the smallest singular value in every certified surrogate. "No positive numerical value of μ is assumed in this paper" (:1650). | **SUPPORTED**, conditional on a future μ > 0, as disclosed | none |
| — | **Contract table** (§ Contract audit, :1654–1682) | Row-by-row against CONTRACT.md line 3. Phase B confirmed the operative text verbatim (P01 and the author's replay). See [contract table detail](#contract-table-detail) below. | **HONEST** | none |
| — | **Closing scope** (:1684–1691) | Lists what Theorem 4 does not exclude: a varying mantle, nonradial solutions, irregular recurrence. "We have neither a negative witness nor convergence to an identified equilibrium on an open set." | **HONEST** | none |

### Lemma 1 detail

**Claim.** For each fixed 1 < k < 7/2 there is an occupied crossing family:
- the m=2 harmonic at Ω = ν/2 for ν near 2ω_c;
- the m=1 harmonic at Ω = ν for ν near ω_c;
- pericentres span the small ball, with T_b > 0, stable under phase-C¹ perturbation.

**Blind.**
- Hand re-derivation (N01–N02): the σ² identity; Pohozaev bound M/R < (5−p)/(p+1); R > 2 sinh(π√2/3) > √(120/7); the Kepler bound; the strict inequality Ω_edge < ω_c.
- S01 exact rational chain: P(109/50) = 4.296287 > 30/7. The chain closes iff π > 3.1297294; the paper uses 157/50. Negative control: π > 3.12 fails.
- S02, on actual Lane–Emden stars:

  | k | 1.0001 | 1.25 | 1.5 | 2 | 2.5 | 3 | 3.4 |
  |---|---|---|---|---|---|---|---|
  | Ω_edge/ω_c | 0.5484 | 0.4540 | 0.3684 | 0.2230 | 0.1119 | 0.0356 | 0.0028 |

  T_b > 0 and E* < E₀ at the resonant radial orbit; Ω monotone.
- Negative controls: the homogeneous sphere (p = 0) gives ratio 2.000000; the failure threshold sits at p = 1.530 (k = 0.030), outside the contract range.

**Phase B.** The cited [one, §2] width lemma and [five, Prop. 16] exactly-harmonic core equilibria were confirmed. The author's k = 3/2 radial cutoff 0.212672 was reproduced.

### Theorem 2 detail

**Blind.**
- Re-derivation of R_m = 2πξ²∫wL|V_m|²/(m|Ω_b|) da (Fejér mass 2π, coarea Jacobian m|Ω_b|, mΩ = ξ on the resonance).
- Abel inversion with H(x,x) = π gives injectivity for every nonzero compact radial profile.
- S03, on the k = 2 star:
  - (abel6) matches direct Cartesian orbit integration to relative error 5.1×10⁻¹⁰. Negative control: a wrong ξ differs by 3×10⁻³.
  - (power6) synthetic Fejér limit: ratio 0.99970 at t = 10⁴. Negative control: an m² denominator is detected.
  - (scale6) ratios R_m/(d⁴·Lim) = 0.98575, 0.99647, 0.99912, 0.99978, 0.99995 for d = 0.4…0.025, i.e. O(d²) convergence. Log-log slopes reach 3.9998.
  - Cost slope R_m/‖V‖²_X = 2.9998, i.e. d³.
  - Negative controls: dropping the 2 in 2(E*−U_c) gives 0.5; exponent 3 at fixed amplitude is rejected.

**Phase B.** My independent code reproduces **every number in the author's `mantle.log` to all 7 printed digits**:
- the k = 3/2 cutoff, the outer turn and both predicted limits;
- R/d⁴ at d = 0.16, 0.08, 0.04, maximum relative deviation 7.7×10⁻⁷;
- central/d, maximum absolute deviation 4.7×10⁻⁸;
- the sign-changing profile (1−s)²(1−7s), whose central-ray coefficient vanishes while the full-arc power stays positive.

The paper states plainly that this is the *prescribed-field* coefficient and an ordered limit, not a damping rate.

### Theorem 4 detail

**Blind.**
- (spatial6): Landau–Kolmogorov interpolation δ^{1−j/3}.
- (zero6): exact returns by transport monotonicity on an incoming section outside supp W.
- (kick6): the signed fast-leg integration with the split at \|p_r\| = δ^{1/6} gives O(δ^{3/2}log^C(1/δ)). The S01 exponent ledger confirms that x = 1/6 is the unique balance 4/3 + x = 5/3 − x = 3/2. A direct supremum bound gives only δ^{4/3}, and the paper says so.
- (hol6): analytic kernel in z = 1/(2(E−U(0))).
  - S04: Lagrange weights satisfy Σ|ℓ_j(0)| ≤ (2z₊n/c)^{N−1}/(N−1)! on random c/n-separated nodes. Negative control: c/n²-clustered nodes violate the bound (4.4×10¹⁰ vs 5.5×10⁶).
  - Hermite remainder verified at 50 digits.
  - 𝔄𝔄v = πF, and [𝔄h]_{1/2} ≤ 4‖h‖∞ (sampled maximum 3.73).
- Closing: γK < 1/6 is the exact threshold. Negative control: equality gives no gain.
- The quantifier order σ₁ → K → γ → μ → A → neighbourhood matches the statement (:439–440).

### Theorem 6 detail

**Blind.**
- (coer6) via −D²σ = (4πρ + U_r/r)σ (S01 symbolic). S05 numeric: maximum ‖U_{wg}‖²_X/‖g‖²_w = 0.602 ≤ 3/4 on a 12-function trial span.
- DG = 2iω_d G (S01; negative control: an anharmonic flow fails).
- (size6): ‖V_d‖²_X ≍ d^{11} with constant 0.070389 (S01).
- (linear6): Duhamel error O(d(1+t)) relative to the pattern.
- The fixed-d, α → 0 nonlinear passage gives a separation ≥ α(2 − ½ − ½)‖V_d‖ ≥ c₁αd^{11/2}.
- The launch error is o_d(1) + O(α/d); the trim estimate O(ℓ^{min(k,2)}) = o(ℓ) was checked in S04.

**Phase B.** I checked that the d_fit centred optimum holds: for nonnegative radial densities the cross term ⟨F₁, τ_bF₂⟩ is a radial potential of a nonnegative radial mass, which is maximal at b = 0. Rotations act trivially.

### Proposition 8 detail

**Blind.**
- (2) ⟺ (3): on TW + t b_* = 0 the input subtraction in M^#(W + tB, ·) vanishes identically, so the joint zeros are invariant. Subtracting the *input* resonant coefficient in **both** K^# and c^# is essential (N06).
- (S6) exactness for the gap-mode solve (S01, k ∈ {0, ±1, 2, 3}).

**Phase B.** The author's `identities.py` and `response.py` paired-shear fixtures agree.

### Theorem 10 detail

**Blind.**
- (schur6) elimination with P_oo ≥ 23/588 (imported).
- Retained rows give s_N g ≤ A_N‖v‖, so s_N(1−D_N) > A_N B_N with D_N < 1 forces g = v = 0. The converse (eventual success for dense trial spaces) also holds (N08).
- S04 surrogates: all 300 certified cases are injective. **Negative control:** with a planted cancelling solution the inequality never certifies, for any N.
- (angular6) constants (S01): 1000/9316 at M = 9; J²_max = 7.2587 ≤ 9; trace constant 51.32 ≤ 55. Negative control: a₀ = 1/45 gives 57.02.

**Disclosure.** "We have not verified (8.3) with certified inputs" (:1583–1584).

### Contract table detail

| Row | Claim | Assessment |
|---|---|---|
| 1 | Classical 3D VP, no point mass | Met: classical radial transport, global by Proposition 7. |
| 2 | Any fixed 1 < k < 7/2 | Met. |
| 3 | Matched mass, no drift | Met: scaling, zero-mass increment, spherical symmetry. |
| 4 | Phase-C¹ launch error below any tolerance | Met: o_d(1) + O(α/d), choosing ℓ, then d, then α. |
| 5 | Connected positivity and compact support | Met: transport of a positive-core increment. |
| 6 | One box for the whole future | **OPEN**: only c/d plus uniform speed. |
| 7 | t → ∞ L² force gap | **OPEN**: bounded interval per launch. |

STATUS.md reproduces the same table.

---

## 3. Findings

**0 F · 0 SG · 0 LRG · 0 FS.** I looked hardest at three places where a gap could hide; none was found:
- the strict δ^{3/2} kick (Theorem 4), where a pointwise bound only gives δ^{4/3};
- the Hölder-to-sup conversion in the extrapolation closing, which needs γK < 1/6;
- the trace-class/Hilbert–Schmidt claims for K^# and T on X = Ḣ¹, where the regularity of W₁ in b is supplied by (hold6).

### ES-1 · The abstract omits the frequency window and small-ball condition of Theorem 4

**Where.** main.tex:69–72: "We also exclude a compact radial time-dependent field for sufficiently small periodic solutions … It allows a varying period …"

**Issue.** Theorem 4 (main.tex:421–428) fixes *one of the two frequency neighbourhoods in Lemma 1* and requires the period "in the indicated range". Its support hypothesis is W = 0 for r > √A with A fixed *small* (tail6), not just compact support. The abstract states neither restriction.

STATUS.md is accurate ("Its period may vary in the stated neighborhoods"), and so is HANDOFF.md ("the temporal frequency is near a Cartesian or radial core frequency"). The theorem statement is correct, so no mathematical content is affected.

**Fix.** In the abstract, write "with period in either core-frequency window of Lemma 1, and a field supported in a sufficiently small central ball".

### ES-2 · The citation at main.tex:1566–1568 is imprecise

The sentence "Here T<21, J≤3 by r²<29 and (r²/29)y≤1/8+15/100000 from [four, Lemma 2]" assigns all three bounds to [four, Lemma 2]. Phase B shows:
- [four, Lemma 2] ("Residual and error", [four] main.tex:155) **states** R < √29.
- The bound 1/8 + 15/100000 appears only in its **proof**, as t·max(y₊,Y₊) ≤ 1/8 + 5ε with ε = 3/100000 ([four] :190, :148).
- T < 21 follows from [four, **Theorem 1**]: Σ² > 97/1000 gives T ≤ 2π/Σ < 20.18.

All three bounds are true; my S05 values for k = 1.0001 are T_max = 19.845, R² = 28.682 and max (r²/29)y = 0.0952.

**Fix.** Cite "[four, Theorem 1 and the proof of Lemma 2]".

### ES-3 · A HANDOFF.md page anchor is off by one

**Where.** HANDOFF.md:27 links "[Section 8](paper/main.pdf#page=17)".

**Issue.** Section 8 ("A finite Schur test with a continuum remainder") begins on **p. 18**. This was checked against the `\newlabel{finite6}` page in the rebuilt `main.aux` and against `pdftotext`. Every other page and equation anchor in STATUS and HANDOFF matches the `.aux` map (see §5.4).

**Fix.** Change the anchor to `#page=18`.

### ES-4 · Three arguments are terse or forward-referenced; each was re-checked and is correct

- **(a) Lemma 1 stability (main.tex:198).** The claim "s derivatives are bounded by o(1)s^{−1/2}" under phase-C¹ perturbation is a sketch. It is correct via Hermite–Genocchi: the inverse square root is integrable when b is bounded below. A two-line justification would help.
- **(b) Corollary 3 (main.tex:392).** "For sufficiently small a" silently also requires a ≤ A₀ of the crossing patch.
- **(c) Proposition 8 (main.tex:1138).** It asserts "K^# is trace class and T is Hilbert–Schmidt", but the proof is completed only in §7.3 ("This completes the operator assertions…", main.tex:1381–1390). Add a forward pointer in the statement or proof.

### ES-5 · The evidence wording overstates some controls

- **(a) STATUS.md:41.** "The finite margins were positive" refers to the finite singular values s_N reported by `response.py`. The diagnostic never computes the (8.3) margin s_N(1−D_N) − A_N B_N, and the next sentence correctly says (8.3) is unverified. Clearer wording: "the finite smallest singular values were positive".
- **(b) `verify/replay.py:65–69`.** The "one-byte mutation rejected" self-test cannot fail: it hashes a different byte string, which differs unless SHA-256 collides. My six real mutants (§5.3) show the actual detection paths do work. Clearer wording: "digest self-test".
- **(c) `verify/identities.py`.** Some advertised "controls" are tautologies:
  - :35 checks `(n*j*m)%n==0`;
  - :42–44 defines `J=x*q-y*p` and then asserts `p*(-y)+q*x-J==0`.

  AUDIT.md lists "omission of the angular boundary term" among the controls. These are illustrative fixtures, not falsifiers of the paper's argument. The diagnostics are explicitly disclaimed as proof inputs, so the impact is nil.

### Observations (not defects)

- **OBS-1 · One diagnostic ω² lies above a rigorous bound.** The split-basis value ω² = 0.089766 in `response.log` exceeds my rigorous Antonov–Ritz upper bound ω² ≤ 0.087592 (k = 1.00005, 16 trial functions) by at least 2.5%. The global-basis value 0.087110 is consistent with the bound. This is diagnostic only; AUDIT.md notes the basis sensitivity of the trace square but not of ω². No theorem uses it.
- **OBS-2 · Several margins are loose but valid:**
  - π > 3.1297 suffices for the Lemma 1 chain (the paper uses 157/50);
  - a₀ ≤ 0.016794 < 1/59.5 (the paper uses < 1/50);
  - max (r²/29)y = 0.0952 against the bound 0.12515;
  - (data6) carries unused 1/(n²ν) slack;
  - `identities.py` bounds 2√2 by 3 to get 54.43 < 55 (exact: 51.32).
- **OBS-3 · Lemma 1 is robust.** Its key inequality Ω_edge < ω_c fails only for k < 0.030, far outside the contract range 1 < k < 7/2. The lemma is non-vacuous and has a wide margin: ratio ≤ 0.5484 across the range.
- **OBS-4 · Imported [four] inputs, for k = 1.0001 (1.00005 for the ω² bound).** Shot 4 is still a research draft with review pending, so Sections 6–8 inherit a dependency risk that the paper discloses.

  | Input | My check | Status |
  |---|---|---|
  | min Ω² > 0.097 | 0.100248, at the radial edge | corroborated |
  | max_{E=E₀} Ω² < 0.142 | 0.126385 | corroborated |
  | T < 21 | T_max = 19.845 | corroborated |
  | R² < 29 | 28.682 | corroborated |
  | (r²/29)y ≤ 0.12515 | 0.0952 | corroborated |
  | ω² < 12/125 | ≤ 0.087592 | corroborated (Ritz upper bound) |
  | ω² > 8/125 | not checkable: Ritz gives upper bounds only | unchecked |
  | P_oo ≥ 23/588 | only `response.py`'s three-field determinant screen | unchecked |

- **OBS-5 · Withdrawn blind item.** Blind item P3 called the (scale6) wording "pure-star data at a=0 and T=2π/ω_c" (main.tex:345–346) ambiguous. On re-reading it simply identifies the resonant radial orbit. Withdrawn.
- **OBS-6 · Process disclosures:**
  - The Claude Code harness stored the output of the one background command I used in its own task file, `/private/tmp/claude-501/…/tasks/bj4h2p8jf.output`, which contains only `exit=0`. All real output went to the audit dir, and everything after that ran in the foreground.
  - `python3 -I` ignores `PYTHONDONTWRITEBYTECODE`, so `__pycache__/le_star*.pyc` were written, but only inside the audit dir. The blind copy is part of the frozen hash set.
  - `/private/tmp/frontier_c_shot2_release39.tar.gz` (mtime 2026-12-19T01:11:20Z) was **not** created by this audit. It comes from a concurrent Shot 2 process; none of my commands targets `/tmp`.

---

## 4. Independent check summary

| Phase | Script | Scope | Result | Negative controls | Script-side reruns (logs kept) |
|---|---|---|---|---|---|
| A | `blind/scripts/S01_symbolic_identities.py` | SymPy/mpmath: Lemma 1 chain, orbit identities, core law, Fejér mass, plane average, DG=2iωG, (size6), Thm 4/5 exponent ledger, (double6), (S6), (testlaw6), a₀, (angular6) | **65/65** | 11 | run 1: 61/65 (4 bugs in my harness) |
| A | `blind/scripts/S02_lemma1_lane_emden.py` (+ `le_star.py`) | Lemma 1 on 7 Lane–Emden stars | **54/54** | 2 | run 1: bracket crash at k=3.4 |
| A | `blind/scripts/S03_theorem2_scale6.py` | (abel6) vs orbit, (scale6) d⁴/d³, (power6) | **13/13** | 4 | run 1: 12/13 (my endpoint quadrature) |
| A | `blind/scripts/S04_extrapolation_schur_trim.py` | (hol6) weights + Hermite, Abel/Hölder, Thm 10 Schur surrogate, §8.1 margin, trim | **12/12** | 2 | run 1: 10/12 (float cancellation in my harness) |
| A | `blind/scripts/S05_imported_inputs_k1.py` | k=1.0001 imported inputs, Antonov–Ritz ω², (coer6) | **13/13** | 1 | none |
| B | `unblind/scripts/P01_contract_and_citations.py` | contract line 3 verbatim; [one]/[three]/[four]/[five] targets, numbering, constants | **23/23** | 1 | run 1: 13/14 (a literal "15/100000" search; [four] writes 1/8+5ε) |
| B | `unblind/scripts/P02_crosscheck_author_diagnostics.py` | reproduce `mantle.log`; ω² vs Ritz at k=1.00005 | **10/10** | n/a | none |
| B | `unblind/scripts/P03_replay_mutants.py` | 6 adversarial mutants of the author's replay | **6/6 rejected** | 6 | none |
| B | author `verify/reproduce.sh --with-inputs` (snapshot) | inventory, receipt, inputs, contract, 3 diagnostics, 3-pass build, PDF bytes | **exit 0** | built-in | none |
| B | independent `verify/build.sh` (`unblind/build2`) + `cmp` + own warning scan | PDF bytes, warnings, `.aux` label/page map | **byte-identical; 0 warnings** | n/a | none |

**Totals.** Phase A has 157/157 checks with 20 negative controls, frozen before unblinding. Phase B has 39/39 checks plus a clean author replay and an independent rebuild.

**Environment.** All scripts ran single-threaded under `nice -n 10`, with `OMP/OPENBLAS/MKL/VECLIB/NUMEXPR_NUM_THREADS=1`. Tools: Python 3.10.14 (numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0) for my scripts; the author's recorded toolchain (Python 3.15.0, pdfTeX 1.40.29 / TeX Live 2026, Poppler 26.02.0) for the replay.

**Script fixes.** Every rerun fixed a bug in *my* harness, never in the paper. Each first-run log is preserved next to the final log, and each fix is commented in the code.

---

## 5. Phase B: package verification and replay

### 5.1 Inventory and pinned inputs
- **`PACKAGE.sha256`.** All 16 entries are OK against the live package and against the snapshot; the inventory excludes itself, so 17 files in total. The author's replay reports "Inventory and receipt agree (16 files)" both before and after.
- **Receipt.** `milestone.json` binds the evidence hashes. It has `unfiled: true` and `review.status: pending`, and its scope fields match the paper.
- **`verify/INPUTS.sha256`.** 14/14 sibling files are OK in place (read-only) and in the mirror copies.
- **Contract text.** CONTRACT.md line 3, from "The forward decision" onward, appears **verbatim** at main.tex:93 (729 characters), with only the en-dash spelled `--`. A one-character mutation is not found. The omitted prefix of line 3 is administrative ("Started 15 December 2026, 04:09 UTC …").

### 5.2 Clean snapshot replay
- **Snapshot.** The 17 package files and the 14 pinned inputs were copied into `unblind/replay/recurrence/…`, preserving relative layout. The snapshot was hash-identical to START.
- **Command.** `env -i HOME=<audit>/unblind/replay_home PATH=/opt/homebrew/bin:/Library/TeX/texbin:/usr/bin:/bin sh verify/reproduce.sh --with-inputs`.
- **Result: exit 0 in 6.53 s.** The replay matched:
  - the inventory, the receipt and the 14 inputs;
  - the contract text;
  - `identities`, `mantle` and `response` byte for byte against the packaged logs;
  - the build: "Final TeX log clean", 21 pages, 11 numbered results, 40 labelled equations, all 9 page anchors, five synthetic warning controls rejected;
  - **PDF byte match, SHA-256 `6c66e2dfdf60d7063cf2385ecf22079bc86457a1a2e1cb817f3d0069aa0fd6d3`**.
- **Afterwards.** No `.replay.*` scratch remained, and the snapshot still equalled START.
- **Independent rebuild** (`unblind/build2`, `verify/build.sh` with a `.make` work dir):
  - `cmp` with `paper/main.pdf` is exact.
  - My broader scan of pass 2, pass 3 and `main.log` finds **zero** LaTeX/Package/Font warnings, overfull or underfull boxes, missing characters, undefined references or errors. The only hits are package names (`infwarerr`, `rerunfilecheck`) and a "main.out has not changed" info line. Pass 1 shows only the expected first-pass undefined references.
  - Path independence comes from `\pdftrailerid{}` and `\pdfinfoomitdate=1` (main.tex:1–2) together with `SOURCE_DATE_EPOCH`.

### 5.3 Adversarial controls on the replay harness (P03)
Each mutant is a fresh copy of the clean mirror, and the author's own `reproduce.sh` was run on it.

| Mutant | Expected and observed failure |
|---|---|
| M1 stray file in package | `inventory mismatch {'stray.txt'}` ✓ |
| M2 one byte of `identities.log`, with manifest and receipt **rebound** | `replay mismatch identities` ✓ |
| M3 one byte of the pinned CONTRACT.md copy | `upstream changed ../angle_time/notes/CONTRACT.md` ✓ |
| M4 receipt promoted to `accepted`, manifest rebound | `receipt scope` ✓ |
| M5 one byte of `main.pdf`, manifest and receipt rebound (full rebuild runs) | `replay mismatch PDF` ✓ |
| M6 contract quote edited in `main.tex`, rebound | `operative contract text` ✓ |

No mutant left scratch behind.

### 5.4 Diagnostics, negative controls and cross-references
- **Diagnostics.** `identities.log`, `mantle.log` and `response.log` replay byte-identically. The `response.log` numbers equal the AUDIT.md table: smin 0.462528 / 0.537237 / 0.473511 / 0.451949; borders −5.06943 / −6.66904 / −5.29952 / −4.86335; trace squares 2.259332 / 3.623182 / 2.541701 / 2.021987.
- **Internal assertions.** The diagnostics' assertions pass. These cover the bordered-determinant vs Schur formula, the exterior Schur complement, the reversed-sign and omitted-virial rejections, and singular fixtures for ker P, invisible kernel, incompatibility and exact cancellation.
- **Independent reproduction.** P02 reproduces `mantle.log` exactly.
- **Equation and page anchors.** Every equation reference in STATUS and HANDOFF maps to the intended label in the rebuilt `.aux`:

  | Reference | Label | Reference | Label |
  |---|---|---|---|
  | (3.2) | power6 | (6.6) | aug6 |
  | (3.3) | abel6 | (7.1) | slope6 |
  | (3.4) | scale6 | (7.5) | double6 |
  | (4.6) | hol6 | (7.7) | testlaw6 |
  | (4.7) | circle6 | (8.1) | schur6 |
  | (5.4) | linear6 | (8.3) | decisive6 |
  | (6.1) | bdata6 | (8.4)–(8.5) | tailbudget6 / tails6 |
  | | | (8.6) | angular6 |
  | | | (8.7) | gain6 |

  The page anchors also match, except ES-3: Lemma 1 at p.2, Theorem 2 at p.3, Theorem 4 at p.5, Theorem 5 at p.9, Theorem 6 at p.10, Proposition 7 at p.12, Proposition 8 at p.14, Theorem 9 at p.15, Theorem 10 at p.18, Proposition 11 at p.20, the contract quote on p.1, the trim on p.12, and §6 on p.13.
- **Citations** (P01):
  - [four] uses a shared counter, so Theorem 1 is "Pure-star crossing and separation" (8/125 < ω₀² < 12/125, Σ² > 97/1000, max Ω² < 71/500, for 1 ≤ k ≤ 1 + 1/10000), Lemma 2 is "Residual and error", and Proposition 9 is "Exterior coercivity…", which contains 23/588.
  - [five, Prop. 16] is "Twist can disappear on an open set" (line 1524): exactly quadratic central potentials, phase-C¹-close, connected positivity, common box.
  - [five, §7] contains the invisible-pattern results.
  - [one, §2] contains the width lemma, [one] contains the trimmed isotropic law, and [one, §4] uses the Im z > 0 convention.

### 5.5 Scope alignment: paper vs STATUS.md vs HANDOFF.md vs milestone.json

| Claim | main.tex | STATUS.md | HANDOFF.md | milestone.json | Aligned |
|---|---|---|---|---|---|
| Rung 7 / fixed-launch decision open; no witness, no convergence | :1654–1691 | "Rung 7 remains open"; table rows 6–7 **Open** | §2.5, "Earlier reviews do not certify this draft" | summary, blockers | ✓ |
| Lemma 1: m=2 at Ω=ν/2 near 2ω_c; m=1 at Ω=ν near ω_c | :154 ff | identical | §1.1–1.2 | — | ✓ |
| Theorem 2 is a prescribed-field coefficient and ordered limits, not a damping rate | :274–363 | "These are ordered limits. They do not give a damping rate" | §1.2–1.3 | "mantle power law" | ✓ |
| Theorem 4: phase-periodic, whole W localized, exponential Fourier bound, period in windows | :421–442, :1684–1689 | "Its period may vary in the stated neighborhoods" | §2.1–2.3 | scope_limits | ✓ except the **abstract (ES-1)** |
| Theorem 5: amplitudes ≤ CM₃^{1/2}‖W‖ through c log(1/M₃) | :696 ff | identical | §2.4 | — | ✓ |
| Theorem 6: O(1/d) cycles on [0,c/d], ≥ c₁αd^{11/2}, α depends on d, no lifetime bound | :812 ff | identical | §2.5 | "finite visible oscillations" | ✓ |
| Contract table rows 1–5 met, rows 6–7 open | :1654–1682 | identical content | — | blockers | ✓ |
| Sections 6–8 provisional [four] inputs, 1<k≤1+10⁻⁴ | :1054, :1706 | "provisionally for 1<k≤1+10^{-4}" | §3.1 | "provisional Shot 4 analytic inputs" | ✓ |
| (8.3) unverified; no nonlinear FGR or breather | :1583–1584 | bold "remains unverified" | §3.5–3.6 | next_step | ✓ |
| Numerics are diagnostics only, never proof inputs | AUDIT.md | ✓ | ✓ | "No floating-point proof inputs" | ✓ (wording nit ES-5a) |
| Review pending, unfiled, no registry edits | — | "pending and unfiled" | ✓ | `unfiled: true`, `review: pending` | ✓ |

---

## 6. Blind-to-unblind reconciliation

| Blind preliminary item (frozen `BLIND_SUMMARY.md`) | After unblinding |
|---|---|
| P1: Theorem 4 window missing from the abstract | Confirmed; **ES-1**. STATUS and HANDOFF state the window correctly. |
| P2: Sections 6–8 depend on [four] | Confirmed and honestly disclosed everywhere. [four] is itself pending review (**OBS-4**). |
| P3: (scale6) wording | Withdrawn on re-reading (**OBS-5**). |
| P4: Lemma 1 stability sketch terse | **ES-4a**. |
| P5: Proposition 8 forward reference | **ES-4c**. |
| P6: loose margins, (data6) slack | **OBS-2**. |
| Phase-B checklist items 1–5 | All done (§5). New in Phase B: ES-2, ES-3, ES-5, OBS-1. |

None of the blind verdicts changed after unblinding.

---

## 7. Phase discipline

**Before the freeze** at 01:14:35Z, the only package file opened was `paper/main.tex`. The other 16 files were only hashed for the start pin, by name; their content was not viewed. Cited sibling manuscripts and CONTRACT.md were not opened in Phase A.

**The freeze** covers 26 files in `hashes/BLIND_FREEZE.sha256`; the SHA-256 of the freeze file is `236b0fad…220f2`. It was re-verified **26/26 OK** at the end. Phase B scripts reuse `le_star.py` only through a hash-verified copy in `unblind/scripts/`.

**In Phase B,** cited sibling files were read through hash-verified mirror copies and by read-only `shasum`/`sed`. The rubric legend was taken from legend lines of non-Frontier-C sibling reviews; no other review of this package was consulted.

---

## 8. UTC timeline

Entries marked BACKFILL were reconstructed afterwards from file mtimes (`unblind/checks/PHASE_A_artifact_mtimes_UTC.txt`). All other entries were appended live to `TIMELINE_UTC.tsv`.

| UTC | Event |
|---|---|
| 2026-12-19T00:40:12Z | AUDIT START; audit dir created (was absent). START HASHES PINNED (17 files) |
| 2026-12-19T00:42:14Z | PHASE A: read main.tex L1-200; note N01 |
| 2026-12-19T00:45:16Z | PHASE A: read main.tex L200-399; note N02 |
| 2026-12-19T00:47:16Z | PHASE A: read main.tex L400-599; note N03 |
| 2026-12-19T00:49:56Z | PHASE A: read main.tex L600-799; note N04 |
| 2026-12-19T00:51:53Z | PHASE A: read main.tex L800-999; note N05 |
| 2026-12-19T00:53:38Z | PHASE A: read main.tex L1000-1199; note N06 |
| 2026-12-19T00:55:32Z | PHASE A: read main.tex L1200-1399; note N07 |
| 2026-12-19T00:57:15Z | PHASE A: read main.tex L1400-1599; note N08 |
| 2026-12-19T00:59:40Z | PHASE A: read main.tex L1600-1707 (EOF); note N09; main.tex fully read |
| 2026-12-19T01:04:01Z | BACKFILL: S01 run 1 (61/65; harness bugs) |
| 2026-12-19T01:04:31Z | BACKFILL: S01 final 65/65 |
| 2026-12-19T01:07:26Z | BACKFILL: S02 run 1 crashed at k=3.4 (bracket) |
| 2026-12-19T01:07:33Z | BACKFILL: S02 final 54/54 |
| 2026-12-19T01:09:15Z | BACKFILL: S03 run 1 12/13 (my quadrature) |
| 2026-12-19T01:09:30Z | BACKFILL: S03 final 13/13 |
| 2026-12-19T01:11:22Z | BACKFILL: S04 run 1 10/12 (float cancellation in my harness) |
| 2026-12-19T01:11:27Z | BACKFILL: S04 final 12/12 |
| 2026-12-19T01:12:32Z | BACKFILL: S05 final 13/13 |
| 2026-12-19T01:14:35Z | BACKFILL: BLIND_SUMMARY.md written; **BLIND FREEZE** (26 files) |
| 2026-12-19T01:14:44Z | **PHASE B: UNBLIND START** |
| 2026-12-19T01:14:52Z | read STATUS.md, HANDOFF.md, milestone.json |
| 2026-12-19T01:15:39Z | read AUDIT.md, reproduce.sh, build.sh, PACKAGE.sha256, INPUTS.sha256, replay.py |
| 2026-12-19T01:16:28Z | read identities.py/.log, mantle.py/.log |
| 2026-12-19T01:16:40Z | read response.py (529 lines, three chunks) |
| 2026-12-19T01:17:55Z | read response.log; begin read-only input and contract checks |
| 2026-12-19T01:18:24Z | mirror snapshot built (17 package files == START; 14 inputs OK) |
| 2026-12-19T01:18:30Z | **REPLAY START** `sh verify/reproduce.sh --with-inputs` |
| 2026-12-19T01:18:36Z | **REPLAY END** (exit 0) |
| 2026-12-19T01:18:58Z | P01 contract and citation checks |
| 2026-12-19T01:20:31Z | independent build2 start |
| 2026-12-19T01:20:33Z | independent build2 end (PDF byte-identical) |
| 2026-12-19T01:22:06Z | P03 mutant controls start |
| 2026-12-19T01:22:13Z | P03 mutant controls end (6/6 rejected) |
| 2026-12-19T01:23:27Z | P02 cross-check start |
| 2026-12-19T01:24:12Z | P02 done (10/10); hygiene sweep |
| 2026-12-19T01:26:56Z | rubric legend read; P01 23/23, P02 10/10, P03 6/6 |
| 2026-12-19T01:26:57Z | **END HASHES PINNED**: END == START (17/17); blind freeze re-verified 26/26 |
| (after writing this file) | post-write re-check of END hashes, recorded in `TIMELINE_UTC.tsv` and `hashes/END_RECHECK_SHA256.txt` |

---

## 9. Start/end hashes and hard-rule compliance

### 9.1 Target package (`recurrence/frontier_c_harmonic_core_witness/`)

START was pinned at 2026-12-19T00:40:12Z (`hashes/START_SHA256.txt`). END was pinned at 2026-12-19T01:26:57Z (`hashes/END_SHA256.txt`).

| File | SHA-256 (START = END) | Match |
|---|---|---|
| `HANDOFF.md` | `7fb2b7f9d440fe82f47e6cf171fccf50e2faf145f1e83a6c2d92ce1824cdebc1` | ✓ |
| `PACKAGE.sha256` | `21d4356792670022f3516e06330168379301d3419db76c10fc8446d767d548de` | ✓ |
| `STATUS.md` | `95076c31f3c5d7423836763d3d61a662625001359f62c566b5b5bcb010c3404e` | ✓ |
| `milestone.json` | `88d4e89c0836b2717cd958e9727bf976169dbea2abf97309f04afed05641e94c` | ✓ |
| `paper/main.pdf` | `6c66e2dfdf60d7063cf2385ecf22079bc86457a1a2e1cb817f3d0069aa0fd6d3` | ✓ |
| `paper/main.tex` | `b0fdcfed1b96a40b7ea95611d0bc0d985b4ea728360bbab024c427e643af6a96` | ✓ |
| `verify/AUDIT.md` | `a0d63bc8e30fbf7f616c38263d851c463b9741844f59a9373934421c764e98ff` | ✓ |
| `verify/INPUTS.sha256` | `91d50a23b91b0e6856adbb965ede954f031ae99f328ae82f4b9c66c326d55438` | ✓ |
| `verify/build.sh` | `deafc504abfab153e0f36c44af6a11ebacd3e2d440f4c020f763dda23ffbd368` | ✓ |
| `verify/identities.log` | `799053617418ef819230ce27a6f9bb3a4ce0039bd8aa92add3082aa7d4084d78` | ✓ |
| `verify/identities.py` | `dc224f28c08460971aecd2cfe6a4b51d2850128352f352a83fc368ec0d7003de` | ✓ |
| `verify/mantle.log` | `0a519e13e854dad7b334083a97a73b81dab5f4cc351a645f5afecd416707a61f` | ✓ |
| `verify/mantle.py` | `5055a1570ad953e7ad6d164696ff948393b3617a52b5c51fe92e56f0ac5b5d55` | ✓ |
| `verify/replay.py` | `8528a175222308a10fbb8c18e46b33a7a21144f7996678919bc720a79d05b78e` | ✓ |
| `verify/reproduce.sh` | `7a33acf9ced2335a2d2b3656e45320647d329243b706d47fbd4cc2ade647bb75` | ✓ |
| `verify/response.log` | `5ad7c60456555a03a5d21c1bf45e6902571b83596e73a08bca2d59db2d5bc17c` | ✓ |
| `verify/response.py` | `e3bc888b549dc467848db9e4b8639bf6bcaf7b96d2f4a3e5284abb519e54574d` | ✓ |

`diff START_SHA256.txt END_SHA256.txt` is empty (17/17). `diff START_STAT.txt END_STAT.txt` is empty for all 20 entries, including the three directories; the fields compared are type, size, mtime and mode. Unchanged directory mtimes also show that no file was created or deleted inside the package at any point.

### 9.2 Hard rules

| Rule | Compliance |
|---|---|
| (1) Zero edits or files outside `independent_audit_frontier_c_shot6_20261218/`, and no temp files in /tmp | **Met.** All writes went to the audit dir: notes, scripts, logs, snapshot, mutants, build2 and hashes. Every replay and build ran on copies. Package END = START by hash and by stat. `TMPDIR` and `HOME` for builds pointed inside the audit dir, and no `.pyc` or TeX cache was written outside it. **Disclosure:** the harness's own task-output file for the one background command (`exit=0`, OBS-6). |
| (2) Zero git commands | **Met.** None issued. |
| (3) No research-handoff registry or shared-file updates | **Met.** None. This overrides the generic CLAUDE.md handoff instruction, as the brief requires. |
| (4) SHA-256 start and end pin with identical end hashes | **Met** (§9.1). |
| (5) Single-threaded, low CPU | **Met.** Thread variables were set to 1 and `nice -n 10` used; the author's replay sets its own thread limits. Every run was a short single process; the full author replay took 6.5 s wall and P02 10.3 s wall. |
| (6) main.tex read in chunks of at most 200 lines, with notes after each | **Met.** Nine chunks, notes N01–N09 (§8). |
| Blind protocol: main.tex only before the freeze | **Met** (§7). |

---

## 10. Recommendations to the author (all editorial)

1. **ES-1:** add the Lemma-1 frequency window and "sufficiently small central ball" to the abstract's Theorem 4 sentence.
2. **ES-2:** cite "[four, Theorem 1 and the proof of Lemma 2]" at main.tex:1566–1568.
3. **ES-3:** change the HANDOFF Section 8 anchor to `#page=18`.
4. **ES-4:** add two-line justifications or pointers at main.tex:198, :392 and :1138.
5. **ES-5:** in STATUS.md:41 write "finite smallest singular values"; call the digest test in `replay.py` a "self-test"; describe the tautological fixtures in `identities.py` as illustrations.
6. **For the research line, not a defect:**
   - certify the imported [four] bounds, in particular the ω² lower bound and P_oo ≥ 23/588, ideally with interval arithmetic;
   - enclose (8.3) with certified D_N, A_N and B_N before any claim about the sign.

**Final verdict: 0 F / 0 SG / 0 LRG / 0 FS / 5 ES. Accept as a research draft with minor editorial revisions. Scope and disclosures are honest. The contract decision (Rung 7, rows 6–7) remains open, as the package itself states.**
