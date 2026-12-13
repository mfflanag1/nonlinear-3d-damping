# Sharp threshold for higher angular sectors

12 December 2026 · Research supplement to the 32-page 3D manuscript

**The universal question remains open.** The supplement proves the unrestricted quadrupole result and several necessary conditions in arbitrary degree. It includes an example that passes the turning-frequency condition and still fails the decay test. That example does not disprove universality.

Read [the 20-page manuscript](paper/main.pdf), [source](paper/main.tex), [self-audit](verify/AUDIT.md) and [handoff](HANDOFF.md). The prior [3D manuscript](../paper/main.pdf) is the source for the nonlinear correspondence and the convergent-weight packets. Its pinned release is unchanged. The [initial contract](CONTRACT.md) records the starting question.

## Meaning of the threshold

Fix a compact isotropic self-gravitating Lane–Emden star, 1 < k < 7/2, without a point mass. Let L ≥ 1 be C¹ and nondecreasing with xL′/L tending to zero. Set Ω(t) = ∫₀ᵗ ds/L(1+s). In the companion's compact classical weak-return class, rapid return at rate exp(−cΩ) is characterized by an outgoing C¹ profile q with the support, positivity and zero invariant mean conditions and a free-field test in spatial L² on positive time. Free means transport in the fixed stellar potential. Visibility refers to the density perturbation. A phase perturbation can be invisible.

* When ∫₁^∞ dx/(xL(x)) is finite the companion constructs visible nonaxisymmetric examples, including packets in any specified higher degree.
* When that integral diverges the entire free density in degrees 0, 1 and 2 vanishes at every real time. The quadrupole statement is new in this supplement. It allows all radial Fourier indices and all five quadrupole components, with other degrees present.
* Thus the criterion is sharp for a nonzero field when the outgoing density uses only degrees 0 through 2. With no degree restriction it is sharp for a visible outgoing quadrupole or a nonzero limiting upper fraction of the weighted late field in degree 2. In the divergent case the combined 0, 1, 2 fraction tends to zero. Section 6 defines the ratio of weighted time-integrated spatial L² norms. It is not a pointwise ratio. Nonlinear mode coupling can still generate transient lower degrees.
* For example, L(x) = (1 + log x)^b with b ≥ 0 gives the threshold b > 1 in those classes. For an unrestricted field with higher visible degrees, the divergent direction is undecided.

## Results and scope

| Result | What was established |
|---|---|
| Theorem 1 and Lemma 2 | The slow quadrupole frequency curve can double back. Its squared pericenter has at most one minimum for small positive frequency. A complex continuation and two Abel equations separate the two energies. |
| Proposition 3 | The same proof applies in any even degree if the observed low positive band is carried by one slow pair. Other pairs may occur outside that band. |
| Theorem 4 | At every boundary of the all-time radial support of a visible free density coefficient, the supported orbits turning at that exact radius must supply every temporal frequency on the divergent side. Crossing orbits alone do not suffice. |
| Theorem 5 | In degree ℓ the energy and period projections must each have length at least c(1+ℓ)⁻³, with c depending on the star. The more precise condition needs only one fixed band. This yields sharpness under sufficiently narrow support in either variable, with no common degree cutoff. No claim that the power 3 is optimal. |
| Proposition 6 | A missing sufficiently low radial action removes the whole group of slow pairs near zero. Every observed support boundary then requires a nonradial resonant turn. In odd degree the latter requirement holds without the missing-action hypothesis. |
| Proposition 7 | For all sufficiently high degrees a smooth physical profile realizes full scalar spectrum and complete turning-frequency coverage at both actual support edges. A flat spectral multiplier makes its even correlation incompatible with every divergent rate. |
| Theorem 8 | For every degree all polynomial radial moments are analytic in free time on the divergent side. A nonlinear perturbation field that vanishes on a future half-line vanishes identically. |
| Theorem 9 | The integral criterion holds in all degrees under local spatial derivative bounds at the rate scale on all velocity moments at one free time, or on each radial density coefficient at accumulating free times. Neither condition has been deduced for arbitrary C¹ profiles. |

The proofs require no B1 sign hypothesis, interacting spectral exclusion or floating-point bound. The appendix contains finite exact rational sign computations with reproducible scripts. These are mathematical arguments with a self-audit, without an independent referee or a formal proof assistant.

## Workstream order

The priority is still the unrestricted higher-sector necessity problem. The optimal stretched-exponential question for general profiles and the general forward damping problem are separate targets. This supplement does not close either. The companion's specific forward obstructions continue to apply.
