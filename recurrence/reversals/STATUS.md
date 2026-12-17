# Two reversals of a compact star

16 December 2026, Eastern time · Rung 7 · Research draft for independent review

[17-page paper](paper/main.pdf) · [LaTeX](paper/main.tex) · [Review guide](HANDOFF.md) · [Checks and limits](verify/AUDIT.md)

**Rung 7 remains open.** An exact second reflection would confine every particle forever by repeating the first segment up to a rotation. The construction here gives arbitrarily accurate second reflections and exact finite measurements on a family of launches. The gap and launch change as accuracy increases.

## The closest construction

Fix one isotropic Lane–Emden star with $1<k<7/2$, without a point mass. The angular distribution of orbital planes has a smooth stream of zero spin and zero field. Two quadrupoles on that stream move at different speeds. At the linearized level of this slow equation they have two exact reversals and a genuinely changing shape. Their spatial responses have one independent angular component initially and two halfway to the second reflection. A rotation cannot erase the difference.

* **Theorem 3 and Lemma 4.** Keep one fixed region of ordinary bound actions. For the full nonlinear orbital-plane equation the second reflection is exact through degree $N$ at almost every action. The remaining phase error is at most $C\eta e^{-cN}$ for oscillation size $\eta=c_0N^{-4}$. The construction evolves the higher degrees as well. Section 4 also gives two zero-spin controls that fix the time and plane and allow $\eta$ up to $c_0N^{-9/4}$.
* **Theorem 2 and Corollary 6, conditional on the transfer inputs.** The physical launch is arbitrarily small in Cartesian phase $C^1$. It has exactly the stellar positive set, mass, energy, zero first moments and spin. On one solution the two force readings differ by at least $c\epsilon\eta$ in spatial $L^2$ after independent translations and rotations. With $\eta=c_0N^{-4}$ there are order $N^3$ such pairs within one common phase box. At the second observation the whole phase reflection defect in $L^2$ is at most $C\epsilon\eta e^{-cN}$. Any prescribed finite list of the orbital tests in (1) vanishes exactly. There is also a fixed dense list of full phase tests in the symmetry class for which any finite prefix can be enforced at fixed reflection plane and fixed slow time. The list is constructed to have independent restrictions to the stationary lift. A prescribed purely fast test can fail that condition.
* **Order of choices.** For orbital tests fix $N$, then the finite list, then take the physical parameter $\epsilon$ sufficiently small. For the dense list fix the prefix before $N$. The slow time $T_0$ corresponds to physical time $T_0/\epsilon$. The argument supplies no lower bound on the admissible $\epsilon$ as $N$ grows. There is no compactness step keeping a positive force gap through infinitely many conditions. The exponential is in $N$.

The physical conclusions depend on the prepared averaging and stability statements in [Forward XIV](notes/inputs/forward-xiv.tex). The common box uses the local encounter bound from [Forward XIII](notes/inputs/forward-xiii.tex) with the lower shell extension in [the rings note](notes/inputs/rings.md). Section 6 gives the hypotheses, the phase-norm improvement by strong convexity, and the argument for transferring exact finite tests. These prior proofs have not been independently reverified here. The plane construction and Theorem 8 are independent of those physical inputs.

## What prevents a simple correction

**Theorem 8** concerns the real six-dimensional physical equation. At any exact double reflection, the linearized endpoint map from initial even perturbations to terminal odd errors fails to be onto in phase $L^2$. Along the true flow its gravitational contribution is compact on each fixed finite interval. Alternating signs on chains of reflected particles give unit terminal tests with adjoint norms tending to zero. Finite extra parameters, including changes of the time or plane, cannot fix this loss.

The actual launch error telescopes along those same particle chains. Section 8.3 gives the precise equation (26) that a gravity correction must satisfy. This is why a failure of general surjectivity alone cannot rule out an exact recurrent solution.

**Proposition 7** gives the order-$\eta^2$ spread of angular return increments for an exact continuation of the two modes. It would have to preserve circles of periodic particles at every rational in an interval. **Proposition 9** gives an independent spherical version using the mean particle action and a prescribed uniform closeness hypothesis. It counts turns even when intermediate trajectories leave the action chart.

No new independent proof verdict, public release, submission or registry update is claimed. The older audit and manuscripts are unchanged. The local milestone is pending.
