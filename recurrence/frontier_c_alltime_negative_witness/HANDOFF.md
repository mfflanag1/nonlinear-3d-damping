# Reentry for Shot 10B

**The fixed-launch decision is open.** Start with [Theorem 1](paper/main.pdf#page=1) and the [seven checks](paper/main.pdf#page=25). The [proof audit](verify/AUDIT.md) records the limits of the argument. Independent review is pending.

## What changed in the finite train

Keep three quantities distinct. The physical time is \(t\), the slow time is \(\tau=\delta t\), and the relative size is \(\varepsilon=\delta^b\). The response operator acts on the full star even though the evolving orientation data occupy two patches. The coherent slow interval has length \(c_0\varepsilon^{-2}\log(1/\varepsilon)\).

1. [Lemma 4](paper/main.pdf#page=5) puts two simple quadrupole eigenvalues above the relevant higher-degree frequencies. Small occupied circles at radii in ratio \(1/16\) make the angular-momentum kernels close to a two-dimensional Gram matrix. The first column also detects the radial means of both eigenvectors. The small neighborhoods are fixed before taking the launch limit.
2. [Proposition 5](paper/main.pdf#page=7) fixes the odd correction to have zero beat average. Its product with the leading field shifts the fundamental speeds. A nonzero constant added to this correction changes the cubic solvability equations. This paper does not recalculate the clock for the exact launch of Release 44.
3. [Theorem 6](paper/main.pdf#page=8) uses a bounded inverse away from the opposite-order matched lines. The matched terms test an axial cubic. Their control uses the distributions of the transported state on each sphere and the periodicity of rotation-invariant measurements of the approximation. The drift bound is \(C\varepsilon^2\) times the squared error plus a fifth-order source times the error.
4. [Lemmas 7–9](paper/main.pdf#page=10) work inside the physical bootstrap. Keep the signed fast-mode identity, the smoothed quadratic energy difference, and the angular change of coordinates for the measured field. Bounding the absolute strain of the leading oscillations would recover the shorter time. The auxiliary transport retains the sphere distributions exactly. No such assertion is made for the actual projected phase density.
5. [Section 9](paper/main.pdf#page=15) uses the phase estimate (8.6) including the odd term. The integrated force error costs a positive power \(\varepsilon^{3/4}\) times logarithms. The centered linear moment controls the fitted translation. The quadrupole measurement is invariant under a fresh rotation at each visit.

## What would change the decision

* **Route A.** To lift a two-speed field, construct a returning distribution through the swept layer. Use the planar convention \(I=I_r+|j|/2\), \(j=h y\) and \(h^2\) equal to the visible amplitude. The quantity that must flatten in [Theorem 11](paper/main.pdf#page=18) is \(P/w_0-H\). Bare kinetic height at fixed energy is a different test. The smooth matching example only solves the limiting equations on the reflection plane. A proof needs the two angular degrees of freedom off that plane, the true nonlinear Poisson source, and bounds uniform over arbitrarily many returns. The analytic exclusion does not apply to a smooth plateau or a family without the stated limit.
* **Route B.** For \(l\ge2\) a harmonic may be embedded. Require the full field and phase equations on every occupied resonant channel. At low frequency the time-averaged bracket in [Proposition 13](paper/main.pdf#page=21) must be large enough at an interior crossing. A difference line of an observable need not occur in the field. The degree-one principal gap requires its own eigenvalue test. No external driving coefficient supplies an autonomous radiation law.
* **Route C.** For a proposed spherical orbit revisiting two folded equilibria, first identify the phase clusters or their action laws and check equality of the squared height integrals with the launch. Then [Theorem 14](paper/main.pdf#page=23) requires concentrated variation on small sets at the visits, even if the intermediate states leave the arc. The remaining issue is whether self-consistent fields can create and repeatedly undo that concentration. A weak loss of height moments or a visit in the force metric alone requires additional information.

Each route still needs one common compact phase box over the entire future and positive late force diameter on the same launch. A single forward connection to a fixed limiting shape has zero late diameter. No extension of the finite train by iteration is justified because the endpoint need not be new prepared data.

## Local record

The [input inventory](verify/INPUTS.sha256) fixes the contextual drafts. The [milestone](milestone.json) uses the historical lane identifier and provisional base zero. The read-only registry had no matching lane. Reconcile before any authorized filing. The receipt is local only, no shared state was changed, and no predecessor review transfers to this paper.
