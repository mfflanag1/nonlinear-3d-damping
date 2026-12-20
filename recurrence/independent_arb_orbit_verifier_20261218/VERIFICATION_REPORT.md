# VERIFICATION REPORT: independent blind FLINT/Arb box-by-box orbit verifier

Date: 18 Dec 2026. Verifier: Claude Opus 5.5, acting as an independent cross-model check of the C++ binary64
orbit-enclosure layer written by Codex GPT-6.3-Astra.
Directory: `recurrence/independent_arb_orbit_verifier_20261218/`. Every other directory was treated as read-only.
No git, GitHub, network, registry or external-model command was run. At most 4 compute threads were used.

## 0. Bottom line

**Phase 1: radial (`radial_embedded_exclusion/`), both stars, 100 % of boxes.**
* All 221,827 (k = 3/2) and 401,878 (k = 2) C++ binary64 boxes were compared box by box with an independent blind
  native-C FLINT `arb_t` reimplementation.
* **R1: 0 non-containments** in 3,117,432 rigorous Arb witness points (corners, centre, norm and <at/r³> witnesses on every box).
* **R4:** the tiling is identical.
* **R3:** every C++ aggregate is at or above the Arb aggregate.
* **R2:** every flag is explained by one of three benign classes (§2.5); none is unexplained.
* The worst finite totals agree in location:
  - k = 3/2: Arb 0.96302845 vs C++ 0.96519804, cell j = 436;
  - k = 2: Arb 0.96917579 vs C++ 0.97117679, cell j = 330.
  The binary64 layer is conservative everywhere, by about 0.2 % at the worst cell.

**Phase 2: dipole v2, quadrupole, high-degree, orbit-enclosure layer.**
* The blind tiling counts and the post-unblinding ledgers match exactly.
* Every check that a package program asserts holds in its own configuration.
* **P-R1: 0 non-containments** in 21,291,748 containment tests:
  - 299,284 Arb witness points;
  - 34,056 boxes, covering the frozen sample, the worst-case boxes, the C++-margin top 8 per check in all 10 configurations
    and up to 4000 boxes per paper-identified worst frequency cell.

**Negative controls.**
* 7 of 7 planted bugs in classes (a)–(d) were rejected before unblinding; the unmodified build was accepted.
* After unblinding, the frozen harness flags only three classes of benign differences, each explained in §2.5.

**Discrepancies.**
* No non-containment was found anywhere.
* The only differences between the implementations are documented:
  - the trivial ⟨a/r⟩ ≤ 1 clip;
  - a conservative extra q-panel at exact Pythagorean edges;
  - integer-ceiling totals versus the frozen binary64 R3b tolerance.
* The automatic `harness` verdict line reads REJECT because of those flags. Each is classified in §2.5–2.6.

**What this does not establish.** This is a second implementation of the papers' stated algorithms and checks.
It was written blind from the paper texts and then compared box by box with the C++ layer.
* It cannot detect an error that both implementations inherit from a shared mis-specification in the papers:
  a wrong lemma, a wrong inequality direction in the text, or a wrong reduction from the eigenvalue problem to
  the checked inequalities. **Review of the shared paper specification still requires human experts.**
* External inputs not re-derived here:
  - the radial static constants 0.605 and 0.50525 (rank/cos index computations);
  - in Phase 2, the spectral numerators: Gram, static, excess, ray and radial-form bounds.
  Phase 2 verifies the shared orbit-enclosure (turning-box) layer only.
* The research-handoff registry (`~/Documents/ECON/research-handoff/registry.json`) was **not** updated.
  The task's isolation rule forbids writes outside this directory and any registry command.

## 1. Protocol, blinding and timeline

| Event | Time (UTC) | Evidence |
|---|---|---|
| Blind phase: only `paper/*.tex` of the four packages read | before 17:31:22 | hashes in `blind_freeze.log`, `logs/phase2_blind_inputs.sha256` |
| `PROTOCOL.md` (rules, tolerances, sampling schedule) and `planted_bugs.log` frozen | 2026-12-18T17:31:22Z | `blind_freeze.log` SHA-256 `ae70ce8d8a6a885352ef13e0e147b92be68b8a044fcb9787656fa682ccfa271e` |
| Unblinding (one event, all four `verify/` directories) | 2026-12-18T17:31:28Z | `logs/unblind.log` |

