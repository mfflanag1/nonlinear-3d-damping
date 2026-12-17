# Local audit guide

The claims under test are Theorem 1.1, Proposition 3.1 and Corollary 6.1 of [the draft](../paper/main.pdf). This is the author's verification record. External review is pending. The middle intervals in [STATUS](../STATUS.md) are unresolved.

## Replay without a network connection

Run these commands from the directory containing STATUS.md. They require Bash, Python with the installed python-flint version in requirements.txt, and a strict IEEE C++17 compiler. The paper build also uses pdfLaTeX, New TX, microtype, Poppler, and shasum. Nothing installs software. Generated tables and executables stay under the local work directory.

~~~sh
shasum -a 256 -c PACKAGE.sha256
bash verify/reproduce.sh
bash verify/build_paper.sh
~~~

The numerical replay prints its fresh output directory. The exact summation can also be replayed from the shipped text alone.

~~~sh
python -BO verify/check_sums.py verify/logs
MODE_ARB_BITS=160 python -BO verify/total.py verify/logs/160
MODE_ARB_BITS=224 python -BO verify/total.py verify/logs/224
~~~

The reference environment was Python 3.10.14, python-flint 0.9.0, Apple clang 17, arm64, with nine threads. The script allows PYTHON, CXX and WORKERS overrides. The reference build uses optimization with assertions disabled. Python guards throw exceptions, and the C++ executables abort on failed runtime checks. The compile-time IEEE representation checks are additional. Do not use fast math. The environment must provide round-to-nearest basic operations, gradual underflow and correctly rounded square roots. An unsupported compiler is a reason to withhold a replay claim.

## Scope of the two precisions

1. Each Arb pass starts from the central data. The profile, curvature and period comparisons, apsidal concavity, static Sturm counts, static moment norm and normalization are redone. The modules profile_arb.py, period_arb.py, twist_arb.py and the slope routine follow the local all-degree calculation. The table export follows the radial calculation. No table, bound file or executable from another directory is read during replay.
2. Each exported binary64 endpoint is checked back against its Arb ball. The C++ cover uses these dyadics and outward intervals. The bulk angular and turning-box loops have binary64 precision in both runs. This is a mixed-precision proof. The two precisions apply to the inputs and the final inequalities.
3. The sums are emitted with denominator $2^{36}$. The Arb reader checks all claimed bins and both ends of each tail. The independent checker imports no producer modules, sums with integers, clears the rational denominators of the moment criterion, and verifies the two log ceilings by Taylor lower sums for the exponential. It compares the rounded rows across input precisions. This tests aggregation independently. It cannot detect a shared analytic error or a shared invalid box enclosure.
4. Floating-point scans are evidence for falsification only. In research order the inner scans preceded all new certificate construction. For replay they run concurrently. The focused and overlapping-band checks were added during investigation. The supplemental run is also available as a separate script taking a replay directory.

## Raw file layout

- The low file starts with star key, Arb bits, frequency denominator, number of bins, number of explicit positive/negative pairs of azimuths, two mesh strides, angular panels, strips, boxes, and an upper ceiling for the slope ratio. Star keys are 100 times the polytropic exponent. Each following line gives the zero-based bin and two nonnegative ceilings. Divide the latter by $2^{37}$ to include the angular weight. They bound the explicit dynamic and mixed contributions. The remaining harmonic tail and the static cross term are added in the reader.
- The tails file starts with star key, Arb bits, strip count, and 14 tested cap thresholds. In a data row, columns 0 and 1 are the strip index and box count. Columns 2 and 3 bound the near-term volume and variation. Columns 4 to 8 enclose the slope ratio, scaled weight derivatives, polar ratio, maximum advance ratio, and inverse lower period slope. Columns 9 to 12 give the dipole regular, surface, volume and positive variation sums. Columns 13 to 16 give their quadrupole counterparts. Remaining pairs are the cap integral and maximum pericentre for each threshold $2^{-j}$ with $j=7,\ldots,20$. Use columns 19 and 20 for $1/256$. Every bound in a data row uses the scale $2^{36}$ except the first two integers. Maxima use a maximum across strips, and integrals use sums.
- The upper cap in the coarea proof is checked separately for the azimuth-zero and absolute-azimuth-two step heights. Taking variation after averaging over azimuths could underestimate the cost. Both signs with the same absolute azimuth can use identical height envelopes even though their transformed coordinates differ.
- The last trial bins have scalar upper estimates above one. These failures are logged intentionally. The test does not assert that the last passing bin is optimal. No interval between the proved low and high ranges is silently covered by a scan.

