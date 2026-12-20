# Verification of `recurrence/dipole_embedded_exclusion_v2/` (Release #25, revision 2) against the v1 audit's repair requests

**Object:** `recurrence/dipole_embedded_exclusion_v2/`. It is checked against the frozen v1 package `recurrence/dipole_embedded_exclusion/` and against Section 8 of the v1 audit, `recurrence/independent_audit_dipole_embedded_20261217/REVIEW.md` (SHA-256 `6767edb3…9046295`, the same hash v2 cites in `verify/logs/changes.log`).
**Date:** 18 December 2026, 11:18–11:46 UTC.
**Verifier:** Claude Opus 5.5 (`claude-opus-5-5`), acting as an independent cross-model verifier. I did not write any part of the package.
**Isolation:**
- I wrote only this file, `scratch/snapshot_dipole_v2/` and `scratch/dipole_v2/`.
- Both package directories were treated as read-only. I verified at the end that neither changed (§1).
- All builds and runs used my copies.
- I ran no git, GitHub, network or registry commands.
- My own scripts ran with `python -I -B`. The package scripts ran as its guide prescribes (`-BO`, with sibling imports), and only inside the snapshot.

---

## 0. Bottom line: **PASS**

| Item | Request (v1 REVIEW §8) | Verdict |
|---|---|---|
| (a) | LRG-1: replace the lower-corner `ratio` in the far.cpp absorb alternative with a box supremum | **PASS** |
| (b) | Exactly 22/260 far zones change per star, and no table maximum changes | **PASS** (recomputed independently) |
| (c) | main.tex: ES-1 (dΩ ≥ 16), ES-3 (trace step per range), ES-6 (shell alignment), plus the b>0 absorb statement | **PASS** (one harmless residual, ES-V2-3) |
| (d) | `check_sums.py` must require 1 < count < 256 | **PASS** |
| (e) | Expected-failure control for dropping trace subtraction | **PASS** |
| (f) | Independent Arb spot check of `Geom` (chord/polar) | **PASS** (scope limits in ES-V2-1) |
| Replay | Proof mode on the snapshot, plus a PDF rebuild | **PASS**: 92/92 archived logs byte-identical; PDF bit-identical |

**New findings:**
- No F, SG, LRG or FS.
- Five exposition/scope (ES) notes, ES-V2-1 to ES-V2-5 in §5.
- Every v1→v2 change is explained by the §8 requests or by regenerated outputs. Nothing is unexplained.

The LRG-1 gap from v1 is closed, and in the right direction:
- `ratio_up` is a rigorous box supremum. My SymPy check confirms the monotonicity directions it relies on.
- Reverting the one changed line in far.cpp reproduces the v1 far ledgers byte for byte.
- The v2 ledgers are byte-identical to the repair the v1 auditor demonstrated independently (`scratch/mutants/ratio_up` in the v1 audit).

The trust base is as in v1 §7. The C++ binary64 orbit-enclosure layer is still reviewed rather than duplicated; the new Arb spot check samples 40 boxes of it.

---

## 1. Integrity pin (start and end)

| File | Required SHA-256 | Start, 11:18:17Z | End, 11:43:40Z |
|---|---|---|---|
| v2 `PACKAGE.sha256` | `139581c8b9f9e15e0080195ec10daa87760f1f521bf654aebde976ade8d1b1f3` | identical | identical |
| v2 `paper/main.tex` | `9e8786c3662ab45ca1c7a2abdbe76693b586a8dc931375d74cc36ed3224e72c3` | identical | identical |
| v2 `paper/main.pdf` | `c9b531035e64de1fd86710aabcb2399a75b483847dd3a3080cc0ef58406baa76` | identical | identical |
| v1 `PACKAGE.sha256` (frozen) | `fe7338b3c19e13818795b5e5a4a17279add8f038d827a72dfa5582e8b500ba15` | identical | identical |
| v1 `paper/main.tex` / `main.pdf` | `13be9a45…f94e` / `0b590683…047a` | identical | identical |

