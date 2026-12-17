# Reading and reentry

Begin with [the manuscript](paper/main.pdf) or [the LaTeX source](paper/main.tex). The proof is local apart from [two standard inputs](DEPENDENCIES.md). No external referee has certified this packet.

## Independent proof review

For the fastest check of the multi-cycle result read the units in §1, Lemma 3, §4 through the angular formula, Lemma 8 and the bootstrap in §6, then §8. The fast residual argument and the density of the time and radius construction are independent of that result.

1. Recompute the outer-turn line of the corrected orbit through a radial passage. Fix the direction of the normal using L = x × v. Reconstruct the signs and normalizations of the angular projection by a direct velocity integral. Check that reversing velocity conjugates the angular factor.
2. In §8 try to force a width loss at the outer turning surface or at the inner angular fold. Differentiate the frequency at fixed velocity direction in the inner region and at fixed radial speed in the outer one. Make the velocity-volume estimates before using them for the derivative bounds. Try a scale between the two regions. Keep the time phase exact after the change of variable.
3. Independently rederive the two work terms for the transported bulk and the stability constant with the Poisson convention in §1. Test the derivative of the narrow frequency band for times longer than the inverse bandwidth. Verify the powers after both time integrations in the true flow. Check the rigid-frame lower bound in Corollary 2.
4. For the sharp theorem attack §5 separately. Is the Fourier gap still available after a large dilation? Does taking the small-speed limit in the closed span really precede the physical small-radius limit? Check every topology in the passage to upper attainment and the special initially zero case.
5. For necessity reconstruct §3 on the original trajectories including hot particles, initially empty labels, small impulses at a turn, and small angular momentum at the source. Then check §7, which allows a harmonic plateau. Try an energy cutoff with 1 < k < 2 and a positive simple resonance at that cutoff.

## Next step on the global problem

For fixed b the programmed band in §8 has positive width. Passive evolution dephases. The next question is whether the nonlinear transport can repopulate comparable precession phases once the envelope has decayed. The present estimate bounds the signed difference H minus its freely transported version only in coarse norms on a finite interval. A useful diagnostic would resolve the action and phase distribution of this difference across the band at the end of that interval and compare it with what is needed for another equal-size visit. The bulk itself may carry phase correlations even when the force is small. Control the same particles, energy, mass and Casimirs through any proposed return.

A sequence of shrinking packets with summable absolute gaps does not meet the recurrence criterion. A negative answer to relaxation needs a fixed arbitrarily small datum with uniformly bounded future support and an absolute force gap along two sequences tending to infinity even after rigid motions. A positive answer needs an open class and selection of a limit equilibrium. No inference in either direction follows from one train of cycles.

To reproduce, extract the review archive into a fresh directory and use the README there. Keep the pinned originals unchanged.
