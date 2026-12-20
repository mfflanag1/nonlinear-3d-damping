# Proof guide and reentry

19 December 2026 · Local, unfiled · [Status and contract](STATUS.md) · [Main PDF](paper/main.pdf)

## Start with the quantifiers

Fix \(f_0\) once. Keep the energy of this reference separate from the energy \(E_*\) of an auxiliary static comparison star. A gap of any positive size may depend on the launch. Consequently an estimate tending to zero only as the launch tends to the reference cannot decide the contract. Every obstruction claimed to rule out separation takes time to infinity **first**, with the launch fixed.

Read [the examples](paper/examples.tex) together with [the trim](paper/result.tex) in Section 6. The occupied region is deformed by the trim and unchanged by the patch. Isotropy of the density does not imply isotropy of the phase law. The two nonradial caps provide an exact, all-time way of testing the low regularity mechanism. The stationary example in strict spherical symmetry is a separate check. All three examples give a static force.

## Proof map

1. [Missing volume](paper/geometry.tex). The transported indicator has invariant integral even if the boundary is rough. Subtract the filled stellar indicator and take the first velocity moment. A field of size \(A\) persists in a space-time cylinder of scale \(s\asymp A/\log(e/A)\). The resulting inequality is \(A s^{11/2}\lesssim m\). At \(m=0\) the moment equation itself fixes the field.
2. [Surface visits](paper/result.tex), Section 2. At depth \(d\) the squared angular momentum is \(O(d)\) on the outer visits. Their duration is \(O(\sqrt d)\). On whole-line limits take both flux traces at \(R-d\). Keep the fixed mean of the free noncrossing labels. It cancels between limits, but may differ from the comparison population. The core identity (2.6) is a density reading of two differently translated traces.
3. For the analytic loop of Lemma 3, smooth in time before continuing. A loop around the turns changes the signs of speed and time to the turn. Subtraction isolates the even part. Taking both real boundary values removes labels which turn too early. This reconstructs the mean of the two virtual tail masses. Returning to actual excursions costs \(CHd^{5/2}D\) by (2.8). The scaling test after (2.8) varies the acceleration of a model flight. It proves no lower bound for a self-consistent solution.
4. The irrational edge argument needs separation of the crossing turns from the surface. Section 3 takes a different route for the pure star. Continue through the inner turns using \(s=r^2\) and follow the negative axis to the first imaginary-radius blowup. Distinct powers separate all moments for irrational \(k\). For \(k=3/2\) the fourth-order resonance gives the second analytic variable \(z=x^4\log x\). Coefficient functions have distinct leading orders at the first negative zero of \(U(0,z)\). The moment of the difference is recovered after a time derivative. Core transport fixes the remaining constants.
5. The filtered argument of Section 4 retains the odd term when no loop is available. Its exponential frequency cost prevents passage to arbitrarily high frequency at fixed width. Section 5 instead transports the entire orientation of each flight at an integer density power. The potential test vanishes in the core after subtraction of a constant. This permits extension past returns. The endpoint densities are \(O(d^{3/2})\) and the squared displacement estimate (5.2) yields a contraction in force \(L^2\).
6. For Theorem 11 the mass rescaling has prefactor \(\lambda^2\), with no velocity change. After choosing the trim, choose the plateau patch much narrower. On a regular radial leg the energy derivative at the new cusp has lower modulus \(c/\log(e+1/h)\) at every fixed time. The traveling oscillation is supported away from that cusp. Varying one squared turn at a fixed final angle exposes the linear shear. Both signs on the angular caps are necessary for exact Poisson closure.

## What would change the decision

* A witness inside the original sublevel must leave missing phase volume. In particular moving values on a fully occupied set while preserving that set for all future times cannot help.
* At \(k=3/2\) or irrational \(k\) a spherical witness in that sublevel must also break the fixed-core hypothesis at every sufficiently small width. A localized launch by itself does not imply a fixed core for later times. Track the response of deep particles before applying any rigidity statement.
* For the \(k=2\) pure star, \(\sigma=2/(p-1)=4/5\) in Section 3. Powers collide and the cubic logarithm argument does not apply. A useful next test is to separate the two trace families there or exhibit a nontrivial kernel consistent with core return. Any surviving kernel would still have to close Poisson's equation on the actual flights.
* For nonspherical candidates, the low angular momentum condition in Theorem 8 is on the support of the entire difference at every time. Extending the argument to large angular momenta would require controlling the density contribution of noncrossing orbits that never meet the common observation interval.
* Changing the cap signs in (7.1) to produce a density signal invalidates the assumed comparison flow. Neither a periodic test population nor linear growth of a phase derivative resolves that feedback. A proposed solution must still furnish a positive lower bound after optimizing both Euclidean motions.

## Reproduction

Run `sh verify/reproduce.sh --with-inputs` in this directory. See [the author checks](verify/AUDIT.md) for coverage. All imported documents are read only. The receipt records the local work and has no review or filing approval.