* All 195 hashes recorded in `blind_freeze.log` were re-verified at the end of the run and still match:
  - 172 files of this directory: sources, scripts, PROTOCOL.md, planted_bugs.log, all blind outputs and logs;
  - 23 paper inputs.
  `PROTOCOL.md` is unchanged (SHA-256 `99cb4c86…a4ce`). Post-unblinding remarks are in this report, not in the protocol.
* No rule or tolerance of `PROTOCOL.md` was changed after unblinding. Where a frozen rule flags something, the flag is
  reported as such and then explained (§2.4, §2.5).

## 2. Phase 1: `radial_embedded_exclusion/`, 100 % of boxes, k = 3/2 and k = 2

### 2.1 Blind Arb results (frozen before unblinding)
Native C, FLINT 3.6.0 `arb_t`:
* the profile is built at 256 bits and evaluated at 128 bits;
* every box bound is outward-rounded to binary64 for export;
* the exact integer kernel is used for θ/π and the sine table.

| | k = 3/2 (p = 3) | k = 2 (p = 7/2) |
|---|---|---|
| R | 6.89684861937696037545… | 9.53580534424485044410… |
| C | 3.64958693635498877408… | 4.87846046991127029664… |
| w0 (re-derived) | [0.2126665795, 0.2126774476] | [0.1287218223, 0.1287292433] |
| rows / boxes (independent tiling) | 468 / 221827, coverage PASS | 625 / 401878, coverage PASS |
| frequency cells j (first j) | 5012 (108) | 5055 (65) |
| worst finite total (cell) | 0.96302845 (j = 436) | 0.96917579 (j = 330) |
| G / H / U | 7.2165041 / 1.6910350 / 1.4374501 | 7.5378322 / 1.4200768 / 1.4519928 |
| high-frequency tail (ω ≥ 10) | 0.7545288 | 0.8080421 |
| verdict | all < 1 | all < 1 |

### 2.2 Reproducing the C++ layer (post-unblinding)
* The input tables were regenerated by the package's own `verify/tables.py` at 160 bits, written into this directory
  (`unblind/radial/tables/`).
* `verify/cover.cpp` was copied unmodified (`unblind/radial/src/cover_orig.cpp`; SHA-256 equal to the package file,
  see `unblind/COPIED_SOURCES.sha256`).
* `src/instrument_cover.py` added **12 dump-only lines and changed 0 lines**: `unblind/radial/src/cover_dump.diff`.
  Every added line is tagged `[DUMP]`. It only copies already-computed values (h, L, U, J, T, T_B, <a/r>, <at/r³>, e_b, W, W′, the
  per-cell slope lower bound (its suffix minimum is formed in the converter), the 8 wave masses, the q-panel count and the frequency) into an array that is written at exit.
* The copy was compiled with the package flags (`clang++ -std=c++17 -O3 -ffp-model=strict -ffp-contract=off`) and run with 4 workers.
* Its response rows are **byte-identical** to the archived `verify/logs/160/150.txt` and `200.txt`.
  The archived 224-bit rows are identical to the 160-bit rows except for the bits field in the header.
* Exact integer recomputation (`src/conv_radial.py`, `src/blocks_radial.py`) uses the `total.py` formula with
  per-term ceilings in units of 2^-32. Applied to those rows, it reproduces all 7 per-block worst cells and
  numerators of the archived `total.log` for both stars.
  Examples: 4145494023/2^32 at j = 436 (k = 3/2) and 4171172567/2^32 at j = 330 (k = 2)
  (`unblind/radial/cmp/blocks_k*.txt`).

### 2.3 R4: tiling, 100 % of boxes
The C++ box lists are identical to the independent blind tiling for both stars: 468 rows / 221827 boxes and
625 rows / 401878 boxes, the same (row, cell) set, with 0 extra and 0 missing.

