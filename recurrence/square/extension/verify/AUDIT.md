# Author audit · Forward XXIII

13 December 2026 · Pending independent review

The input root is [XXII](../../PACKAGE.sha256), whose manifest also pins XXI and the response to the XVI–XVII audit through its input list. The audit at the historical tag gives no independent certification of these proofs. New work is in an additive subdirectory. Scratch is confined to recurrence/work/square/extension.

## Proof checks

1. **Time ordering.** In Proposition 3 the free inputs are paired on the whole invariant phase band. Their symbols are real multiples of a common imaginary factor, including channels where the work multiplier is zero. The symmetry is used on the full free triangle only. Every true/free rectangular difference uses a common parent entry for both factors. The true field never differentiates the frequency cutoff. Below length \(\delta\) the error includes \(\delta h_I\) and the stopping length is \(\delta^2\).
2. **Angular tail.** Only the \(wq\) term needs truncation. The small fraction of equatorial orders gives the extra half power of \(N\). It is essential that the streaming band contains all planes. The bound uses two angular derivatives of the potential. With \(N\) of order \(\delta^{-3/10}\), the cost \(\varepsilon N\) vanishes. The weighted phase remainder has power \(5/4+23/30=2+1/60\) before logarithms. This improvement assumes \(\sigma\le K\delta^{1/4}\).
3. **Surface and center.** The convex remainder applies to the transported isotropic population and the weight includes \(d\) through the moving cutoff. The derivative acts on the phase test before weighting. The comparison (4) uses energy translation at fixed turn ratio with a Jacobian comparable on both sides. Its denominator argument applies only to bounded physical frequencies and finitely many harmonics. Infinite tails are handled separately by (7). In Lemma 4 the Hermitian matrix depends on the angular momentum vector, avoiding a derivative of its direction. The estimate uses all \(2l+1\) components with the same radial profile, then finite-degree orthogonality.
4. **Maximum.** The adjoint estimate comes from [XXI Lemma 10](../../../fast/paper/main.tex) on the full occupied set using [XXII (22)](../../paper/main.tex) on the inner arc. The added derivative in (6) costs a further inverse power of height. The change of measure \(dx=\delta\,d\eta\) gives the derivative cost \(\delta^{-2}\). Uniformity in test and degree is unnecessary by spatial precompactness. Only the low pass calls on (V).
5. **Divided rows.** Lemma 5 uses Poisson regularity inside the collar and finite spherical degree. At small \(j\) one must allow the extra matrix orders in differentiating the inverse. Their common diameter value is regular by hypothesis. Away from the diameter the unused orders are removed by differentiating the actual projections. The extension of a zero trace past the vacuum costs \(O(d)\), affordable since \(d=O(y)\). The derivative estimate after division gives a vanishing residual at the unshifted level only. The Hermitian finite forms locate possible shifts. The stronger order-zero result uses reflection of the entire streaming operator. Merely finding a zero generalized eigenvalue would not suffice.

## Diagnostics

Run `sh verify/reproduce.sh` from the extension directory. It pins both ends of the inherited check, compares 47 inherited and four new logs bytewise and rebuilds the ten-page manuscript in a new scratch directory. The build rejects warnings and bad boxes and compares extracted layout text to the packaged PDF. Rendered pages were inspected separately.

| Test | Independent comparison and failure control |
| --- | --- |
| [rotation](rotation.log) | The degree-two Cartesian matrix derivative agrees with finite differences of direct rotation quadrature through zero angular momentum. Reversing the derivative sign fails. |
| [tail](tail.log) | A direct azimuthal FFT and inclination quadrature reproduce the small equatorial fraction. Exact rational arithmetic gives the margin \(1/60\), which becomes negative without the angular gain. |
| [shifts](shifts.log) | A continuum model has a two-dimensional embedded kernel. Direct Cauchy integration at height \(\varepsilon^3\) tests both predicted shifts. The opposite streaming sign fails. |
| [collar](collar.log) | Six near-vacuum orbit families with two Lane–Emden indices compare energy translations by \(3d\) against a wider shift. The wide shift loses frequency comparison. The stellar potential routine is inherited from XXI. |

These are checks of formulas and scale bookkeeping. They do not realize a nonlinear excursion, certify a spectral exclusion for a particular star or audit the inherited proofs.
