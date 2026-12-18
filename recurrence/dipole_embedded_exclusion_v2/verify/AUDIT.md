# Verification guide

The object under test is Theorem 1.1 of [the manuscript](../paper/main.pdf). The proof uses the phase norm and full field identity, followed by sufficient strict inequalities on closed frequency cells. Starting from the previous low and high endpoints is unnecessary. The finite computation starts at $0^+$ and includes 24. A separate decreasing estimate also starts at 24.

## Offline replay

From the package root, with the local dependencies already present, run

~~~sh
shasum -a 256 -c PACKAGE.sha256
bash verify/reproduce.sh
~~~

The default mode runs both diagnostics on the first resolution concurrently with the interval programs. It regenerates all proof inputs and bounds at each precision, checks the controls, independent sums and altered ledgers, compares the two final ledgers and rebuilds the paper. Each run has a fresh directory under work/. It prints the location. Archived data are never replaced. The only shell tools used for the manuscript are local TeX, PDF inspection and file utilities. The plot is regenerated from the fresh ledgers. The sealed full replay compares the plot and the rebuilt PDF with their archived copies.

Other entry points are

~~~sh
bash verify/reproduce.sh proof
bash verify/reproduce.sh check
bash verify/refine.sh
bash verify/build_paper.sh
~~~

* **proof** rebuilds and executes every proof stage and control without the midpoint scans or TeX.
* **check** compiles the C++ programs and replays the controls, Arb assembly, exact integer check and deliberate corruptions from the archived component tables. This is a quick consistency check. A proof audit should also recompute the orbit and profile bounds.
* **refine** repeats the diagnostic at 224 bits on a larger grid. It is independent of the proof.
* **build_paper** with no argument replaces the local paper PDF from its source, using work/tex for auxiliary files. A new output directory argument keeps the bundled PDF untouched. The last of three passes must have no warnings, missing characters, underfull or overfull boxes. Every page is rasterized for inspection.

The recorded host used macOS on arm64, Python 3.10.14, python-flint 0.9.0, NumPy 2.2.6, SciPy 1.15.3, Apple Clang 17.0.0 and TeX Live 2026. See [Python dependency versions](requirements.txt). The script accepts PYTHON, CXX and WORKERS, defaulting to python, clang++ and 8 workers. Worker counts from 1 to 12 are supported. C++17 requires IEC 60559 binary64, round-to-nearest and correctly rounded elementary arithmetic and square roots. The shell uses strict floating point, contraction disabled, optimization level 3, warnings as errors and -DNDEBUG. Python runs under -BO. Verification predicates throw or abort unconditionally. No proof decision depends on a removable assertion. No external services, sibling directories or installed data files from prior studies are used.

## Falsifier and exact controls

[initial150.log](logs/initial150.log) and [initial200.log](logs/initial200.log) are the pre-certificate runs with 952 and 1098 probes. The current [scan.py](scan.py) includes eight further probes per star, at and around the continuous-profile zero of the translation pairing. [diagnostic.py](diagnostic.py) constructs the orbits from profile midpoints and uses outgoing angular quadrature. The scan constructs a signed Green vector and a Galerkin response, corrects trial traces on the translation direction, and retains the full test space on the left when computing the least singular residual. The columns energy_t and energy_center use different constraints. In the scalar_test column a value above one is failure of the unshifted estimate. In least_full a zero would signal a candidate full mode.

| Log prefix | Arb bits for orbit midpoints | Orbit grid | Field rank | Shells | Outgoing nodes |
|---|---:|---:|---:|---:|---:|
| initial and scan | 160 | 22 × 24 | 20 | 120 | 448 |
| refined | 224 | 28 × 30 | 28 | 160 | 576 |

