# Five separated observations in a stellar core

15 December 2026 · Proposed proofs · Independent review of this manuscript pending

[20-page manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Reentry and review guide](HANDOFF.md) · [Dependencies](DEPENDENCIES.md) · [Checks](verify/AUDIT.md) · [Starting question](notes/CONTRACT.md)

**A first energy crossing forces a signed correlation across five separated time intervals, measured entirely with passive probes of the gravitational field.** This is Theorem 13, equation (53), page 17. The five intervals can be required to have gaps comparable to their common scale, with a small fixed proportionality constant. The test needs no record trajectory, later density derivatives, or estimates of the differential of the true flow.

**Permanent confinement from the critical force bound alone and Rung 7 remain open.** The missing step is an upper bound on the interacting quantity in (53), or an alternative way to exclude first exit. Even that would leave the initial-data problem.

## Scope and normalization

Use spherical classical nonnegative gravitational Vlasov–Poisson in three dimensions without a point mass. The comparison is a fixed isotropic Lane–Emden star with \(1<k<7/2\). Assume bounded phase height and \(E=|V|^2/2+U_*(r)\le e_1\) on the support through a sufficiently late time \(A\). Test first exit at a higher fixed \(e_3<0\), including the support boundary. Assume on each \(I=[N,2N]\) clipped at the exit, \(N=2^iA\),

\[
 \|F-F_*\|_{L^2(I\times\mathbb R_+,\,dt\,r^2dr)}
   \le C_0 N^{-1}(\log N)^q.
\]

This is a hypothesis about one solution. Its full-window root mean square size is \(N^{-3/2}\) up to logarithms. The analysis does not derive this bound from small initial data.

## The result in operational terms

1. At fixed \(z=N\ell\) with \(\ell\) squared angular momentum, transport an arbitrary population of probe labels in the actual force. Look in the stellar radial frequency and angle coordinates at the part with angular harmonics of order \(\sqrt N\) and Fourier variable dual to frequency at most order \(N\), allowing powers of \(\log N\). Pull the resulting quadratic measurement back to the initial slice. Equation (39) defines its time average.
2. **Theorems 8 and 10.** A crossing would require the same initial slice and starting time to work across every allowed duration on many such pairs. A single density on each selected slice survives all these tests, even if their durations are averaged with arbitrary probability weights.
3. **Theorem 11.** Write \(d=N^{-1/2}\), \(Q=Pd\), where \(P\) is a duration. At least \(d^{-3}Q^{-3}\) eigenvalues, up to logarithms, must be at least an inverse logarithmic power. The proof modulates the same transported law by a lattice of phases. Bounded phase height prevents this lower bound from coming from one large eigenvalue. It gives a fifth trace moment test in (46).
4. **Lemma 12 and Theorem 13.** The signed fifth moment must survive removal of repeated intervals and boundary strips on some dyadic \(N^{1/100}\le Q\le N^{1/10}\). Thus \(N^{0.51}\le P\le N^{0.60}\). Each of the five intervals contributes an operator \(H_i\). Their order in the product can differ from chronological order. With the normalization of (53), the real part of the averaged trace multiplied by \(Q^3\) must reach an inverse logarithmic power. For stellar motion the magnitude is \(O((\log N)^C/Q)\). A bound \(O(Q^{-\epsilon})\) on this normalized quantity for the actual dynamics across the candidate scales and distinct tuples would suffice.

## A mechanism the proof rules out

**Theorems 1, 7, 8 and 9.** Two simpler necessary tests measure Fourier transfer in a particular direction and the displacement of two probes of nearly equal initial frequency. One multiscale train of prescribed central forces passes both, even requiring the same starts and momentum slices across scales. Its nonnegative density and current obey continuity and Poisson's equation with fixed total mass. Its probes follow true Newton trajectories. The source is prescribed and the construction does not solve the Vlasov equation for that matter. It gives no crossing. The signed operator tests of Theorems 10 and 11 reject this example.

The [earlier paper](inputs/balance.pdf) supplies the signed observation law and individual test bounds. Appendix A gives the fixed-star path estimate directly, including the momentum kernel and bisection costs from [Repeated central passages](inputs/passages.pdf). The audit of the earlier packet does not cover this draft. All powers are existential. No numerical certificate, publication, or submission is claimed.
