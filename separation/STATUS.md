# Forward IV — separating stars and fixed-amplitude nonrelaxation

12 December 2026 · Candidate mathematical results · Author checks only

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Self-audit](verify/AUDIT.md) · [Referee guide](HANDOFF.md)

## What is claimed

Fix the three-dimensional attractive Vlasov–Poisson equation with no point mass. For any compact isotropic Lane–Emden star \(f_*\) with \(1<k<7/2\) and every \(\epsilon>0\), the proposed Theorem 2 constructs compact classical data with exactly the stellar mass and energy, zero total momentum, center and angular momentum, and no axial symmetry. The entire forward solution stays within \(\epsilon\) of the star in the sum of three distances.

* The phase \(C^1\) norm.
* The \(L^1\) norm with weight \(1+|v|^2\).
* The \(L^2\) force norm with normalization \(1/\sqrt{4\pi}\).

For each one of these solutions, writing \(\mathcal G\) for arbitrary spatial translations and rotations,

\[
 \inf_{B\in\dot H^1}\liminf_{t\to\infty}\inf_{G\in\mathcal G}
       \|\nabla(U_{f(t)}-G B)\|_2>0 .
\]

This permits a different fixed shape for each solution and arbitrary motion of the reference frame. The positive lower bound may tend to zero with the size of the perturbation. Earlier finite-horizon results did not give this order of limits.

## Mechanism and scope

The primary sits at the origin. Four much lighter self-bound components leave in opposite pairs with asymptotically distinct velocities. Each retains a nonzero force norm as it moves to infinity. Any single fixed template in a moving frame eventually misses at least four of the five concentrated fields.

The main technical claim is Theorem 1, a construction with any finite list of compact polytropic components and distinct limiting velocities. It gives \(C^1\) convergence in each moving frame and a leading \(t^{-3}\) kinetic tidal response with a phase \(L^2\) remainder of order \(t^{-29/8}\). Corollary 7 computes the first displacement relative to the Newtonian center trajectories, of order \(t^{-5}\) with a strict sign for two stars.

The topology is essential. Initial supports are compact separately and grow across the sequence. A common support, perturbations confined to the occupied phase region, large spatial weights, and a prescribed set of Casimirs are outside this example. Local decay at the primary is compatible with the global lower bound. A separate [periodic example](../satellites/STATUS.md) has a persistent local tide and small nonzero angular momentum.

No numerical verification or spectral exclusion is a premise. The new proof has no dependence on the other unpublished forward manuscripts. Independent expert review is outstanding.
