# REVIEW — Frontier C · 19A `frontier_c_vrr_nutation_and_alltime_lift`

**Strict blind hostile cross-model audit.** Auditor: Claude Opus 5.5. Author of the package:
Codex. Audit window: 2026-12-20 04:09:42Z → 05:03:24Z (UTC).
Target (read-only throughout):
`recurrence/frontier_c_vrr_nutation_and_alltime_lift/` (24 files).
Audit outputs: only inside `recurrence/independent_audit_frontier_c_19a_vrr_nutation_20261219/`.
No git commands were run. No registry, handoff or shared record was touched.

## 1. Bottom line
- **No fatal error and no substantial gap.** Every numbered result (Thm 1, Lemmas 2–4, Prop 5,
  Lemmas 6–7, Thm 8, Lemma 9, Props 10–11, Cors 12–13) and all 26 labelled equations survive a
  line-by-line hostile reading.
- **185/185 fresh blind numerical/symbolic checks pass.** Each script has negative controls that
  correctly reject the altered variants.
- **The non-rigidity is genuine modulo all of SO(3)×R³.** It is not secretly rigid.
  - The rotation-invariant `tr(S_τB) = cos 2τ` drives Lemma 4.
  - A full SO(3)×R³ fit of `U_* + δW` on a k=2 polytrope gives `d/δ = 1.711`, against the
    proved floor `1.181`. The optimal shift is ~1e−9·δ.
  - The interior quadrupole alone is rigid (`d ≈ 3e−16`), as the paper itself says.
- **Remaining issues:** three local, repairable gaps (condensed proofs: (7.1)/§7.1 existence,
  "polynomial derivative cost" claims, the covering argument of (6.8)) and seven
  editorial/scope slips.
- **Zero Rung 7 overclaiming.** All five scope statements say "Rung 7 remains open". The paper,
  STATUS and HANDOFF explicitly concede that clauses 6 and 7 of the forward decision (one box
  for the entire future; two unbounded time sequences on one orbit) are **not** met.
- **Reproduction is exact.**
  - `sh verify/reproduce.sh --with-inputs` gives rc=0 with empty stderr.
  - The closed hash chain verifies.
  - Five hostile mutations are all rejected.
  - 0 final TeX warnings.
  - The PDF is byte-identical three ways under `cmp`: shipped = independent build = my
    blind-phase build from the `.tex` alone.
- **The target is 100% hash-, size-, mtime- and mode-invariant** from START to END.

## 2. Counts (rubric: F Fatal · SG Substantial Gap · LRG Local/Repairable Gap · FS Formula Slip · ES Editorial/Scope Slip)
| Phase | F | SG | LRG | FS | ES |
|---|---|---|---|---|---|
| **Blind** (frozen 04:59:50Z) | 0 | 0 | 3 | 0 | 6 |
| **Final** (after unblinding) | **0** | **0** | **3** | **0** | **7** |

The only change is ES-7, which concerns the verification package (`verify/exact.py`). It could
only be seen after unblinding. No blind verdict was reversed.

## 3. The four attack directions
**(a) Polarised transport and non-rigidity (pp. 3–7): HOLDS.**
- The rotor `a_i = p(1−b/h)(L_3 − hQ_τ)` solves `∂_τa + [a, hQ_τ] = 0` exactly for arbitrary
  `b(J)`, `h(J)` (symbolic, a04). NEG: dropping the odd `L_3` term fails.
- The exterior constraint `Σc_iu_i = 0` makes `v ≡ 0` beyond the last interior apocentre
  (3.5e−18). NEG: violating it leaves the predicted tail, 1.063e−3.
- The marker potential `Ψ` lives on a hollow shell and vanishes on interior orbits (a02). So
  **each potential vanishes on the other's active orbits**, and the H-norm splits.
- Lemma 4:
  - BFGS global minimum over SO(3), worst ratio to `c_0²|Δcos 2τ|²` is 1.0021 ≥ 1;
  - 0/9000 random-rotation violations;
  - true H-norm function fits give ratios 1.45–3.49.