### 2.4 R1: rigorous containment, zero tolerance, 100 % of boxes
Command: `bin/harness <k> out/k* unblind/radial/cand_* --wstride 1` (every box, 3 threads).
Logs: `unblind/radial/cmp/full_k*.log`.
Witnesses per box:
* the four corners and the centre, restricted to b ≥ a;
* `witness_point`, 256 angular panels: h, L, U, J, e_b, T, T_B and <a/r>;
* at the centre, `witness_single` (256 × 256): rigorous lower bounds for a‖v_{b,n}‖² (n ≤ 8) and <a t/r³>.

| | k = 3/2 | k = 2 |
|---|---|---|
| boxes | 221827 (100 %) | 401878 (100 %) |
| witness points | 1,108,667 | 2,008,765 |
| of which unoccupied (h > 0 not certified; information only) | 2203, with 0 violations | 3054, with 0 violations |
| **non-containments at occupied points** | **0** | **0** |
| wall time (3 threads) | 30 min 25 s | 60 min 01 s |

### 2.5 R2: same-algorithm consistency, every box and every exported column
Rule: the C++ bound may not be tighter than the Arb bound of the same formula by more than 2^-20 relative + 2^-60.
Every flag was classified individually (`src/cmp_radial.py`; per-box tables `unblind/radial/cmp/perbox_k*.csv.gz`).

| Flag class | k = 3/2 | k = 2 | Explanation | Unexplained |
|---|---|---|---|---|
| `aor_up` (<a/r>) | 1612 boxes | 2399 boxes | C++ clips `aM=min(1,…)`: a/r ≤ 1 on every orbit (r ≥ a), so 1 is a valid bound. Arb's box enclosure of the same average is wider than the trivial bound, exceeding it by ≤ 0.44 %. All flagged C++ values are exactly 1. | 0 |
| `atr3_up` (<at/r³>) | 1 box (row 0, cell 1) | 1 box (row 0, cell 1) | Same clip propagated: `aN = min(aM,…)/b²` with aM = 1. | 0 |
| `Jq` (q-panel count) | 1808 boxes, C++ = Arb + 1 | 2553 boxes, C++ = Arb + 1 | Occurs exactly when (32·Jq)² = (j+32)² − i² (Pythagorean equality of the q-grid point with the corner apocentre). The C++ outward rounding of q2.h includes that boundary panel. One extra nonnegative term is conservative. | 0 |
| every other column | 0 | 0 | | 0 |

Apart from these classes, every exported C++ bound is at least as conservative as the Arb bound.
Minimum signed relative margins are ≥ +3.5·10^-16 in every other column, i.e. the C++ is never tighter.

| Column (C++ looser than Arb by) | median k = 3/2 | max k = 3/2 | median k = 2 | max k = 2 |
|---|---|---|---|---|
| h, L, U, J, e_b | ≤ 1.4·10^-14 | ≤ 5.5·10^-5 | ≤ 1.3·10^-14 | ≤ 6.4·10^-5 |
| T_lo / T_hi, Ω | 3.7·10^-10 | 1.4·10^-5 | 1.4·10^-10 | 1.6·10^-5 |
| T_B lower bound, suffix-min slope | 6.2·10^-5 | 1.06·10^-3 | 1.9·10^-5 | 1.09·10^-3 |
| wave masses a‖v_{b,n}‖², n = 1…8 | 1.3·10^-3 … 6.6·10^-3 | 1.7·10^-3 … 1.26·10^-2 | 1.3·10^-3 … 6.8·10^-3 | 2.1·10^-3 … 1.24·10^-2 |

R2 verdict: **0 unexplained discrepancies** in 221827 + 401878 boxes. The frozen harness counts the same totals:
3421 = 1612 + 1 + 1808 (k = 3/2) and 4953 = 2399 + 1 + 2553 (k = 2).
Because of these classified flags and the R3b artefact below, the automatic harness verdict line reads REJECT.
No flag is unexplained.

### 2.6 R3: aggregates
| | k = 3/2 | k = 2 |
|---|---|---|
| bins (19 groups × 592 bins × 2 sums): C++/Arb | min 1.000000, median 1.000211, max 1.0182 | min 1.000000, median 1.000234, max 1.0176 |
| totals, all cells: C++ − Arb | +1.16·10^-5 … +4.31·10^-3 | +1.40·10^-5 … +4.53·10^-3 |
| G, H, U: C++ ≥ Arb | yes | yes |
| R3 discrepancies (C++ < Arb·(1 − 2^-16)) | 0 of 27511 entries | 0 of 27554 entries |

