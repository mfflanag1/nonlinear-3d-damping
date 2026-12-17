# Review and reentry

[Claim limits](STATUS.md) · [Paper](paper/main.pdf) · [Source](paper/main.tex) · [Inputs](DEPENDENCIES.md) · [Checks](verify/AUDIT.md)

The highest priority is the signed result in §9. One can check it without accepting the scalar or Fourier tests in §§3–4 or the prescribed-force construction in §6. All statements concern the same fixed star. Time outside the clipped window is used only to extend an operator by zero.

## Shortest path to (53)

* Check [the input](inputs/balance.tex) at its (50), (53), (54) through the end of the regularity argument. The only use of the record trajectory is to obtain a signed observation family on one common window. For the longer short-leg replacement, this manuscript gives the proof in Lemma 3 using Appendix A. No claim about a growing family of nearly sharp solutions enters that argument.
* In Appendix A do the momentum operator at **fixed frequency** after taking the physical energy derivative at fixed momentum. Verify the factor \(h^{3/2}\) in the row integral on a piece with radial kinetic energy of order \(h\). In (57) compare two volume-preserving maps at the same momentum. In (59) check both length regimes before summing the dyadic prefixes. This is an integrated estimate over the momentum band. A uniform version at fixed momentum has not been assumed.
* In §2 verify the two incomplete blocks for every shift, the parent failure sum, the \(1/(pd)\) normalization, the uniform height cut and restoration of angular cancellation. Check that the first angular derivative in \(L^1\) costs only \(d^{-1}\) up to logarithms after normalization.
* The primitive in Theorem 8 selects forward averages on a **single** set in start and momentum. Verify the costs on a grid of length \(d^{-1}\), including the last padded cell. The slice bounds needed for the lattice argument use this grid and the local budget. The smaller grid controls (25) only. The signed lower bound comes before the Fourier and scalar parts of Theorem 8.
* For (39)–(44), write \(U_{s,v}h=h\circ\Phi_{v,s}\). Check the adjoint of \(R\) with invariant input measure. One power of the chart density is already in \(R\). The Fourier kernel against invariant volume has only the two cutoffs. The factor \(1/P\) stays even on the shorter suffix.
* For Theorem 11, check the initial cutoff is one wherever the backtracked test is nonzero. The transported multiplier has input frequency \(\gamma_m\) and angular index \(j\), and test frequency \(\gamma_m-j(s-v)\). Its approximation error uses **backward** angular displacement from the end frequency in (47). Check the bound for every shorter length simultaneously. The Bessel estimate uses phase height and completes the entire Fourier lattice. The trial functions need never be orthogonal.
* For Lemma 12, start with two pairs and one single letter. Average the single first. The alternating order uses Hilbert–Schmidt Cauchy–Schwarz before averaging. The order with one pair inside another uses the marginals of squared entries in different eigenbases. Taking absolute values on the original five-tuples invalidates the argument.
* Theorem 13 selects a maximum of \(Q^{7/2}Z(Q/d)\), with the zero-extended true operators. The lower bound \(Q^{-3}\) forces this maximum onto a power scale. Trimming costs \(m^{-1/2}\) in the integrated fifth norm. Repetitions cost \(O(m^{-1/8})\) relative to the fifth power. The final tuple is selected after integrating the real part in start and momentum.

## Separate adversarial targets

For the spectral test in §3, inspect the order of the smoothing, translation and cutoff errors. The smoothed rectangle has scaled area of order \(Q^3\) up to logarithms. Losses already paid before Fourier inversion must never be multiplied by this area. The angular carrier can be nonintegral. The sign in (3) and the shift of the angular lattice come together.

In §6, try to invalidate the pulse example on one common momentum slice. Distinguish two free hits from consecutive true hits. Only the segment between the latter is known to be free. The sparse train needs the \(L^2\) error \(O(md)\) in (36) to be small compared to \(\sqrt{\tau}/Q_0\). The dense train needs only an area estimate. The two trains occupy disjoint cells and the same force realizes all the assigned lengths. The exact time allocation and its boundary exclusions matter. Then check the free-interval estimate (43) independently.

## Next attack

Use \(A_s(z)=U_{s,N}^*R^*\Pi_D R U_{s,N}\) and the five retained intervals in (53). The genuine open task is a signed upper bound on their product under (1) when the **source of the force is transported by that force**. The new reduction permits working only with times a fixed fraction of \(P\) apart on a scale strictly larger than \(\sqrt N\) by a power. There is no need to estimate configurations with nearly coincident times. Keep both angular signs in the kernels. The cancellation can occur across the integrations in the five labels or across the five times.

A concrete first comparison is to expand one difference from free transport by Duhamel while leaving the other four factors as time averages. A telescoping sum of separate operator norms loses the four free residence gains. Test cyclically which factors still have long free stretches and whether the terms containing five active stretches can be linked through the same Poisson source. This is a research suggestion. No estimate on those terms is supplied.

Permanent confinement under the assumed force law would still leave qualitative relaxation on an open class, or a single uniformly confined small datum with a positive recurrent force gap after frame optimization. Do not substitute a prescribed forcing or a changing sequence of launches.

Use a new subdirectory for follow-up work. Keep the pinned predecessors and every audit directory unmodified. Run the reproduction script from this package or an extracted copy.