- The full SO(3)×R³ force fit is described in §1.
- Translations are handled in §7 (dipole and mass tests). The shift cost
  `‖F_* − F_*(·−y)‖/(M|y|) = 10.59` is stable.
- NEG controls all reject: exterior axis ∥ `e_3`, no exterior, interior only, and `τ ↔ −τ`
  (rigidly equivalent; only `cos 2τ` is invariant).

**(b) Theorem 8: HOLDS (LRG-2, LRG-3).**
- There is exactly one fast primitive (Lemma 9), averaging only the linear error. The quadratic
  remainder is absorbed by the energy-Casimir defect. (6.5) and (6.6) were checked to 1e−14 in a
  Poisson model. The Fenchel remainder is `O(δ^{2+ν})`, with observed exponents 2.9–3.1.
- The J→0 log control (6.3): `‖∇_vB_h‖²` grows exactly linearly in `log 1/h`. NEG: without the
  cutoff, a log divergence. `|{J<η}| = O(η²)`.
- **No hidden mode exclusion.** Only the static gap of Lemma 2 enters: λ_max = 0.44 < C/(C+4),
  and the degree-0 value 0.60 < 3/4. NEG: the odd translation mode has ratio 1.000000000.
- **No Kepler equidistribution.** The atmosphere gives `2π − Δ_n > 0` on marker labels, while
  Kepler gives exactly `2π` (NEG). Lemma 7 sublevels decay polynomially at a fixed star.
- **No fast-component leak.** The fast part enters only through the prescribed test of Lemma 9
  and the defect.

**(c) Section 7 and Theorem 1: HOLDS (LRG-1).**
- Exact mass by scaling plus a torque-free spherical correction.
- Zero centre and momentum drift by simultaneous `(x,v) → (−x,−v)` inversion, preserved by the
  flow.
- Connected positivity holds.
- A common box: `R_n → R_b`, a fixed negative ceiling and the work bound (6.9).
- **`θ_δ → 0` separately from δ, with no rate.** This is honestly stated. a10 shows why no rate
  can come out of this proof: Lemma 7 margins `2π − Δ_n → 0` as n → ∞.
- **Every designated pair satisfies `cδ ≤ d ≤ c^{-1}δ`.** Diagonal halving thresholds `δ_j` make
  (1.2) uniform on `[0, T_δ]`. The radial `U^{(δ)}` cancels under rotation, and the window
  separation is ≥ √2.
- The order of choices (h → n → δ) is correct and necessary.

**(d) Props 10–11, Cors 12–13: HOLDS.**
- The √δ change in J on time `δ^{-1/2}` was reproduced by **direct 3D test-particle orbits** in
  `U_* + δV`. The deviation from the reduced libration scales as √δ (ratio 0.497 for ε-ratio
  0.5).
- (8.1) conserves `Y·n`, `|n|` and `I`. The torque mean is `n × ∇𝒰` to 3e−10.
- Cor 12 libration: `max|y| = √(|α|/γ)` exactly. The invariant circle needs `F'(0) = 0`; NEG:
  `F'(0) ≠ 0` breaks it. `Ce^{Cs}(…) = o(1)` for `s ≤ c' log 1/δ` gives `c log(1/δ)` returns.
- Cor 13 (one late excursion only, as stated):
  - corner derivative `R_*√K(0)Γ` (FD 6.89779 versus 6.89781);
  - the exponent budget `q·max(1, 2(2−k)/k) < d` holds across k ∈ (1, 7/2);
  - the two-annulus transversality argument is self-contained.

