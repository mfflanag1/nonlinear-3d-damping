# Author checks and unresolved review risks

13 December 2026, Eastern time. These are author checks of a proposed proof. No external model or independent referee reviewed this construction. The independent central-limit report applies to a different pair of papers. The proof does not depend on their results.

## Analytic checkpoints

* The harmonic turning variable is squared radius, and l denotes squared angular momentum. The change of variables has dl = −2λ dλ at fixed energy. The lower Green flux is positive for the chosen minus sign. The logarithmic term from the angular weight cancels the derivative of log λ in the equation away from zero. The only nonzero lift lives in a collar separated from λ = 0.
* The isotropic correction is confined by the increasing map Y and its energy cap. Its negative part lives where the lower ellipsoid is uniformly positive for the chosen geometry. The dipole has a separate positive reserve by compact inclusion. Those constants can degenerate as R decreases. First choose geometry, then the potential amplitude, then the translation amplitude. The proof needs no uniform inverse bound on the last two choices.
* The background difference is constant on the two compact translated supports in the small-translation gap calculation. Each compact force integrates to zero. The mixed term vanishes exactly. The global lower bound used for every fixed example also follows by barycenter and compactness without the expansion.
* With a single narrow angular cutoff the squared derivative integral fails to tend to zero. Averaging yields a log convolution with L¹ kernel. At E of order R² the remaining confined contribution costs O(R⁻²/N) in squared H¹. The coarea factor is bounded by concavity even when the roots coalesce. The trace at v-perpendicular = 0 obstructs Lorentz L²,¹ convergence.
* For the outer derivative bounds one divides only by the high-energy integral D₀, uniformly separated from zero. The angular law has a hole, so no derivative divided by the law is used. The Hessian of the force is recovered from the density gradient. A shrinking velocity shell at the upper cutoff is harmless for k > 1.
* The force and density can be very close to stellar even though fast particles are missing on radial trajectories. This is the central limitation. Smallness of the conserved mass and energy difference by itself would give no phase supremum bound.

## Recomputable tests

| File | Independent quantity sampled | Control |
|---|---|---|
| [lift.py](lift.py) | Rectangular physical radial-velocity and transverse-energy quadrature of the harmonic lift, then a translated dipole | Omitting the angular logarithm or the displacement inside the dot product |
| [center.py](center.py) | Speed integral of the Abel correction from a separately interpolated residual, radial mass and finite differences of the material derivative | Halved coefficient and unshifted velocity |
| [star.py](star.py) | Two polytropic indices, confined density in two velocity charts, outer angular reconstruction, continuation of the spherical Poisson equation through the cutoff | Replacing the fractional derivative by the raw residual |
| [cost.py](cost.py) | Numerical angular derivatives after averaging and inversion at one energy, across six log widths | One shrinking width |
| [gap.py](gap.py) | All-space force quadrature and shift optimization for aligned radial components including a Newton exterior | Freezing the frame |

The lift profile has a finite-order smooth join sufficient for the quadrature. The center test uses a polynomial invariant and an interior test potential. The star test uses three resolvable widths, a smooth finite-order approximation to the cutoff shapes, and sets the tiny bridge to zero. It checks neither connectedness nor exactness at an exponentially small radius. The small observed overshoot of the multiplier above one is allowed. The cost model uses a logistic transition. The gap test uses a uniform ball with a sharp outer edge and a compact polynomial perturbation. Its reduction to aligned centers tests the leading coefficient, while the proof controls the full group. There is no simulation of the full nonlinear flow and no inference from finite samples to infinite time.

During development the first star run stopped at a Python unpacking typo, repaired before any values were produced. An initial test radius of 0.47 for the gap gave a 1.17 percent frozen-frame discrepancy, below the two percent control threshold. Changing the test radius to 0.65 raised the signal to about 3.1 percent with nonnegative total density. The analytic coefficient and acceptance thresholds were unchanged.

## Reproduction and review

Run `sh verify/reproduce.sh` in the parent of this file. The script checks pins before and after, regenerates each log byte for byte, builds three times without shell escape, rejects warnings and compares extracted PDF text. The project machine toolchain is used by default. All work is in fresh scratch. The source manifest includes the campaign statement as provenance. Independent re-derivation, especially at the interface of the two angular inversions, is still required.
