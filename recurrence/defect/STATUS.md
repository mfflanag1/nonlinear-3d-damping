# An energy cost for a force excursion

13 December 2026 · Proposed proof · Author checks only

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Checks](verify/AUDIT.md) · [Reentry](HANDOFF.md)

For an excursion with a prescribed incoming weak stream, define the transfer D to be minus ε times the integral of the incoming signed stream multiplied by the full true particle energy increment. This is the asymptotic excess stellar energy of the transported isotropic component. It is nonnegative by convexity.

**Theorem 1 has no future phase hypothesis.** Keep the two-sided exponential force envelope of [Work and action transmission](../balance/paper/main.pdf), with inverse duration δ comparable to ε³ and coefficient 0 < B ≤ Kδ². For a sequence whose spatial L² force peaks reach a fixed positive fraction of B, the manuscript proves

\[
 \mathfrak D/(B^2\delta^{5+\kappa})\longrightarrow+\infty
 \qquad\text{for every fixed }\kappa>0 .
\]

This replaces the exact zero-work assumption for the earlier peak obstruction by a power bound. It uses previous manuscript inputs, especially the shrinking-band particle argument and the work estimate. The power is sufficient for the proof. Optimality is unknown.

## Method

A small net transfer gives an L² estimate for the energy increments. A Poisson bracket controls the nonconstant angular part of the angular momentum increments. A cycle integral with the correct winding controls the mean that the bracket misses. The comparison allows central passages. The two outgoing time primitives may fail to match at the anchoring time. A separate first-moment bound pays for their jump in the peak test.

## Limits

An arbitrarily small strictly positive transfer at fixed parameters has no contradiction with the sign argument alone. The lower bound here is asymptotic and normalized. The proof imposes a two-sided force envelope and a prescribed phase law in the past. It does not show that a force excursion exists, that the transfers add over multiple passages, or that a general compact star converges. Rung 7 remains open.

Run `sh verify/reproduce.sh` here. Builds and log comparisons use the specified project tools and remain under recurrence/work. The local handoff proposal is pending independent proof review.
