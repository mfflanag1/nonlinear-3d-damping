# Author audit

14 December 2026 · No independent proof audit of this packet

[Paper](../paper/main.pdf) · [Source](../paper/main.tex) · [Review order](../HANDOFF.md)

## Proof checks

* The force norm is a full spatial norm, with fresh rigid alignments. Compactness in the fixed box gives the actual radial field in the limit of low mean cost. The time average of phase densities gives a bounded stationary law generating that field. No fine phase histogram is assigned to this weak limit. The histogram is used before time averaging.
* The moving strip in Lemma 3 has flux \(H-\dot R_0 D\). Removing speeds within \(\sigma\) costs \(O(\sigma)\) at a fixed face. After radial averaging the field error contributes \(O(q_I/l)\). Taking \(l=q_I^{3/4}\) and \(\sigma=l^{1/3}\) gives power \(1/4\). The variational equation needs signed primitives with a supremum over subintervals. Uniform convergence of instantaneous densities is unnecessary.
* In Lemma 4 the frozen comparison starts afresh on each fixed block. The variation error for a very short chord uses the derivative of the difference map, followed by an inverse Lipschitz lower bound for the chord length. Unit tangents stay nonzero. The constants can grow with the block length. Time tends to infinity first.
* A self-count based on a single vertical line may be infinite even at many particles on a regular contour with a vertical segment. For Theorem 1 the second statistic takes the smaller of the counts through the particle on two perpendicular lines. In Theorem 10 the selected point can lie on an exceptional short arc. Its comparison uses the supporting half-plane at the final end and the fixed regular curve at the initial end. An area-averaged estimate for rotations would leave that comparison open.
* Chord comparisons keep the lift along the material arc. The missing multiple of a full turn in a principal-angle calculation can be proportional to time. For exterior probes the disk minus the probe is simply connected. For the comparison about an interior point, transport the actual boundary arc, which remains an arc. Do not deform it across the interior point.
* The two frequency comparisons in §4 are needed together. A shift of an ordered population fools the inversion comparison. Vacant area can also give a negative contribution on a reversed population. In (24) the probability laws conditioned on a rank may have atoms in current action. The distinguished particle need not have a bounded action density. The lower cutoff for the integral is removed by the modulus of the frozen frequency at zero.
* The loss in §7 is charged after integrating over each inversion pair. The integral of \(\log^3 u/(u-1)^2\) converges at both ends. The stronger proof in §10 uses a separate argument. The first two interval losses in (24) are absorbed for \(s\ge C_5d_j\) on the band \([s/4,s/2]\). The last loss uses the product of two genuine area marginals. With \(\alpha=19/20\) the large-momentum cutoff costs at most \(b^{57/20-3/4}=b^{21/10}\). The deleted collar costs \(b^{3(k+2)/4}=o(b^2)\). The small-momentum cutoff costs \(O(b^3)\).
* The cone perturbation has a conserved energy plus Casimir difference. For the linearized variance argument, tests are allowed to depend on the momentum modulus because the sorted discrepancy is measured per slice. Compactness of normalized potentials uses the fixed box. Smallness of the sorted discrepancy alone would give no support bound. The cone proof first obtains stability without using the long-time limit. Its final contradiction takes the cone tolerance to zero only in the outer sequence.
* Appendix A includes the stellar variance and period calculations. The two example constructions are imports. Their nonlinear estimates have not been independently verified here. The force can converge while the velocity variation grows linearly. Neither alternative has been established for the actual small shear at infinite time.

## Deterministic checks with failure controls

The scripts use no downloaded data. [star.py](star.py) solves the Lane–Emden equation with a surface event. Where volume or time is discretized the tests are diagnostics of finite computations. In particular the signed kernels, kicked oscillator and arbitrary conditional laws are tests of proof steps, not realizability claims for nonlinear Vlasov–Poisson.

| Script and log | Measured signal | Failure control |
|---|---|---|
| [turns](turns.py) · [log](turns.log) | Six orbital pairs, three indices. Integrate radial motion and the variational equation, and compare lifted rotations with separate turning quadrature. | Assigning the inner frequency to the chord misses by 4.3 to 17.6 turns. |
| [geometry](geometry.py) · [log](geometry.log) | Deform a disk and compare changes of chords and a tangent with endpoint argument integrals. | Principal angles lose full turns. An initial control placed the test point outside the inner particle in action and had only 0.399 turns of differential rotation. Exchanging their action order made the missed turns visible. |
| [layers](layers.py) · [log](layers.log) | Product pairs and a cumulative sweep agree for ordered, shifted, reversed and mixed rank populations. | Each single comparison misses a positive energy gap. |
| [drift](drift.py) · [log](drift.log) | A sequence of small translations in a twisted plane gives fixed total drift. Compare the moving action prediction and lifted angles. | Launch frequency has residual about 0.148 at 18,000 steps. |
| [circular](circular.py) · [log](circular.log) | A thin change of a Lane–Emden force. Variational returns and two-sided frequency differences give a negative inner twist and positive outer twist. | Assuming the stellar sign throughout fails. The total source is tested on the sampled orbits. No Vlasov stationary realization is claimed. |
| [absorption](absorption.py) · [log](absorption.log) | Optimize a rank permutation by assignment. For three scales the signed cost divided by the cube of the scale is about −0.33. | Clipping negative twist gives the wrong sign. |
| [histogram](histogram.py) · [log](histogram.log) | Invert height graphs on a compact stellar patch. The sorted convex energy has measured order 4 against full order 2. | Adding a mean reduces sorted order to 2. |
| [visible](visible.py) · [log](visible.log) | At seven heights on a stellar velocity line, two orbital resolutions agree on 88, 351 and 1,406–1,407 crossings at three times. | A constant frequency gives at most one crossing. This tests the free packet only. |
| [moving](moving.py) · [log](moving.log) | Direct flux and moving-face integrals agree for a compact-speed free transport test, also with narrowing slabs. | Omitting face motion breaks the balance. The time supremum in the wave test stays large. |
| [anchor](anchor.py) · [log](anchor.log) | Three layer integrals against direct frequency pair sums, including concentrated choices of the selected actions. | Reversing the arc sign changes the outer case from about 0.197 to −0.197. |
| [median](median.py) · [log](median.log) | Conditional mixtures, rank quantiles, and three regions in the inversion estimate. The midpoint check has explicit grid slack. | Dropping the same-rank term allows a negative integrand. |

## Reproduce

Use [reproduce.sh](reproduce.sh) with sh from the parent directory. The runner verifies the input and package manifests before and after, requires the eleven logs byte for byte, and builds the new paper and four earlier inputs with no warnings, box errors or missing characters. It compares extracted PDF text against the shipped PDFs. Exact matches can depend on toolchain versions. These checks do not certify the infinite-time or continuum arguments.