R3b recomputes the candidate's totals from its own bins. The frozen harness does this in binary64 with a relative
tolerance of 10^-9. That flags the C++ totals, because the C++ `total.py` takes an integer ceiling per harmonic term
(units 2^-32). The deviation is positive (conservative) on every cell:
* k = 3/2: +1.928·10^-8 … +2.520·10^-8;
* k = 2: +1.925·10^-8 … +2.517·10^-8;
* in both cases below the 194·2^-32 = 4.5·10^-8 ceiling allowance.
The exact integer recomputation matches the C++ ledger exactly (§2.2). This is a tolerance-specification artefact
of the frozen check: the protocol did not anticipate integer-ceiling totals. It is not a C++ error.

### 2.7 Worst margins: true Arb (128-bit) vs C++ binary64
| Quantity | Arb k = 3/2 | C++ k = 3/2 | Arb k = 2 | C++ k = 2 |
|---|---|---|---|---|
| worst finite total (cell) | 0.96302845 (j = 436) | 0.96519804 (j = 436) | 0.96917579 (j = 330) | 0.97117679 (j = 330) |
| margin to 1 | 0.03697 | 0.03480 | 0.03082 | 0.02882 |
| G | 7.2165041 | 7.2176641 | 7.5378322 | 7.5392652 |
| H | 1.6910350 | 1.6911977 | 1.4200768 | 1.4202335 |
| U | 1.43745014 | 1.43745014 (+2·10^-9) | 1.45199279 | 1.45199279 (+2·10^-9) |
| tail (ω ≥ 10) | 0.7545288 | 0.7545885 | 0.8080421 | 0.8081153 |

The worst cell is the same in both implementations. The C++ is about 0.2 % looser at the worst cell.
This comes almost entirely from the wave masses and the pairwise wave differences: float32 encodings with 2^-21 padding,
and phase brackets over whole angular cells. These are up to 1.3 % larger than the exact-kernel Arb values and enter
the excess sums. Every C++ aggregate is above the Arb aggregate: the binary64 layer is conservative everywhere.

## 3. Planted-bug negative controls (frozen before unblinding; `planted_bugs.log`)
Set-up: rows 35–38 of k = 3/2, compared by `bin/harness` with an unmodified reference run.

| Plant | Class | Outcome |
|---|---|---|
| 0 | unmodified build | ACCEPT |
| 1 | (a) wrong-corner enclosure, h_max at upper corner | REJECT (R1 13455, R2 6734, R3 115443) |
| 2 | (b) max instead of sum in anchor b-cell sums | REJECT (R3 94506) |
| 3 | (c1) off-by-one sine-table bracket | REJECT (R2 26795, R3 50786) |
| 7 | (c2) off-by-one u-bin index floor(j/n)+1 | REJECT (R3 1716, R3b 5012) |
| 8 | (c3) off-by-one profile-table index 32i+1 | REJECT (R1 10357, R2 54639, R3 113973) |
| 4 | (d1) interior cell 100 of row 37 dropped | REJECT (coverage gap, R3 43129) |
| 5 | (d2) last boundary cell of row 37 dropped | REJECT (coverage: next cell not certified outside, R3 9518) |
| 6 | disclosed rigor-only control (neighbouring Taylor cell), not counted | ACCEPT, as predicted |

Result: 7 of 7 planted bugs in classes (a)–(d) rejected, and the unmodified build accepted.
* The first attempt of (d2) is kept in `logs/planted_bugs_attempt1.log`. It dropped the cell before the surface-cell
  selection, so the planted program aborted on its own assertion. The plant was moved after that selection.
* The undetectable rigor-only control is disclosed as a limit of numerical comparison.

## 4. Phase 2: dipole v2, quadrupole, high-degree (orbit-enclosure layer)

### 4.1 Tiling and ledgers
* Blind recount, before unblinding, matches the texts exactly:
  - 468/221827, 234/111135 (468 diagonal panels), 234/55634;
  - 625/401878, 313/201242 (625), 313/100695;
  - radial cells 3532/4883 and 374392/517704; N = 882/1220;
  - quadrupole frequency cells 1536 + 480 + 224 + 356 = 2596; high-degree 424 bands.
