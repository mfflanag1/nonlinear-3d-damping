# Referee guide for exact constraints

Read [the source](paper/main.tex) and the [companion proof](../periodic/paper/main.tex). The unproved dependencies to challenge are listed below. Neither the earlier central-force audit nor the historic instability series certifies this work.

1. Test the reduction to a span on the open low-value interval when there is an atom at the threshold. Check the normalization of the two-constraint minimum, identification of all minimizers and the role of translations.
2. In Lemma 2, check the uniform Fréchet derivative at the energy minimum in the weighted space V/r². Test compactness of the derivative, the subtracted constant at the outer boundary, the energy coarea projection, and the radial kernel. Recheck regularity when the modified volume law crosses the reference stellar edge in §7.
3. Check the energy row of Lemma 3 with the Newton variation computed before averaging. In the finite-dimensional solve at positive bridge, verify the order of the choices, uniformity on the shrinking parameter ball and the distinction between unmatched initial trials and actual motions.
4. Verify that deleting the low-energy connector preserves strict overlap and that the signed integral never reaches a high value. Confirm why there is no final dilation and why the primary slope target changes. Track the sign and coefficient of the unavoidable excess.
5. In Theorem 4, first read the upper bound independently. Challenge the near-minimizer compactness step, the sign in the dual energy inequality, the cap at infinity and the possibility of very small values on enormous phase volumes. The limiting cone has a monotonicity constraint.
6. Test sharpness with a minimizer having flat portions or unbounded trace at zero. Verify moment correction after joining, independence of the energy row for every finite nonexceptional power list, smoothness of the actual composed law, the primitive cancellation in the small energy row, and the exterior mass in a translated ball. Take the accuracy and threshold limits in order.

The proof of the force gap depends on Sections 2–7 of the 13-page periodic paper. The five diagnostics here are author checks only. A further target is a common spatial bound with phase C¹ smallness, which the large-radius method cannot supply.
