# Strict blind hostile cross-model audit: `c1_periodic_rigidity_transport`

**Target.** `recurrence/c1_periodic_rigidity_transport/`. This is the manuscript *Transported levels and higher resonances of spherical shells. Critical periodic points, action graphs and the first extra harmonic* (31 pp.), produced by GPT-6.3-Astra max (package producer field: "Codex, c1_periodic_rigidity_transport"). The package has 16 inventoried files plus `PACKAGE.sha256`.
**Auditor.** Claude Opus 5.5 (independent model family). The audit was single-threaded throughout.
**Audit directory (all outputs).** `recurrence/independent_audit_c1_rigidity_transport_20261218/`
**Date.** 18 December 2026 (UTC times below).

---

## 0. Verdict

**No Fatal (F), no Substantial Gap (SG), no Formula Slip (FS).** The audit found one Local/Repairable Gap (LRG) and four Editorial/Scope Slips (ES), plus two non-coded notes on the verification suite.

The mathematical content of every numbered result survived a line-by-line blind reading of `paper/main.tex`. It also survived 140 independent numerical checks: 96 positive checks and 44 adversarial negative controls, all rejected as designed. No check contradicts any formula, constant, exponent or quantifier in the manuscript.

The package's mechanical claims replay exactly:

- 16/16 inventory hashes match.
- 8/8 diagnostics pass.
- 24/24 negative controls are rejected, each with its designated message.
- The PDF rebuild is byte-identical, 31 pages, with zero final warnings or boxes. This was confirmed both by `verify/reproduce.sh` and by an independent 3-pass build.

Scope statements in STATUS.md, HANDOFF.md, milestone.json and AUDIT.md agree with the manuscript. In particular, the **universal bare-C¹ periodic dichotomy remains open**. This is stated explicitly in STATUS.md, milestone.json, the abstract and §12. HANDOFF.md frames it as the "highest-priority unresolved question". AUDIT.md makes no universal claim. The package claims no exact nonstationary C¹-small shell and no exclusion on a ball about the zero shell.

**Recommendation: accept as a research-grade partial result, with minor revisions.** The main revision is to expand Appendix A and §8.4 from sketch density to referee density (LRG B-1), plus the four editorial fixes below. The 140 checks test necessary consequences and concrete constants. They cannot certify the infinite-dimensional theorems, and the package itself makes the same disclaimer.

---

## 1. Protocol and isolation (hygiene record)

