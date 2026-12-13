# Forward VI · Internal oscillations in one confined star

12 December 2026 · Proposed mathematical results after author checks · Independent review pending

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Checks](verify/AUDIT.md) · [Review guide](HANDOFF.md)

## Main conclusion

Theorem 1 constructs exact periodic classical solutions arbitrarily close in \(C^1\), uniformly for all time, to every isotropic Lane–Emden polytrope without a central mass, \(1<k<7/2\). There is a common compact phase bound and one connected star with the original spatial ball, mass and energy. The center and both momenta vanish. The data are velocity even at time zero. One can choose a spherical example or one with no axis of rotational symmetry. A localized second velocity moment against a fixed radial test oscillates with a nonzero amplitude for arbitrarily long times at each fixed datum. It survives arbitrary time-dependent simultaneous rotations. Corollary 5 allows finitely many independent frequencies.

This rules out weak relaxation of the distribution in an entire small \(C^1\) neighborhood, even after allowing a nearby stationary distribution as the limit. It does not address generic data. The density and force are exactly stationary throughout each example, and coincide with those of a nearby equilibrium. Only the kinetic distribution oscillates. The potential equals the original outside an arbitrarily small central ball. Some low angular momentum corrections to the distribution travel beyond that ball.

## Three regularity statements

* Theorem 2 concerns a **static spherical field**. It gives a sharp threshold for weak mixing of the spherical projection in a weighted phase \(H^3\) scale, with block weights \(b_j\) as specified there. The criterion on the mixing side is \(\sum_j b_j^{-2}<\infty\). For \(b_j=\sqrt{1+j}\) the oscillatory solutions persist.
* At every index the two-sided result measures the departure from the polytropic law in the actual potential. At \(k>5/2\) both directions also hold in ordinary distance from the prescribed star. At lower indices the ordinary weighted upper bound still holds. The lower construction in that norm is limited by the displaced energy boundary.
* Theorem 3 uses regularity **over a time interval**, with no stationarity hypothesis. Local time integrability of the ordinary perturbation in \(H^{k+1/2}_{\rm loc}\) forces the interior force to agree with the prescribed star, and the whole force agrees if mass is fixed. At \(1<k\le5/2\) the examples are uniformly small at every fixed strictly lower ordinary Sobolev order. No propagation of initial smoothness across the original phase boundary is assumed.

## A force criterion without symmetry

Theorem 7 shows that weak convergence of the unweighted occupied phase volumes as measures implies strong global \(L^2\) convergence of the force. There are quantitative bounds in terms of discrepancies over matched unit windows. In particular a phase region which is the same at every time forces a static gravitational field. Containment in a common compact set is a weaker condition.

[Forward VII](../transfer/STATUS.md) proves an implication in the other direction for sufficiently fast decay to a regular spherical target. Its two-frequency hypothesis fails identically on the harmonic core used here.

The outstanding question is whether the force itself always converges, modulo appropriate modulation, for small uniformly confined single-star perturbations with a moving phase boundary. Neither the damping rate nor a counterexample to that force statement follows here. No sign condition on apsidal derivatives, spectral exclusion or numerical hypothesis enters these results.
