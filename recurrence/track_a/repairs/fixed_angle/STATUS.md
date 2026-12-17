# Successor copy for Track A

The source packet and the independent report remain frozen. This copy includes the corrected shell proof of chains Lemma 6, using one-dimensional radial Hölder after integration on each spherical shell. The critical condition is p > 3. Use the [revision instructions](../README.md) in place of historical build paths and review status below.

The two-population interval test concerns the fitted table. It does not rule out the perturbative branch of radial_range Theorem 6. The table requires the third population for zero spin. The revised verifier charges both velocity terms, checks both mismatch radii separately and rejects disabled assertions. The initial zero coefficient at degree five, order zero is explicit.

## Archived entry follows

# A fixed-angle test for stellar returns

**16 December 2026, New York.** Research draft and author checks. Independent proof audit pending. [Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Audit record](verify/AUDIT.md) · [Reentry](HANDOFF.md)

## Decision

At η = 1/√18 and δ/λ = 6 the second reflection plane is α = π/3. A low-degree fit gives a false impression of exact closure. The fixed-angle test rejects an entire family specified by the table on page 3, including a continuum of sixth-harmonic adjustments and arbitrary additional structure invisible to the tested moments. It does not exclude all detuned launches.

## Computer-assisted conclusion

[Theorem 1](paper/main.pdf#page=3) concerns the full nonlinear **orbital-plane equation** with stellar polarization. For each isotropic Lane–Emden star with 1 < k < 7/2 take three disjoint sufficiently narrow positive-width regular patches near the circular radii R, 2R, DR, with D sufficiently large and R then sufficiently small. The time unit may use the exactly tuned frequency. No point mass or spectral certification is needed. The proof uses the two-circle regularity estimate in the [pinned chains source](notes/inputs/chains.tex).

* The input condition is on the two **patch averages**. Through some sufficiently large finite angular degree N, their normalized errors relative to the table are at most 2×10⁻⁵ and 0.12 times that, in probability-area L². The real coefficient at degree and order six on the inner patch ranges from −0.0001 to 0.00020205620781. One can vary this coefficient with action. Large changes of patch mean zero and untested high harmonics are allowed within the stated smoothness, height, mean and symmetry restrictions.
* The inner average at the terminal time has reflection mismatch **greater than 2×10⁻⁵ already through degree 28** in the same normalization. Zero total spin is possible. The analytic argument gives neither a usable value of N nor numerical patch sizes. Closeness of the unprojected averages is sufficient.
* At the two endpoints with weighted input error at most 10⁻¹², each first-patch action has a bracket for the lifted longitude equation of M³ at φ = π/12. Throughout each bracket the height mismatch at any longitude root has absolute value between 0.00034 and 0.001, with opposite signs in the two experiments. This is a test at one longitude. A sign reversal by itself cannot restore reflection.

The finite arithmetic verifies the full polynomial transport residual and its interpolation error, with separate path enclosures. [Lemma 4](paper/main.pdf#page=5) transfers the estimates to smooth patches by comparing the trajectories of all particles. This transfer, the stellar limits and the stability inequalities are mathematical arguments subject to review. The floating Galerkin solver is used only for discovery and diagnostics.

## Analytic conclusion

[Theorem 7](paper/main.pdf#page=9) applies **if** an exact reflected solution has the stated smooth family of rational circles. The linearized reflection map misses infinitely many independent smooth action targets even when arbitrary finite-order angular Gevrey corrections are allowed. Adding finitely many correction directions cannot fix this. A nonlinear right inverse on the full target class with the specified finite-derivative estimate of exponent greater than 1/2 is also impossible. The proof uses closed-orbit cancellation and mixed oscillations of the turning radii. It does not show that the actual residual fails a compatibility condition.

[Proposition 8](paper/main.pdf#page=11) gives an exact identity and a necessary inequality for correcting a possibly failed shot. The shot's own reflection residual always telescopes to zero on any closed chain of its paired map. On a nearly closed chain the endpoint survives. The field response in the inequality costs O(N⁻⁴) on a mixed oscillatory test for a fixed angular H⁵ input norm. The constant depends on the background and test. This bound has not been turned into an exclusion for the entire branch.

## Evidence and limits

[Section 8](paper/main.pdf#page=13) recomputes the field at finite radius for k = 3/2. Two projected fits with residual below 2×10⁻¹⁵ still show paired height mismatches near 10⁻³. One scalar can be tuned to below 10⁻⁹ while the trace test at another point still fails. These numbers and the directly evolved eight-step diagnostics are numerical. Only the paired three-cycle and population tests in Theorem 1 are covered by the interval argument, on their own stated families.

**Rung 7 is open.** There is no exact double reflection here, no proof that a different branch cannot close, and no six-dimensional recurrence or forward damping theorem. The previous finite-visit result and its order of limits are unchanged. No external review, submission or release is implied.
