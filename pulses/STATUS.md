# Forward X · Delayed force pulses in a single confined star

12 December 2026 · Proposed proofs, author checks only · Independent mathematical review outstanding

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Proof checks](verify/AUDIT.md) · [Review guide](HANDOFF.md) · [Manifest](verify/SHA256SUMS)

## What the proposed counterexample decides

Can every sufficiently small classical initial perturbation of a compact isotropic Lane–Emden star relax at the proposed inverse-square or inverse-five-halves rate, allowing a different final equilibrium and a different constant for each datum? In a full relative \(C^1\) neighborhood with common phase bounds, the paper gives a negative answer. It works for each \(1<k<7/2\), with no external or central mass. Each example is one fixed solution observed at arbitrarily late times.

In units of mass and radius one, for every \(\varepsilon>0\) the example starts within \(\varepsilon\) in \(C^1\), with the same mass and energy and zero center, momentum and angular momentum. At every forward time the occupied phase region is connected. Its spatial projection is a single ball of radius at most \(1+\varepsilon\), and all velocities satisfy a common bound depending only on the star. The force is spherical. The distribution can have no rotation axis.

Write \(d_B(t)\) for the global spatial \(L^2\) distance of the force from the best translation and rotation of any one field \(B\) chosen for this solution. Theorem 1 asserts, for every \(B\) and every \(\delta>0\),

\[
\limsup_{t\to\infty}t(\log t)^{2+\delta}d_B(t)=\infty,\qquad
\limsup_{T\to\infty} T^{3/2}(\log T)^{2+\delta}
  \left(T^{-1}\int_T^{2T}d_B(t)^2\,dt\right)^{1/2}=\infty .
\]

Thus all powers above 1 pointwise and above \(3/2\) in dyadic root mean square fail on the same datum. The certificate of separation is a change in the squared \(L^2\) force norm, which rigid changes of frame preserve. The force still **converges** to a smooth nearby spherical equilibrium field in \(C^1\) and \(L^2\), with arbitrarily small integrated \(C^1\) error. Sparse late pulses allow both statements.

## Stronger regularity and the phase-space question

**Theorem 7.** For \(0<\beta<\min(1,k-1)\), there are \(C^{1,\beta}\)-small examples violating every pointwise power greater than \(\max(8/5,1+\beta)\), and every dyadic root mean square power greater than that number plus \(1/2\). This includes failure of the pointwise inverse-square rate. For \(k>2\), \(C^2\)-small examples violate pointwise powers strictly greater than 2. The \(C^2\) inverse-square endpoint is undecided here.

**Theorem 8.** The examples of Theorem 1 can simultaneously have no weak phase \(L^2\) limit, even after arbitrary rotations. No nonzero weak limit is possible after arbitrary position and velocity shifts either. A localized velocity moment oscillates forever while the force converges slowly. This optional construction uses an exactly harmonic core in the limiting equilibrium and a signed addition of zero density transported by the true spherical field.

## Boundaries

The examples use additional occupied velocities near the surface, including near-circular orbits above the original phase cutoff. They have no vacuum gap separating components. There is no assertion that their initial densities decrease monotonically, that the perturbation is a small displacement of the entire original occupied set, that their initial supports lie inside the original phase region, or that the phenomenon is generic. The estimates concern the initial distribution norm. Uniform-in-time derivative smallness of the distribution is not claimed. The proof uses no numerical premise, apsidal sign or exclusion of point spectrum.

**Qualitative convergence of the gravitational force for arbitrary small, uniformly confined single-star data remains open.** This manuscript disproves the proposed general rates in the stated topologies at the level of a proposed proof. It does not disprove qualitative force convergence. A reference allowed to change its shape with arbitrarily slow variation is outside the rate comparison. No optimality, independent certification or priority claim is made.