## Arithmetic and analytic review points

The turning variables are physical radii $a,b$ and their squares $X,B$. The letter $B$ in an orbit derivative means squared apocentre. In a dipole trial field it appears with a frequency subscript. The response uses one representative of each positive/negative frequency pair with the paired measure. Check the factors $a$ and $1/2$ when comparing this normalization to raw action volume.

- geometry.h encloses the four-node differences by simplex monotonicity. Repeated endpoints supply the fallback near the diagonal. A full rectangle is counted even for a partially active triangular box. A pericentre strip is truncated only when the most favorable corner has negative energy depth. Angular panels are closed. The positive term uses a larger apocentre anchor and the negative term a smaller one.
- Bounds on phase derivatives use normalized time. At fixed polar angle the intermediate squared-radius derivative is $(s/B)\sin^2 x$. At fixed turning angle it is $\sin^2 x$. Confusing these derivatives changes the sign test for the azimuthal frequency. The regular expression for the angular correction also gives a derivative bound at small pericentre.
- orbital.h brackets the arctangent by products of tabulated sines. The library arctangent supplies only a starting index. A direct and a uniform derivative bound coexist. For the direct bound, the smooth coefficient is integrated against the larger field radius. The displacement term uses the smaller orbit's density. The near-cell gain uses the maximum probability of the set of angles whose interval of displacement crosses a given radius.
- low.cpp takes an upper sum for each possible anchor, a maximum over anchors including the no-pole alternative, and finally the strip sum. The positive term and the mixed functional have different signs and regularity requirements. The latter needs both sides of each pole. In a cell containing the pole the inverse square-root mean uses 3 instead of the one-sided 2. At $h=0$ the bound is integrated with the physical depth weight. Circular substitution is permitted only on nonzero radial harmonics.
- tails.cpp uses kinetic Parseval on all later harmonics. For the first positive harmonic the map to the sawtooth coordinate has positive derivative. Both volume and positive jumps are charged, including an initial jump. The small-angular-momentum bound uses monotonicity in pericentre at fixed apocentre, only after a boxwise test localizes the active cap.
- Each basic interval endpoint is widened by a relative pad $2^{-51}$ and an absolute pad $2^{-280}$ with the appropriate sign. The pad exceeds the rounding error of the operation and the final outward addition under the stated IEEE conditions. Exact input grid coordinates, squared dyadic grid points, powers of two, integer and table indices are used where indicated. Wrong setup, nonpositive divisors, empty intersections, invalid roots, overflow, invalid floating operations, division by zero, and incomplete worker counts are fatal. The term counts are checked independently after export.
- The low test uses $K_0t=t$. The action of $K_0$ on $r$ is evaluated separately. The final reader adds the shifted static functional with bounds 0.113 and 0.108. The denominator is $(0.9+0.1u)^2$. Bin endpoints are 492 and 354 in units of $1/4096$. Omitting the static term yields unsupported longer ranges.

## Falsifiers and controls

The first 1,394 cases include the initial grid, onset neighborhoods, estimated internal thresholds and reference cases. Above 10 the outer sweep tests 2,697 additional edge labels. A band can have zero interior crossing rows at its endpoint. The second outer pass includes an overlapping harmonic for each such frequency and verifies an interior crossing, with at least 12 interpolated rows. The Galerkin solver retains at most four trace directions. The grids have finite angular and harmonic cutoffs. Higher precision in the arithmetic does not resolve all discretization errors.

The 68 focused tests use unrestricted Poisson test vectors against the trace-subtracted input. Their residual column is the least singular value on the sampled centered domain. It has no rigorous lower-bound interpretation in the full space. A compressed quotient above one is detected in both stars. The strict continuum obstruction is proved independently by surface correction in Proposition 3.1.

The controls module checks the unit-strength zero translation, wrong signs, changed strength, and a symbolic centered root with exterior leakage. The weaker-attraction crossing uses the independently checked stellar inequalities in the paper. The synthetic multiplication operator has an actual square-integrable embedded eigenfunction. Deleting every embedded candidate, introducing trace leakage, or omitting the second Poisson test must each be detected. The integer reader rejects removed bins and enlarged response bounds. All tests run with Python optimization enabled.

## Evidence boundary

The shipped logs contain both Arb passes, the two sets of dyadic tables, aggregate outputs, controls and the original numerical diagnostics. The optional paper rebuild overwrites only this package's PDF and local scratch files. Recheck hashes before rebuilding on a different TeX installation. The manifest covers the source, paper, evidence, and pending local receipt. Scratch products and the manifest itself are outside its scope.