**v2 manifest.**
- `shasum -a 256 -c PACKAGE.sha256` gives 143 OK and 0 non-OK, at both start and end.
- 0 files are unlisted (`PACKAGE.sha256` excludes itself by design) and 0 listed files are missing.
- The manifest listing and the on-disk listing are byte-identical at start and end.
- `find -newer pin_start.log` returns 0 files.
- No `__pycache__` or `work/` directory was created in the original.

**v1 manifest.** 128/128 OK at both ends, with an unchanged listing and 0 newer files.

**Snapshot.** `cp -Rp` to `scratch/snapshot_dipole_v2/` gave 143/143 OK with the same manifest hash. It still gave 143/143 after the replay; `work/` is transient and excluded by design.

Logs: `scratch/dipole_v2/pin_start.log` and `pin_end.log`.

---

## 2. v1 → v2 diff

`diff -rq` output is in `scratch/dipole_v2/diff_rq.txt`.
- **Files:** 0 removed and 15 added. Of the 128 v1 manifest files, 29 changed and 99 are byte-identical; `PACKAGE.sha256` was regenerated. 99 + 29 + 15 = 143.
- **Unchanged:** `moment.cpp`, `positive.cpp`, `middle.cpp`, `traces.cpp`, `infinite.cpp`, `basis.h`, `total.py` and all Arb and profile code (`profile_arb.py`, `tables.py`, `*_arb.py`).

| Class | Files | Content |
|---|---|---|
| **Repair: LRG-1 (code)** | `geometry.h` (+9/−2), `orbital.h` (+2/−2), `far.cpp:80` (1 line) | New `Geom::ratio_up`, with `need(ratio_up>0&&ratio_up<=1,"absorb bound")`. `Cell` carries `ratio_up`. far.cpp line 80 uses `v.ratio_up` in place of `v.ratio`. |
| **Repair: ES-8** | `check_sums.py:79` | `w[1] > 0` becomes `1 < w[1] < 256` |
| **Repair: ES-9 / §7 controls** | new `challenge.sh`, `no_trace.py`, `probe.cpp`, `spot.py`; `reject.py` (two new corruptions per star and precision: rc count 1 and 256; the REJECT line now prints the value); `reproduce.sh` (runs `challenge.sh` in proof and full modes; scans now concurrent); `build_paper.sh` (plot from fresh ledgers; sealed full mode `cmp`s the PDF) | Controls and harness |
| **Repair: ES-1, ES-3, ES-6, LRG-1 text** | `paper/main.tex` (7 hunks), `paper/main.pdf` | See §3(c) |
| **Ledger regeneration** | `logs/{160,224}/far{150,200}.{txt,log}` and `cells{150,200}.tsv` (12 files); new `logs/{160,224}/{mutant.log, probe{150,200}.txt, spot{150,200}.log}` (10 files); new `logs/changes.log`; `rejections.log`, `replay.log`, `paper.log`; `paper/bounds.tex` (exactly 22 plot steps per star) | Consequences of the repair and the new controls |
| **Docs** | `AUDIT.md`, `STATUS.md`, `HANDOFF.md`, `milestone.local.json` | Repair record; review status "pending"; registry untouched per its own text |
| **Unrequested but explained** | main.tex title "Release 25, revision 2"; main.tex:219 ES-4 wording "the tail verifier checks p_K<0.45p_T on every box" (accurate: `infinite.cpp:18` has `need(hi(o.dbK.h/o.dbT.l)<.45…)` per box); main.tex:674 sentence saying the checks "do not certify the unsampled boxes" | Benign; ES-4 was a v1 ES item not listed in §8 |
| **Unexplained** | none | — |

---

## 3. Repair-by-repair verification

### (a) LRG-1, `far.cpp:80`: PASS