* Ledgers after unblinding (`src/p2_ledgers.py`, `unblind/p2/ledgers.txt`): every ledger tiles its stated range with
  shared closed endpoints, no gaps or overlaps, and the stated counts.
  - Dipole: 947 / 921 cells on [0, 24].
  - Quadrupole: 2596 / 2596 cells on [0, 64].
  - High-degree: 193 bands in degree 3 and 33 in each of degrees 4–10, for 424 bands, plus one ℓ ≥ 11 row.
  - The high-degree strip populations in `ledger/160/radial*.txt.xz` are **identical** to this verifier's blind
    L32x32 row counts: 468 strips / 221827 boxes and 625 / 401878.

### 4.2 Blind Arb witnesses and stated global checks (frozen)
* 8773 points (k = 3/2) and 8585 points (k = 2) were evaluated, with 1024 x-panels and 1024 u-panels at 128 bits.
* They cover a seeded stratified sample (seed 0x5EED20261218) plus a sweep for the worst cases.
* There are 0 contradictions for every stated check.
* The blind constants also agree with the dipole paper: w1, C²√A(C), A(R), A_R√N_r, <r,t>, ‖t‖², the pairing zero, K0[e].

| Arb extreme over witness points | k = 3/2 | k = 2 | claim |
|---|---|---|---|
| max B·G1 | 0.3416 | 0.3233 | < 1/2 |
| max g*/g0 | 2.614 | 3.176 | < 3.2 |
| max κ | 0.8356 | 0.9198 | < 1 |
| max p_K/p_T | 0.3326 | 0.3313 | < 0.45 |
| min p_T | 0.01488 | 0.007966 | > 1/132 |
| min p_b(19/64) | 0.02514 | 0.00806 | > 0 |
| min L0 + 2B p_b | 2.979 | 2.113 | ≥ 0 |

### 4.3 C++ layer reproduced: full scans of every configuration
* Each package's `verify/geometry.h` was copied unmodified (hashes in `unblind/COPIED_SOURCES.sha256`).
* It was compiled with the package flags into `unblind/p2/bin/geom_dump_{dip,quad,hd}` (`unblind/p2/src/geom_dump.cpp`).
  The driver calls `Geom(i, j, i+DA, j+DB, PN)` exactly as the package programs do, and changes no package arithmetic.
* For high-degree, the drift and ordinary-rate lines of `mesh.h` (plan {0,19}) are copied verbatim and tagged `[HD-COPY]`.
* Ten configurations were scanned over **all** boxes: 1,259,728 `Geom` evaluations for k = 3/2 and 1,810,410 for k = 2.

| Configuration | Package programs |
|---|---|
| dipole A L32x32 NT512, B L64x32 NT512, C L64x64 NT512, D L64x64 NT128 | positive, middle, moment, centre, far, infinite |
| quadrupole E L64x64 NT128, F L64x32 NT256, G L64x64 NT256, H L64x64 NT256 PN128, I L64x64 NT128 PN64 | infinite, ordinary, far, slow, degree |
| high-degree J L32x32 NT256 PN256 | bands |

The C++ box extremes are in `unblind/p2/cxx_global_margins.txt`. Every check that a package program *asserts*
holds with positive margin in the configuration that asserts it. Two checks are tight at box level for k = 2:
* min p_T = 0.0076771 against 1/132 = 0.0075758, in the NT128 configurations;
* max p_K/p_T = 0.4405 against 0.45, in dipole/quadrupole `infinite.cpp`.

The corresponding Arb point extremes are 0.007966 and 0.3313.

Observation (not an error): in the dipole NT512 configurations A–C, the C++ box bound B·max(G1, G2) reaches
0.55–0.60 (> 1/2).
* These configurations never assert the bound. They use the G1/G2 bounds only as conservative values.
* The finer angular mesh widens the end-panel enclosures of the third differences.
* `infinite.cpp` certifies the claim on L64x64 boxes with NT128: max 0.4306 (k = 3/2) and 0.4535 (k = 2).
* The Arb point maxima are 0.3416 and 0.3233.

