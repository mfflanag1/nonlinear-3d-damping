# Reentry guide · Frontier C 18B

Start with [the decision](STATUS.md) and [the 20-page manuscript](paper/main.pdf). The argument keeps 17A's fixed-well notation until changing to the true instantaneous well in Section 5. The two projections serve different purposes.

## Testing the virial level

1. The first two pages fix the signs of the field pairing, the velocity derivative and the stellar projector. Energy changes by \(-q^2/2\), because the first variation vanishes. In a confined orbit the long-time mean of \(V=I''\) is zero uniformly in the starting time. A recurrent absolute norm deviation therefore suffices for a force gap. For nonnegative radial densities the cross interaction is largest at zero relative displacement, by the shell formula for their radial convolution. The conversion to the optimized spatial force metric costs exactly \(\sqrt{4\pi}\).
2. In Section 2, test \(L(t)\dot C=N(J+p\dot B_0)\) with the odd multiplier. The projection and mean correction disappear. The radial integration produces \(+\|A\|_{\mathcal H}^2/2\). Subtract the left-end value of \(C\) before integration by parts on each unit interval. Compare with the same-mass rescaling at the end of the section before drawing any conclusion from divergent variation.
3. [The cell proof](paper/spatial.tex) replaces \(r\) by \(a_P=r^2\int_r^R{\bf1}_P(s)s^{-2}ds\). The normalized increment is a space-time root mean square of \(rA_r\). A sign switch of a continuous scalar requires a zero between the endpoints. This explains the factor two and why the late range must use all times in the interval. A single cell with a persistent oscillation is enough, even if the global norm stays near \(B_q\).

## Where the finite horizon comes from

Take a nontrivial linear signal, approximate its backward scattering state by a smooth packet on regular labels, and shift copies by the free flow. Fix the number of targets before choosing separation and amplitude. In Section 4, let \(L_T=1+T\). On the stopped interval the perturbation and the time-integrated squared field current have sizes \(O(\delta)\) and \(O(\delta^2)\), respectively. Count passages through \(r<u\) using growth of \(x\cdot v\) there. The dyadic sum bounds the density by \(C\delta\sqrt{L_T\log(2+T)}\). At fixed angular momentum only the energy component of the tangent can carry the quadratic growth of the free return-time derivative. This gives the small factor \(C\delta L_T^{5/2}\sqrt{\log(2+T)}\). In the last source estimate change variables to the earlier phase point before integrating the later force square. The singularity \(1/|v|^2\) is integrable in three velocity dimensions.

The final scalar tolerance for any countable addition can depend on this specific \(T\). Moving to a longer list changes the launch. A diagonal limit of these constructions has no fixed lower bound on later signals.

## The extra regularity test

Read Definition 4 literally. In particular \(g=(1-\Pi_U)f\) must have a uniform \(C^{1,1}\) bound and small \(C^{1,3/4}\) and \(W^{2,6}\) norms in cone coordinates. The well must be close in the squared radial variable and the mean energy derivative must stay near the reference slope. These are interval assumptions.

- Section 5 differentiates the angular primitive in the outer squared turn. The positive shear term controls \(G^2=\|g\|_2^2\) up to the squared current. A compactness argument transfers the linear observation estimate on a fixed window. Choose its length first. Subtract the triangular forward integral of the squared current to obtain a monotone quantity \(\mathcal P\) on the right-trimmed interval.
- Section 6 sorts at each angular momentum. Track the quadratic cutoff and the part outside the rearranged support in the upper bound. Together the energy inequalities imply \(G\ge c\eta^2\). Integrate \(d\mathcal P/(\eta^4+|\mathcal P|^{4/3})\) to obtain the interval-length bound.
- [Section 7](paper/variation.tex) uses \(\mathcal P'\ge cG^2\) and \(|\mathcal P|\le CG^{3/2}\) a second way. Integrating the derivative of the signed cube root controls path length. The conditional limiting phase law is given by an absolutely convergent time integral of the derivative of the instantaneous mean.

## Next question

For the same small raw packet, estimate the **range** of one of the localized signals across successive irregular intervals after fine phase structure has developed. A bound on the unlocalized variation alone cannot decide this. Any negative witness must also keep a common phase box in the full future. Any positive result must prove propagation on an open set and identify its limit.

Run `sh verify/reproduce.sh --with-inputs` from this directory. See [the audit](verify/AUDIT.md) for the limits of the tests. The receipt is local and unfiled. The historical lane identifier is absent from the read-only handoff inventory. Reconcile the identifier and revision before any future filing. No publication or submission approval is implied.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.