**Code** (`geometry.h:198–215`, read line by line). For each angular panel [t, u] of sin²x:
- `f = min(1, ah/√(ah² + (b²−ah²)t))` is the supremum of a/r. Its maximum is at a_max, B_min and v_min.
- `part = u·b²/(a² + (b²−a²)u)` is the old lower-apocentre fraction. It is now used **only** through `ratio/b²`: far.cpp:82 `cap`, middle.cpp:73, moment.cpp:92 and positive.cpp:75.
- The new `upper = u·bh²/(a² + (bh²−a²)u)`, or 1 when a = 0, is accumulated as `sup += f·G.h·upper`.
- `ratio_up = min(1, divu(sup, sum.l))`: the panel-wise supremum numerator divided by the lower sum of g, with outward rounding.
- `sq(a)` and `sq(bh)` are exact dyadics, since i, j ≤ 40960 on the 2⁻¹² grid.

**Monotonicity** (`scratch/dipole_v2/monotone.py` and `.log`, SymPy). Write F = Bv/(X(1−v)+Bv):
- ∂F/∂B = Xv(1−v)/den² ≥ 0, ∂F/∂v = XB/den² ≥ 0 and ∂F/∂X = −Bv(1−v)/den² ≤ 0. The supremum is therefore at (X = a_min², B = b_max², v = u). **This is exactly what the code evaluates.**
- F/B decreases in B, so the divided use of b_min² is correct.
- (a/r)² increases in X and decreases in B and v, so `f` is correct.

The time average uses the uniform-x panels. Σ sup·G.h / Σ G.l dominates the average over every orbit in the box, and the product of separate suprema of nonnegative factors is a valid upper bound.

**Remaining undivided uses** are `middle.cpp:90` and `positive.cpp:92`. Both are still guarded by `need(l<2&&a.b==0&&…,"uncontrolled centre")`, where `ratio` ≡ 1.

**Path maxima (the point HANDOFF asks the next reviewer to check).** In far.cpp:65–73, G, P, H, M and rate are maxima along boxes l…right−1, but `ratio_up` comes from box l. This is consistent with the paper:
- Q² is defined on the smaller orbit B₋ = min(B, Z) (main.tex:238).
- On the positive side y* > 0 and ν decreases in B, so the pole satisfies Z > B. Hence B₋ = B, the box-l orbit, and (B−X) in G* is also that orbit's.
- C₁ is a path supremum (main.tex:266–271), hence the maxima.

The new paper text (main.tex:459–463) states exactly the box-supremum evaluation. It is correct.

