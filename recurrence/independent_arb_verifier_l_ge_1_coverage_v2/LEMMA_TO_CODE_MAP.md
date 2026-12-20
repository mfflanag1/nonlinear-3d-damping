# From each mathematical claim to the calculation

All locations are one-based, inclusive, and refer to the exact files in `verify/INPUTS.sha256` or `PACKAGE.sha256`. The short names below are local to this index. For R, D, Q and H, TeX files are under `paper/` and computation files under `verify/`. O and V paths are relative to their roots. Intervals in source references are checked by `verify/check.py`, including inventory of all numbered results. Analytic rows identify the mathematical step that a referee must check and the numerical inputs, if any.

| Key | Root relative to this package | Scope |
|---|---|---|
| R | `../radial_embedded_exclusion` | degree 0 |
| D | `../dipole_embedded_exclusion_v2` | degree 1 |
| Q | `../quadrupole_embedded_exclusion` | degree 2, cone and earlier large-degree estimate |
| H | `../high_degree_cutoff_sharpening` | degrees 3 and up |
| O | `../independent_arb_orbit_verifier_20261218` | Release 35 |
| V | `.` | this supplement |

## Repeated ingredients

| Claim or primitive | Where to inspect |
|---|---|
| Profile, first zero, circular extremum and shape | `R/main.tex:333-347`, `D/main.tex:615-644`, `Q/profile.tex:1-17`, `H/profile.tex:1-17`. In each of R,D,Q,H, `profile_arb.py` lines 34-125 implement `jet`, `Profile.__init__`, `bisect` and `raw`, lines 126-257 implement `A`, `centre`, `shape`, `switch`, `certify` and `cover`. See `R/profile_arb.py:34-257`, `D/profile_arb.py:34-257`, `Q/profile_arb.py:34-257`, `H/profile_arb.py:34-257`. |
| Knot export and binary enclosures | `table.write` and `table` in `R/tables.py:10-66`, `D/tables.py:10-66`, `Q/tables.py:10-66`, `H/tables.py:10-66`. Enclose W, W', H, -H' at i/4096 and quarter-sines at j/65536 of a quarter turn. All four files have identical bytes. |
| Nonradial monotonicity and action derivatives | `D/main.tex:130-141`, `Q/appendix.tex:1-35`, `H/appendix.tex:1-35`. `twist` with `moments` and adaptive `go` in `D/twist_arb.py:7-89`, `Q/twist_arb.py:7-96`, `H/twist_arb.py:7-96`. `radial` in `D/period_arb.py:6-14`, `Q/period_arb.py:6-14`, `H/period_arb.py:6-14`. Profile comparisons and invocation in `D/arb_pass.py:89-105`, `Q/arb_pass.py:13-57`, `H/arb_pass.py:13-57`. |
| Turning rectangle, angles, period and apsidal bounds | `D/main.tex:97-133`, `Q/orbits.tex:1-32`, `H/orbits.tex:1-43`. `read_table`, `lookup`, `slope`, `Ends::eval`, `D0`, `knots` and `Geom` in `D/geometry.h:23-251`, `Q/geometry.h:23-264`, `H/geometry.h:23-268`. Look first at the lower corner and clipped upper corner in D lines 167-174, Q/H lines 169-176. The field `L` in these programs denotes the paper's divided difference P. |
| Static Gram construction | `D/main.tex:373-410` and `Q/finite.tex:9-31`. `generate` in `D/static.py:9-69` and `Q/static.py:9-57` proposes 16 columns. `basis` in `D/basis.h:9-35` and `Q/basis.h:9-36` checks the residual. `resonance`, `circle`, `regress`, `rotatebasis`, `bound` and `solve` in `D/traces.cpp:9-201` and `Q/traces.cpp:9-196` handle strict brackets, arbitrary proposals and the Gram upper bound. |

## R - radial proof

