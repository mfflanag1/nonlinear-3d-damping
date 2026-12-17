# Rung 7 · A fixed datum with recurrent force shapes

14 December 2026 · Research drafts · Independent verification pending

**Decision on the question as posed.** The proposed examples disprove convergence for all sufficiently small data in the specified norms when one compact phase bound is required for the entire orbit of each individual solution. The result holds near each compact isotropic Lane–Emden star with 1 < k < 7/2. Each example uses the same fixed initial condition at every visit, no point mass and no external field. Two sequences separated by a quarter period have a fixed positive gap in global spatial L² of the field after taking the infimum over translations and rotations independently at each observation. Its size can depend on the datum.

[Start with the standalone 13-page proof](../periodic/paper/main.pdf). It takes the force shape distance to be the minimum mismatch under rigid motions. Each solution is smooth, nonnegative, with a connected open positive set, connected nonempty velocity fibers, a fixed occupied ball, stellar mass and energy, and zero center and momenta. The small displacement examples stay close to the reference in phase C¹, H¹, L¹ and force C², L² for all time. A second choice yields large repeated offsets of the primary from the fixed center of mass despite initial closeness.

**How the examples differ**

| Smallness and localization | Periodic solutions | Several incommensurate frequencies |
|---|---|---|
| One support bound along each orbit, phase C¹, H¹ and L¹ small | [Periodic](../periodic/STATUS.md) | [Several intervals](../intervals/STATUS.md) |
| One common support bound across the family, phase H¹ and every fixed finite Lᵖ small | [Interior](../inward/STATUS.md) | [Nested](../nested/STATUS.md) |
| One common bound across the family and phase C¹ small | Open | Open |

The outer examples use a distant thin population whose radius diverges along the sequence. The interior examples require large phase values in a small set and omit fast radial particles from the center. The several-frequency variants have trivial spatial rotation stabilizer at each actual time and force limit sets containing cubes of any prescribed finite dimension. Their proofs have additional dependencies.

**Exact conserved quantities.** [The 14-page paper](../casimirs/paper/main.pdf) tests any finite list of C¹ integrands when the full phase distribution above an arbitrary fixed level a is already prescribed. There is a precise derivative criterion on (0,a). In particular any finite list of positive integer moments can be prescribed at their stellar values. Among finite lists of powers above one, requiring the power 1+1/k forces rigidity at fixed stellar mass and energy. The latter implication uses the established constrained energy minimum. Full equimeasurability therefore remains impossible for nontrivial examples at that energy. For power constraints with no exceptional exponent, Theorem 4 gives the sharp coefficient for exterior mass of order a^(1+2/k) as a tends to zero and the radius tends to infinity.

**What is unresolved.** The new proofs have had author checks only. They do not establish how typical recurrence is, a positive theorem on another open class, or decay rates for that class. The force gap can become very small. The main quantitative proof needs no external spectral statement. The constrained extension cites two external theorems. The old instability, recurrence and scattering manuscripts are not inputs to these constructions.

The [reading volume](paper/companions.pdf) contains the seven related proofs with local numbering and linked contents. See the [reentry guide](HANDOFF.md) for dependencies and the [author checks](verify/AUDIT.md) for reproducibility. An independent audit of the previous central-limit papers is outside this packet and did not examine the results above.