**Mutants** (`scratch/dipole_v2/mut/`, built with the package flags, on the replay's fresh 160-bit tables):

| Build | k=3/2 `far150.txt` | k=2 `far200.txt` |
|---|---|---|
| v2 `far.cpp` (clang 17 -O3) | byte-identical to the v2 archive | byte-identical to the v2 archive |
| **Revert** line 80 to `v.ratio` | **byte-identical to the v1 archive**; 22 zones differ from v2 | **byte-identical to the v1 archive**; 22 zones differ from v2 |
| GCC 16.1.0 -O3 `-ffp-contract=off` (far and probe) | identical to the archive | identical to the archive |
| `geom_revert` (`upper` computed with b instead of bh, so `ratio_up ≡ ratio`) | probe: only the `ratio_up` column changes (15/18 rows); **`spot.py` aborts** with `('majorant', 64, 64, 0.50106 < witness 0.66775)` | probe: 19/22 rows change; **`spot.py` aborts** at (64,64), 0.50107 < 0.66777 |

The v1 auditor's own demonstrated repair (`independent_audit_dipole_embedded_20261217/scratch/mutants/ratio_up/far{150,200}.txt`) is byte-identical to the v2 archive. The two `geometry.h` versions differ only in variable names, the added `need`, and `b==0?1:` versus `min(1,·)`; both evaluate to 1 at b = 0.

### (b) 22/260 far zones; no table maximum changes: PASS

This was recomputed independently (`scratch/dipole_v2/zones_diff.py` and `.log`) from the v1 and v2 archived ledgers, at both precisions.

| | k=3/2 | k=2 |
|---|---|---|
| Far zones changed | **22 / 260** at both 160 and 224 bits; zone geometry unchanged | **22 / 260** at both 160 and 224 bits |
| Changed zone ids | 42, 43, 79, 105, 106, 126, 143, 144, 158, 171, 182, 192, 201, 209, 217, 224, 230, 236, 242, 248, 253, 258 (ω from 366/128 = 2.859 to 3053/128 = 23.85) | same ids |
| Direction | all increases | all increases |
| Max increment | 62863227·2⁻³⁶ = **9.148e-4** | 79437313·2⁻³⁶ = **1.156e-3** |
| Cells changed in `cells*.tsv` | 22/947, all type `far`; left, right, test and choice unchanged | 22/921, all `far` |
| Largest changed cell (v2) | 0.736719 | 0.815540 |

All five finite maxima are identical in v1 and v2, by value and by cell, and they equal the paper table:

| Test | k=3/2 | k=2 |
|---|---|---|
| moment | 0.867167 [246,250] | 0.850635 [177,180] |
| low | 0.942297 [252,254] | 0.962642 [242,244] |
| centre | 0.796039 [792,796] | 0.911567 [1148,1152] |
| kinetic | 0.900934 [1152,1160] | 0.914619 [1152,1160] |
| far | 0.884377 [4096,4128] | 0.916666 [4096,4128] |

**Tails.** `tail*.txt` and `inf*.txt` are byte-identical v1 to v2. The tail numerators are 59714079227 and 66169196038.

**Other agreement.**
- `paper/bounds.tex` changes in exactly 22 plot steps per star.
- `logs/changes.log` agrees with my counts and increments in every line.
- The v1 auditor's third exact-rational assembly, run on v2 (`scratch/dipole_v2/third/third_sum_v2.log`, from a copy), gives **0 mismatches** over 947 + 921 cells in all four folders (archive and replay, 160 and 224 bits). Both tails match. `THIRD-SUM PASS`.

### (c) main.tex ES-1 / ES-3 / ES-6: PASS

| Item | v2 text (line) | Judgement |
|---|---|---|
| **ES-1** | main.tex:499: "For ℓ=1, \|j\|=1 and dΩ = ω + t*Ω > ω ≥ 24. Using the weaker dΩ ≥ 16 in both terms…" | **Resolved.** d = ω/Ω + t* (main.tex:486) and t* > 0, so dΩ > ω ≥ 24 > 16. The 16 appears in both √2/(16a) and 1/(48Ω) = 1/(3·16·Ω). The second v1 remark (\|j\| ≤ 2 inherited) is half-addressed: see ES-V2-3. |
| **ES-3** | main.tex:374: "In both stars … step 384/4096 on [ω_s, b0] (including the overlap below ω_s) and 512/4096 on [b0, 9/16]" | **Resolved.** It matches `reproduce.sh:54` (`traces … 1024 1024 $left $cut 384`, where left is two bins below ω_s) and `:56` (`traces … 512 512 $((cut/2)) 288 512`) for both stars. |
| **ES-6** | main.tex:316: "every noncircular trace pericentre must be a shell boundary. The code checks this alignment before using full widths δ_i… The separate circular row encloses the jump on any intersected shell." | **Resolved.** It matches the `traces.cpp` guard `need(i%(RGRID/dr)==0,"radial mesh")` (unchanged from v1, where it was shown to fire). |
| **LRG-1 text** | main.tex:459–463 | **Resolved.** The stated evaluation point (b_max², v_max, a_min²) and the divided use of b_min² match the code and the SymPy signs above. |

### (d) `check_sums.py` 1 < count < 256: PASS

`check_sums.py:79` now reads `require(t == v[0] == w[0] and 1 < w[1] < 256 and len(v) == 4, "trace")`. It applies to **both** `rows{k}` (low) and `rc{k}` (centre), and now matches `total.py:108`.

**Boundary test** (`scratch/dipole_v2/count_bounds.py`). The count was set in two rows (lines 1 and 40) of each of `rows` and `rc`, for both stars and both precisions, with 6 values each: 96 cases per implementation.

| count | v2 `check_sums` | v1 `check_sums` (copy) |
|---|---|---|
| 0 | REJECT (trace) | REJECT |
| **1** | **REJECT (trace)** | ACCEPT |
| 2 | ACCEPT | ACCEPT |
| 255 | ACCEPT | ACCEPT |
| **256** | **REJECT (trace)** | ACCEPT |
| 1000 | **REJECT (trace)** | ACCEPT |

`reject.py` adds rc = 1 and rc = 256 corruptions, giving 8 new REJECT lines in `rejections.log`. These replayed byte-identically.

### (e) Trace-subtraction expected-failure control: PASS

**What it does.**
- `no_trace.py generate` patches the unique anchor `Mat b=regress(Z,lambda);` in a copy of `traces.cpp` and zeroes the fitted coefficients. It requires the anchor to occur exactly once.
- `challenge.sh` compiles the copy with the package flags and runs the production arguments for k=2 in the low range (88…168/1024, step 384).
- `no_trace.py test` then checks four things:
  - all 80 rows changed in the last column only (`live mutation`);
  - the mutant's static bound crosses one (peak 762705366168 / 549755813888 = **1.387** at cell 167/1024);
  - production is accepted by both `total.consume` and `check_sums.verify`;
  - the mutant is rejected by each, with the exact reasons `overlap` and `static`.

**How failure is handled.** The harness passes the control only when the expected exception occurs; acceptance raises `mutant accepted`. Under `set -euo pipefail` a raised error aborts `challenge.sh`, and therefore `reproduce.sh`, before `PASS`. I verified both propagation paths, through `| tee` and through `wait "$pid"`, with a toy run: rc 1 and rc 3.

**Replayed.** The fresh output is identical to `logs/{160,224}/mutant.log`.

**Is the control vacuous?** No. I fed `test()` a null mutant, the production `rows200.txt` itself, and it fails with `live mutation` (`scratch/dipole_v2/null_mutant.py` and `.log`).

### (f) Independent Arb chord/polar `Geom` spot check: PASS

**Independence.**
- `probe.cpp` exports hex endpoints of `Geom`/`Cell` fields: h, L, U, D0, T, κ, Ω, ∂_B log T, ∂_B log κ, `ratio_up`, `ratio`, `m1` and `wmax`. It uses the far configuration DA = DB = 64, NT = 512, PN = 32.
- `spot.py` recomputes them using only `profile_arb.Profile`, the certified Lane–Emden Taylor tube that is unchanged since v1. Its methods:
  - the chord-height formula for D, with confluent endpoints;
  - monotone rectangles in x for T;
  - a polar-angle integral for κ;
  - one-sided endpoint choices for g, v/s and a/r.
- It reads neither the binary tables nor the sine table, and uses none of the C++ interpolation or angular-correction code. It is therefore independent of the C++ `Geom` code path. It shares only the profile solver, and it was written by the package author.

**Checks.**
- Strict ball containment of 9 interval fields at 2 interior orbits per box, at fractions (1/8, 3/8) and (3/8, 7/8).
- Strict upper inequalities for `ratio_up`, `ratio/b²` (when b > 0), `m1` and `wmax`.
- Quadrature is retried at n = 512, 2048 and 8192; a pass at any n is a rigorous enclosure.
- A panel-majorant witness built from Arb corner orbits must lie strictly below `ratio_up` unless `ratio_up` is capped at 1.
- A sampling control requires the old factor to fall below the witness in at least one box.

**Precision and sample.** Both 160 and 224 bits. k=3/2: 18 boxes and 36 orbits. k=2: 22 boxes and 44 orbits. The same deterministic list is used at each precision.

**Result.** PASS at both precisions. The old undivided factor falls below the intended majorant in 15 and 19 sampled boxes. The output replays byte-identically. My `geom_revert` mutant shows that the check catches an LRG-1 regression (§3a).

---

## 4. Replay

**Proof mode.** Command: `cd scratch/snapshot_dipole_v2 && PYTHON=python CXX=clang++ WORKERS=10 bash verify/reproduce.sh proof`.
- Ran 11:21:40Z–11:37:38Z with exit 0 and `PASS proof`: 957.8 s wall, 5903 s user. The host was heavily loaded by unrelated processes, with a load average of about 135.
- Run directory: `snapshot_dipole_v2/work/replay.EuMeR4s1/`. Console log: `scratch/dipole_v2/replay_proof.log`.
- Toolchain: Apple clang 17.0.0, Python 3.10.14, python-flint 0.9.0, NumPy 2.2.6, SciPy 1.15.3. This is the recorded host configuration.
- `continuity … PASS` for both stars at 160 and 224 bits. In-run `cmp` of `cells*.tsv` and `tail*.txt` between 160 and 224 bits: identical.

**Byte comparison** (`scratch/dipole_v2/compare_replay.sh` and `replay_compare.log`).
- **92/92 archived files are byte-identical**: all 45 files in each of `logs/160` and `logs/224` (every component table, `cells*`, `tail*`, `far*`, `arb.log`, `basis*`, `controls.log`, `markers.log`, `mutant.log`, `probe*.txt`, `spot*.log`), plus `integers.log` and `rejections.log`.
- 0 files differ and 0 are missing. The only replay-only files are the regenerated binary tables and bases (`*.bin`, `*.s`), which are not archived by design.

**Console transcript against the shipped `replay.log`** (`replay_console_diff.txt`). The only differences are:
- the replay-directory path;
- the full-mode-only lines: two scan SUMMARY lines, the paper build lines, and `PASS full` instead of `PASS proof`.

**PDF rebuild.** Command: `bash verify/build_paper.sh $run/tex $run` (`paper_rebuild.log`, 11:38:14Z, exit 0, "Clean final pass").
- `bounds.tex` was regenerated from the **fresh** ledgers. Its SHA-256 `b4e15590…c91e` matches `paper/bounds.tex` (`cmp` passed).
- pdfTeX on TeX Live 2026 produced 18 pages with no TeX warnings.
- **The rebuilt `main.pdf` has SHA-256 `c9b531035e64…6baa76`, bit-identical to the shipped PDF** (`cmp` passed).

**Not replayed.**
- Full-mode diagnostic scans (`scan.py`; non-proof diagnostics, two SUMMARY lines) and `check` mode.
- clang -O0 and `-ffp-contract=fast` variants, and GCC builds of the four unchanged programs.

All of these were run by the v1 audit on code that is unchanged in v2 apart from `Geom::ratio_up`, which affects only `far`.

---

## 5. New findings (all ES; no F, SG, LRG or FS)

- **ES-V2-1 (spot-check scope).**
  - **What it covers.** 40 fixed, hand-picked boxes: 18 of 55,634 for k=3/2 and 22 of 100,695 for k=2. Only the far mesh configuration is sampled (64×64, NT 512, PN 32).
  - **What it misses.** Geom under the 64×32 and 32×32 meshes of `moment`, `positive`, `middle` and `traces`, and the `Wave`/`Cell` harmonic routines.
  - **Independence.** It shares `profile_arb` and is written by the package author.
  - The v1 §7 recommendation asked for a *random* sample. A deterministic list is acceptable as a falsification check, and the package states the limitation (main.tex:674; AUDIT.md "do not certify the unsampled boxes"). The C++ enclosure layer therefore remains reviewed rather than duplicated, as in v1 §7.
- **ES-V2-2.** `reject.py` corrupts only the centre counts (`rc`). The identical guard on the low `rows` counts is exercised only by my boundary test (§3d). This is cosmetic.
- **ES-V2-3.** main.tex:520 still uses "\|j\| ≤ 2" in the resonant-case coefficient, while the refinement now says \|j\| = 1. The weaker bound remains valid, so this is harmless; it is a leftover of the second v1 ES-1 remark, which §8 did not request.
- **ES-V2-4.** `build_paper.sh:8` copies a regenerated `bounds.tex` into `paper/` when **no** `PACKAGE.sha256` is present and two arguments are given (authoring mode). It is inert in the sealed package, but running it on an unsealed copy rewrites `paper/bounds.tex`. A comment in the script would make this clear.
- **ES-V2-5.** The no-trace control covers k=2 in the low range only. Zeroing the regression coefficients also changes the rotation proposal, which AUDIT.md notes, so the size of the overshoot (1.387, against the v1 audit's Gram-level mutant at about 1.018) is not a calibrated sensitivity measure. It does show that trace subtraction is load-bearing and that both assemblies catch its loss. Quick (`check`) mode does not run `challenge.sh`.

---

## 6. Artefacts (`scratch/`)

- `snapshot_dipole_v2/`: the v2 copy. `work/replay.EuMeR4s1/` holds the proof replay, the challenge outputs and `tex/` with the rebuilt PDF.
- `dipole_v2/pin_start.log`, `pin_end.log`, `v{1,2}_listed*.txt`, `v{1,2}_found*.txt`: integrity pins and listings.
- `dipole_v2/diff_rq.txt`: the v1→v2 file diff. `pdf_worddiff_v1_v2.log` and `v{1,2}_main_raw.txt`: PDF text comparison (word level; noisy where equations reflow).
- `dipole_v2/zones_diff.py`, `zones_diff.log`: item (b). `third/third_sum.py` (copy of the v1 auditor's script) and `third_sum_v2.log`: third exact assembly.
- `dipole_v2/monotone.py`, `monotone.log`: SymPy monotonicity signs.
- `dipole_v2/count_bounds.py`, `count_bounds_v{1,2}.log`: item (d).
- `dipole_v2/null_mutant.py`, `null_mutant.log`: item (e) non-vacuity.
- `dipole_v2/mut/`: `build.sh`, `gcc_far.sh`, `far_revert/`, `geom_revert/`, `out/` (far and probe outputs of the revert, v2 and GCC builds; `spot*_geomrevert.log`), `far_revert_compare.log`, `gcc_far.log`.
- `dipole_v2/replay_proof.log`, `replay_compare.log`, `replay_console_diff.txt`, `paper_rebuild.log`, `compare_replay.sh`.
- `dipole_v2/snapshot_v1/`: a copy of frozen v1 (128/128 OK), used only for the v1 `check_sums` import.

---

## 7. Lead-auditor addendum (18 Dec 2026, 13:41 UTC)

The lead auditor of the combined task (Claude Opus 5.5) delegated Part 2 to a sub-run and then independently spot-checked its key claims.

**Spot checks (all confirmed):**
- The three v2 hashes and 143/143 manifest entries match, with 143 files on disk.
- `far.cpp:80` now uses `v.ratio_up`.
- `ratio_up` in `geometry.h:206–215` takes the box supremum, in the correct directions.
- `check_sums.py:79` enforces the 1 < count < 256 bound.

**End-of-session re-pin** (the shared end pin in `scratch/end_pin.log`, taken after all Part 1 replays, variants and mutants had finished):

| Package | PACKAGE.sha256 | main.tex | main.pdf | Manifest | Unlisted / missing | Newer files |
|---|---|---|---|---|---|---|
| v2 | `139581c8…d1b1f3` | `9e8786c3…224e72c3` | `c9b53103…06baa76` | 143/143 OK | 0 / 0 | 0 |
| v1 (frozen) | `fe7338b3…500ba15` | `13be9a45…c4b3f94e` | `0b590683…d1fe047a` | 128/128 OK | 0 / 0 | 0 |

**Verdict unchanged: PASS.**