Fourier phases, linear algebra and trace interpolation in the scan include binary64 steps. At most six trial trace combinations are retained. Harmonics run through $\lfloor 24/w_0\rfloor+4$ pairs. Surface and circular extrema in this diagnostic are sampled. None of these approximations is an input to the interval inequalities. [markers.py](markers.py) checks the continuous-profile zero separately using composite Simpson integration with a fourth-derivative bound. The proof switches projection strictly earlier. Run "python -BO verify/scan_summary.py" to reconstruct [the scan summary](logs/diagnostics.log) and check that the expanded scan retains every original data row.

[controls.py](controls.py) checks the translation residual and the moment leakage at the exact compressed root, tests strength and sign changes, and verifies an actual crossing in the gap at modified attraction using a strict lower trial quotient and compact continuity. A rank-two continuum example accepts the embedded dipole multiplet at $5/4$ and detects a missing field equation. [dipole_control.py](dipole_control.py) separately integrates rational polynomials for a rank-three continuum with the exact dipole identity. It accepts translation and the full $5/4$ mode, rejects the compressed root at squared frequency $7/6$ and detects a $1/10000$ perturbation of the moment coupling that is invisible to the other equations. These controls test the algebra and logical distinctions. The synthetic operators have their own orbits and coupling and do not use the stellar mesh.

[reject.py](reject.py) exercises the latter model and damages temporary copies in six ways per star and precision. It requires rejection of a mixed gap, a kinetic overrun, a corrupted frequency integral cell, an altered infinite strip and centre trace counts of 1 and 256. Every test expects its particular failure reason. Earlier checks that pass before a corrupt row is encountered can appear in the rejection log.

## v2 controls and the interval repair

[Section 8 of the v1 audit](../../independent_audit_dipole_embedded_20261217/REVIEW.md) by Claude Opus 5.5 is the change request. The [handoff](../HANDOFF.md) maps all five items. For LRG-1, the proof in Section 7 of the manuscript bounds the numerator before normalization using $g_{\max}$ on each angular panel, a separate upper bound on $a/r$, and the increasing fraction evaluated at $B_{\max}$ and the upper $\sin^2 x$. Divide the sum by the lower sum of $g$. Cap at one by normalization. The old choice $B_{\min}$ is still used in the calculation that is divided by $B_{\min}>0$. No other far-zone strategy changed.

[challenge.sh](challenge.sh) runs the following tests in both proof and full modes at both precisions. Quick mode only uses stored components.

1. [no_trace.py](no_trace.py) builds a fresh copy of traces.cpp with its fitted coefficients zeroed before the rotation proposal. It runs all 80 low cells for 200 on the actual profile and basis. The static bounds change while indices, counts and flags stay fixed. Both assemblies must accept the original and reject the variant specifically on the static test. The test also demands that a selected cell exceed **one**. See [160 bits](logs/160/mutant.log) and [224 bits](logs/224/mutant.log). The changed rotation proposal can change the amount of overestimation.
2. [probe.cpp](probe.cpp) exports hexadecimal endpoints from Geom and Cell. [spot.py](spot.py) reconstructs two strictly interior orbits per box at fractions $(1/8,3/8)$ and $(3/8,7/8)$ of the two sides. The deterministic selection includes the central box, nearly circular, nearly radial, outer and intermediate orbits. The checker calls the same Taylor profile at fresh radii. It computes $D$ by the height below the chord divided by $(s-X)(B-s)$, with confluent endpoints. It bounds $T$ by monotone rectangles in $x$, and $\kappa$ by rectangles in polar angle with $s=X B/(B\cos^2u+X\sin^2u)$. It never reads the production profile or sine tables. The increasing weight $g$ and increasing $v/s$ use right endpoints, decreasing $a/r$ uses left endpoints. A finer grid is tried if even a single containment fails. The test requires complete ball containment for $h,P,U,D_0,T,\kappa,\Omega,\partial_B\log T,\partial_B\log\kappa$ and strict upper inequalities for the undivided and applicable divided estimates, mean $a/r$ and maximum normalized weight. For the logarithmic derivatives differentiate the chord at fixed $s$, with $M_B=-\partial_B D$ and $M_s=-\partial_s D$. Bound both decreasing third differences by their panel endpoints. The differentiated integrand is $g^3(M_B+M_s s_B)/2$. In the time integral $s_B=\sin^2 x$, and in the polar integral $s_B=(s/B)^2\sin^2 u$. Both increase along a panel. For the latter include the logarithmic derivative of $\sqrt{D_0}$ as well.
3. An additional check reconstructs the ideal 512-panel majorant directly in Arb using the exact corner orbits. Unless capped at one, the new bound must exceed this ball. The old undivided candidate falls below the intended majorant in 15 and 19 boxes. This diagnoses the missing monotonicity step even if every sampled physical orbit also fits the old estimate. It does not demonstrate an actual orbit violating that estimate.