### 4.4 Rule P-R1: zero-tolerance containment, every compared box in every configuration of its layout
Rule (frozen, §6.5): zero tolerance, occupied witness points only.
* For each witness point, the C++ box containing it is evaluated in **every** package configuration with that layout:
  - L32x32: hd J, dipole A;
  - L64x32: dipole B, quadrupole F;
  - L64x64: dipole C and D, quadrupole E, G, H and I.
* Every mapped quantity is tested against the Arb point enclosure:
  - two-sided enclosures: C++ lower end ≤ Arb upper and C++ upper end ≥ Arb lower;
  - one-sided upper bounds: C++ ≥ Arb lower.
* Box sets (rules frozen before unblinding; selection in `unblind/p2/sel/selection.txt`):
  1. the frozen stratified sample and the blind worst-case sweep (§4.2);
  2. for every configuration and every stated check, the 8 boxes with the smallest C++ margin
     (from the full scans; 12 checks × 10 configurations);
  3. for each paper-identified worst frequency cell, every box whose C++ frequency enclosure Ω(n + jκ) meets the cell
     in some configuration of the package. If there are more than 4000, the seeded pick (splitmix64,
     seed 0x5EED20261218 + 1000·cell) keeps 4000.

| Frequency cell | k = 3/2 candidates → witnessed | k = 2 candidates → witnessed |
|---|---|---|
| dipole worst cell ([252,254]/2048 for k = 3/2, [242,244]/2048 for k = 2) | 7540 → 4000 | 19574 → 4000 |
| quadrupole [1352,1353]/8192 | 3725 → 3725 (all) | 10774 → 4000 |
| quadrupole [2, 2+1/64] | 42848 → 4000 | 117318 → 4000 |
| high-degree degree-3 worst band ([109,110]/256 for k = 3/2, [112,113]/256 for k = 2) | 18581 → 4000 | 55633 → 4000 |

* New boxes were witnessed after unblinding with the **frozen** `bin/phase2 witness` (1024 x-panels and 1024 u-panels):
  - k = 3/2: 15631 boxes, 139485 admissible points;
  - k = 2: 15983 boxes, 142441 points.

| | k = 3/2 | k = 2 |
|---|---|---|
| witness points (blind + new) | 148,258 | 151,026 |
| distinct boxes, by layout L32x32 / L64x32 / L64x64 | 6400 / 6179 / 4288 | 6380 / 6298 / 4511 |
| containment tests: dipole v2 / quadrupole / high-degree | 4,273,590 / 4,708,949 / 1,517,251 | 4,378,482 / 4,896,998 / 1,516,478 |
| **non-containments** | **0** of 10,499,790 | **0** of 10,791,958 |

Minimum relative margin (C++ bound − Arb witness)/|witness| per quantity, over all configurations and both ends:

| Quantity (C++ field) | k = 3/2 | k = 2 |
|---|---|---|
| h, P (=`L`), U, D0 (two-sided) | ≥ 2.3·10^-15 | ≥ 2.4·10^-15 |
| T, Ω | 4.8·10^-8 | 5.5·10^-8 |
| κ (`k`) | 0 (exact equality κ = 1/2 at a = 0; all 116 zero-margin boxes) | 0 (same; 126 boxes) |
| p_T (`dbT`) | 1.03·10^-3 | 1.04·10^-3 |
| p_K (`dbK`) | 3.0·10^-2 | 3.3·10^-2 |
| G1 (`m0`, upper) / G2 (`rel`, upper) | 1.27·10^-4 / 1.27·10^-4 | 1.49·10^-4 / 1.50·10^-4 |
| g*/g0 (`grel`, upper) | 1.07·10^-5 | 1.25·10^-5 |
| <a/r> (`m1`, upper) | 4.5·10^-4 | 4.7·10^-4 |
| `wmax` ≥ π/(√U·T) (derived in Arb) | 1.30·10^-5 | 1.51·10^-5 |
| high-degree p_b(19/64) (two-sided) | 1.81·10^-3 | 1.84·10^-3 |
| high-degree drift.l ≤ L0 | 4.4·10^-3 | 3.3·10^-3 |
| high-degree (drift + 2B p_b).l ≤ L0 + 2B p_b (derived in Arb) | 4.6·10^-3 | 3.4·10^-3 |

