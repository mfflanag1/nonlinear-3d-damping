# Proof review and next experiment

Start with [§10 of the paper](paper/main.pdf) and [the exact hypotheses](STATUS.md). The fastest path to the recurrence claim is Theorem 10, Lemma 11 and Corollaries 12–13. Read §9 for the two-visit argument, §8 for the orbital coercivity estimate, §7 for action variation, §3 for the bound energy margin and §2 for the stellar period derivative. The proof of the force cost in (35) does not use the exterior current estimate. The last interior conclusion of Theorem 10 does.

## Attack these steps first

1. In Lemma 11 initially there is only uniform potential and force closeness. Verify time-integrated convergence of the variational matrices on distinct-turn paths, including sequences approaching a center crossing. No pointwise bound on the density error at the center is available at that step.
2. On constant circles above the largest exceptional action \(A\), simple connectivity excludes lower holes and connectedness excludes higher islands. Absence of positive atoms supplies the interior point in the second argument. Check separately when there is no positive circle above \(A\).
3. Verify the residual height \(O(A)\), velocity volume \(O(A)\), and the response \(O(A^2)\) in the potential through two spatial derivatives. The projection in §8 is onto fixed radial orbits. Its variance is bounded above by the variance after projecting only on energy.
4. Differentiate the return in the dimensionless initial radius at fixed angular momentum. With apocenter \(\lambda\) and \(D=\sqrt I/\lambda\), the absolute derivative error is \(O(A^2/D^2)\) and the reference derivative has size \(\lambda^2D\). The relative error is \(O(\sqrt A)\) when \(I>A/2\). Check the implicit-root estimate before dividing by the small crossing speed.
5. For Corollary 12 trace convergence is on almost every circle along a subsequence chosen for that circle. Strong volume convergence alone would not preserve holes. Verify the Fatou and uniform-integrability step, the patchwise transport comparison in integral norm, and the last application of the strict energy comparison.
6. For Corollary 13 check the first-moment test against translations, the two weights at opposite endpoints, and the packing of visit times. The comparison pulses show the power eleven cannot be lowered using those inequalities alone. They do not solve Vlasov–Poisson.

For the separate current result, inspect the coordinate derivative at fixed frequency in §3, the partial orbit integrals with moving radius in §5, the zero extension across both turns in §6, and the suppression of the final free term. Lemma 6 uses a material circle at one late time and a non-atomic intermediate height, even if the limiting action law has plateaus.

## The remaining decision

Fix the stellar shear family in §9. Two estimates on one solution would now suffice for a negative witness. Prove a common forward phase box across the small family, and prove positive upper Banach density for one fixed regularity test per solution. A bounded time average of a superlinear integral of the gradient along one sequence of long intervals is enough. An initially bounded derivative or a sequence of isolated low-cost times does not imply that condition. Ordinary shearing can make gradient costs grow indefinitely while preserving all level areas.

A complementary route is to analyze the dynamics with gradients escaping every such test. Derive field convergence from cancellation in the filamented distribution, or find a field obstruction that survives weak phase limits. Bounds on the force and energy alone do not supply the missing compactness. The exterior estimate has different hypotheses and cannot be inserted into this branch without a new propagation argument.

Keep the full nonradial question separate. For data with nonspherical fields the angular momentum slices and the averaged transport equation both fail. None of the results in this packet gives the angular coupling needed there.

Reproduce from a disposable copy with the [script](verify/reproduce.sh). No dependency on another local manuscript is required at runtime. The checks are described in the [author audit](verify/AUDIT.md).