At each precision the sample covers 36 and 44 orbits, respectively. See [150](logs/160/spot150.log) and [200](logs/160/spot200.log) at 160 bits and [150](logs/224/spot150.log) and [200](logs/224/spot200.log) at 224 bits. The two precisions use the same sample. Neither these controls nor exact summation duplicate the interval proof over all boxes.

## Mathematical audit map

| Files | What to compare with the paper |
|---|---|
| [profile_arb.py](profile_arb.py), [period_arb.py](period_arb.py), [twist_arb.py](twist_arb.py) | Profile tube, first zero, circular endpoint, period derivatives and weighted concavity of the apsidal integrand in Appendix A. |
| [dipole_arb.py](dipole_arb.py), [arb_pass.py](arb_pass.py) | Sturm index at $2/5$, static projections, normalization, geometric constants and validated input generation. Only the degree-one index is used. |
| [tables.py](tables.py), [geometry.h](geometry.h) | Arb-to-dyadic enclosure, monotone divided differences, time, angular corrections, Jacobian and logarithmic derivatives in Sections 2 and 4. |
| [orbital.h](orbital.h) | Enclosed partial times and angles, derivative comparisons, running Green primitive and both energy projections in Sections 4 and 5. |
| [moment.cpp](moment.cpp) | Signed static and clipped dynamic sum, projection onto the complement of translation, and the two-sided mixed remainder in Sections 3 and 5. |
| [static.py](static.py), [basis.h](basis.h), [traces.cpp](traces.cpp) | Entire-space static kernel residual, strictly bracketed trace representatives and interval Gram bound in Section 6. |
| [positive.cpp](positive.cpp), [middle.cpp](middle.cpp) | Static excess and kinetic excess with the positive half of each resonance comparison in Section 6. |
| [far.cpp](far.cpp), [infinite.cpp](infinite.cpp) | Change of variable on the positive side in Section 7 and one-period integral with step function variation in Section 8. |
| [total.py](total.py), [check_sums.py](check_sums.py) | Two derivations of the complete set of frequency inequalities. |
| [figure.py](figure.py) | Deterministic TeX plot of all archived finite cells, with no role in verification. |

The inherited mathematical lemmas and code are adapted locally. The auxiliary radial-period correction in period_arb.py, the separate shifted static estimate printed by arb_pass.py and unused entry points in the inherited modules provide no required step beyond the inputs described in the paper.

## Points requiring care

* The full response acts in the weak identity against arbitrary field tests. The resonant trace is required for the eigenfield on interior levels by the phase norm. No bounded response operator on every trial field in the continuum is assumed.
* In the signed test the endpoint coordinate and the moment equation have distinct roles. The exterior scalar belongs to the norm. The missing field equation is a test against the unit moment field. At the false root the exterior scalar of the proposed eigenfield vanishes, while the test against the moment field fails.
* A fixed pericentre strip can intersect the circular diagonal in either of two apocentre panels. The mixed sweep uses both. The extension to frequencies above the circular value is permitted only for nonzero radial harmonics. See the [handoff](../HANDOFF.md) for the difference from the frozen predecessor. At $n=0$ the later centered calculation uses an interior circular trace only with strict brackets. No terminal resonance is assumed to vanish merely because it meets the boundary.
* For the shell-vector sum, an action box clipped by the surface or the diagonal receives lower weight zero. For the mixed remainder, take the maximum over possible pole panels and the terminal alternative for each strip. Averages of the inverse square root are taken over whole panels. The positive excess calculation may discard frequencies below the trial frequency.
* The static basis comes from an untrusted eigendecomposition. Its coefficient doubles define actual trial factors. The Hilbert–Schmidt residual over all shell pairs includes the lost first shell, and the proposed orthogonalization and row weights are rechecked by interval arithmetic. No Galerkin truncation hypothesis applies to a putative eigenfield.
* The large-frequency integrator uses a common true pole or terminal alternative along the short near-zero interval in the changed coordinate. In the infinite calculation the variation is taken on the actual upper step function, including the initial positive jump. Bounding independent pole locations for each harmonic would lose this control.