* The p_K containment also settles the normalization question: the C++ `dbK` is κ_B/κ in the same B = b² units as
  this verifier's blind p_K, with ≥ 3 % slack at the tightest point.
* Per-box records: `unblind/p2/perbox_k15.csv` and `perbox_k2.csv`, one line per compared box, with the smallest margin
  and where it occurs. Full tables: `unblind/p2/compare_k*.txt` and `unblind/p2/summary_PR1.txt`.

**Quantities not checked** (no rigorous point enclosure here):
* `ratio`, `ratio_up` (b-weighted angular averages);
* the quadrupole/high-degree κ partials `ak`, `bk`;
* `q2`, `J`, `W`, `V`, `area` (closed-form box weights);
* `slowbot`, `rate`, `arate`, `ang` (per-panel arrays);
* everything downstream of `Geom`: waves, Gram/static/excess sums, rays, radial forms.

## 5. Every comparison at a glance
| Comparison | Scope | Tests | Non-containments / unexplained |
|---|---|---|---|
| Radial R4 tiling | 468 + 625 rows, 221827 + 401878 boxes | 2 lists | 0 / 0 |
| Radial R1 Arb witnesses | 100 % of boxes, both stars | 3,117,432 points | **0** |
| Radial R2 every column | 623,705 boxes × 26 columns (25 bounds + q-panel count) | 16.2 M | 0 unexplained (8374 classified) |
| Radial R3 aggregates | bins, totals, G/H/U | 55,065 | 0 |
| Radial C++ ledger recomputation | 7 blocks × 2 stars | 14 | 0 mismatches |
| Planted bugs | 7 plants + control + clean | 9 runs | 7/7 rejected, clean accepted |
| Phase 2 tiling and ledgers | 3 layouts × 2 stars, 6 ledgers | exact counts | 0 |
| Phase 2 C++ full scans | 10 configurations × 2 stars | 3,070,138 Geom | all asserted checks hold |
| Phase 2 P-R1 | 34,056 boxes, 299,284 points | 21,291,748 | **0** |

## 6. Files
* `PROTOCOL.md`: frozen pre-registration.
* `blind_freeze.log`: freeze record (SHA-256 `ae70ce8d…271e`).
* `planted_bugs.log`: planted-bug outcomes.
* `src/`: verifier sources.
  - C: `profile.c`, `box.c`, `cover.c`, `harness.c`, `orbit2.c`, `phase2.c`.
  - Post-unblinding Python: `conv_radial.py`, `cmp_radial.py`, `blocks_radial.py`, `instrument_cover.py`, `p2_select.py`, `p2_compare.py`, `p2_ledgers.py`, `p2_cxx_margins.py`.
* `Makefile`.
* `run_blind.sh`, `run_planted.sh`, `run_phase2.sh`: blind runs.
* `out/`: frozen blind outputs. `logs/`: run logs.
* `unblind/`: copies of package sources (unmodified, hashed), instrumented driver, C++ dumps converted to the
  harness format, every comparison output.
* `reproduce.sh`: full replay into a fresh directory with byte comparison (threads ≤ 4).
* `PACKAGE.sha256`: SHA-256 of every file in this directory except itself.
* Size: about 0.54 GB. Most of it is regenerable data:
  - `out/k*/boxes.f64`, frozen;
  - `unblind/radial/cand_*/boxes.f64`;
  - the Phase 2 witness tables.
  The raw C++ radial dumps (`dump_*.f64`, 160 MB) were deleted after conversion. Their SHA-256 is kept in
  `unblind/radial/dump_f64.sha256`, and `reproduce.sh` checks a replayed dump against it.

## 7. Reproduction status (stated honestly)
* Every command in `reproduce.sh` was executed in this session, individually and with the same arguments, to produce the
  archived outputs.
* The script as a whole was only syntax-checked (`sh -n`). The end-to-end replay was not re-run as one job.
  It takes about 8–9 h at 4 threads, dominated by the 100 % R1 witness pass (30 min for k = 3/2 and
  60 min for k = 2 at 3 threads) and the Phase 2 witnesses (about 280k points).
* Determinism: a rebuilt PLANT=0 cover reproduced its rows byte-identically during the blind phase.
  The instrumented C++ copy reproduces the package archive byte-identically.