| Paper claim | Computational content |
|---|---|
| Theorem 1.1 `R/main.tex:59-61`, conclusion `R/main.tex:458-460` | Response reduction, virial and traces at `R/main.tex:75-146` are analytic. The proof combines the index, finite sweep and tail below. `certify` in `R/arb_pass.py:13-62` runs prerequisites. |
| Lemma 3.1, moving radius `R/main.tex:157-195` | The displacement inequality is analytic. `Orbit` in `R/cover.cpp:139-222` bounds T, its slope and averages. `sine`, `weight`, `Wave::diff` at `R/cover.cpp:224-297` and `Cell::G` at `R/cover.cpp:326-346` implement the alternatives and zero-radius cancellation. |
| Proposition 3.2, compression `R/main.tex:197-202` | Trace-norm summability and compactness are analytic. Only the upper endpoint enters `solve_row` at `R/cover.cpp:347-437`, where each anchor accumulates a sum before taking the maximum, followed by the terminal alternative. |
| Edge and static index `R/main.tex:232-321` | `period` in `R/period_arb.py:17-39` verifies the 0.12 correction. `inertia`, `fields`, `grid`, `cell` and `upper` in `R/radial_arb.py:9-211` test shooting and the finite Schur complement. Edge caps are 0.95 and 0.80. The static bound is 0.32 + 0.285. `projection` at `R/projection.py:6-73` and `R/arb_pass.py:39-56` improve the first star's bound to 0.50525 on the stated interval `R/main.tex:323-328`. |
| Finite and infinite tails `R/main.tex:204-227`, `R/main.tex:376-456` | `solve_row` at `R/cover.cpp:377-433`, `main` at `R/cover.cpp:438-471` export G,H,U and paired 2^-32 ceilings. `high` and `assemble` in `R/total.py:38-92` use 19 groups, n = 1..192, bin floor(j/n), upward integer division by n squared, the lesser of direct and static-plus-excess, then one Parseval remainder. `check` at `R/check_sums.py:28-82` uses lcm(1..192) squared and a 1/500 remainder plus a rational log cap for the tail from 10. |

## D - dipole revision 2

| Paper claim | Computational content |
|---|---|
| Theorem 1.1 `D/main.tex:65-67`, Prop. 3.1 `D/main.tex:185-194` | The Fourier and full Poisson identities in `D/main.tex:137-183` explain the spurious centered root. Its failure is analytic. `extras` and `run` at `D/arb_pass.py:13-109` check the stellar constants. `index` in `D/dipole_arb.py:51-110` verifies the 0.4 static cap on the translation complement. The mixed test `D/main.tex:196-217` uses the missing scalar equation. |
| Displacement and signed primitives `D/main.tex:218-324` | `angles`, `prepare`, `Wave`, `paircost`, `Cell::slope` and `major` in `D/orbital.h:38-249`. Shell arithmetic is specified at `D/main.tex:676-677`. |
| Mixed band `D/main.tex:325-367` | `strip`, `translate` and `main` in `D/moment.cpp:14-168` sum four harmonics, both diagonal panels and the terminal case. `consume` at `D/total.py:10-92` and `verify` at `D/check_sums.py:14-63` use the last endpoint to form q and u, clear denominators in the mixed square, and add the projected remainder. |
| Static and kinetic `D/main.tex:370-437` | `solve` at `D/positive.cpp:19-103` and `D/middle.cpp:19-100`, with the Gram rows above. `D/total.py:93-130` and `D/check_sums.py:64-90` minimize the three scaled choices over 8 times 2^36, remove the two overlapping static cells and use the 1/8 kinetic payment. |
| Far and infinite `D/main.tex:439-563` | `ulog`, `calc` and `main` in `D/far.cpp:11-155`, `solve` and `main` in `D/infinite.cpp:10-85`. `D/total.py:131-178` forms the 1/8 plus coarea test and sums six tail columns. `D/check_sums.py:91-162` enforces all joins and reconstructs the rational bound at 24 using log(4608) < 2109/250. `add` at `D/check_sums.py:33-37` takes floor times 2^36 plus one for every rational finite result. |

## Q - quadrupole and the two higher-degree ranges

