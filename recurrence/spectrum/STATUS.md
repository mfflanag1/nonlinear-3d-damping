# Which force oscillations survive in a shrinking stellar core?

14 December 2026 · [Manuscript](paper/main.pdf) · [LaTeX](paper/main.tex) · [Proof review guide](HANDOFF.md) · [Author checks](verify/AUDIT.md)

**The fixed-support phase C¹ forward question remains open.** This is a proposed obstruction to a class of recurrent solutions, with a matching construction for the approximation problem. It concerns any fixed isotropic Lane–Emden star with 1 < k < 7/2 in three dimensions, without a point mass. Independent proof review is pending.

## Strongest consequence for recurrence

**Theorem 14 and Corollary 15, pp. 16–19.** Let δ be the initial phase C¹ error and A the rms spatial L² force error from the stellar field over a period P. For a family of periodic forces with common compact initial phase support, suppose δ tends to zero, δ^(9/2) ≤ C A, A/δ → 0 and P ≤ C (δ/A)^(3/7). The period need only be a period of the force.

Set r₀ = (A/δ)^(2/7). Inside every fixed multiple of r₀ the time average of the spatial L² distance to the period mean is o(A). If two sets occupying at least a fraction ε of the period have force shapes separated across them by at least εA, the rms norm of the changing field **outside** each such ball, divided by A, has lower limit at least ε√(ε/2). This applies even when the separation test allows a fresh translation and rotation at every comparison.

There is no assumed spatial profile, density derivative bound, torque bound or temporal regularity estimate. The result permits changes on the scale of the whole star and sparse excursions. The proof first treats nonperiodic solutions on a finite window and then chooses the window from the size and period of a putative recurring force.

## What is excluded

Let b tend to zero. Observe a core of radius b through time T = b^(−3/2). The field scale is b³, so the global spatial L² scale is σ = b^(9/2). Suppose initial supports lie in a common compact phase box, initial phase C¹ distance δ tends to zero, and the rms spatial L² deviation from the stellar force is O(σ). No symmetry, pointwise force envelope, torque decay, potential time derivative or future confinement is needed for Theorems 1 and 9.

* **Theorem 1.** Subtract the time mean projected onto gradients of even potentials. In the scaled core every fixed spatial reading loses its coherent temporal signal uniformly over physical frequencies through C b^(−1/2). A growing set of frequencies also loses its total squared reading subject to (5). In particular δ = o(b^(1/4)) suffices for the entire band of order b on interior windows.
* **Theorem 9.** If δ = o(√b), the mean absolute deviation of each reading goes to zero. This remains true for arbitrary changes of the spatial test in a compact family. A sequence of different test functions can follow an irregularly rotating disturbance. The result needs no prescribed time waveform.
* **Corollaries 12 and 13.** A window can start at any time the phase smallness and support conditions hold. Two sets occupying fractions at least ε with force shapes separated across the sets by εσ, even after rigid alignment, require a normalized rms tail of at least ε√(ε/2) in the sum in (34). For each fixed R and N this tests the changing field outside radius Rb and at spatial frequencies above N/b. The static mean is removed. If the changing field stays tight in the rescaled position, its rms density fluctuation divided by b^(7/2) must diverge. Compact scaled field histories cannot exhibit these visits.

* **Theorem 14.** At δ = O(b) the mean absolute convergence holds for the full spatial L² norm on each scaled ball. Fine structure inside the core cannot account for the required force separation. The exterior term alone must supply the full lower bound in (36). The proof controls the part of the density with no direct spatial compactness by using its dilation in time and position. The same result holds at every smaller amplitude mb under δ = O(m/b) and rms error O(m b^(5/2)).

## The attainable bound

For a continuous family of periodic profiles with a clock and slowly changing envelope, Theorem 2 computes the best scaled mean square error. In a fixed frame only the static mean projected onto gradients of even potentials can be matched at leading order. For a unit spatial field times cos(bt), the least limiting scaled rms error is 1/√2.

Corollary 10 handles arbitrary measurable time histories in a compact profile family with δ = o(√b), allowing translations and rotations at every observation. It assumes the stellar mass, zero center and momentum and a common spatial support bound through observation. The optimum is the distance to a single static gradient of an even potential after optimizing the rotation at each time. The construction preserves mass, energy, center, momentum and spin and keeps the positive phase set connected. The common support bound for the constructed data runs through observation. The construction does not prescribe the entire distribution of phase values.

Proposition 11 treats every smaller amplitude mb with 0 < m ≤ b². For the strong result the phase conditions are δ = o(√b) and δ b^(7/4)/m → 0. Both hold, for example, for δ = O(m/b). The field budget must scale down to O(m b^(5/2)).

## What is left of Rung 7

Confinement does not supply small phase derivatives at late restart times, the field budget or spatial concentration of the time-varying field. There can also be sparse visits with negligible time fraction, changes on the scale of the whole star, and evolution much slower than the window. An arbitrarily long finite observation on each of a sequence of different data cannot prove convergence or nonconvergence for one fixed orbit. A solution of the original problem must still either select one equilibrium force shape for an open class or construct arbitrarily small data with a common compact bound for all time and a fixed positive gap at infinitely many times for each datum.

The separate periodic construction uses radii diverging across the family. The separate confined interior construction lacks small phase C¹ distance. No new example here satisfies both properties. There is no claim of priority, publication readiness or independent certification.
