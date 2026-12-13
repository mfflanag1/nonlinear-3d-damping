# Internal audit of supplement VII

12 December 2026

The compact-band result has a conventional analytic proof building on the central range theorem and the crossing argument. The checks below are numerical diagnostics. No external referee or model has reviewed this supplement.

## Checks on the argument

1. **Two different domains.** The initial chord arc is inside the occupied annulus. Large absolute longitude keeps the same branch from that arc up to the surface by the small-inner-turn derivative of the apsidal angle. Negative binding energy is allowed on this continued identity alone. It never enters the physical chart construction.
2. **Uniformity.** The interval of inner turns is chosen using strict positivity of the radial apsidal correction up to the surface. The annulus is fixed before the frequency. The longitude cutoff needed for continuation can depend on the frequency. Tests at one point have analytic representatives by supplement V.
3. **Surface continuation.** The potential extends on the inner half disk. Convexity keeps the time integral segments inside its domain. The second Abel integration uses an initial cut and a separated lower segment to avoid assuming that the test already extends to the surface. Volterra estimates are needed only on compact subsets of the half disk.
4. **Arithmetic selection.** The apsidal numerator is even and the denominator is odd and coprime to it. Both parities then give progressions. The step of the Fourier index is the numerator of the apsidal ratio. The finitely many omitted coefficients give a trigonometric polynomial which need not be zero.
5. **Angular continuation.** The ODE for squared radius has uniformly negative second derivative near the outer turn in the sense of its real part. The bound in the horizontal direction isolates the two possible singular points. Neighboring translates need no uniform separation in the denominator of the rational pair. For each chord only finitely many translates occur. The reflected ratio removes all zeros of the spatial test meromorphically before taking a logarithmic derivative.
6. **Zero frequency.** A comparison of two imaginary angular coordinates replaces the time-phase argument. A holomorphic change of coordinate preserves the first fractional coefficient divided by the linear one. The two selected chords have different values of the negative radial polynomial at the surface. The only surviving test is the reciprocal squared radius.
7. **Finite cutoff.** At nonzero frequency finitely many columns span a finite residual system. At zero the conjugate difference is zero as a spatial column, with nonzero pairing of its derivative against the missing row. A residual derivative term acting on the zero column therefore contributes nothing. The actual chart combination is smooth for a compatible target. Compactness applies to the prescribed band separately for each parity.
8. **Scope.** The paper does not take an unbounded union while retaining one degree. It makes no claim of an explicit cutoff or a counterexample from bounded spectra.

## Numerical checks

The shared [model](model.py) solves the normalized Lane–Emden equation at \(N=2.75\). Direct evaluation of neighboring divided differences uses a midpoint derivative when appropriate. An initial prototype attempted a dense ODE evaluation on an empty array. The final code explicitly skips that empty branch.

* [branches](branches.log) follows four resonant graphs of two parities from positive binding energy to the same unoccupied chord. The smallest sampled Jacobians are positive. This does not certify a continuum of points.
* [projection](projection.log) compares a root-of-unity filter in physical azimuth with an integration using the arcsine coordinate between turns. The test spatial function is 1. Its selected Fourier coefficients are nonzero. The calculation tests the exact normalization without assuming annihilation.
* [moment](moment.log) compares direct sine-identity quadratures with finite differences using opposite labels. Four choices include both parities.
* [fractional](fractional.log) evolves the residual after removing the homogeneous stellar solution before subtraction can lose precision. The two final ratios have relative errors below 0.00003 against their predicted coefficients.

All four logs reproduced byte for byte under Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3 and SymPy 1.14.0, with warnings as errors. The final three-pass build gave 10 pages, no warnings or box diagnostics and identical extracted text. The rendered page overview was inspected.