## Ledger specification

In logs/160 and logs/224, suffix 150 denotes $k=3/2$ and 200 denotes $k=2$. All component text files except the single-integer tails have a parameter header with the star and precision first. Let $S=2^{36}$. Positive real-valued bounds in the body are recorded as upper integers in units $1/S$. Frequency indices have the scales below. The final cells files are tab separated and have no header.

| File stem | Body, in order | Use |
|---|---|---|
| signed | left, right, box count, $D,M,P$ | Endpoints in units $1/2048$. Divide $D,M$ by $2S$ and $P$ by $S$. These are the finite positive correction, unresolved mixed part and projected signed vector norm. |
| low and centre | index, three excess numerators | Divide excesses by $2S$. Grids have denominators 1024 and 512. |
| rows and rc | index, trace count, circle flag, static numerator | Same grids as low and centre. Divide the last entry by $S$. The last header entry bounds the kernel error. |
| kinetic | index, auxiliary, excess, auxiliary | Grid denominator 256. Use only the third column for the bound $1/8+\mathrm{excess}/(2S)$. |
| far | index, left, right, excess | Denominator 128. Add the last entry divided by $S$ to $1/8$. The factor from the sign weights and change of variable is already included. |
| inf | strip index, box count, six upper numerators | Sum by column and divide by $S$ to obtain $R_*,S_*,V,P_+,V_N,P_N$ of Section 8. |
| tail | single integer | Strict upper numerator of the decreasing tail evaluated at 24. |
| cells | left, right, test, choice, upper numerator | Denominator 2048 for frequency and $S$ for the bound. Choice is zero based. |

For the signed rows use

$$
 q=\frac{\omega_{\rm right}^2}{4 w_0^2-\omega_{\rm right}^2},
 \qquad u=\omega_{\rm right}^2/A_R,\qquad
 \frac25(1+q)+\frac{D}{2S}+
 \frac{u(u-1)_+}{(0.9+0.1u)^2}
 \left(\frac{M}{2S}+\frac{P}{S}+c q\right)^2 .
$$

The lower inputs $(w_0,A_R)$ and upper $c$ are $(0.2126,0.00615,0.217)$ and $(0.1286,0.00218,0.153)$ respectively. For the static rows with numerator $Y$ and the corresponding excess $D_i$, take the smallest $(1+\beta_i)Y/S+D_i/(2S)$ over $(1/8,1/4,1/2)$ on low or $(1,3/4,1/2)$ on centre. The static sweep begins two bins before each switch, and both the overlap and the selected rows are checked. Final numerators are the floor of the assembled bound multiplied by $S$, plus one. The infinite sum uses $\log(4608)<8.436$, proved in Arb and separately with positive Taylor terms for the exponential.

| Test | Cells for 150 | Cells for 200 | Right endpoint for 150 and 200, in units $1/2048$ |
|---|---:|---:|---|
| moment | 12 | 11 | 250 and 180 |
| low | 163 | 78 | 576 and 336 |
| centre | 144 | 204 | 1152 for both |
| kinetic | 368 | 368 | 4096 for both |
| far | 260 | 260 | 49152 for both |
| Total | **947** | **921** | 24 followed by the infinite estimate |

