# Author checks · 14 December 2026

[Source](../paper/main.tex) · [Proof review map](../HANDOFF.md) · [Input map](../DEPENDENCIES.md)

These are local checks of a proposed proof. They give no independent referee verdict. No computation certifies the exponential radii, estimates an optimal decay exponent or integrates a nonlinear star out to infinite time.

## Numerical and algebraic checks

Each row links to the runnable calculation and its reference output. The tests include controls that would fail under a specific change in the calculation.

| Test | What is checked | Control |
|---|---|---|
| [Frequencies](frequencies.py) · [log](frequencies.log) | Inverse-action derivative by fixed-energy differences against angle advances by time quadrature on three Lane–Emden potentials. Apocenters up to 20,000 stellar radii | Doubling the derivative and using a full Kepler revolution for the azimuth fail |
| [Double turn](doubleturn.py) · [log](doubleturn.log) | Logarithmic growth on both sides of a coincident pair of turns in a stellar exterior | Removing the second weight loses the logarithm |
| [Area formula](area.py) · [log](area.log) | A prescribed nonautonomous stellar well, 65,536 sampled labels, two paths and a boundary integral. The corrected error is about 0.000021 | The bare mechanical action difference misses by more than 0.002 |
| [Selector](selector.py) · [log](selector.log) | 33,720 candidate positions of a distinguished point in a model with small-action sign reversal | A low rank really has a negative signed integral |
| [Two weights](gaps.py) · [log](gaps.log) | Discrete ranks with holes, permutations across the dividing rank and unbound cells. Direct pair sums against independent layer integrals | Omitting the inversion term or the occupied term fails |
| [Fixed-area derivative](endpoint.py) · [log](endpoint.log) | Evolve a boundary polygon in a stellar potential. Compare finite differences against angular work and two endpoint integrals | Absence and doubling of the correction both give errors about 0.00065 against 1.3e-8 with the factor one half |
| [Columns](columns.py) · [log](columns.log) | Differences of inverse energies on a fixed area annulus against separate angular time integrals | A nonconstant fraction has residual above 0.001 |
| [Core scale](scaling.py) · [log](scaling.log) | Integrate the velocity density, compute mass, reconstruct the field and use radial quadrature for the gravitational energy at three indices. Check the initial energy shift and the predicted scale | Taking a square root in place of a cube root fails |
| [Moving strip](strips.py) · [log](strips.log) | The integrated derivative of a regularized reciprocal and a freely transported packet with varying width | The pointwise derivative loses a power of velocity width |
| [Abel modulus](abel.py) · [log](abel.log) | Direct integral and closed expression for a half-Hölder cusp under Abel integration | The difference quotient grows logarithmically, ruling out a general Lipschitz shortcut |
| [Two-time kernel](kernel.py) · [log](kernel.log) | Integrate the trajectory and variational equation in a prescribed time-dependent stellar well. Intersect the transported curve with a fixed observation radius on two grids. Test terminal signs and the signed inverse Jacobian | Taking absolute values leaves a large kernel as the number of intersections increases from 10 to 40 |
| [Powers](powers.py) · [log](powers.log) | Exact rational exponent comparisons at both momentum ends, in distance improvement and for growing blocks | Weaker central and strip powers lose the claimed estimate. At the endpoint the dyadic series test fails |

[star.py](star.py) solves Lane–Emden in central enthalpy units. All stellar tests are floating point. The test fields in the area, endpoint and kernel checks are prescribed. The kernel diagnostic tests a mechanism for finite times and uses no claim that the imposed forcing meets the small block hypothesis. The discrete and Abel examples check algebra or sharpness of component bounds only.

## Development corrections

* The first polygon trial with final time 2.6 lost the convexity required by the numerical vertical-fiber quadrature. The shipped test stops at 1.4 and verifies strict polygon convexity. The proof uses simple connectivity and does not impose convexity.
* A first two-weight control left every low rank below every high rank. The omitted term for the second weight was then identically zero. The test now swaps three ranks across the cutoff and rejects the omission. The threshold for the wrong formulas is 1e-6 against a correct integral tolerance of 3e-14.
* The first exponent script counted the length factor in the path comparison twice. The final computation multiplies the integrated force error once by the propagator bound. Its signed primitive target is minus two.
* The analytical estimate keeps a loss at small angular momentum and another near the maximum angular momentum. The exponent 9/8 for the excess-energy error is intentionally below the limiting powers of these bounds. The proof of the exponential profile under the stronger hypothesis uses the separate estimate of Lemma 14.
* The first signed work calculation used coarser cutoffs. The proof in §12 integrates the reciprocal derivative over velocity, cuts on the product of the speeds and uses a logarithmic modulus. The quoted power depends on all three steps. No optimality is asserted.

## Reproduction and limitations

Run [reproduce.sh](reproduce.sh) with sh from the manuscript directory. The strict runner checks [the package pins](../PACKAGE.sha256), [the verification pins](SHA256SUMS) and [the input pins](inputs.sha256), compares all twelve logs byte for byte with warnings treated as errors, and rebuilds all three papers in scratch directories with three pdfLaTeX passes. It rejects final-pass warnings and box errors and compares layout-preserving PDF text. The PDF itself has a recorded SHA-256 for integrity. A rebuild may change PDF metadata. The checks cover neither correctness of the proofs nor other project manuscripts. The most consequential outstanding work is independent review of Lemmas 8, 12–15 and the position dichotomy, then the forward behavior of an actual compact perturbation.
