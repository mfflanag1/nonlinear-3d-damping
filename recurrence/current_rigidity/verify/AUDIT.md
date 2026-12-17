# Author checks and proof risks

14 December 2026 · No independent audit of this manuscript has been completed.

[Paper](../paper/main.pdf) · [Claims and limits](../STATUS.md) · [Proof review guide](../HANDOFF.md) · [Reproduction](reproduce.sh)

## Analytical checks

* The angular momentum parameter is the modulus, not its square. The radial plane has area \(2\pi I\) below action \(I\), and phase volume integrated over angles is \(16\pi^3j\,dj\,dI\). The two velocity signs subtract at observation of the current. The zero Fourier coefficient therefore drops out.
* In the frequency coordinate the average derivative of the time-varying potential must be included. A fixed cutoff multiplies the whole transport identity. Differentiating that cutoff inside the source would introduce an extra term.
* The mixed Sobolev indices give \(s>1/2\), \(s/p+b<1\), \(s+b<3/4\), \(p-1/2<1/8\) and \(s+1/8<h<1/2+b\). The circular cost integrates as \(a^{-h}\,da\). Failure of the sine cancellation at a turn would invalidate the observation estimate. The advanced identity is taken after the forward estimate gives time integrability and before summing all labels.
* In the material-circle argument the area comparison holds only while the material curve winds around the instantaneous minimum. First exit is considered in a larger annulus. The non-atomic height is selected strictly between two putative limits.
* The energy difference alone does not force the convex distance from the star to vanish. The perturbed field contributes with a negative sign. The zero-band conclusion of Corollary 12 uses the strict sorted Hamiltonian comparison in Lemma 9. In the Stieltjes comparison the factor \(j\) controls the possible \(1/r\) loss and the variance vanishes at a circular atom.
* Theorem 10 only needs to rule out an angle-dependent limiting law supported on circles with zero radial twist. It does not assert strict twist of every nearby potential. The \(C^2\) response estimate follows after the first localization and sorting. The scaled root derivative uses the difference of the implicit equations with the reference derivative factored out.
* In Corollary 12 the weak phase limit argument is avoided by strong integral compactness at the visits. The circle subsequence may depend on both actions. No claim is made at the endpoint of merely bounded total variation.
* In (35) the good-time window is \(2TL_0/(N_D-L_0)\). The integral of squared error over this window plus its length times the initial squared error is at least a constant times its length to power \(-9\). Integration over good starts gives the eleventh power. A time-dependent target beyond rigid motions is excluded.

## Computation with failing controls

These diagnostics test specific steps. They are not certificates of the infinite-time assertions.

| Program and log | Experiment |
|---|---|
| [radialclock](radialclock.py) · [log](radialclock.log) | Perturbed Cartesian orbits versus fixed-phase angle and frequency derivatives on three stellar indices and exterior Kepler paths. Scaled errors below \(1.8\times10^{-7}\). Omitting the mean derivative or reversing the angular term fails. |
| [radialform](radialform.py) · [log](radialform.log) | Shoot the energy to keep radial area fixed, then second-difference the filled energy. All ten projected variances agree to relative error below \(8\times10^{-8}\). Uncentered second moments fail. The step law tests one Stieltjes layer. |
| [turngain](turngain.py) · [log](turngain.log) | The observed quadratic and deliberately quartic turning slopes are 0.500001 and 0.248143. An unsigned extension fails the same fractional norm refinement check. |
| [dualtime](dualtime.py) · [log](dualtime.log) | Direct pole integrals versus transformed Gaussian packets for both time directions. A reversed phase fails. The discontinuous control loses cancellation. |
| [areatest](areatest.py) · [log](areatest.log) | Advect a loop in a prescribed varying stellar potential, independently solve for the instantaneous equal-area loop and test crossing. The largest recorded area error is \(5.9\times10^{-5}\). A contracted loop misses. |
| [twistidentity](twistidentity.py) · [log](twistidentity.log) | Symbolic radial differentiation and Lane–Emden sign tests through index 3.45. Dropping the radial derivative term loses the sign. |
| [endpoints](endpoints.py) · [log](endpoints.log) | Integrate a localized action kick in both orientations and compare distinct phase labels. Interchanging the weights fails. A clock with a genuine plateau defeats phase separation. |
| [bandturn](bandturn.py) · [log](bandturn.log) | Radial Jacobi equations for sixteen near-circle tests with fixed and shrinking radii. A force correction of size \(4h^5\) on scale \(h\) gives relative derivative errors below 0.001. A \(4h^3\) control gives errors above 0.19. |
| [pulsecheck](pulsecheck.py) · [log](pulsecheck.log) | Reconstruct auxiliary pulses by radial mass integration, check weighted errors and compute the period-averaged squared norm. The eleventh-power normalization stays constant while the tenth-power control decays. This is a test of the comparison estimate only. |

## Development record

The first orbit code used matrix multiplication on an incompatible list. It was corrected before recording results. The Jacobi control was first required to differ by more than 20 percent. One central sequence approached 19.7 percent. The final test applies the same 2.5 percent tolerance to the perturbed and control derivatives, with all ratios logged. An initial absolute quadrature tolerance at zero total pulse mass triggered a roundoff warning. The final tolerance scales with the integration volume. The endpoint plateau control uses distinct labels. The proof and tests leave the constants for a given nonlinear solution unevaluated.

Use a clean copy to reproduce. The script checks SHA-256 manifests, compares nine logs byte for byte, rebuilds in a separate scratch directory with warnings treated as errors, compares extracted PDF text and verifies the pins again. Package integrity covers source, documentation, diagnostics and manuscript. Different numerical libraries and TeX versions can change last digits or page breaks.
