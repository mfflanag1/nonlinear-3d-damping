# Forward XVIII · Which modes can leave a returning star?

13 December 2026 · Proposed manuscript proofs and author checks. Independent review pending.

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Self-audit](verify/AUDIT.md) · [Reentry](HANDOFF.md) · [Manifest](verify/SHA256SUMS)

**Global recurrence remains open.** We have a first absolute departure theorem, a nonlinear classification of accurate long visits, and a test on one hypothetical global excursion that would force a second absolute departure for an entire family. We have no example of the required stellar crossing. Two departures with changing data would still fall short of infinitely many for one datum.

## Decision problem

A negative answer to qualitative relaxation would follow from one arbitrarily small, connected, all-future confined classical star with two sequences of late force observations a fixed positive distance apart in spatial \(L^2\), even after optimizing translations and rotations separately. A positive answer requires convergence to an identified equilibrium in a specified open class. Neither follows from this paper.

We take a compact Lane–Emden law \(G(E)\), \(1<k<7/2\), without a central point mass. The reference \(\bar f=G(E)+\varepsilon w(E,j)L_3\) has the original density, mass and field, zero total spin and no center drift. The interior weight has two separated populations in the example. Streaming can be arbitrarily small in phase \(C^1\). Constants may depend on the fixed streaming and on the rate. The instability argument concerns these nearby equilibria. No instability of the isotropic law is inferred.

## What is obtained without assuming a global return

| Result | Statement and scope |
|---|---|
| Theorem 10 | Every nonconstant classical ancient history converging to \(\bar f\) at a fixed exponential rate in phase \(L^2\), supported sufficiently far back in \(E\le e_a\) with \(e_0<e_a<e_b<0\), reaches a uniform positive spatial \(L^2\) force gap modulo arbitrary rigid motions while confined in \(E\le e_b\). All-future confinement is unnecessary for this first departure. |
| Lemmas 2–3 and Theorem 1 | For a single-mode incoming tail of rate \(\beta\) and nonzero pairing, transport the final particle energy and axial angular momentum along the true reference. Their two corrected observables have exactly quadratic variation. At the cost in (7), all normalized first-order departures lie in the growth space above \(\beta/2\) with one complex coordinate removed. Necessity needs no symmetry of the comparison. Sufficiency realizes the entire remaining space in the inversion and axial half-turn class with the exact conserved quantities and phase histogram. |
| Theorem 4 | At fixed small outgoing amplitude, (22)–(23) hold exactly for the tails with vanishing asymptotic complex coefficient (21). These form a Lipschitz graph of real codimension two in the small fast chart. Equation (24) computes the leading joint energy and spin defect when transmitting arbitrary tails by the unconstrained construction. The duration varies the initial datum. |
| Proposition 12 | At each stated index, narrow signed populations give simple static branches with both orders \(+2,-2\) and a nonzero dynamical pairing. For the slower incoming branch the reversed copy is rejected under (22)–(23), while a different branch at the same star is allowed. The finite branch calculation is included. It uses neither an infinite spectrum claim nor global apsidal monotonicity. |

These are analytical claims in an unrefereed draft. In Theorems 1 and 4 the one-sided tail hypotheses are essential. Proposition 12 provides such examples. The threshold \(\beta/2\) belongs to the weighted comparison cost. It is not a threshold for decay of arbitrary forward data.

## What a true global excursion would give

| Hypothesis | Conclusion |
|---|---|
| A full, confined, exponentially returning orbit in the mode of (4)–(5) | Theorem 5 bounds the error of adjoining a second copy of amplitude \(b\) below by \(c b e^{-\beta T/2}\) in the weighted, aligned history norm from (25), uniformly in axial phase. This permits larger errors, other modes and slower histories. |
| In addition, fast past chart and the symmetry class | Theorem 7 reduces the attachment of any selected next tail through an actual past to a sufficient linear test. Of the \(n\) variations growing from the past, exactly two must remain \(O(e^{\gamma t})\) in the future. Theorem 6 supplies the construction. |
| An exact phase crossing \(p(0)=p(0)\circ R\) with \(R(x,v)=(Qx,-Qv)\), \(Q=\operatorname{diag}(1,-1,-1)\) | Uniqueness supplies a homoclinic. For such a return as above, Theorem 8 computes the slow space as the kernel of the symmetric matrix (31) using only the past. Time and axial angle are always in its kernel. At rank \(n-2\) Corollary 9 isolates the crossing locally up to those symmetries. |
| Any nonzero matrix rank at that crossing, or any transverse cone as in Theorem 11 | An entire cone of nearby past histories has two absolute departures with an intervening field arbitrarily close to the star. The second occurs by \(\gamma^{-1}\log(1/\eta)+O(1)\) for parameter size \(\eta\). Confinement holds through that time. Each gap survives independent rotations and translations. No target for the second shape need be prescribed. |

The aligned cost in (25) and the instantaneous distances of Theorems 10–11 answer different questions. A single homoclinic converges in the future. The two-departure conclusion gives no third departure and no uniform continuation of the support estimate after the second.

## Evidence and limits

Seven deterministic checks include signed work and torque, a transported-observable test, stellar orbit populations, dual pairing, constrained selection, growth of the stellar flow derivative, and the crossing matrix with an extra-kernel control. They do not solve the nonlinear stellar crossing problem. See [audit](verify/AUDIT.md) for the limits of each. No external-model audit was commissioned here. The separate XVI–XVII review is not evidence for XVIII.

All new work is inside this directory. Baseline tag `forward-xvii-audit-20261213` points to `8a08350edbb137d532c1f3ef08351d71f1d4c939`. No new release, submission, push or registry update is implied.
