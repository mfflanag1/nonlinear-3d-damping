# Action shear and exact returns of stellar orbital planes

**16 December 2026 · Author arguments and interval checks, pending independent review.** [13-page manuscript](paper/main.pdf) · [source](paper/main.tex) · [audit notes](verify/AUDIT.md) · [re-entry](HANDOFF.md).

## What changed

The first two results in the [paper](paper/main.pdf#page=2) are analytic. They concern the nonlinear orbital-plane equation with the full polarized response of a Lane–Emden star, not the six-dimensional Vlasov evolution.

* For positive-width central patches carrying a specified quadrupole, simultaneous dilation of the two turns forces signed work on **every** time interval. The particle maps have action derivative at least proportional to elapsed time in supremum norm. No small phase-derivative hypothesis enters. Freezing the angular momentum would lose four fifths of the leading coefficient.
* An exact relative period would give an improper symmetry at its midpoint. A Baire-residual set of reversible smooth launches has no such symmetry at any positive time. In the polynomial family one can vary only the real order-six wave on **both** inner patches with both averages fixed. Explicit arbitrarily small label variations that are C¹ and nowhere C² on open subsets also exclude all exact relative periods in this family. This last class is a separate regularity statement.
* The [uniform test](paper/main.pdf#page=8) covers all initial populations in specified moment neighborhoods, with any allowed fine structure. At the largest radius $2\cdot10^{-5}$ it excludes every symmetry plane at every time in $(0,\pi/4]$. At radius $10^{-6}$ the interval goes through $\pi$, excluding relative periods through $2\pi$ in scaled time. The comparison allows $-1\le\theta\le2$, triple the earlier parameter length. The angular cutoff requested at launch and the admissible widths are existential. This part uses interval arithmetic.

## What the requested correction test found

The [adjoint](verify/check.log) includes the common self-consistent field variation in time. At the finite-radius seed, the contrast of two area measurements has instantaneous integrated cost 0.21558 at degree 12. The coupled adjoint costs 0.19491, or 0.015208 with just the first-patch sixth harmonic. See [equation (4)](../area_test/DECISION.md). The norms here are discrete normalized ones.

A nine-coefficient correction fits all nine training areas. [Off-grid errors](verify/fit.log) in the same field reach $3.34\cdot10^{-7}$ and interior phases still fail. The reflection error grows from 0.00116 to 0.00808. A [full terminal fit](verify/population.log) cuts the initial error by only about 0.13%. The [radial refinement](verify/refine.log) invalidated a much larger cost suggested by a coarse mesh. These computations give no certified finite-radius bound.

**Still open.** A specially chosen smooth launch could return exactly after a longer period. Approximate returns can occur without exact periods. Neither signed shear nor the generic conclusion decides convergence of the force. This packet does not give a single all-time physical star with recurrent force shape or a forward theorem on an open class.
