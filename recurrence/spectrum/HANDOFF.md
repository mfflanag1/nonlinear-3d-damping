# Review guide and next experiment

Start with [the 19-page manuscript](paper/main.pdf). Read Theorem 14 and Corollary 15 first, then work back through Theorem 9, Corollaries 10, 12 and 13 and Proposition 11. Theorems 1 and 2 use a weaker size condition for the specified frequency range. The obstruction and the matching construction have separate proofs.

## Critical proof checks

1. Check the radial-period normalization in (8), including the extension at the harmonic center. In Lemma 4 differentiate position at fixed corrected angle. At fixed physical time the small derivative near a passage can fail. Test the estimate on both sides of the line separating large speed from small radial velocity.
2. Try to violate (18) with an exact turning resonance. Trace the nearest term, the signed endpoint spacing and the summation in N. Check that the one-sided kernel has a square-decaying derivative even when the lower endpoint of the integration is in the observing window.
3. Check the hot mass estimate against true escaping particles and the adjoint identity in Lemma 5. The high energy estimate is for interior temporal tests. The extension to unrestricted windows applies to the full reading by the rms bound.
4. In (21) track the factors of a, b and the Haar measure. In particular the trace at zero angular momentum is retained. The fourth endpoint coefficient can be logarithmic before multiplying by the input size. The weak-limit argument uses all interior tests and a global L² bound.
5. Independently check the mixed derivative bound for (22), the two moment corrections and the work identity for the transported star. In (29), bounding by a single time supremum before Gronwall loses the endpoint. The first-crossing argument controls the volume of escaping labels. It assumes no uniform angular momentum control for individual particles.
6. Attack Theorem 9 separately. In (31) use a label-specific impulse bound only after removing the large impulse set in phase volume. In (32) include both the small-energy cutoff and the full frequency multiplicity. Recompute the time weights on the short intervals. The sum of their contributions uses the original global rms bound.
7. In Corollary 10 allow arbitrarily large translations on exceptional time sets and measurable rotations. Test the projection argument without any assumed bound on the spatial support of the target. In (34) center the time-dependent field first and check that subtracting the same mean leaves the fixed-frame pair differences unchanged.

8. For (37) distinguish the full initial perturbation in the true-path comparison from the energy-truncated free term. Check (38) for labels selected by a visit at any time. Check the weighted occupancy (39) separately for low-speed particles and for large-impulse labels. The smallness of δ compared with b matters in this step.
9. In the free calculation on pp. 17–18 include every plane harmonic. Audit the common rotation average after velocity integration, the cutoff in |p|b/(|n|l) and the speed derivative on its support. For the zero fast index, the stellar drift rotation has angle of order S and its error due to replacing the energy and squared angular momentum has size O(S b²) on a fixed scaled ball.
10. Check the H⁻¹ dilation argument with η fixed before b tends to zero. The global field budget bounds the full density in H⁻¹ independently of the test ball. The L² approximating sets may grow with 1/η. Then check the harmonic remainder after the local Poisson solve, the finite test argument, and the conversion to a radius fixed by A and δ.

## Next target

At δ = O(m/b) equation (36) now forces the changing field to persist outside each fixed multiple of the core, whenever two sets of visits occupy fixed fractions. The next question is which larger length scales can carry that field. Control the actual nonlinear density in an intermediate annulus with angular momenta beyond the crossing set. Keep the time mean separate from the outset. A large static exterior field cannot pay (36). For the weaker δ assumption of Proposition 11(2), high frequencies in (34) also remain possible.

The harder infinite-time problem is to replace the phase C¹ hypothesis at a late restart by something transported from the initial state, or to find a repeatable excursion taking advantage of its failure. The previous finite train examples and the two periodic constructions address other quantifiers. Keep the support box fixed across the entire family and all future times. A positive answer must also identify the limiting equilibrium.

## Reproduction and scope

Run `sh verify/reproduce.sh` from this directory. Use a fresh copy for review. See [author checks](verify/AUDIT.md) for controls, changes after initial runs and limits. The digest lists bind this packet only. No live registry, external audit or public release is part of the packet.