## 4. Result-by-result table
| Result | Blind | Final | Principal evidence |
|---|---|---|---|
| Thm 1 Repeated separation, (1.1), (1.2) | Holds (inherits LRG-1..3) | Holds | §7 conclusion by hand; a01 full fit; a09 translation |
| Lem 2 Static gap (2.1) | Holds | Holds | a03 34/34, k = 1.5, 2, 3 |
| (2.2) polarisation, (2.3) elliptic, (2.4) VRR | Holds | Holds | hand; a04 brackets; a06 model |
| Lem 3 Marker (3.1), (3.2) | Holds | Holds | a02 19/19; package exact.py marker check agrees |
| Lem 4 Fitted gap (3.3) | Holds | Holds | a01 (and package numerical.py 1.41421 matches a01 √2.000000) |
| Prop 5 Rotor (4.1) | Holds | Holds | a04 22/22 |
| Lem 6 Auxiliary stars | Holds | Holds | a10 13/13 |
| Lem 7 Apsidal sublevels (5.1)–(5.3) | Holds (LRG-2) | Holds (LRG-2) | a05 19/19 |
| Thm 8 Prepared comparison (6.1)–(6.9) | Holds (LRG-2, -3) | Holds (LRG-2, -3) | hand; a06 13/13; a09 |
| Lem 9 Primitive | Holds (LRG-2) | Holds (LRG-2) | hand |
| (7.1) smoothing, existence | Holds, condensed (LRG-1) | same | hand tally; a04 `P_ℓ(0)` |
| (7.2) approximation, (7.3) tracesphere | Holds (ES-4) | same | hand |
| Prop 10 Radial labels | Holds | Holds | a08 direct orbits, a05 `∂I_r` |
| Prop 11 Averaged motion (8.1) | Holds | Holds | a08 |
| Cor 12 Repeated action changes | Holds | Holds | a08 |
| Cor 13 Pure interior | Holds | Holds | a05, a09, hand |

## 5. Findings (final)
- **LRG-1** `transfer.tex:4–68`: (7.1) and VRR existence/C^{1,β} label regularity on compact
  patches are a condensed "adaptation of [prior, §8]", an unaudited local draft. The scalings
  are consistent and each step is standard. *Repair:* write out the per-degree bound and the
  label regularity.
- **LRG-2** `auxiliary.tex:112`, `prepared.tex:96,114,332`, `interior.tex:55–62`: the
  "polynomial derivative cost off deleted strips" claims are asserted, not derived. They are
  numerically corroborated (linear `‖DΦ^t‖`, polynomial sublevels). *Repair:* routine.
- **LRG-3** `prepared.tex:282–311`: the covering argument for the trace estimate (6.8) is
  condensed. The kernel pieces and log are verified (a09). *Repair:* routine.
- **ES-1** The package name and the brief say "nutation". The interior mean is a **rigid
  precession** about `e_3`; non-rigidity is relative orientation against a stationary tilted
  exterior. The word never occurs in any package text; it appears only in the directory name and
  the `PACKAGE` constant of `replay.py`.
- **ES-2** Heavy symbol overloading: `b`, `h`, `d`, `L`, `W`, `K`, `M`, `q`, `P`, `S`.
  `b_0 = δ⁴` in (6.8) but `b_0 = l^{2/k}` in Cor 13. `M` is both the mass and the cutoff
  (`interior.tex:73`).
- **ES-3** `main.tex:139–142`: the project-management text (start time, checkpoint,
  `handoff/CODEX.md`) inside the manuscript. *Unblinded:* this is the deliberate "contract line
  3 verbatim" that `replay.py` checks for in main.tex, STATUS and HANDOFF. It is intentional, but
  still out of place in a mathematical manuscript.
- **ES-4** `transfer.tex:117–122`: "by the J dJ measure" justifies only the central edge. The
  circular and energy strips need width O(h²). "So that" permits this, but it is unstated.
- **ES-5** Numbering collision: subsection 8.1 and equation (8.1). Lemma 4 sits in §3 with
  (3.3).
- **ES-6** `interior.tex:112–113` cites "[prior, Proposition 3 and Corollary 15]" while
  `main.tex:121–124` and STATUS say prior Cor 15 rests on mode exclusion and is not a premise.
  The given argument (`interior.tex:114–137`) is self-contained, so this is attribution wording
  only.
