# Author checks on the surface argument

13 December 2026. The proposed theorem has not had independent proof review. None of the scripts evolves a complete self-consistent perturbation.

## Analytical checks

* The signed lift uses two radial periods. The action is 2I + j. A single radial period would reverse the direction at a diameter. The condition on the Hessian comes from the effective potential at R, including the centrifugal term.
* The proof uses the [graph selector theorem of Paternain, Polterovich and Siburg](https://www.dpmms.cam.ac.uk/~gpp24/intlag.pdf) on smooth Hamiltonian images, with approximation on a compact tube. Only the differential inclusion almost everywhere is used. The inclusion of the zero section in the limiting image precedes the appeal to invariance of domain.
* The first moment gives a derivative of the limiting invariants. A general derivative of the limiting angles transverse to the zero section is not assumed. The graph used in §7 has bounded negative part at the quadratic scale. The exact characteristic circle integral controls its total signed radial pushforward. The Dini condition is used in Gronwall at zero. Mixed angular tests are necessary since a zero radial marginal alone permits anisotropic errors.
* In the weak cancellation argument, testing with a multiple of the incidence equation gives invariance in the tangent circle. The remaining exceptional radial measure grows quadratically at zero and is excluded by the fourth-power total variation bound. The sphere Jacobian in the last integral is essential. Strictness for the phase variable is checked on a small disk, without a uniform upper bound for the rescaled graph.
* The negative energy collar in §8 traps the support under the hypothesis being contradicted. The energy and mass correction in Corollary 2 uses the full nonlinear potential energy. It does not prove unconditional future trapping.

## Reproducible diagnostics

| Script | Observation | Control |
| --- | --- | --- |
| [sign](sign.py) | Subtracted derivative versus actual orbit limits at eight indices. The ratio aR² ranges from 0.90452 at k = 1.01 to 11.75496 at 3.45. | A universal positive sign and a half derivative are rejected. No numerical cutoff is certified. |
| [mass](mass.py) | Direct phase volume on five stars recovers the shell coefficient to within 8 × 10⁻⁷ after extrapolation. | Missing the cover factor leaves a ratio near 1/2. |
| [convex](convex.py) | Distorted sphere maps and circle mixtures give strict gaps. | Flipping the sign reverses a comparison. Omitting the Jacobian gives an error about 0.278. |
| [graph](graph.py) | Generating function examples with nonconstant volume. The nonradial integrated identity gives residuals below 10⁻¹⁸ at two orders. | Omitting volume gives about −6.97 × 10⁻⁵. Separate probes detect angular anisotropy and the exceptional radial power. |

The star routines use the pinned earlier stellar integrator. The first convex control requested an arbitrary separation above 0.3. The measured discrepancy 0.278 led to a control threshold of 0.1. An early trigonometric choice made the omitted weight invisible by parity, so the phase of that test changed. A pointwise outgoing momentum test for a general nonradial observable also failed, near 0.00077. The proof only requires the integrated identity. The shipped test integrates the general probe over momentum and uses a quadratic radial example for a separate fixed-momentum check.

The package checksums, three-pass warning check, extracted PDF text comparison and deterministic logs are handled by [reproduce.sh](reproduce.sh). The rendered pages were checked for layout.
