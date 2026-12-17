# Referee guide

This standalone version presents four results for a fixed compact isotropic Lane–Emden equilibrium without a central point mass. The kinetic exponent is $k$, the Lane–Emden index is $n=k+3/2$, the angular momentum magnitude is $j$, and $L=j^2$. The frequency labeled azimuthal uses the full angle swept in a radial period. Figure 1 subtracts half the radial frequency only to display the boundary geometry.

## Review priorities

1. **Period derivative, Section 3.** Check the factorization at simple turning points, the distributional integration by parts in (9), and the limit as the two radii coincide. Both turning points move when energy varies.
2. **Apsidal derivative, Section 4.** The sign of the comparison polynomial is needed at zeros of the crossing function. Check the reduction from (13) through (17), the quartic contact and the subtraction at the radial edge. The proof does not assume the sign of the period derivative in squared angular momentum.
3. **Vacuum and circular boundaries, Sections 5–7.** Check the global inverse by following a fixed apsidal angle, the strict endpoint curvature, and the derivative order chosen in (23). For the two integer indices the width test is exact modulo seven. The reversal range in Theorem 2 is sufficient, with no assertion about the first transition.
4. **Response, Section 8.** Check the per-order normalization in (25), both measures in (26), and the passage from a quadratic tube width to a linear length bound. At a circular crossing the density can jump. It is the length estimate that controls the line integral. The radial and vacuum weights vanish.
5. **New quantitative details.** Please check the explicit modulus from (29) through (31). In particular the radial cutoff in angular momentum gives a dual norm exponent of $1/36$. Interpolation with (28) and control of the Cauchy integral leave one quarter of $\min(1/36,k-1)$ for the final bound. The exponent is not asserted to be optimal.

## Scope of prior review

An independent computational and mathematical check of an earlier project draft covered the core geometry, sign reversal, stationary values and high-degree trace estimate. It reported no counterexample in that scope. It identified a sketch in the regularity proof. The present version gives the cutoff powers, line comparison, boundary transform and degree summation explicitly. The revised proof, figure and standalone presentation await fresh review. This is an AI-assisted preprint. No formal verification or journal peer review is claimed.

The previous draft also discussed a nonlinear application built on multiple separate manuscripts. None of that application is asserted or needed here. In particular the arguments in this paper do not require asymptotic visits or scattering at either time end.

## Diagnostics

| Script in verify/ | Check | Contrast or control |
| --- | --- | --- |
| comparison.py | Exact fixed-energy derivatives and substitution at a crossing | Endpoint factorization and discriminant |
| barriers.py | Exact differential barriers, curvature, inverse jet and reversal range | Rational Taylor tail bounds and the limiting polynomial at $n=4$ |
| width.py | Integer-index inverse series and coprimality | Missing radius scale violates the boundary slope |
| orbits.py | 63 derivative matrices from Cartesian trajectories on seven stars | Reverse the mixed-derivative sign |
| energy.py | 28 independent period-derivative quadratures | Drop the positive square |
| abel_angles.py | 42 angles from inverse branches and trajectories | Substitute an affine map for the fractional linear map |
| surface_jet.py | Seven noninteger inverse jets, including the logarithmic cases | Remove the density at the same expansion point |
| slicing.py | Static response versus phase-space integration and circular contact | Remove the angular momentum factor or the tangent tilt |
| boundary.py | Exact power ledger, a local model for line integration, and Cauchy boundary values | A jump instead of a square-root edge gives logarithmic growth |
| figure.py | Regenerate Figure 1 from the equilibrium, radial quadrature and trajectories | Compare every embedded coordinate and check slope ordering |

The numerical scripts share a Lane–Emden solver in stellar.py. The boundary model illustrates the loss of regularity and does not simulate the full stellar response. Algebraic substitutions, trajectory tests and numerical examples support review of different steps. They do not establish an all-index theorem.
