# Audit and reproduction guide

## Scope

The target is absence of nonzero positive real eigenmodes in the occupied regions of two Lane–Emden stars. See [the paper](../paper/main.pdf) for normalization, admissibility and derivations. Codes 150 and 200 denote \(k=3/2\) and \(k=2\). The variable in the ledgers is frequency. Convert to physical density units as in Section 1.

The evidence includes the initial Galerkin runs, two computations of the profile, orbit bounds, finite totals, frequency tails and high-degree tests, byte comparisons, exact rational checks and negative controls. Development runs used the individual stages. The short replay was also run through the supplied script. All numerical inputs come from the sources here. This guide records the author's checks. Independent mathematical review is pending.

## Entry points

Run from the package root.

~~~sh
shasum -a 256 -c PACKAGE.sha256
python -BO verify/constants.py
python -BO verify/check_sums.py verify/logs/160 verify/logs/224
bash verify/reproduce.sh check
bash verify/reproduce.sh proof
bash verify/reproduce.sh full
~~~

- The first three commands verify files, elementary rational relaxations and all final arithmetic. The Python commands here need only the standard library.
- `check` recompiles the binary input guard, copies the raw integer exports into a fresh scratch directory, runs both Arb assemblies and the controls, and compares the outputs. It does not repeat the adaptive or orbital integrations.
- `proof` also generates new profiles, shape and twist checks, binary tables and static basis data, and repeats all six C++ computations at each precision. It omits the nonproof scan and TeX.
- The default mode `full` adds the initial Galerkin scans before the proof passes and a manuscript rebuild and rendering after them. It takes substantially longer than the short replay. The package is checked first if the manifest is present.
- `bash verify/build_paper.sh` refreshes the PDF from the archived data. The full reproduction uses a scratch output directory instead. Figure source must match regeneration from the paired ledgers. The final TeX pass fails on warnings, overfull or underfull boxes, missing characters or errors. All pages are rasterized for inspection.

Each run of `reproduce.sh` prints the path of a new directory under `verify/work/`. The controls modify scratch copies only. The drivers keep temporary and module cache directories inside the study. They invoke no installer or network service. `PYTHON`, `CXX` and `WORKERS` select executables and thread count, with defaults `python`, `clang++` and 8. Accepted counts are 1 to 12. Workers calculate different strips and the summation order is fixed.

The reference machine was arm64 macOS with Apple Clang 17.0.0, Python 3.10.14, python-flint 0.9.0, NumPy 2.2.6 and SciPy 1.15.3. Version pins are in `requirements.txt`. Rendering used pdfTeX 1.40.29 from TeX Live 2026, NewTX, TikZ and Poppler utilities. The scripts use Bash and `shasum`. Binary inputs use native byte order and are generated and consumed on the same machine. `logs/inputs.sha256` records their reference hashes. With the printed scratch directory stored as `run`, this checks the inputs after a full or proof run.

~~~sh
hashfile="$PWD/verify/logs/inputs.sha256"
(cd "$run" && shasum -a 256 -c "$hashfile")
~~~

Basis proposals can depend on the local eigensolver. A different implementation can produce different valid endpoints. The driver demands agreement with the archive as well as within the newly computed pair. A mismatch requires inspection.

## Reading the programs

| Files | What to verify |
|---|---|
| `diagnostic.py`, `scan.py` | 20 field coordinates, 16 by 18 Gauss orbits, 1,024 angular samples and explicit boundary rows. All output equations are retained. Up to six trace combinations restrict only the input. The full residual is the smallest singular value of the rectangular difference. |
| `profile_arb.py`, `arb_pass.py` | Degree-16 Taylor polynomial plus interval remainder, affine surface bracket, curvature sign change, inverse comparison, 4,096 profile cells, \(sA<1\), \(L_c<3\). Mesh lookups proposed by floating point are rechecked. |
| `period_arb.py`, `sturm.py`, `twist_arb.py` | Radial period with 32,768 rectangles, static upper comparison on the log grid and adaptive moments on the circular-radius by radius rectangle. The stronger twist bound is required unless the subregion is proved disjoint. |
| `tables.py`, `geometry.h` | Checked dyadic exports at radial spacing \(1/4096\) through radius 10 and 65,536 sine intervals in a quarter wave. Monotone divided differences, derivatives, polar and turning coordinates and the occupied domain. |
| `orbital.h` | Angles, signed primitives, Green functionals, derivative and displacement bounds, enumeration, worker checks and deterministic reductions. |
| `slow.cpp` | Three comparison directions for \((-1,2)\), separated multipliers and cancellation of the vanishing circular factor by the Jacobian. |
| `static.py`, `basis.h`, `traces.cpp` | Proposed rank-16 basis, enclosed kernel residual including both ends of the half-line, and verified trace subtraction with vacuum continuation. |
| `ordinary.cpp` | Fixed-pericentre enumeration for three regular harmonic series, plus the terminal alternative. |
| `far.cpp` | Relative squared frequency, split integral and envelope over all possible panels. |
| `infinite.cpp`, `degree.cpp` | First-harmonic step variation, geometry extrema, integral counts at fixed pericentre and maxima in 256 energy bins. |
| `total.py`, `check_sums.py`, `constants.py` | Arb totals, separate integer and fraction replay, and rational relaxations. |
| `controls.py`, `reject.py` | Exact synthetic eigenfunctions, sensitivity in both real profiles, damaged certificates and binary inputs. |