[total.py](total.py) checks the input headers, actual box counts, omitted harmonics, trace counts, adjacent indices and final margins. [check_sums.py](check_sums.py) imports only sys and pathlib. It uses integer products, integer comparisons, sums and Euclidean division to derive the same choice and strict bound for every recorded interval. Both implementations require finite bounds below 0.99 and tails below 0.98. The mathematical threshold is one. The second summation does not constitute a second orbit integration.

## Floating-point scope

Arb runs at 160 and 224 bits independently enclose the ODE, profile tests, tables, static data and assembly. The bulk action integrals subsequently use the same binary64 interval algorithm on each set of enclosed inputs. The distinct precision passes can produce the same outward dyadics. Only the enclosures enter the proof.

The C++ lower and upper endpoint helpers widen by a relative $2^{-51}$ and absolute $2^{-280}$. Operations intended as exact are on sufficiently small dyadic grid points or powers of two. The shell-difference dot product has a separate roundoff allowance as detailed in Appendix A. The arithmetic defining trial coefficients does not have to round outwards, since the resulting binary numbers are checked in the final inequalities. A proposed polar angle must pass a sine-table bracket check. Large-frequency logarithms use the rational upper series in Section 7. Every worker checks invalid operations, division by zero and overflow. Results are combined in fixed strip order. The package assumes the compiler, standard arithmetic, Arb and its Python bindings implement the indicated operations. It has no formal proof-assistant certification.

## Spot checks at the exceptional frequencies

The [160-bit markers](logs/160/markers.log) and [224-bit markers](logs/224/markers.log) lie strictly inside the following ledger cells. The two left and right endpoints in each pair are in units of $1/2048$. Each bound in the table is an integer divided by $2^{36}$ and applies on the entire cell.

| Star | Frequency | Cell | Upper numerator | Static trace rows | Circular row |
|---|---|---|---:|---:|---|
| 150 | $\sqrt{A(R)}$ | [152,168] | 41845087875 | Mixed test | — |
| 150 | $\sqrt{A(C)}$ | [400,402] | 57782983170 | 58 | No |
| 150 | $\langle B_\omega,t\rangle=0$ | [628,632] | 43372113533 | 56 | Yes |
| 200 | $\sqrt{A(R)}$ | [80,104] | 35721515277 | Mixed test | — |
| 200 | $\sqrt{A(C)}$ | [256,258] | 65750704226 | 71 | No |
| 200 | $\langle B_\omega,t\rangle=0$ | [596,600] | 48050667569 | 95 | Yes |

The cells containing $\sqrt{A(C)}$ close without imposing a trace at a surface circle. Both cells containing the translation pairing zero use the centered kernel estimate, so the computation avoids a division at that zero. At $\sqrt{A(R)}$ the signed moment test is already active. The last mixed-cell left endpoints are 246 and 177, precisely the earlier low cutoffs.

The comparison can be read directly from [the first ledger](logs/160/cells150.tsv), [the second ledger](logs/160/cells200.tsv) and the corresponding rows and rc files. Divide the first ledger endpoint of a low cell by two or that of a centre cell by four to get the row index.

## Recorded execution

The [v2 full replay](logs/replay.log) used twelve workers. The local temporary path is abbreviated. Both sets of tables were built afresh. See the [integer results](logs/integers.log), [rejection tests](logs/rejections.log), [160-bit controls](logs/160/controls.log) and [224-bit controls](logs/224/controls.log). All proof decisions remain active with optimizations enabled. The expanded scans and optional refined diagnostic were rerun. A second [clean paper build](logs/paper.log) gave an identical PDF. The trailer identifier is derived from the source and the regenerated plot.

The two precision passes give identical final ledgers and tails. The [v1 comparison](logs/changes.log) reports the changed far-zone entries. Different BLAS implementations can change proposed basis vectors. Their validity is rechecked. The manifest covers all delivered files except itself, excluding transient replay directories under work/. Independent review of this exact revision is pending.