- **ES-7** *(Phase B only)* `verify/exact.py:93–100`: the three "rotor patch, reverse spin"
  checks evaluate `(c−h) + (1−c/h)h`, which vanishes identically for every c and h. The
  reverse-spin "control" only detects `c ≠ h`. These checks are algebraic tautologies and do not
  exercise the bracket identity of Prop 5. The package correctly says diagnostics are not proof
  inputs; my a04 checks the actual identity symbolically.
- **FS:** none. **Overclaim:** none.

## 6. Blind versus unblinded diff
| Item | Blind verdict | Package claim (STATUS/HANDOFF/AUDIT/milestone) | Diff |
|---|---|---|---|
| Polarised transport: exact π-periodic, `≥ c_0|Δcos 2τ|`, mutual vanishing | confirmed | same | **agree** |
| Interior alone rigid | confirmed (`3e−16`) | "interior part by itself has zero fitted contrast" | **agree** |
| Thm 1 gap `cδ..Cδ` on every pair, o(δ) uniform | confirmed | same | **agree** |
| `θ_δ → 0` without rate; N without rate | confirmed, and explained by a10 | same | **agree** |
| No mode exclusion, no Kepler equidistribution, no prior nonlinear tracking | confirmed | same | **agree**; ES-6 wording only |
| Cor 13: one late excursion, C¹ ≤ δ log^d | confirmed | same | **agree** |
| Actions: √δ on δ^{-1/2}; c log 1/δ returns; no force inference | confirmed | same | **agree** |
| Rung 7 open; clauses 6 and 7 not met | confirmed | same | **agree** |
| Forward-decision box in the paper | ES-3 | deliberate pinned contract line | ES-3 kept, annotated |
| "diagnostics/" directory | absent (noted) | "diagnostic programs" = `verify/exact.py`, `verify/numerical.py` | resolved; no finding |
| Package exact diagnostics | not seen | "fails when … spin is reversed" | **ES-7** new |
| SO(3) sampled minimum | a01: √2.000000 (BFGS) | numerical.log: 1.41421, "no sampled search certifies an infimum" | **agree** |

## 7. Phase B reproduction
- **Isolated replay.** The target (24 files, byte-identical copy checked) and the 10 pinned
  read-only sibling inputs were copied into `replay/recurrence/…`, mirroring relative paths.
  `sh verify/reproduce.sh --with-inputs` ran 05:01:28Z → 05:01:34Z with **rc=0, stderr 0 bytes**:
  - 23 payload files, pending receipt, 10 verified inputs plus the contract line;
  - exact and numerical diagnostics, including altered controls, byte-equal to their logs;
  - two clean builds, each giving an identical PDF and report;
  - the inventory re-check;
  - the full output is in `replay/REPLAY_STDOUT.txt`.
- **Closed hashes.** `PACKAGE.sha256` (23 rows) and the receipt's 22 evidence rows both match my
  START pins with 0 mismatches. The manifest excludes only itself; the receipt excludes the
  manifest and itself, avoiding a circular digest. Pre/post sibling-input hashes equal
  `verify/INPUTS.sha256`.
- **Negative controls.** All package-internal controls are rejected inside the run; each one
  asserts that the altered formula fails. Hostile mutation suite (`replay_neg/`, results in
  `NEG_RESULTS.txt`):
  - unmutated control: rc=0;
  - PDF byte flip: **FAIL**;
  - `exact.log` edit: **FAIL**;
  - sibling input edit: **FAIL**;
  - stray file: **FAIL**;
  - scope sentence removed with all hashes and the receipt consistently re-pinned: **FAIL** at
    the rendered-text guard "scope or unresolved references";
  - a sibling edit without `--with-inputs` is not detected (rc=0). This is the documented role
    of the flag.
- **TeX.** `build.sh` guards report 0 final warnings, 0 bad boxes, 0 missing glyphs and 0
  unresolved references. My blind build also showed 0 real warnings. 23 pages, 13 results, 26
  equations.