| Paper claim | Computational content |
|---|---|
| Theorem 1.1 `Q/main.tex:58-60` | `Q/main.tex:87-114`, `Q/response.tex:1-43` reduce analytically to strip comparisons. `Q/regular.tex:1-60` uses `angles`, `prepare`, `Wave` and `Cell` in `Q/orbital.h:37-210`. `radial`, `az` and `gammaQ` at lines 161-163 give the three regular sequences. |
| Slow branch `Q/slow.tex:1-66` | `Tile`, `fillrow`, `capA`, `capB`, `capH` and `solve` in `Q/slow.cpp:8-196` bound (-1,2), check the maximum below 3/16 and cover 1,536 cells. |
| Static, ordinary and far `Q/finite.tex:1-58` | `index` in `Q/sturm.py:6-57` gives the 9/20 test. The Gram rows above supply the next test. `solve` in `Q/ordinary.cpp:11-117` sums 29 and 24 groups. `calc` and `main` in `Q/far.cpp:20-152` cover 2 to 64. `assemble` at `Q/total.py:108-150` and `check` at `Q/check_sums.py:25-86` test numerators over 160 times 2^36 with payments 81/160, 9S/8, 1/4 and 1/8, respectively, where S is the normalized trace test. |
| Infinite tail and Corollary 6.1 `Q/infinite.tex:1-74`, `Q/infinite.tex:75-91` | `solve` in `Q/infinite.cpp:13-93` exports strip extrema and first-harmonic sums. `numerical_tails` at `Q/total.py:23-54` and `Q/check_sums.py:88-119` apply log(4096) < 208/25 and 64 times 5/6 < 54. Scaling to omega >= 54 ell is analytic. |
| Earlier cutoff `Q/degree.tex:1-136` | `solve` in `Q/degree.cpp:3-54` computes fixed-a sums and 256 energy-bin maxima. `Q/total.py:55-107`, `Q/check_sums.py:120-177` and `verify_constants` in `Q/constants.py:22-126` check the two sides of 6 ell / 5 at ell = 2^19, then the three integer upward ceilings. Monotonicity for larger degrees is analytic. |

## H - uniform exclusion from degree three

| Paper claim | Computational content |
|---|---|
| Theorem 1.1 `H/main.tex:64-66` | The harmonic reduction `H/response.tex:1-33`, `H/orbits.tex:33-43` is analytic. The common ingredients above and the following four estimates give the contraction. |
| Lemma 3.1 `H/rays.tex:4-27` | Integration by parts and the endpoint conditions are analytic. For the split and choices of J and K at `H/rays.tex:30-38`, `H/rays.tex:40-63`, `H/rays.tex:64-95`, inspect `plans`, `Box::at` and `Box` at `H/mesh.h:3-66`. The backward strip maxima, forward minima and 512-bin envelope are in `build` at `H/mesh.h:81-115`. |
| Derivative enclosures `H/intervals.tex:1-56`, `H/intervals.tex:57-75` | `Cap::take`, `Rates::include` and `Rates` in `H/local.h:6-91` enclose ray derivatives. `shape`, `moments`, `curve`, `setupCurves` and `tile` in `H/curve.h:9-96` bound curvature and the angular denominator. |
| Order sums, bands and coarea `H/forms.tex:1-23`, `H/forms.tex:24-49`, `H/forms.tex:51-61`, `H/intervals.tex:76-108` | `excess` and `offers` in `H/bands.cpp:12-82` bound the two directions. `export_up`, `run` and `main` in `H/bands.cpp:85-174` accumulate radial panels, take maxima over groups of four and round up in units of 2^-32. |
| Square completion `H/forms.tex:63-80` | `read`, `weights`, `propose` and `run` in `H/assemble.py:11-95` produce proposals. `choose`, `weight` and `load` at `H/check_sums.py:13-48` load both ledgers. `verify` and the driver at `H/check_sums.py:51-125` apply the integer test below and check precision agreement. |

Put S = 2^32, M = 4^ell, d = 1000 M, L = 999 M S. Verify the angular weights sum to M and their twice-second moment is M ell (ell+1). For the weighted integer coefficients A, B put P = L - 1000 A, Q = ell (ell+1) L - 1000 B. Slopes are s_i / S. Test P > 0, then at both k = i, i+1 with t = d s_k require P (Q - t - k d (s_(i+1) - s_i)) > t squared. Finally 1000 s_N > -999 S (ell+1). The uniform row tests 1000 max A < 999 S and 1000 max B < 999 x 132 S directly.

## O - independent orbital verification

