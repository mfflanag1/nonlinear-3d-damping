# One compact star with a genuinely periodic field

13 December 2026, Eastern time · Proposed proof with author checks · Independent review pending

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Diagnostic scope](verify/AUDIT.md) · [Review guide](HANDOFF.md)

**Theorem 1 gives a negative answer to the forward question in the specified phase topology.** For each compact isotropic Lane–Emden star, 1 < k < 7/2, the proposed proof supplies arbitrarily close smooth nonnegative initial data. Each datum yields a global periodic classical solution. The field at one phase has strictly positive global spatial L² distance from the field at a quarter-period later, even after arbitrary independent translations and rotations. The same distance recurs forever for that one solution. The gap shrinks across the sequence.

The comparison is uniform in time in phase H¹, every fixed finite phase Lᵖ and spatial force C². Proposition 5 strengthens the phase gradient estimate to Lorentz L²,ᑫ for each q > 1. The support bound is common to the sequence and to all times. Each state has one connected open positive set in phase space with connected nonempty velocity sections. The occupied spatial ball is fixed along an orbit. The stellar mass and energy are exact, and first spatial moment, momentum and spin all vanish. Each density snapshot has an axis. No axis persists over time, and the phase distribution has trivial rotational stabilizer.

**The uniform norm question remains open.** Smoothness of each constructed datum is different from convergence in smooth norms. Here the distribution takes values of order R⁻³ or larger on a shrinking set of very small angular momentum. Fast radial particles are absent from the center. There is no smallness in phase C⁰, C¹, or gradient Lorentz L²,¹. No claim is made about generic data, equimeasurability with the star, an open set of nonconvergent solutions, oscillation stability, or decay rates for a separate regularity class.

## How it works

1. Build a stationary star with a small harmonic core. Only particles confined to this core can reach a much smaller central ball. Averaging angular cutoffs over a long interval of log radii makes the squared derivative cost small.
2. Give that population an exactly compensated potential change of mass zero. Translate it along an ellipse. The potential change follows, but so would the much larger unperturbed density.
3. Lemma 2 restores the displaced background using a signed harmonic distribution on almost circular orbits. It avoids the moving force and lives inside a compact region of strict positivity. Taking the displacement small preserves pointwise positivity of the sum. Everything solves the same transport equation.
4. The exterior remains fixed. The barycenter pins the translation in any exact match. Unequal radial offsets of the compact force witness inequivalence. The proof also computes the leading gap after optimizing the frame.

The argument is self-contained given the reference star. It uses no estimate from the forward recurrence chain, no numerical certification, and no assumption on apsidal angles or the spectrum. The [separate external review](../independent_audit_center_20261213/REVIEW.md) concerns only the previous central limit papers. It does not cover this manuscript.

From this directory run `sh verify/reproduce.sh`. The checks use one low-priority process at a time and scratch under the adjacent work directory. The milestone is local and awaiting review. No submission, push or registry update is implied.