- **PDF bytes (`cmp`).** `replay/independent_build/main.pdf` = shipped `paper/main.pdf` =
  `blind/build/main.pdf`, SHA-256 `a344bb3d…8fdb`.
- **Rung 7.** The phrase "Rung 7 remains open" appears in STATUS, HANDOFF, milestone, AUDIT and
  main.tex, and in the rendered PDF (enforced by replay). There is no closure claim anywhere.

## 8. UTC timeline (2026-12-20)
| Time (Z) | Event |
|---|---|
| 04:09:42 | START SHA-256, stat and dirstat pinned (`hashes/START_*`) |
| 04:10–04:37 | Phase A: all 9 `paper/*.tex` read in full; hand verification |
| 04:29:06 | Blind pdflatex build of `.tex` copies (3 passes, rc=0) |
| ~04:35 | Deviation 1 (empty here-doc; see §10) |
| 04:37:12–04:50:15 | a01 (38/38) |
| 04:39:18–04:54:29 | a02–a10 runs, including superseded harness-bug runs (`blind/logs/RUNS.txt`) |
| ~04:57 | `blind/BLIND_VERDICTS.md` written |
| **04:59:50** | **BLIND FREEZE**: 45 files, aggregate `14f6d055…`; `blind/` made read-only |
| 04:59:54 | Unblinding: first non-`.tex` target file opened |
| 05:01:28–05:01:34 | `reproduce.sh --with-inputs` replay, rc=0 |
| ~05:02 | Independent `build.sh` build with `cmp` |
| 05:02:32–05:02:45 | Hostile mutation suite |
| 05:03:24 | END SHA-256, stat and dirstat pinned; sibling inputs re-pinned |

## 9. Hash invariance proof
- `cmp hashes/START_SHA256.txt hashes/END_SHA256.txt`: **identical**, 24 files. Both files hash
  to `c0d22550…99dee5`.
- `cmp START_STAT END_STAT` (size, mtime, mode): **identical**, 24 lines.
- `cmp START_DIRSTAT END_DIRSTAT`: **identical**, 3 directories.
- Sibling inputs PRE = POST for SHA-256 and stat: **identical**, 10 files.
- `blind/` re-hashed after Phase B equals `BLIND_FREEZE_SHA256.txt` (45 files).

## 10. Deviations (full text in `DEVIATIONS.md`)
1. ~04:35Z: one empty shell here-doc was used as a no-op, without TMPDIR exported. At most one
   transient zsh temp file may have been created; there is no target impact and no verdict
   impact. No here-doc or process substitution was used afterwards.
2. The agent harness (not any audit command) captures background-task stdout under
   `/private/tmp/claude-501/…`. Only PASS/SUMMARY tail lines are captured.
3. `run_one.sh` was switched to `python3 -u`. Script edits were made with inline `python3 -B -c`.
   Neither creates a temp file.

Other notes:
- Superseded blind script versions (a02, a03, a08, a09, a10) were all harness bugs and are kept
  with their logs.
- The brief's `diagnostics/` directory does not exist; the "diagnostic programs" are
  `verify/exact.py` and `verify/numerical.py`.
- A07 was merged into a06.

## 11. Artefacts
- `hashes/`: START_*, END_*, BLIND_FREEZE_SHA256.txt, BLIND_FREEZE_UTC.txt,
  SIBLING_INPUTS_{PRE,POST}_*.
- `blind/`: BLIND_VERDICTS.md, scripts a01–a06 and a08–a10 plus polytrope.py, logs with
  RUNS.txt, and build/.
- `replay/`: the mirror, REPLAY_RUN/STDOUT/STDERR, INDEPENDENT_BUILD_STDOUT.txt and
  independent_build/.
- `replay_neg/`: run_neg.sh, per-case outputs and NEG_RESULTS.txt.
- `DEVIATIONS.md`, and this report.
