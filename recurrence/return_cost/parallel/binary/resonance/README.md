# Isolating a single impact among moving stellar cores

[Standalone 11-page manuscript](main.pdf) · [Proof source](main.tex) · [Verification log](check.log) · 16 December 2026

## Main result

This is the strongest result of the local patching branch. The phase law can vary freely in the exterior, and the actual motion need not preserve any plane. Compare initial phase values with the Lane–Emden star only on one incoming band on a fixed sphere. Uniform closeness suffices. Consider smooth potentials with a spherical background approaching the stellar one in spatial C², plus finitely many compact local changes on commensurable harmonic paths in the shrinking core. Their balls can overlap or nest. Profiles can change sign arbitrarily often up to the edge and can have finite analytic angular and time expansions. The field farther inside the outermost radius can also be prescribed arbitrarily with a strict radial margin.

If the phase trajectory is relatively compact in C¹, then the following conditions are necessary.

* At least one outermost center describes a circle. Every outermost circle has the same directed angular velocity Ω. This excludes two equally far-reaching circles with different axes, senses of rotation or speeds, and excludes a family in which all outermost orbits are proper ellipses or lines.
* For outer radius b, the product b|Ω| is bounded by a constant times the initial uniform error. Also |Ω| is bounded by a constant times the initial spatial derivative error tangent to the comparison sphere at fixed velocity. In particular a fixed nonzero harmonic speed is incompatible with arbitrarily good initial phase-C¹ approximation, including configurations with many overlapping changes.
* On the unperturbed grazing surface in a smaller interior energy band, the phase trace and its full first derivatives agree with one scalar function of the Jacobi energy.

These conclusions apply to a periodic phase law of any period. If a stated necessary condition fails, means of the C¹,γ norms for every γ in (0,1] diverge on all long windows. The proof does not assume self-consistency. A periodic force with deteriorating phase regularity remains outside the exclusion. No gap for a single recurrent star is constructed. No direct conclusion on a hidden center follows from the common angular velocity of outer circles.

## Proof checks

1. The spherical twist comparison and use of phase averages build on [the planar single-center argument](../../edge/rotor.tex). The required proofs are included. On an unaffected torus a sequence of bounded C¹ snapshots already forces constant angular data. Stroboscopic averages yield a periodic invariant locally near each closed test orbit. Only a finite-time continuation is used to extend the limit from one phase.
2. First prescribe a rational advance of a linear combination of pericenter angle and time. The corresponding family consists of finitely many parallel circles. Slide those circles up to first impact. A second rational choice closes the orbit through the touching phase and avoids all other exact impacts. For each fixed datum and each fixed closed orbit, the margin at the other passages can be arbitrarily small. Penetration goes to zero before changing the orbit.
3. The free return shear on a closed grazing orbit makes both phase derivatives of the invariant vanish. A single signed Abel normalization then tests energy and all three components of angular momentum. The actual trajectory is used in the kernel, including on the penetrating side. No comparison of a flat profile with its absolute derivative is needed.
4. At a circular impact two nearby rational angular slopes provide independent torque directions. Their two constraints imply a common Jacobi gradient in the plane of the test normal and the rotation axis. Comparing two axes and integrating along meridians yields the uniform error test. At an elliptic impact two large angular slopes instead make both the energy derivative and radial momentum derivative vanish. The quadratic minimization orders ties by radial curvature, signed tangential speed and radius, with an odd denominator excluding the antipode.
5. A stationary center at the origin is outside the nonzero harmonic path hypothesis. The [companion collar manuscript](../collar/main.pdf) includes a separate rotating-pattern test there. The new resonance argument needs no premise or numerical input from that manuscript.

## Reproduction

Run from the project root with a single low-priority worker.

    nice -n 10 sh recurrence/return_cost/parallel/binary/resonance/reproduce.sh

The [script](reproduce.sh) writes auxiliary files in the matching scratch directory and refreshes the PDF and verification log after a warning-free build. The [diagnostics](check.py) test rational phase grids, a duplicate-contact control, the tilted-plane differential and torque identities, projected-radius and overlap formulas, signed Abel cancellation, and the two-speed tests. They check formulas and no mathematical conclusion relies on them.