| Rule | Compliance |
|---|---|
| (1) No writes outside the audit dir; target and siblings read-only; no temp files in /tmp | All files written by this audit are inside `independent_audit_c1_rigidity_transport_20261218/`. Python ran with `-B` and `PYTHONDONTWRITEBYTECODE=1`, so no `__pycache__` was written anywhere. The package replay ran on a **copy** in `replay/snapshot/`, because `verify/reproduce.sh` creates its `.replay.*` scratch inside the package directory. TeX caches (`TEXMFVAR/CONFIG/CACHE`) and `HOME` were redirected into `replay/`. No new files appeared in the user TeX trees, and none appeared in `/tmp` at depth 1. **Disclosure:** the agent harness (not an audit script) once auto-backgrounded a runaway foreground command, the first version of check_08, which allocated a 1e13-element array. The harness then created its own task-output file under `/private/tmp/claude-501/…` for that command. The command was killed and its output was empty. Every later long command ran under a hard `perl alarm` cap to prevent a recurrence. |
| (2) Zero git commands | None issued. |
| (3) No research-handoff registry or shared-file update | None. The package's milestone.json says "No registry action", and none was taken. |
| (4) SHA-256 start/end pinning of all target files | Start hashes were pinned for all 17 regular files (16 inventoried plus PACKAGE.sha256) before any reading. An interim check before unblinding and the end check are both identical (§6). |
| (5) Single-threaded / low CPU | `OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1` in every script and runner. The package replay forces the same. |
| Blind protocol | Phase A read **only** `paper/main.tex`, from line 1 to line 967, and re-consulted it later, which is allowed. STATUS.md, HANDOFF.md, verify/*, milestone.json, PACKAGE.sha256 and main.pdf were not opened until after the freeze. The blind notes and all scripts and outputs were hashed into `hashes/blind_freeze.sha256` and made read-only (`chmod -R a-w blind`) at 21:19:22Z. Unblinding happened at 21:19:27Z. |

Environment: Python 3.10.14 (numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0); pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026). These match the replay environment AUDIT.md declares.

---

## 2. UTC timeline (blind → freeze → unblind → replay)

| UTC | Event |
|---|---|
| 2026-12-18T19:59:22Z | Session start; audit dir confirmed absent; target file **names** listed only |
| 2026-12-18T19:59:31Z | Audit dir created; START SHA-256 + stat of all 17 target files pinned (`hashes/start_target.*`); sibling listing pinned |
| 20:04:32Z → 20:22:14Z | **Phase A (blind)**: `paper/main.tex` read line by line in six blocks (1–319, 320–527, 528–705, 706–820, 821–900, 900–967) |
| 20:22:30Z → 21:17:19Z | Phase A: blind scripts `check_01`…`check_10` written and run; final full run 21:12:50Z–21:17:19Z via `blind/run_all.sh`: **140/140** |
| **2026-12-18T21:19:22Z** | **FREEZE**: interim target hash check identical; 23 blind files hashed (`hashes/blind_freeze.sha256`); `blind/` made read-only |
| **2026-12-18T21:19:27Z** | **UNBLIND**: first opening of STATUS.md, HANDOFF.md, milestone.json, PACKAGE.sha256, verify/AUDIT.md, verify/*.py, verify/reproduce.sh |
| 21:21:22Z | Read-only snapshot copy (`cp -Rp`) into `replay/snapshot/`; snapshot hashes = START |
| 21:21:27Z → 21:21:30Z | `sh verify/reproduce.sh` inside the snapshot: exit 0 (log `replay/reproduce_run1.log`) |
| 21:21:52Z → 21:21:54Z | Independent 3-pass pdflatex rebuild in `replay/mybuild/`: 31 pp., 0 warnings, byte-identical |
| (see §6) | END hash/stat verification of all 17 target files |

The full log is in `TIMELINE_UTC.md`.

---

## 3. Findings (rubric: F = Fatal, SG = Substantial Gap, LRG = Local/Repairable Gap, FS = Formula Slip, ES = Editorial/Scope Slip)

### B-1 [LRG]: Appendix A and §8.4 are at sketch density
Appendix A is the *only* analytic input to Theorem 1, Corollary 3 and Theorem 8, through the signed estimate (2.2). Several of its steps are stated rather than carried out:

- "The shift cost follows from the forward chart."
- The L⁴ label-derivative bound (A.1) is derived in four sentences.
- The three dyadic band bounds after summing in l are displayed, but only the per-factor costs are indicated.
- "These estimates justify the transfer by smooth approximation."

§8.4, the pole comparison (8.8), compresses the moving-bracket transfer and the two-scale slope replacement in a similar way.

Every step I re-derived is correct, and the quantitative skeleton was checked numerically:

- (A.1) holds with the sharp exponent D₀^{-1/4} (check_10 C10d/C10d′; a uniform bound is rejected, N10d).
- The band bounds sum to O(εN/j²) for j ≤ h^{-1/8} (C08g).
- The fixed-n sum gives (1+log(2+n))/(1+n) and squares are summable (C08g).
- The window sum in (8.3) is O(1) and the model ∫_I G² is O(λ₀h³) (C08a/b).
- The core cost in (8.8) is ≤ CB(1+log(2+j))/j² (C08f), and the J* tail is o(B) (C08e).

A journal referee would nevertheless require the omitted computations written out. **Repair:** expand App. A (shift cost, (A.1), band bounds) and the transfer in §8.4 to full detail. No change of statement is expected.

### B-2 [ES]: Claims resting on external manuscripts are not checkable from this package
The following rely on [Int] = *Resonant return maps for periodic shells…* (local manuscript, 18 Dec 2026), which was deliberately not opened under the isolation rules:

- the d = 2 application to the two-transition equilibria of [Int], via [Int, Prop. 8], at the end of §8;
- the inclusion of those equilibria in Theorem 7;
- the intro claim that the argument "removes the edge hypothesis of [Int, Theorem 2(iii)]";
- the identities quoted from [Int, §3.1] in §12.

AUDIT.md acknowledges this ("cited for its verified-in-that-manuscript hypotheses (H1)–(H3) only"). STATUS.md's row "The same proof applies to the previous two-transition examples" should carry the same qualifier. **Repair:** add "(assuming [Int, Prop. 8])" at these places.

### B-3 [ES]: The abstract omits the hypothesis of the geometric exclusion
"This gives a geometric exclusion without a derivative modulus, even below the exponential force scale" refers to Corollary 3. Its exclusion conclusion requires a **power-law width bound** w_t(ξ,s) ≤ Cε^{-p₀}s^γ on the active radial critical boundary at one section. The hypothesis is geometric, not a derivative modulus, so the sentence is defensible. But read alone it suggests an unconditional exclusion. The arithmetic of the corollary is correct (C08k; a constant width, γ = 0, gives no contradiction, N08k). **Repair:** say "a geometric exclusion of families with power-law width of the critical boundary at one section".

### B-4 [ES]: Theorem 1 can be satisfied in plateaux
The two critical periodic points may lie where S is locally constant (∇S = 0 in a plateau or vacuum). The informative content is then (1.2) together with Corollary 3. §12, STATUS.md ("may be in vacuum") and HANDOFF.md ("The selected points may be inside a narrow plateau") say this explicitly. This is a scope note, not an error. **Repair:** none needed beyond perhaps one sentence after the statement of Theorem 1.

### B-5 [ES]: The signed estimate (2.2) is attributed three different ways
- §1: "proved in [Int, Appendix A]".
- §2.1: "[Int, Appendix A and Section 2]".
- App. A: "the analytic estimate of [Gap, Sections 2–3], adapting the proof in [Int, Appendix A]".

This is harmless because App. A contains the proof, but the attributions should be unified.

### Notes (no rubric code; verification suite, Phase B)
- **N-1.** `verify/reproduce.sh` puts its scratch (`TMPDIR`, `.replay.*`) **inside the package directory** and deletes it on exit. This is documented in AUDIT.md and works correctly, verified on a copy. Auditors bound to read-only rules must replay from a copy, as done here.
- **N-2.** Some diagnostics are identity or tautology checks with little probative weight. AUDIT.md already disclaims probative value ("neither numerical certification nor evidence…").
  - `critical.py`'s "regular arc direction" test sets `slope=k` and checks `-1·k + k = 0`.
  - `levels.py`'s calibration checks an exact quadratic identity.
  - `first.py` uses a sample potential V(r) = r rather than the field eigenmode.

  Several blind checks here cover the same claims with stronger, independent tests: check_05 uses the actual positive eigenmode, check_09 runs full-flow shooting at all angles, and check_06 uses a non-even weight with b₂ ≠ 0.

---

## 4. Result-by-result verdict table

The blind verdicts were frozen before unblinding (`blind/BLIND_NOTES.md`, SHA-256 `fc70352e…`). "Checks" cites the blind scripts in `blind/`.

| Result (main.tex) | Claim audited | Blind verdict | Independent checks | Findings |
|---|---|---|---|---|
| **Theorem 1** (§2.1–2.2) | Every small nonstationary shell, at any force amplitude N > 0, has k, j ≤ C𝔭 and a label set A on which (1.2) holds. Each (a, ξ) is within N^{1/3} of ≥ 2 distinct radial critical fixed points of P_L^q. | **Correct**, given the signed estimate (2.2) from App. A. Selection (discard costs O(1/K), O(ε), O(c₁), O_K(c₂²), O(c₃²)), chart bounds, (2.3) interp, (2.4) map, shooting, mean-zero sign change, the fixed-regular-arc argument and the one-revolution contradiction re-derived. | C01a–k (chart identities), C02a–c (crossing formula (2.1), (pv(R))_j = ijyA_j). **C09a–e end to end**: exact coefficient selection D_j = −2πq·ijξA_j(z_{jξ})e^{−ijξt} (err 1e−15); true-flow dE = D + O(N²) (rel. err 3.1e−2 → 3.1e−3 as N = 1e−3 → 1e−4); L(ψ) − L_c = O(N); 4 sign changes; a zero is a fixed point of P^q (2e−16). C08j margin. Negatives N09a–c. | B-4 (ES), B-5 (ES) |
| **Corollary 3** (§2.3) | Width test ∫_h^1 w_t(ξ, C(s+N^{1/3})) ds/s ≥ c/ε. A power-law width family is stationary. | **Correct.** Reflection, transport to the section, chart Lipschitz bounds, and log(1/N) ≳ 1/ε from (2.2). | C08k (ε·∫ ≤ Cε(1+\|log ε\|) → 0), N08k (γ = 0 gives no contradiction) | B-3 (ES) |
| **Theorem 2**, statement (§1) | For every large m, w = m^{-2}: smooth single-transition F_m with ‖F_m‖_{C¹} ≍ 1/log(1/w), active slopes in (1+cw, 1+C√w). The active interval contains (m+1)/m and no k/j > 1 with k ≤ m. Simple linear mode; order-(m+1) forced equation has no solution with its own Poisson field. | **Correct** (assembled from §§3–6). | C04a–g (exact rational arithmetic m = 10…1200 and 2000, 5000, 10⁴, 10⁵; J_b − log m = −3.794540 for m = 200…10⁶; band ⊂ (1+2.7w, 1+1.6√w)); N04a–c | (none) |
| §3 operators, (H1)–(H3), (3.1)–(3.10) | Pairing constant −16π³, kernel (3.4), B_k form (3.5), multiplier T_k, (3.6) major, recursion (3.7), raw/normalised trace (3.8)–(3.10) | **Correct.** Re-derived from (1.1) with dr dp = dψ dJ and J_E = 1/y. | C02d–h (canonical Jacobian 6.7e−10, 8π² factor exact, pairing 0.3269541982 vs 0.3269541984, kernel 7.8e−10); N02a–e | (none) |
| §4 primary layer, (4.1)–(4.3), §4.1 | Nonresonance through grade m+1; factor 1/3 from y_E = −3; positive kernel ⇒ simple top eigenvalue, positive eigenvector; ‖D⁰_k‖ < λ (k ≥ 2); pericentre matching with separated apocentres; source displacement ~m²/9, probe ~m | **Correct.** | C03a–g (λ = 0.20376, λ₂/λ = 0.0126, ‖D⁰_k‖/λ = 0.325, 0.146, …; A⁰₁(e) ≤ −0.201 < 0); N03c: without the 1/k of (2.1) the ratios exceed 1. C05a–e: ψ_p = y/g (1e−6), m\|L_p−L*\| → 0.0955, m\|Δr_apo\| → 1.323, R₁ ratios → 1, b₁/m² → 0.0129 ≠ 0; N05a: equal detunings give b₁ → 0. Apocentres re-coincide at L_p − 0.76/m, consistent with "for this fixed m". | (none) |
| **Lemma 4** (two derivatives of separation) and (5.1)–(5.6) | Uniform bounds (5.4); Fredholm for 2 ≤ k ≤ d; left null functional at k = 1; (5.5) tracedot; (5.6) weakcost O(η^{5/2−d}) | **Correct** (structure). Re-read in Phase B because AUDIT.md flags it as the review priority. The pushforward bound η^{−(d−3)−1/2} is valid but not sharp. A turn-by-turn count (the fibre length inside an η-window is ≲ η/√(\|r−r_turn\|+η)) gives O(η^{−(d−3)}\|log η\|^{1/2}), which only widens the margin over the direct η^{2−d} term. | (analytic; spectral gap via C03d) | B-1 context (dense but complete) |
| **Lemma 5** (contact coefficient), (6.2) | −2a(0,0) log D; I^{(d)} ~ 2a₀(−1)^{d−2}(d−3)! D^{2−d}; grade-d coefficient 2(−1)^{d−2}(d−3)!/d!·C_*b₁^d D^{2−d} | **Correct.** | C06a–c in 30-digit arithmetic with a **non-even** weight and **b₂ ≠ 0**: rel. err ≤ 1.4e−8 (d = 3…7, D = 1e−7); Faà di Bruno rel. err 2.9e−5 → 0; N06a–d ((d−2)!, missing 2, wrong sign, wrong log coefficient) rejected | (none) |
| §6.2–6.3 activation | η^{2−d} direct dominates C_mη^{5/2−d} induced and O(1); single transition kept; upper endpoint in ((m+1)/m, 1+1/(m−1)); only l = m pole at grade m+1 | **Correct.** | C04c, C04d, C08 (exponent bookkeeping) | (none) |
| §7.1–7.2 comparison, (7.1)–(7.5) | Converted Hamiltonian, defect (7.2) with top-index bookkeeping, remainder scale B = b* + a^d, potential bounds (7.5) | **Correct.** | (analytic) | (none) |
| **Lemma 6** (HJ displacement \|u\| ≤ C√B), (7.6)–(7.7) | Birkhoff graphs; chord/characteristic inequalities; average start bound; dyadic telescoping | **Correct**, and the √B scale is **sharp**. | C07a: pendulum sup\|u\|/√B = 4/π exactly (B = 1e−2…1e−8). C07b: standard map osc/√K = 0.295–0.297. C07c/d: 0/200000 violations. C07e: telescoping. N07a (linear bound fails), N07d (123508/200000 violations with c′ = c), N07e | (none) |
| §8 (8.1)–(8.9) and **Theorem 2(i)** | Local stationarity of exact C¹ annular rearrangements, no uniform edge modulus, no branch differentiability. Mean mass via vanishing graph mean; adjustable width max(1, a(1+\|l\|)); pole comparison; trace contradiction with (H3) | **Correct.** | C08a–f: (8.3) o(h³); (8.7) lemma C ≤ π+1 (max 0.171) and shift sum ≤ 0.72·√a B L²; **N08d: a fixed width D ≡ 1 fails for d ≥ 5** (S/B up to 9.7e4), confirming the adaptive width is essential | B-1 (LRG) |
| **Theorem 7** (§9) + Remark | Varying ordered areas, C¹-convergent action law, bounded pure ∂_L^j f (j ≤ 10⁶(d+1)⁴). Local stationarity with non-Dini action edges. Explicit inverse-log example | **Correct.** Total-derivative trick f_I = d/dI f − f_L L_I places all needed regularity in L at fixed I. | C10a (δJ = (δV − av δV)/y, rel. err 2e−7; N10a), C01f (J_L\|_{r,p} = L/(yr²) − 1 ≠ 0 at turns), C01i (y = (I+L)^{−3}), C10e (1/log(e/t) non-Dini, 1/log² Dini), C10f (Remark law gives Lipschitz slice coefficient; **N10f**: a law rough in L at fixed I gives \|ΔC\|/s → 6281, so the anisotropic hypothesis is not vacuous), C08i (reserve) | B-2 (ES, two-transition case) |
| **Theorem 2(ii)** (§10) | Uniform C^K bound, K = 10⁶(m+2)⁴; no rearrangement or tube assumption | **Correct.** Disc coordinates, (10.1) divide (4 + 1 + 1 derivatives), (10.2)–(10.4), finite induction. | C01g (y_L\|_ζ = −3√(−2E)L^{−3}, y_L\|_{r,p} = −3√(−2E)L/r²), C01h (radial Laplacian identity), **C08h exact numerology for all d ≤ 400 and d = 1000, 5000, 20000**: (R₀′+12)/⌊K/2⌋ < γ, σ_j < 1/4 (j ≤ d+1), interpolation consistency, R_d′ = 20(d+2), 13 ≤ 20. N08h (K = 100(d+1)², γ = 1/(100(d+1)) failing at d = 48, σ₂ = 2γ) | (none) |
| **Theorem 8** (§11) | 1 ≤ C(ε + ∫_{√N}^1 ω_F̄(s) ds/s) with modulus only in L at fixed J; Dini in that direction ⇒ stationary; ordered annular area-law version | **Correct.** Unfreezing cost, near-circle facts, W da db = L dE dL, dyadic J ≍ D² bands, σ = c(D/(1+j))^P, second assertion via Lemma 6 with B = N | C10b (J = d_c²P₁, J_{d_c}/d_c → 2P₁, (d_c)_{t_c}\|_J = O(d_c)), C10c/C10c′ (half-angle O(√(s/d)) with C ≤ 2.22; Lipschitz bound fails with ratio 1922, N10c; crossing variation ≤ 0.29·min(√s, 1/m)) | (none) |
| **Appendix A** | (A.1) appfold, (A.2) apppeak, local square bound, core, band bounds; ‖(1−K_{n,h})z_n‖ ≲ εN(1+log(2+n))/(1+n) ⇒ (2.2) | **Correct structure; sketch density.** | C10d/d′ (A.1) sharp D₀^{−1/4} (adversarial ratio 0.278 → 0.241); C08g; N10d | **B-1 (LRG)**, B-5 (ES) |

---

## 5. Independent check summary (blind, frozen)

All scripts are in `blind/`, run single-threaded, with outputs in `blind/outputs/`. All of them were written from `main.tex` alone, before unblinding.

| Script | Scope | Positive | Neg. rejected |
|---|---|---|---|
| check_01_chart_identities | §2 divided-difference chart, ℓ_b = aP[a,b,b], Ω signs, y_L\|_a; §9 J_L at turns; §10 y_L, Laplacian identity; Kepler y = (I+L)^{−3}; J_E·y = 1 | 22 | 5 |
| check_02_crossing_pairing | (2.1) vs FFT (5e−12), (pv(R))_j, A_{−j} = A_j, Jacobian, 8π² factor of (1.1), pairing (3.3), kernel (3.4) | 8 | 5 |
| check_03_primary_spectrum | Discretised D⁰_k: positivity, simplicity, positive eigenvector, high-mode gap, A⁰₁(e) < 0, \|sin kψ\| < k sin ψ | 8 | 5 |
| check_04_resonance_arithmetic | Exact rational pole bookkeeping (§4, §6.3, Thm 2), J_b = log m + O(1) | 8 | 3 |
| check_05_pericenter_displacement | §4.1 pericentre matching, apocentre separation, R₁ scalings, b₁ ≠ 0 | 10 | 3 |
| check_06_collision_coefficient | Lemma 5 / (6.2) in 30-digit arithmetic (non-even weight, b₂ ≠ 0) | 3 | 4 |
| check_07_hj_sqrtB | Lemma 6: sharp √B (pendulum, standard map), inequalities, telescoping | 5 | 4 |
| check_08_summations_numerology | (8.3), (8.7), (8.8), App. A sums; §10 and §9 numerology; Thm 1 margin; Cor 3 | 16 | 8 |
| check_09_theorem1_shooting | Theorem 1 mechanism end to end on Kepler + periodic field | 8 | 3 |
| check_10_sec9_sec11_appA_kepler | δJ formula, near-circle J, half-angle, crossing variation, (A.1) sharpness, non-Dini edge, anisotropy | 8 | 4 |
| **Total** | | **96** | **44** |

The scripts' own test designs were corrected seven times during the blind phase, each logged in `BLIND_NOTES.md`. Examples are precision limits in C03f, the O(1/m) separation window in check_05, the d ≥ 4 restriction of N06a, and the isolation of the total-derivative mechanism in N09b. **None of these corrections changed or weakened a claim of the paper.**

### Phase B cross-check of the blind results against the package diagnostics

| Package diagnostic | Overlapping blind check | Agreement |
|---|---|---|
| `return.py` (ξ = 3/2, q = 2, single ψ, z = h r cos(3t+φ)) | check_09 (ξ = 3/2, q = 2, all ψ, general z, coefficient formula) | Yes. Both find work/N → D with O(N) relative error. |
| `first.py` (first pole, sample potential) | check_04 (exact, m ≤ 1.2·10³ plus large m), check_05 (actual eigenmode) | Yes: (m, m+1) is the only pole; source/probe ≈ m/9 |
| `fold.py` (model triangle, (d−3)! coefficient) | check_06 (non-even weight, b₂ ≠ 0, 30 digits) | Yes: 2(−1)^{d−2}(d−3)!/d! |
| `newton.py` (log slope with both legs) | check_06 C06a (−2a(0,0) log D), N06d | Yes |
| `levels.py`, `critical.py` | check_07, check_09 C09d′ | Yes (see N-2 on probative weight) |
| `indices.py` | check_08 C08h/C08i/C08d (all d ≤ 400, large d, numeric sums) | Yes |
| `direction.py` (slice identity) | check_10 C10f / N10f | Yes |

---

## 6. Phase B replay of the package (inside the isolated scratch dir)

Replay command: `cd replay/snapshot && HOME=…/replay/home sh verify/reproduce.sh`. The snapshot is a `cp -Rp` copy whose 17 hashes equal START. The run had exit code 0 and a wall time of 2.95 s; the full log is `replay/reproduce_run1.log`.

| Requirement | Result |
|---|---|
| 16 PACKAGE.sha256 hashes | `PASS exact SHA-256 inventory of 16 files`, at both the start and the end of the replay. My START hashes of all 16 entries also equal PACKAGE.sha256 line by line. |
| 8/8 diagnostics | return, critical, first, fold, newton, levels, indices, direction: all PASS. Python 3.10.14, `-I -B -W error`. |
| 24/24 negative controls | All 24 rejected **with their exact designated `ValueError` message** (`grep -Fx`). |
| 0-warning, byte-identical, 31-pp. PDF | The script reported `PASS byte-identical PDF with zero final warnings or boxes. All 24 controls rejected.` My independent 3-pass build (`replay/mybuild/`, same SOURCE_DATE_EPOCH/TZ/LC_ALL, private TEXMF dirs) gave `Output written … (31 pages, 511765 bytes)`, **0** hits for the script's warning pattern, SHA-256 `65210d85d7be390eb62be119fb30a1f75480a898caf2d259fc61f888494bbe96`, and `cmp`-identical bytes to the package PDF. The six matches of a broader case-insensitive scan are package names and info lines (`infwarerr`, `rerunfilecheck … has not changed`). |
| No residue | The snapshot is unchanged after the replay (`replay/snapshot_pre.sha256` = `snapshot_post.sha256`), with 0 leftover `.replay.*` folders. `replay/home` is still empty, and no new files appeared in the user TeX trees. |

### Scope alignment (STATUS.md / HANDOFF.md / milestone.json / AUDIT.md vs main.tex and this audit)

| Package statement | main.tex | Audit |
|---|---|---|
| Thm 1 & Cor 3: "every small nonstationary classical candidate, at any force amplitude … at least two nearby genuine radial critical periodic points … width obstruction … at a single time section" | Thm 1, Cor 3, §2.3 | Aligned. Cor 3 needs the power-law width hypothesis (B-3). |
| Thm 8: "logarithmic integral … angular-momentum derivative … at fixed radial action … no modulus condition on the action derivative … ordered annular version" | Thm 8 (11.1) and second assertion | Aligned |
| Thm 2 §§3–6: "(m, m+1) at w = m^{-2} … linear mode is genuine … trace fails after Poisson" | Thm 2, §§3–6 | Aligned (C04, C05, C06) |
| Thm 2(i): "no uniform edge modulus and no branch differentiability … same proof applies to the previous two-transition examples" | Thm 2(i), end of §8 | Aligned; the second clause depends on [Int] (B-2) |
| Thm 7: "pure L-derivatives at fixed action … genuinely non-Dini edges … explicit inverse-logarithmic example" | Thm 7 + Remark | Aligned (C10e/f) |
| Thm 2(ii): "joint derivative index 10⁶(m+2)⁴ deliberately large; no sharp regularity claim" | §10, K = 10⁶(d+1)⁴ with d = m+1 | Aligned (C08h) |
| "does not prove that a periodic point must be hyperbolic … may have trace two and may be in vacuum" | End of §2.3; §12 | Aligned (B-4) |
| "No estimate … uniform in m … does not furnish a neighborhood of the zero shell" | Last paragraph of §1 | Aligned |
| **Remaining obstruction**: "The universal bare-C¹ periodic dichotomy remains open"; "no exact nonstationary C¹-small shell"; plateau and island components; rough changing areas; trace derivative ≠ trace value; δ log(1/B) loss | Abstract ("We do not decide the unrestricted bare C¹ dichotomy"), §12 ("We neither construct … nor exclude all such shells") | **Aligned and honest.** STATUS.md (first line and "Remaining obstruction") and milestone.json ("The unrestricted periodic dichotomy is open", scope_limits, blockers) state it explicitly. HANDOFF.md treats it as the "highest-priority unresolved question" and "main missing inference". AUDIT.md makes no universal claim and disclaims probative value. No package file overstates. |
| AUDIT.md proof-map line ranges (53–120 … 821–903, 904–end) | Section boundaries at lines 53, 121, 233, 318, 361, 433, 487, 587, 707, 760, 821, 891, 903–904 | Exact |
| HANDOFF item 2 "(4.3) source displacement ~m², test ~m"; item 4 "η^{2−d} vs C_mη^{5/2−d}"; edge removal "O(√B) … adjustable width max(1, a(1+\|l\|))" | §§4.1, 6.2, 7.3, 8.3 | Confirmed numerically (C05e, C06, C07, C08d/N08d) |

---

## 7. Start and end hash table: zero mutation of the target

The START hashes and stats were pinned at 2026-12-18T19:59:31Z, before any file content was read. The END hashes and stats were taken at the close of the audit.

| # | File | START SHA-256 (pinned 2026-12-18T19:59:31Z) | END SHA-256 (2026-12-18T21:26:12Z) | size / mtime / mode start = end |
|---|---|---|---|---|
| 1 | `HANDOFF.md` | `fcc0c713f8262de01ce3cd5ed69a86623a87826427711cd72e2e0b00f6349105` | identical | 5243 B / 1797623653 / -rw-r--r--: identical |
| 2 | `PACKAGE.sha256` | `9f33668223eb76c9ac3901935790e39b9ec9a6dd51fb945709478fa75d8b732c` | identical | 1317 B / 1797623777 / -rw-r--r--: identical |
| 3 | `STATUS.md` | `d046f01c886a8467df8b49ff0e56d81eb0a724b130792715f4a65e86d17198c7` | identical | 4879 B / 1797623620 / -rw-r--r--: identical |
| 4 | `milestone.json` | `055e50bf28ced07628c73dc97110cbbefdbce886e4275a9415f52ecf1a9a3653` | identical | 5264 B / 1797623768 / -rw-r--r--: identical |
| 5 | `paper/main.pdf` | `65210d85d7be390eb62be119fb30a1f75480a898caf2d259fc61f888494bbe96` | identical | 511765 B / 1797623589 / -rw-r--r--: identical |
| 6 | `paper/main.tex` | `bf173bb31d220f29f352dcb41dbf355ac747a1ad06e65bf15ec20e3aa60f1d6a` | identical | 114684 B / 1797623586 / -rw-r--r--: identical |
| 7 | `verify/AUDIT.md` | `6561299defb3f903f30cb41976aa5c75b5b3496760ad80b224adbd595ad781c1` | identical | 9077 B / 1797623701 / -rw-r--r--: identical |
| 8 | `verify/critical.py` | `a11079b658a9a28d0072ae8104a613de4f26299a4dddb04626b77b6304192d2f` | identical | 1243 B / 1797623461 / -rw-r--r--: identical |
| 9 | `verify/direction.py` | `ff90be68cf936903b09a745ab99064f7453a105cc61610a5063c966e14bcb229` | identical | 850 B / 1797623461 / -rw-r--r--: identical |
| 10 | `verify/first.py` | `c775648a087604480804986d053d8733133d3e13df7977242b699049c6f71f7c` | identical | 1185 B / 1797623419 / -rw-r--r--: identical |
| 11 | `verify/fold.py` | `2df56c37ccdd28380e5e6c4ded95db1bad08286bb4abd0a7768e3c6f377afa64` | identical | 1467 B / 1797622471 / -rw-r--r--: identical |
| 12 | `verify/indices.py` | `9f079d25b6dc548df1dd01f1fb0737870eff0f5b7699628b71b7903f33aa55c2` | identical | 1032 B / 1797623441 / -rw-r--r--: identical |
| 13 | `verify/integrity.py` | `b3e6d0998a55c5d22a17e42995cfa6ba7848a51fcd26d5d446717a3b9279b97b` | identical | 779 B / 1797623475 / -rw-r--r--: identical |
| 14 | `verify/levels.py` | `f934312e89a9af21b039799739243056bf1f1279f966f3173fb534f4d337d002` | identical | 1279 B / 1797623441 / -rw-r--r--: identical |
| 15 | `verify/newton.py` | `dc062db814f4bf0d12d7560f361dfb55dd584e105be12a2172107af6fd7f1629` | identical | 1256 B / 1797623407 / -rw-r--r--: identical |
| 16 | `verify/reproduce.sh` | `bfb20cbff7fe1e7bf2e7c74d50fe975ee124b7f52e808b489982413706617450` | identical | 3095 B / 1797623475 / -rwxr-xr-x: identical |
| 17 | `verify/return.py` | `7caa045388ee736c1b8210257a07d4cd480b45581ed6c9e5a176e742e71d2a46` | identical | 1826 B / 1797623475 / -rw-r--r--: identical |

**Result: all 17 files identical in SHA-256, size, mtime and mode at START and END.** No file was added to or removed from the target tree: `hashes/end_target_tree.txt` lists exactly the 17 files and 3 directories. The interim check before unblinding (`hashes/interim_pre_unblind_target.sha256`) was also identical. Raw files: `hashes/start_target.sha256`, `hashes/end_target.sha256`, `hashes/start_target.stat`, `hashes/end_target.stat`.

The sibling `recurrence/` listing is compared in `hashes/end_recurrence_listing.diff`. Its only differences are entries **not created by this audit**, together with the audit directory's own growth; details are in §7.1.

### 7.1 Sibling directories

Between the START listing (19:59:31Z) and the END listing, `recurrence/` changed **only** in these ways:

- **Changed or created by other concurrent processes, not by this audit:** `alltime_rigidity_signed_double_denom_v2`, `frontier_c_connected_oscillation`, `frontier_c_l2_filter_bridge`, `frontier_c_outgoing_and_fgr`, `independent_audit_c1_nondini_exact_20261218`, `independent_audit_frontier_c_shot1_20261218`, `independent_audit_signed_double_denom_v2_20261218`. These are other packages and other auditors' folders that appeared or were modified during the session.
- **Changed by this audit:** its own directory's size and mtime, and the parent `.` entry count and mtime.

The `c1_periodic_rigidity_transport` entry itself is unchanged in the listing. This audit wrote only inside its own folder. That can be checked in the frozen scripts: every output path is `blind/outputs/` or `replay/`.

---

## 8. What this audit does not establish

- It does not certify the infinite-dimensional theorems. The numerical checks test necessary consequences, constants, exponents and sign conventions on model or Kepler data.
- It did not open the external local manuscripts [Lip], [Dini], [Gap], [Int] or any sibling package, under the isolation rules. Statements that depend on them are flagged in B-2.
- It did not regenerate the PDF with any toolchain other than the declared one, TeX Live 2026 with pdfTeX 1.40.29. AUDIT.md notes that bytes may differ under other distributions.

**Final verdict: no F / no SG / no FS; 1 LRG (B-1); 4 ES (B-2…B-5). Accept with minor revisions. The universal bare-C¹ periodic dichotomy remains open, exactly as the package states.**

---
*Final re-verification at **2026-12-18T21:27:42Z**, after this report was written: all 17 target files are identical to START in SHA-256, size, mtime and mode, and the target tree still has 20 entries (17 files and 3 directories). The output is `hashes/final_target_recheck.sha256`. No git command was run. The research-handoff registry was not touched.*