`logs/scan150.log` and `logs/scan200.log` contain every exploratory probe. They use midpoint quadrature, Fourier reconstruction of angles and interpolated crossings. Neither the samples nor their conclusions enter a proof bound.

## Arithmetic and coverage

`MODE_ARB_BITS` selects 160 or 224. Each model and precision has its own input files. Each real interval written as two IEEE binary64 endpoints is checked for strict containment in Arb. The static basis vectors are arbitrary finite coefficients. The fit, rotation and power weights are choices checked after they are made.

~~~text
-O3 -std=c++17 -ffp-model=strict -ffp-contract=off -Wall -Wextra -Werror -DNDEBUG -pthread
~~~

The programs require round to nearest, IEEE binary64 with ordinary correctly rounded arithmetic and square root, and no reassociation or contraction. They check stream state, domains, ranges, positive denominators, intersections, coverage and floating exceptions. Architecture requirements are enforced at compile time. Numerical conditions use `need` and `check`, including under `-DNDEBUG` and Python `-BO`. For a rounded value \(z\) the padding in the appropriate direction is \(2^{-51}|z|+2^{-280}\), covering the operation, calculation of the padding and final addition. The absolute term dominates subnormal errors. Exact mesh arithmetic, intersections, trial proposals and combinatorial choices need no padding. In certified angle brackets `atan2` proposes a knot and cross products with the sine table check it. No library trigonometric value supplies a rigorous binary64 bound. The upper logarithm uses the positive series in Appendix B. `constants.py` checks the binary literal for the upper bound on \(\log 2\).

The table uses radial knots as length units. Partial boxes are included.

| Pass | Pericentre width | Apocentre width | Angle panels | Other details |
|---|---:|---:|---:|---|
| Slow | 64 | 64 | 256 | 1,536 bins of width \(1/8192\) |
| Static traces | Fixed radii every 512 | Brackets | 1,024 | 480 bins of width \(1/512\), radial shells of width \(1/128\) in radius |
| Ordinary static | 64 | 32 | 256 | 29 groups, 288 bins of width \(1/256\) |
| Ordinary kinetic | 64 | 32 | 256 | 24 groups, 224 bins of width \(1/256\) |
| Integrated excess | 64 | 64 | 256 | 16 groups with extra primitive bounds, remaining groups bounded analytically, 356 cells |
| Infinite and degree | 64 | 64 | 128 | Separate passes with different angular derivative grids |

The two stars have 234 and 313 strips. The square meshes have 55,634 and 100,695 occupied or possibly occupied boxes. The ordinary meshes have 111,135 and 201,242. At a pericentre strip starting at knot \(i\), the two possible positive-width circular panels begin at \(i\) and \(i+32\). The upper inner corner is clipped at the upper outer corner. Both panels participate in the complete loop over possible pole locations, subject to occupancy and the frequency enclosure. The last strip of the second star is truncated. Diagonal counts are 468 and 625. `check_sums.py` enforces both counts in both ordinary passes.

`Geom::ratio` at positive lower apocentre bounds the angular integral with numerator \(b_{\min}^2\sin^2x\). Dividing by \(2b_{\min}^2\) gives a displacement coefficient. After cancellation with the actual \(B=b^2\), the code instead uses \(2BQ^2\le1\). This distinction matters for `far.cpp`. The final calculation also reduces the subtracted constant after rounding the upper integration limit to keep the comparison kernel nonnegative.

