# REVIEW: Frontier C · Shot 1 v2 (`recurrence/frontier_c_connected_oscillation_v2/`)

**Strict blind, hostile, targeted v2 re-audit**, 19 December 2026 (UTC). Audit directory: `recurrence/independent_audit_frontier_c_shot1_v2_20261219/`.

This audits the v2 repair of `frontier_c_connected_oscillation/` against the v1 report `../independent_audit_frontier_c_shot1_20261218/REVIEW_FRONTIER_C_SHOT1.md`. That report gave PASS with 0 F / 0 SG / 3 LRG / 0 FS / 8 ES.

## 0. Verdict

**PASS. All three v1 LRGs and all eight v1 ES items are CLOSED.**

| Class | New findings in v2 | v1 items still open |
|---|---:|---:|
| F (fatal) | **0** | 0 |
| SG (substantial gap) | **0** | 0 |
| LRG (locally repairable gap) | **0** | 0 of 3 (L-1, L-2, L-3 closed) |
| FS (formula or sign slip) | **0** | 0 |
| ES (exposition or scope) | **1** (ES-N1, cosmetic) | 0 of 8 (ES-1 … ES-8 closed) |

- **Theorem 1 is unregressed.**
  - Its statement is byte-identical to v1.
  - Its proof chain changes only by the ES-1, ES-3 and ES-5 edits. These strengthen a bound or expand a proof, and change no statement or quantifier order.
  - Contract clauses 1–6 hold and clause 7 (absolute late gap after independent fits) fails, exactly as in v1.
- **Rung 7 remains OPEN.** The package overclaims nothing. All six prose locations state "Rung 7 remains open/OPEN", and the receipt is unfiled with review pending.
- All 14 result numbers, 38 equation numbers and 8 section numbers are preserved. All 60 `\newlabel` entries are identical to v1.
- **Reproduction.**
  - `sh verify/reproduce.sh --with-inputs`, and the default mode, exit 0 in an isolated copy under the recorded toolchain.
  - The PDF is byte-identical by `cmp`, and the final TeX log has 0 warnings.
  - The replay harness caught 9/9 independent tamper controls.
  - All 18 target files are 100% identical at START and END (SHA-256, size, mtime, mode, inode), and so are the 3 directory stats.

## 1. Constraints honoured and hygiene

- **Git**: zero git commands. The v1/v2 diff used plain `diff`.
- **/tmp**: zero files. Every process ran with `TMPDIR=<audit>/tmp`, which now holds only three empty HOME dirs. The author's replay sets `TMPDIR` to the package root of the audit-local copy.
- **Read-only**: the target and all siblings were only read.
  - Target START = END, in §9.
  - The 36 pinned sibling inputs verify OK at Phase B and again at END (`hashes/END_INPUTS_CHECK.txt`).
  - The replay, the independent build and all tamper controls ran on audit-local copies.
