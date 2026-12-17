# Force relaxation and linear growth of phase variation

14 December 2026 · [Paper](paper/main.pdf) · [Proof source](paper/main.tex) · [Author checks](verify/AUDIT.md) · [Reentry](HANDOFF.md)

**Rung 7 remains open.** This manuscript gives a necessary condition for rapid forward relaxation, a test for nonconvergence of one solution and sharp powers for work on short intervals. The proofs await independent review.

## Which solutions

Take a nonnegative global classical gravitational Vlasov–Poisson star without a point mass and with a spherical force centered at zero. Average the phase law over simultaneous rotations. Its initial value must be different from, and sufficiently close in supremum to, a fixed compact isotropic polytrope with \(1<k<7/2\). At each positive angular momentum magnitude \(j\), all positive superlevel areas of that average in radial position and velocity must agree with the star. Almost every nonempty such level bounds a regular Jordan disk as specified in §1. The initial phase box is fixed.

The shear \(f_*(x,v-\varepsilon x)\) meets these requirements, approaches the star in \(C^1\), has connected positive set and preserves mass, center, momentum and spin. Its positive energy excess is proportional to \(\varepsilon^2\). The scaling at the end of §10 also gives an energy-matched family with a correspondingly scaled reference.

## What the proofs give

1. Theorem 1 allows independent best rigid alignment at each observation and even a different comparison field on each overlapping dyadic window \([T,4T]\). If the mean spatial \(L^2\) force error is \(O(T^{-p})\) there for \(p>1\), then
   \[
   \liminf_{t\to\infty} V(t)/t>0,\qquad
   V(t)\le\|\partial_w g(t)\|_1\le\|\nabla_v f(t)\|_1.
   \]
   Here \(g\) is the rotation average and \(V\) integrates the smallest projected boundary variation, allowing a new axis per time, level and momentum. The general condition (3) is time-integrable error to some shape. This is equivalent to summability of the optimized error integrals on these overlapping windows. No future support bound or uniform rate across data is needed.
2. A separate conclusion gives a common all-future phase box for a family with a uniform initial negative stellar energy margin and a sufficiently controlled family of rates. For the shear and pointwise power \(2\) the coefficient may grow as \(o(|\varepsilon|^{-1/2})\), and for power \(5/2\) as \(o(|\varepsilon|^{-7/8})\). The pointwise and root mean square thresholds for this conclusion are still above powers 4/3 and 3/2, respectively. See (5)–(6) for the full hypotheses, including the distinct mean-square test.
3. Theorem 2 bounds from below the sum of the time integral of force error to a fixed shape and \((1+V(a)+V(b))/(b-a)\) on any interval with bounded log-squared spatial moment at either end. The smallness threshold depends on that moment budget. Constants need a positive energy floor for uniformity. Corollary 3 gives a lower bound for mean squared force error quadratic in the fraction of time spent at regular visits after a fixed allowance. Positive upper Banach density of these visits gives a fixed positive gap for two late sequences on the same orbit. A prescribed \(L^1\) velocity gradient budget alone implies the moment test, with appropriate initial smallness.
4. Lemmas 8–9 and Theorem 10 give sharp powers \(3/4\) and \(5/6\) for signed particle work in the maximum spatial \(L^2\) field difference on intervals of length at most one. The second uses a uniform phase gradient bound. The examples compare with the star inside its occupied region. The second family consists of exact rearrangements. These results do not establish sharp long-time rates or logarithmic corrections.

## What is undecided

No proof gives the required visits for the shear, excludes indefinitely growing phase variation, or confines this family forever without further hypotheses. A positive force gap without the requested permanent support control would still leave the localized problem open. No convergence theorem for an open class or result for general nonspherical forces is claimed. No numerical estimate enters a proof.