## Exact ledgers

Write \(Q=2^{36}\), \(L=2^{19}\). The `.txt` files in a precision directory are unsigned integer exports with one header. The first two fields identify the model and precision. Mesh dimensions and row counts are checked explicitly. The endpoint unit is \(1/Q\) with upward rounding. Human-readable logs and plotted decimals never supply numerical inputs.

`cells150.tsv` and `cells200.tsv` have seven fields per row with no header. In order these are the left and right endpoints in \(1/8192\) ticks, method number, payment data \(S\), ordinary numerator \(P\), slow numerator \(D\), and final numerator \(Y\). The denominator of the final test is \(160Q\).

| Method | Interval | Rows | Exact value \(Y/(160Q)\) |
|---|---|---:|---|
| 1 | \((0,3/16]\) | 1,536 | \(81/160+(P+D)/Q\) |
| 2 | \([3/16,9/8]\) | 480 | \(9S/(8Q)+P/Q\) |
| 3 | \([9/8,2]\) | 224 | \(1/4+P/Q\) |
| 4 | \([2,64]\) | 356 | \(1/8+P/Q\) |

In methods 1, 3 and 4 the stored payment data are 81, 40 and 20. Only method 1 uses \(D\). The `slow`, `low` and `kin` rows give bin number and upper numerator. `trace` gives bin, trace count, circular indicator and \(S\). `far` gives index, endpoints in \(1/128\) ticks and \(P\). Starting at 256 such ticks the upper tick is the smaller of 8192 and the lower tick plus the larger of 1 and the integer part of the lower tick divided by 96. Adjacent bounds coincide. Every positive endpoint is covered.

`tail150.tsv` and `tail200.tsv` each have five rows.

1. Model code, attractive-sign flag 1, unit-coupling flag 1, frequency cutoffs 64 and 54, and \(L\).
2. Strip maxima of \(p_K/p_T\), \(B\max(G_1,G_2)\), polar ratio, \(\kappa\) and \(1/p_T\), in \(1/Q\) units.
3. Sums of the six upper numerators for \(R_*,S_*,V,P_+,V_N,P_N\), in that order.
4. The small-pericentre maximum of \(\kappa\), \(A_0,A_1\) and \(256 A_2\), all in \(1/Q\) units. The last entry sums the maxima **across strips for each energy bin**. Its integrand includes \(\kappa\).
5. Three final upper numerators over \(Q\), for the tail at 64, the higher-frequency degree test and the lower-frequency degree test.

The `inf` rows contain strip index, population, \(V_N,P_N\), the five geometry bounds and \(R_*,S_*,V,P_+\). The `degree` rows contain index, population, \(A_0,A_1\) contributions, small-pericentre maximum and 256 upper numerators. The populations must coincide. See Sections 6 and 7. The assembly uses \(208/25\) as an upper bound on \(\log4096\), \(133/10\) as an upper bound on \(\log L\) and 700 as a lower bound on \(\sqrt L\). These relaxations have independent rational checks.

`check_sums.py` imports no proof module, NumPy or Arb. It constructs rational tests directly from the raw exports, checks every row and join, reconstructs all tail constants and applies exact integer ceilings. It compares all raw numerical rows after identifying the precision tag and compares the final ledgers as bytes. The assembly verification shares the mesh enclosures with `total.py`. Regeneration and mathematical review are needed to validate those enclosures.

## Controls and interpretation

The exact controls use two embedded multiplication-operator eigenvalues in five angular copies. All five coordinate vectors and a mixed vector must solve both field equations. The wrong sign, a shifted coupling, leakage into the second test, a nonzero resonant numerator and a rule rejecting all continuum modes fail. These synthetic examples demonstrate why trace vanishing or one scalar equation alone is insufficient. In the actual profiles a lower sum on \(r^2\) with decaying continuation invalidates the unit static comparison at coupling 1024. This sensitivity check makes no claim of a mode at that coupling.

`reject.py` makes 17 individual mutations and two truncations per star and precision, then presents an empty binary input to the optimized executable. All 80 cases must fail. They include altered endpoints, a missing diagonal count, a modified trace numerator, sign, coupling, cutoff, all three tail bounds and truncated ledgers. See [logs/rejections.log](logs/rejections.log) and the two `controls.log` files. Hashes provide integrity against other archive changes. The negative tests cannot establish correctness of every analytic estimate.
