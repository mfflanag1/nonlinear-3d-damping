# A peak obstruction for localized excursions at the trapping scale

13 December 2026 · Research draft · Author checks only · Independent review pending

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Audit](verify/AUDIT.md) · [Reentry](HANDOFF.md)

## Main claim

Let a three-dimensional star leave the weakly streaming equilibrium of XXII. Assume the exponential force envelope (1) with inverse duration δ comparable to ε³ and coefficient 0 < B ≤ Kδ² for any fixed K. Suppose along each orbit in a fixed neighborhood of the active stream both limiting stellar energy and magnitude of angular momentum agree at the two ends. If the smooth low pass of the even nonspherical potential at physical width √ε is uniformly o(B) in field energy norm, then the **entire force peak in spatial L² is o(B)**.

**A single scalar equality suffices.** Theorem 2 shows that the negative of the net work on the signed stream, including its factor ε, is nonnegative. Equality is equivalent to transmission near the stream and to a strong future phase L¹ visit on one fixed compact regular band enclosing the stream. It is also equivalent to uniform future phase convergence in this class. In particular, for a sequence with comparable force peaks the defect must be strictly positive in every sufficiently late member. This is a strict sign, with no quantitative lower bound.

The visit implication uses XXI Theorem 13. Uniform phase convergence supplies the low pass by XXII Theorem 1 and the local transfer in [Transmission](../transmission/paper/main.pdf). A return to the same phase law or an exact reversing crossing satisfying the reflected envelope meets the conditions.

The result covers all compact polytropic indices 1 < k < 7/2, per star, with no point mass. It controls positive, negative and zero frequency, all angular degrees and simultaneous critical values under these assumptions. It needs the interior stellar twist of XXVI Theorem 1. It does not rely on the high-degree response bound, the reality or absence of poles, the list of critical values, or the boundary analysis in the other recent packets.

## Why the proof changed

A time cut of a free impulse is estimated from its full integral with a uniform error O(δ log(1/δ)) in phase L². The proof resolves the dual action frequency into dyadic bands. Exact transmission and rigidity of a forced circle control the angular error on the actual orbits. The resulting estimate of the ordered work at every time leaves coefficient one in the energy inequality. A strict static margin and the slow mean equation then give a maximum estimate without taking a limit of power measures.

## Boundaries

* A nonzero force history can still lie below the envelope by a vanishing relative factor in L². The bound is asymptotic in ε.
* A visit on a band containing the stream is different from visits only near zero angular momentum. The latter alone do not supply the missing transmission on the active population.
* An outgoing instability need not come back with an exponential envelope, and a field return need not imply a phase visit. No trajectory with infinitely many changes of shape is constructed. Qualitative convergence of a single confined star remains open.

Run `sh verify/reproduce.sh` here. Scripts use the designated local Python and TeX toolchain and keep scratch in the sibling work tree. The local handoff proposal is pending review.