| Claim | Implementation and evidence |
|---|---|
| Blind protocol `O/PROTOCOL.md:19-57`, `O/PROTOCOL.md:70-103` | `build_centre`, `tube`, `prof_state`, `prof_WH` and `prof_build` at `O/src/profile.c:38-225` and `O/src/profile.c:238-393`. `stop_certified` and `upper_corner_negative` at `O/src/box.c:93-111` delimit the radial scan. |
| Radial interval audit `O/VERIFICATION_REPORT.md:69-183` | `box_compute` at `O/src/box.c:153-323`, `process_row` and `main` at `O/src/cover.c:38-191` and `O/src/cover.c:220-351`. Compare block indices, ceilings and convolutions at `O/src/blocks_radial.py:4-16`, `O/src/conv_radial.py:34-76` and `O/src/cmp_radial.py:21-107`. See `O/VERIFICATION_REPORT.md:126-168` for differences requiring interpretation beyond the automated rejection rule. |
| Planted tests `O/PROTOCOL.md:104-122`, `O/VERIFICATION_REPORT.md:184-203` | `witness_point` and `witness_single` at `O/src/box.c:324-456`, `wworker` and `main` at `O/src/harness.c:72-204`. R4, R1/R2, R3 and R3b start at lines 136, 144, 172 and 186 respectively. |
| Nonradial witnesses `O/PROTOCOL.md:123-166`, `O/VERIFICATION_REPORT.md:204-326` | `ow_point` and `tile_layout` at `O/src/orbit2.c:57-242`. `freq_tilings`, `do_tiling`, `do_sample`, `wk` and `do_sweep` at `O/src/phase2.c:33-215`. Read `O/src/p2_ledgers.py:1-32` and `O/unblind/p2/src/geom_dump.cpp:15-124` for ledger and C++ extraction, `O/src/p2_select.py:22-71` and `O/src/p2_compare.py:31-85` for selection and containment. |
| Counts `O/VERIFICATION_REPORT.md:327-337` | Compare `O/unblind/p2/scan_run.log:1-20` with the twenty individual headers and `O/unblind/p2/summary_PR1.txt:1-16`. The scan count correction is on page 1 of the supplement. The O audit's historical run status is `O/VERIFICATION_REPORT.md:361-368`. This supplement uses the frozen files. |

## V - independent coverage supplement

| Report | Exact checks |
|---|---|
| Pages 1-2, hypotheses and cuts | `hypothesis`, `dip_inputs`, `quad_inputs`, `high_inputs` at `V/src/spec.c:29-129`. `sources` and `parameters` at `V/src/spec.c:131-221`. `power`, `centre`, `jet`, `advance` in `V/src/profile.c:8-103`, `surface`, `circle` and `integrate` in `V/src/profile.c:111-190`. |
| Page 3, every closed strip | `read_table`, `keep`, `occupied` at `V/src/orbits.c:10-76`. `erase`, `alter` and `row_union` at `V/src/orbits.c:77-117`. `scan`, `read_trace` and `orbits` at `V/src/orbits.c:119-216`. Each certificate row indexes a complete arithmetic progression of b cells, clipped as on page 3. |
| Page 4, positive frequencies | `regular`, `traces`, `strip_counts` and `far` at `V/src/spectra.c:14-76`. `dipole` at `V/src/spectra.c:77-139` and `quadrupole` at `V/src/spectra.c:140-199`. `ticks`, `gap` and `spectrum` at `V/src/main.c:47-71` use exact integer comparisons, including endpoint flags. |
| Page 4, degrees and radial joins | `V/src/high.c:9-54` and `V/src/high.c:55-131` read the order blocks and check every slope row using FLINT integers for the H formula above. `main` at `V/src/main.c:73-112` selects one thread, checks both stars and both exports, or requires rejection of a specified mutation. |

### Native records behind page 3

The instrument and capture functions in `verify/native.py` add observers to the pinned Release 35 scan listed above. The post-join loop in `verify/trace.inc` tests every retained index before printing a row. See `results/native/builds.json` for the three actual builds and `results/native/TRACES.sha256` for their logs. The C reader takes the observed bounds from those logs. `verify/check_native.py` separately checks the timestamps, provenance, settings and agreement with the strip certificate.