- **Outputs**: everything is inside the audit directory. No registry, handoff, milestone, memory or other shared-state update was made, per the user's override of the CLAUDE.md handoff instruction.
- **Execution**: single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`), `python3 -B` (or `-I -B` in Phase B), foreground runs, with logs redirected into `blind/logs` and `unblinded/logs`.
- **Toolchain**: there is no `verify/build.log` in v2, and none in v1. The recorded environment is in `verify/AUDIT.md`: "Python 3.15.0 and TeX Live 2026". Phase B matched it:
  - `python3` resolved to Homebrew 3.15.0;
  - pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026);
  - Poppler `pdfinfo`/`pdftotext` 26.02.0.
  - Phase A used Python 3.10.14 with NumPy 2.2.6, SciPy 1.15.3, SymPy 1.14.0 and mpmath 1.3.0 for its own scripts.
- **Scratch**: no `.replay.*` remains anywhere, and no `__pycache__`/`.pyc` exists in the audit tree. One `.make` work dir is kept on purpose, in the audit-local copy `unblinded/buildcheck/…/.make`, to show the TeX log that was inspected. None is in the target.
- **Self-disclosures**:
  - Ten script-side development fixes in Phase A (§3.4).
  - The Phase-A diagnostic `blind/scripts/smoke_le.py` was deleted by me by mistake at about 17:44Z. It was restored verbatim from the session transcript at 17:45Z, before the freeze, and its log was regenerated in the final re-run.
  - My own `NOTES_A1` miscounts the diff as "24 hunks"; the correct figure is 25 normal-diff hunks. The erratum is in `BLIND_VERDICTS.md`, and the notes are left as written.

## 2. UTC timeline

| UTC | Event |
|---|---|
| 17:00:12 | Audit start (first clock read) |
| **17:00:20** | **START pin**: SHA-256, stat and directory stat of all 18 target files (`hashes/START_*.txt`) |
| 17:00:29 | Phase-A inputs hashed (`hashes/PHASE_A_INPUTS_SHA256.txt`) |
| 17:00:46 | **Phase A (blind) begins**: v1 report read, v1→v2 diff of `paper/main.tex` |
| 17:05–17:12 | Hand verification notes A1 (Prop 3, L-1), A2 (§3, L-3), A3 (§4, L-2, ES sites) |
| 17:14 | Blind PDF builds of v1 and v2; S00 numbering |
| 17:19–17:43 | Blind scripts S01 (L-1), S02 (L-3), S03 (L-2) and S04 (ES) developed and debugged (dev-fixes 1–10) |
| 17:48:13–17:52:44 | Final clean serial re-run of the whole blind suite (`blind/run_all_blind.sh`): 59 PASS / 0 FAIL, 29/29 controls |
| **17:55:12** | **Blind freeze**: 43 files, manifest digest `decb734a…544e`, `chmod -R a-w blind/` |
| **17:55:19** | **Phase B (unblinded) begins**: STATUS, HANDOFF, milestone, AUDIT, `verify/*`, PACKAGE and INPUTS read; [train] §2 and bibliography cross-checks |
| 17:59:38 | Replay tree built (`replay/`, 54 files, 53/53 recorded hashes OK) |
| ~18:00 | Three diagnostics re-run independently under Python 3.15.0: byte-identical |
| 18:00:23–18:00:33 | `sh verify/reproduce.sh --with-inputs`, then default mode: both exit 0 |
| 18:01:29 | Nine independent tamper controls of the replay harness: 9/9 detected |
| 18:02:30 | Original-file hash checks; independent `build.sh` build; `cmp`; TeX-log audit |
| 18:03:33 | Ledger re-derivation, page-reference audit, Rung-7 scope scan |
| ~18:04 | v1→v2 diffs of STATUS, HANDOFF and AUDIT reviewed |
| **18:04:58** | **END pin**: identical to START (§9); 36 inputs OK |

Raw log: `hashes/TIMELINE_RAW.txt`. Phase-A milestones there are reconstructed from file birth times, as labelled.

## 3. Phase A (blind)

### 3.1 Inputs

Only three inputs were opened:
- v2 `paper/main.tex`;
- v1 `paper/main.tex`, for the diff and a blind rebuild only;
- the v1 review.

Their hashes are in `hashes/PHASE_A_INPUTS_SHA256.txt`. STATUS, HANDOFF, milestone, `verify/*`, PACKAGE, `paper/main.pdf` and all siblings stayed closed until the freeze.

### 3.2 Diff and regression

- v1 has 1627 lines and v2 has 1957. There are 25 normal-diff hunks (17 unified blocks), removing 105 lines and adding 435.
- Every hunk is classified in `blind/BLIND_VERDICTS.md §1` and `blind/diff/HUNK_MAP.txt`. The three LRG closures are long hunks:

| LRG | v2 lines |
|---|---|
| L-1 | 340–420 |
| L-3 | 506–642 |
| L-2 | 763–943 |

- The ES fixes:

| ES item | v2 lines |
|---|---|
| ES-1 | 1363, 1394–1395 |
| ES-3 | 1473–1484 |
| ES-5 | 1534–1564 |
| ES-4 | 1757–1785 |
| ES-6 | 260–263, 308–309 |
| ES-2 | 1954–1956 |

- Scope additions are the two "Rung~7 remains open" lines (99, 1915) and the header "V2".
- Every other line is byte-identical to the v1 text that the v1 audit verified, so nothing outside the hunks can have regressed.

**Numbering (S00).**
- All 60 labels keep identical printed numbers: 14 results, 38 equations and 8 sections.
- All `\ref`/`\eqref` targets are defined, and the static environment sequence is identical.
- Pages grow from 21 to 25 (`blind/build/PAGE_MAP.txt`).

**Blind rebuild.** The rebuild used `-no-shell-escape`, 3 passes, `SOURCE_DATE_EPOCH=1797595200`, and HOME/TEXMF* inside the audit dir. Both PDFs came out byte-identical to the shipped ones, without consulting `build.sh`:
- v1 gives `df177b03…f78c`, the v1 PDF;
- v2 gives `520764c3…0841`, equal to the START hash of the shipped v2 PDF.

### 3.3 Blind mathematical verdicts (hand, then script)

- **L-1 (Prop 3, the k↓1 limit): CLOSED.** Every step was re-derived:
  - Lane–Emden units and a₀,k = 1/(16π²√2 B(k+1,3/2));
  - the integral formula for y′ and the Gronwall bound, giving C¹ convergence;
  - R_k → R₁, E₀,k → E₀,₁ and Σ_k → Σ₁, and Hausdorff convergence of the occupied regions in squared turns;
  - the θ map, and c_k² as the density of w dμ = R_k⁴ L_k k a₀,k (E₀−E)^{k−1} dx dy;
  - the Hilbert–Schmidt majorant C 1_{t>c√x}/t², whose radial integral is C/√x, integrable on the triangle;
  - the multiplier is uniformly Lipschitz for q ≤ q_* < 1, and the bracketing of r_k.

  S01 (18 PASS, 5/5 controls) shows:
  - ‖J_k − J₁‖_HS ~ √(k−1);
  - sup_q |b_k − b₁| is linear in k−1;
  - r₁ = 0.932120 is stable under refinement, and r_k → r₁ monotonically.

- **L-3 (§3, C^{2,α} regularity through turning points): CLOSED.**
  - The turning-point period lemma holds. Y(s) = y(√s) is analytic, and the Hermite–Genocchi and Taylor factorizations are correct.
  - In the z-chart the odd arcsine moments vanish and the even ones are ≤ π. The value π/√H_E(c) equals (2.1) at a = b, and radial orbits are included.
  - Schauder regularity of h holds, including the centre, the surface and k = 1, where the concentric velocity-ball volume is Lipschitz.
  - (3.4) holds and is checked against a Fourier series, with the νT gap.
  - The time-dependent Lie transform K = H∘Φ^η − ∫₀^η(∂_tG)∘Φ^s ds was re-derived independently, giving the O(η^{2+α}) remainder in (3.5).

  S02 (12 PASS, 9/9 controls) shows:
  - (T−T₀)/h → constant, i.e. the period is analytic in h, while the one-sided negative control keeps a √h term;
  - the Lie-formula deviation is 2.4e-13, while the sign-flip control gives 0.23.

- **L-2 (Thm 6, uniform Hölder trace, strip and PV limit): CLOSED.** These hold:
  - b ≥ b₀ > 0 on Ω⁻¹(I₀);
  - T_b > 0 at double turns, via ∂(node)/∂b ≥ 0 and (−A)‴ < 0, including in vacuum;
  - the two-leg first-trace formula and the Cauchy–Schwarz trace bounds;
  - the split at deleted angle d^{1/8}, giving d^{1/16} + d^{1/8} + d^{1/4};
  - the slice density is Hölder min(1, k−1) and vanishes at the physical endpoints;
  - ρ = min(k−1, 1/16), with Plemelj O(ξ^ρ) and ξ∫t^{ρ−1}/√(t²+ξ²) ≤ (1/ρ + 1/(1−ρ))ξ^ρ;
  - dℓ/|∇Ω| = da/|Ω_b|, the unweighted strip bound, and the PV limit.

  S03 (11 PASS, 5/5 controls) shows:
  - the T_b formula agrees with finite differences to 2e-10, on more than 1100 points per k, including double turns;
  - the first trace through both legs equals the time-Fourier coefficient to 1e-9;
  - the observed dual-norm Hölder slopes are ≥ 0.5, far above the 1/16 claimed;
  - the Plemelj error slopes are ≈ ρ, and the strip volume is linear in s, while the critical-point control gives √s.

- **ES-1: CLOSED.** In (6.3) the error κ|ζ|^{1/4} becomes κ|ζ|^{1/2}, and the new justification is correct:
  - ∫₀^Δ |ζ|s^{−1/2}/(s+|ζ|) ds ≤ π|ζ|^{1/2};
  - w₀ ≤ |ζ|²;
  - the sign integral is log(1 − Δ²/ζ²);
  - the L¹ distance of the smoothed sign is 2w₀.
  
  The S04 toy gives slope 0.494, while the 1/4-Hölder control gives 0.232. Prop 11 needs only o(κ), so the stronger bound only helps.
- **ES-3: CLOSED.** (√(s²+w₀²))″ ≤ 1/w₀, with equality at s = 0, and ∇s ≠ 0 by Lemma 10. Hence ‖·‖_{C²} ≍ κ/w₀. Nonlinear estimates are at fixed width, and the quantifier order is unchanged.
- **ES-5: CLOSED.**
  - Schur form and word counting give ‖M^j‖ ≤ Σ_{m≤5} C(|j|, m)(C₀+1)^m for all integers j.
  - DΦ_{jT} = Q^j M^j.
  - The fixed-time continuity and density extension is correct.
  
  S04 checks random unimodular 6×6 matrices, Jordan-6 growth of degree 5.03, and the Plummer-orbit identity for j = 2, 3, 5, −1, −2. Its controls are |eig| = 1.01 and the wrong composition order.
- **ES-6 (paper side): CLOSED.** The positive Fredholm essential spectrum [Σ,∞) is now in the statement of Prop 3, with its space. The bands cover [Σ,∞) because 2Σ < Ω_c (S04 E5, k = 1, 1.5, 2.5, 3.4).
- **ES-4: internal logic correct; source check deferred.** Jensen gives ‖Uv‖² ≤ ∫W|v|² ≤ C_W‖v‖², the coercivity holds, and the block norm is ≤ 2C_W/(l(l+1)). The proposition still lists the estimate as a hypothesis.
- **ES-2 (paper side): CLOSED.** The note says [2]–[7] are internal, with versions pinned by `verify/INPUTS.sha256`.
- ES-7 and ES-8 are package-level and were deferred to Phase B.

**New finding, blind: ES-N1 (cosmetic).**
- The new L-2 passage (v2 l.838) names the slice density `m(a,x) = wL/|Ω_b|`.
- But `m` is already the mass function `m(r) = r²U₀′(r)` throughout (l.160, 170, 208, 294–297, 360).
- The meaning is unambiguous in context, and no formula is affected.
- Suggested repair: rename the slice density, e.g. ϖ(a,x).

Two things are recorded as observations and not counted:
- The other overloads (α for exponent and angle, x for label and frequency, z for phase point and frequency) pre-exist in v1.
- The exponent 1/16 is not sharp. Only ρ > 0 is used, so this is harmless.

### 3.4 Blind script suite (`blind/RUN_SUMMARY.txt`, final serial re-run 17:48–17:52Z)

| Script | Scope | PASS | FAIL | Negative controls |
|---|---|---:|---:|---:|
| S00 `s00_numbering.py` | numbering and cross-references | 7 | 0 | 4/4 |
| S01 `s01_L1_klimit.py` | L-1 | 18 | 0 | 5/5 |
| S02 `s02_L3_regularity.py` | L-3 | 12 | 0 | 9/9 |
| S03 `s03_L2_trace.py` | L-2 | 11 | 0 | 5/5 |
| S04 `s04_es_items.py` | ES-1–6 and bibliography | 11 | 0 | 6/6 |
| **Total** | | **59** | **0** | **29/29** |

Development fixes, all script-side, none in the paper:
1. The velocity-integral exponent was wrong (y^{k−1/2} instead of y^{k+1/2}).
2. The ODE range was too short for k = 3.4.
3. 48 quadrature nodes were too few at k = 3.
4. The 12×12 Duffy rule was too coarse.
5. D2 sampling hit the frequency preimage too rarely.
6. D4 needed an adaptive dual-norm grid.
7. D4 needed an exact α(t) inversion.
8. D2 first tested b_min > 0.05R², which is not the claim; it now tests b ≥ b₀ > 0 as stated.
9. The E3 control needed larger j.
10. The E4 Jensen control now also tests v ≡ const.

Every pre-fix failure was diagnosed as a script defect (`blind/BLIND_VERDICTS.md §4`).

### 3.5 Freeze

At 17:55:12Z the manifest of all 43 files under `blind/` was written to `hashes/BLIND_FREEZE_SHA256.txt`, with SHA-256 `decb734a6a2abb9e6c4262d6631c2fee370c57728e1b2a8338d2a038f34c544e`. `blind/` was made read-only. A re-hash after Phase B matches the manifest exactly (`unblinded/logs/u09_blind_recheck.txt`).

## 4. Phase B (unblinded)

### 4.1 Package documents

STATUS, HANDOFF, milestone.json, AUDIT.md and all of `verify/` were read in full: `build.sh`, `reproduce.sh`, `replay.py`, `limits.py`/`.log`, `identities.*`, `response.*`, `v1-numbering.txt` and `INPUTS.sha256`. PACKAGE.sha256 was also read.

- **PACKAGE.sha256** lists all 17 files other than itself. On the originals, 17/17 hashes are OK.
- **milestone.json** binds the same 16 evidence hashes, which equal the START hashes. It is `"unfiled": true` with review `"pending"`.
- **INPUTS.sha256** has 36 entries, made up of:
  - all 15 files of v1 (the v1 directory has exactly 15 files);
  - the v1 review;
  - 20 inherited inputs, identical in paths and hashes to v1's own 20 inputs.
  
  All 36 are OK on the originals, at Phase B and at END.

### 4.2 Replay (`unblinded/logs/u00_setup_replay.log`, `u02_replay.log`)

- **Setup.** The target and the 36 inputs were copied into `replay/recurrence/…`, preserving relative paths: 54 files, 53/53 recorded hashes OK, and `diff -rq` against the originals is clean.
- **Run.** The command was `sh verify/reproduce.sh --with-inputs`, then the default mode. It ran serially with `env -i`, an audit-local HOME and the recorded toolchain.
- **Result.** Both runs exit 0 in 5 s each. The output covers:
  - "Inventory and receipt agree (17 files)" and "Read-only context agrees (36 files)", before and after the run;
  - the three logs byte-matched, each with its one-byte mutation rejected;
  - "Final TeX log clean";
  - "All 52 v1 labels, kinds and numbers match. Label swap rejected";
  - "PDF byte match, one-byte mutation rejected";
  - "Five warning controls rejected. 25 pages, 14 results, 38 equations";
  - `PDF SHA256 520764c3…0841`.
- **Cleanup.** No `.replay.*` or `.make` was left in the replay copy, and it still verifies 17/17 afterwards.

### 4.3 Independent checks beyond the author's replay

- **Diagnostics** (`u01_*`). `identities.py`, `limits.py` and `response.py` were run directly under Python 3.15.0 with `-I -B -W error`. Their outputs are byte-identical to the shipped logs, with empty stderr.
- **Build** (`u05_hashes_and_build.log`). The author's `build.sh` was run in a separate copy, keeping its work dir.
  - It exits 0, with 25 pages, 60 `\newlabel` entries and no `??` in the text.
  - `cmp` finds the rebuilt PDF byte-identical to both the copy and the **original** `paper/main.pdf`. The Phase-A blind build is byte-identical to the original too.
  - The final TeX log has **0** hits for the `build.sh` pattern and **0** for the `replay.py` pattern.
  - A deliberately broad pattern has 7 hits, all benign (`u05_broad_pattern_hits.txt`). They are the `file:line:error` banner, the `infwarerr`/`rerunfilecheck` package descriptions and the rerunfilecheck "File `main.out' has not changed" info lines, which show convergence.
- **Harness tamper controls** (`u04_harness_controls.log`, 9/9 detected). Each control ran on an audit-local copy, and each was caught with the expected diagnostic:

| # | Control | Caught by |
|---|---|---|
| 1 | Byte flip in `main.tex` | digest mismatch |
| 2 | Stray file | inventory mismatch |
| 3 | Byte change in an input | upstream changed |
| 4 | Byte flip in the PDF, with hashes **re-sealed** | replay mismatch PDF |
| 5 | Edited `limits.log`, re-sealed | replay mismatch limits |
| 6 | Swapped ledger rows, re-sealed | label changed |
| 7 | Injected overfull box, re-sealed | `build.sh` exits non-zero with `Overfull \hbox` |
| 8 | Receipt marked filed, re-sealed | receipt scope |
| 9 | Inserted equation renumbering §6, re-sealed | label changed |

- **Ledger** (`u07_*`). An independent parser re-derived the 52-row `v1-numbering.txt` byte-for-byte from the Phase-A blind v1 build and again from the Phase-B v2 build.
- **Page references.** All 25 STATUS and HANDOFF page claims land on pages that carry the cited material. Examples:
  - L-1 on p.5 (within "pp. 4–5"), L-3 on pp. 7/8, L-2 on pp. 10/11;
  - (6.3) on p.18, the ES-3 remark on p.19, the ES-5 triangularization on p.20;
  - the ES-4 block on p.23;
  - the clause table, with final row "Fails", on p.25.
- **ES-4 source.** `[train]` is `../track_b_slow_recurrence/paper/main.tex`. Its SHA-256 is `9486ddd7…560f`, it is pinned in INPUTS, and it is unchanged since v1.
  - §2, "Analytic inputs and normalization", contains at l.224–229: G_ℓ = p_ℓ² U D_ℓ⁻¹ U*, D_ℓ = S_ℓ − W + p_ℓ² U*U, with S_ℓ(v) = ∫(r²|v′|² + ℓ(ℓ+1)|v|²)dr and W(v) = ∫|v|² 4πr² ∫w dv_vel dr.
  - p_ℓ = P_ℓ(0), and U is radial time-averaging against the probability measure dp_s.
  - This is exactly the paper's D_l[v] = ∫(r²|v′|² + (l(l+1) − W)|v|²)dr + p_l²‖Uv‖². The cited block formula exists where claimed.
- **ES-2 pins.** All six internal references are pinned in INPUTS:

| Reference | Pinned path |
|---|---|
| [2] contract | `../angle_time/notes/CONTRACT.md` |
| [3] alltime | `../track_b_alltime/paper/main.tex` |
| [4] p3 | `../fable_existence/paper/main.tex` |
| [5] shell | `../c1_periodic_integrability_obstruction/paper/main.tex` |
| [6] train | `../track_b_slow_recurrence/paper/main.tex` |
| [7] decision | `../rung7_fixed_launch_decision/paper/main.tex` |

- **Package-level ES items.**
  - **ES-6.** STATUS now presents the essential spectrum as part of Proposition 3, with the space and "Embedded eigenvalues remain possible".
  - **ES-7.** STATUS now reads "On a fixed compact regular interior subarc a phase C¹-small adjustment cannot flatten the stellar slope even on an arbitrarily thin set". This matches the paper's l.698–699. v1 said "on the entire interior resonance", which understated it.
  - **ES-8.** AUDIT's former "Deterministic falsifiers" section is now "Diagnostic scope". It identifies rows 18–22, 27 and 29 as seven normalization records "with no independent test", separate from the other 22. These are exactly the v1-flagged rows.
- **v1→v2 diffs of STATUS, HANDOFF and AUDIT** (`u08_diff_*`). Every change is either a page-link update, a finding-table row, a scope sharpening or replay wording. No new mathematical claim appears that the paper does not contain.
  - The STATUS heading "At the pure star, conditional on a radial gap mode" became "At the pure star", and the condition moved into the sentence "If a radial gap mode exists …".
  - The two following ω-sentences stay scoped by that condition. Their unconditional reading is also true by Lemma 2 ("every point strictly above Σ is in the interior of a band on a regular occupied arc").
  - This is not counted as a finding.
- **Contract table.** The STATUS contract table agrees row by row with the paper's clause table (l.1917–1931): six rows hold and the last fails.

## 5. Blind versus unblinded

| Pre-registered blind expectation (`BLIND_VERDICTS.md §5`) | Phase-B observation | Agreement |
|---|---|---|
| P1: PACKAGE lists `main.tex` b0733dea… and `main.pdf` 520764c3… | Listed, and equal to START | ✓ |
| P2: the replay rebuilds the PDF byte-identically; `build.sh` uses the epoch 1797595200 | `build.sh` exports `SOURCE_DATE_EPOCH=1797595200` and the PDF is byte-identical | ✓ (the blind build had already reproduced it) |
| P3: k↓1 values in `verify/limits.*` | **Location wrong.** `limits.py` holds six exact toy-model checks. The values are in the v1-inherited `response.log` and the AUDIT table | Values ✓; location ✗ (see below) |
| P4: `v1-numbering.txt` agrees with S00 | Byte-identical, by an independent parser on blind and Phase-B builds | ✓ |
| P5: ES-6, ES-7 and ES-8 fixed at package level | All three fixed (§4.3) | ✓ |
| P6: [train] §2 contains p_l²UD_l⁻¹U* with D_l as in Prop 14 | Present at l.224–229, term-for-term | ✓ |
| P7: INPUTS pins references [2]–[7] | All six pinned | ✓ |
| P8: no Rung 7 overclaim in the package documents | 6 "remains open" statements, 0 overclaim | ✓ |

The P3 values agree as follows (blind S01 against the author's finest resolution in `response.log`):

| Quantity | Blind S01 | Author (finest of 3) |
|---|---|---|
| r₁ | 0.932120 | 0.93212 |
| r_{1.001} | 0.932437 | 0.93244 |
| r_{1.01} | 0.935286 | 0.93529 |
| r_{1.1} | 0.963213 | 0.96322 |
| Σ₁ (radial edge) | 0.316643 | 0.31664 |

For r_{1.1}, the author's three resolutions give 0.96358, then 0.96326, then 0.96322, decreasing toward the blind value. These are floating-point observations only, and neither side uses them as a proof input.

How the verdicts moved after unblinding:
- ES-4 went from "internal logic correct, source pending" to **CLOSED**.
- ES-2 and ES-6 went from "paper side closed" to **CLOSED**.
- ES-7 and ES-8 went from deferred to **CLOSED**.

**No blind verdict was reversed. Phase B surfaced no new F, SG, LRG, FS or ES item, and ES-N1 stands.**

## 6. Final disposition of the v1 findings

| v1 finding | v2 location | Verdict | Evidence |
|---|---|---|---|
| L-1 · Prop 3, k↓1 limit on varying domains | l.340–420 (pp. 4–5) | **CLOSED** | Hand derivation (NOTES_A1); S01 18/0, 5/5 |
| L-2 · Thm 6, uniform Hölder trace, strip and PV | l.763–943 (pp. 10–12) | **CLOSED** | NOTES_A3; S03 11/0, 5/5 |
| L-3 · §3, two derivatives at turning points | l.506–642 (pp. 7–8) | **CLOSED** | NOTES_A2; S02 12/0, 9/9 |
| ES-1 · (6.3) exponent | l.1363, 1394–1395 (p.18) | **CLOSED** | S04 E1 |
| ES-2 · internal references | l.1954–1956 (p.25); INPUTS | **CLOSED** | S04 E6; all six [2]–[7] pinned |
| ES-3 · C² size and width | l.1473–1484 (p.19) | **CLOSED** | S04 E2 |
| ES-4 · Prop 14 angular estimate | l.1757–1785 (p.23); [train] §2 | **CLOSED** | S04 E4; [train] l.224–229 |
| ES-5 · Lemma 12 extension | l.1534–1564 (p.20) | **CLOSED** | S04 E3 |
| ES-6 · essential-spectrum placement | Prop 3 l.260–263 (p.3); STATUS | **CLOSED** | S04 E5; STATUS text |
| ES-7 · STATUS flattening wording | STATUS "At the pure star" | **CLOSED** | Matches paper l.698–699 |
| ES-8 · AUDIT tautological checks | AUDIT "Diagnostic scope" | **CLOSED** | Rows 18–22, 27, 29 separated |

## 7. Findings in v2 (this audit)

| ID | Class | Location | Finding | Suggested repair |
|---|---|---|---|---|
| ES-N1 | ES (cosmetic) | `paper/main.tex` l.838 and its uses on l.840–858 | The symbol `m` is reused for the slice density m(a,x) = wL/\|Ω_b\|, clashing with the mass function m(r) = r²U₀′ used throughout | Rename the density (e.g. ϖ(a,x)) |

**Totals: 0 F, 0 SG, 0 LRG, 0 FS, 1 ES.**

These observations are not counted:
- the pre-existing v1 notation overloads (α, x, z);
- the conservative Hölder exponent 1/16, where only ρ > 0 is used;
- the STATUS heading rewording discussed in §4.3.

## 8. Artefact index (audit directory)

- `hashes/`:
  - `START_{SHA256,STAT,DIRSTAT}.txt` and `END_{SHA256,STAT,DIRSTAT}.txt`;
  - `END_INPUTS_CHECK.txt` and `PHASE_A_INPUTS_SHA256.txt`;
  - `BLIND_FREEZE_SHA256.txt` and `BLIND_FREEZE_MANIFEST_DIGEST.txt`;
  - `TIMELINE_RAW.txt`.
- `blind/` (read-only since the freeze):
  - `BLIND_VERDICTS.md` and the hand notes `NOTES_A1–A3`;
  - `diff/` and `build/`, with v1/v2 blind builds and the page map;
  - `scripts/`, holding S00–S04, `le_common.py` and diagnostics;
  - `logs/`, `run_all_blind.sh` and `RUN_SUMMARY.txt`.
- `unblinded/scripts/`: `u00_setup_replay.sh`, `u02_replay.sh`, `u04_harness_controls.py`, `u05_hashes_and_build.sh` and `u07_ledger_pages_scope.py`.
- `unblinded/logs/`: `u00`–`u10` logs, including this report's hash table source `u10_start_end_table.md`.
- `replay/`: the pristine isolated replay tree, still verifying.
- `unblinded/nc/`: nine mutated copies used for the tamper controls, plus their outputs.
- `unblinded/buildcheck/`: an independent build copy with its `.make` work dir kept for log inspection.

## 9. START and END pins of the target (`recurrence/frontier_c_connected_oscillation_v2/`)

- **START** was pinned at 2026-12-19T17:00:20Z and **END** at 2026-12-19T18:04:58Z, with identical commands (`find | sort | shasum -a 256`; `stat -f "%z %m %Sm %Sp %i %N"`).
- `START_SHA256.txt` and `END_SHA256.txt` are byte-identical (SHA-256 of each list: `c6c64c3d…bd4a`).
- `START_STAT.txt` and `END_STAT.txt` are byte-identical (`c48c733b…9ace`): size, mtime, mode and inode for all 18 files.
- `START_DIRSTAT.txt` and `END_DIRSTAT.txt` are byte-identical (`e54d71fb…061ba2cb`). The three directory mtimes are unchanged, so no file was created or deleted in the target.
- All file mtimes predate the audit start: local 2026-12-18 22:22–22:44 UTC−6, i.e. 2026-12-19 04:22–04:44Z.

| File (under `recurrence/`) | Bytes | mtime (local, UTC−6) | START SHA-256 | END SHA-256 | Same? |
|---|---:|---|---|---|:-:|
| `frontier_c_connected_oscillation_v2/HANDOFF.md` | 7240 | 2026-12-18T22:30:49 | `b9e68035013837f5452221c67081ece0e095cc34518eb58f3d05d8d2ad53c72a` | `b9e68035013837f5452221c67081ece0e095cc34518eb58f3d05d8d2ad53c72a` | yes |
| `frontier_c_connected_oscillation_v2/PACKAGE.sha256` | 1419 | 2026-12-18T22:44:46 | `4727dec044de1c3db263617f580a68aebb31a175ab1c6b8a991ee35509be8872` | `4727dec044de1c3db263617f580a68aebb31a175ab1c6b8a991ee35509be8872` | yes |
| `frontier_c_connected_oscillation_v2/STATUS.md` | 9583 | 2026-12-18T22:30:04 | `fc286ccc92f49c4341737908da850d292887a34da885bae5bd9cc5fe31df3837` | `fc286ccc92f49c4341737908da850d292887a34da885bae5bd9cc5fe31df3837` | yes |
| `frontier_c_connected_oscillation_v2/milestone.json` | 7637 | 2026-12-18T22:44:46 | `87bb2ced893860406468e4700e15c404d8774697520e35e4cf0e21dcd4bcbe87` | `87bb2ced893860406468e4700e15c404d8774697520e35e4cf0e21dcd4bcbe87` | yes |
| `frontier_c_connected_oscillation_v2/paper/main.pdf` | 499742 | 2026-12-18T22:28:45 | `520764c31cb1883375138fca57e5975cae5135fb35829bad33c88bddbbd20841` | `520764c31cb1883375138fca57e5975cae5135fb35829bad33c88bddbbd20841` | yes |
| `frontier_c_connected_oscillation_v2/paper/main.tex` | 93990 | 2026-12-18T22:26:51 | `b0733deac6681dd8f081a822f8973f2117c7db0f8ed5a0a91762e2fab7eeaaf7` | `b0733deac6681dd8f081a822f8973f2117c7db0f8ed5a0a91762e2fab7eeaaf7` | yes |
| `frontier_c_connected_oscillation_v2/verify/AUDIT.md` | 14962 | 2026-12-18T22:30:49 | `6f6c57aa36187e7c9c03f7cc17528746849251123f393f8988ab4af2f7547589` | `6f6c57aa36187e7c9c03f7cc17528746849251123f393f8988ab4af2f7547589` | yes |
| `frontier_c_connected_oscillation_v2/verify/INPUTS.sha256` | 4062 | 2026-12-18T22:22:20 | `75ca2d3585fee9eb730989d006d23f76a58a58bbf0762443872eb269870bb2b7` | `75ca2d3585fee9eb730989d006d23f76a58a58bbf0762443872eb269870bb2b7` | yes |
| `frontier_c_connected_oscillation_v2/verify/build.sh` | 1037 | 2026-12-18T22:22:02 | `deafc504abfab153e0f36c44af6a11ebacd3e2d440f4c020f763dda23ffbd368` | `deafc504abfab153e0f36c44af6a11ebacd3e2d440f4c020f763dda23ffbd368` | yes |
| `frontier_c_connected_oscillation_v2/verify/identities.log` | 1782 | 2026-12-18T22:22:02 | `31398bcaabb25bb5650df3d20a636aea0a195295f84669333a410d9f1d77494b` | `31398bcaabb25bb5650df3d20a636aea0a195295f84669333a410d9f1d77494b` | yes |
| `frontier_c_connected_oscillation_v2/verify/identities.py` | 5387 | 2026-12-18T22:22:02 | `5caaa2419ad83170cc5583f178862378b33af361febb11cb7c578e2be8ad0659` | `5caaa2419ad83170cc5583f178862378b33af361febb11cb7c578e2be8ad0659` | yes |
| `frontier_c_connected_oscillation_v2/verify/limits.log` | 445 | 2026-12-18T22:28:25 | `fd483418c3ac3f55c51f6d5efd955aa266b3e8b4a9cb9d26bda92b6c7a82758d` | `fd483418c3ac3f55c51f6d5efd955aa266b3e8b4a9cb9d26bda92b6c7a82758d` | yes |
| `frontier_c_connected_oscillation_v2/verify/limits.py` | 2477 | 2026-12-18T22:28:25 | `6d4a83f73b12ad1bf8cec986749941db7ff63439a3f79b44a2faee3dc7b46829` | `6d4a83f73b12ad1bf8cec986749941db7ff63439a3f79b44a2faee3dc7b46829` | yes |
| `frontier_c_connected_oscillation_v2/verify/replay.py` | 5965 | 2026-12-18T22:29:04 | `4ab530d1ce2ee244db8652cb6d4f72a7c0b637b2181afea7bd4560bfae479b13` | `4ab530d1ce2ee244db8652cb6d4f72a7c0b637b2181afea7bd4560bfae479b13` | yes |
| `frontier_c_connected_oscillation_v2/verify/reproduce.sh` | 501 | 2026-12-18T22:22:02 | `7a33acf9ced2335a2d2b3656e45320647d329243b706d47fbd4cc2ade647bb75` | `7a33acf9ced2335a2d2b3656e45320647d329243b706d47fbd4cc2ade647bb75` | yes |
| `frontier_c_connected_oscillation_v2/verify/response.log` | 1321 | 2026-12-18T22:22:02 | `d7020d5ec2d4a6acacef22d3508966df2acc31d9e8f6ae2ea7b4b02ab8fb38f4` | `d7020d5ec2d4a6acacef22d3508966df2acc31d9e8f6ae2ea7b4b02ab8fb38f4` | yes |
| `frontier_c_connected_oscillation_v2/verify/response.py` | 10554 | 2026-12-18T22:22:02 | `61e58c391556b54552c6773b119ef535496535553efc3642b11008cd83ffb52e` | `61e58c391556b54552c6773b119ef535496535553efc3642b11008cd83ffb52e` | yes |
| `frontier_c_connected_oscillation_v2/verify/v1-numbering.txt` | 905 | 2026-12-18T22:28:45 | `5aad60621d642d540eb6bb1f3a7ff5da242c383a663341791e83862ea9bc65ea` | `5aad60621d642d540eb6bb1f3a7ff5da242c383a663341791e83862ea9bc65ea` | yes |

**Result: 18/18 files and 3/3 directories are 100% IDENTICAL at START and END. The target and its siblings were kept strictly read-only.**

**Post-report re-check** (2026-12-19T18:08:12Z, `hashes/FINAL_RECHECK.txt`): target SHA-256, stat and directory stat are still identical to START; the 36 inputs are 36/36 OK; `blind/` is identical to the freeze manifest.
