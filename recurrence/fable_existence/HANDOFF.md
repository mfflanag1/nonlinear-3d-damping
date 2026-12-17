# Review and re-entry

**Rung 7 is open and this package does not close it.** The package contains one manuscript on instability of spherical equilibria, its checks, and a record of which routes to Rung 7 were tried.

| File | Content |
|---|---|
| `paper/main.pdf` | Self-contained manuscript |
| `STATUS.md` | Each claim with its state and limits |
| `DECISION.md` | Screen of the three doors and the reasons for the choice |
| `verify/AUDIT.md` | What each script tests, controls, errors found and corrected |
| `verify/reproduce.sh` | Reruns the checks and rebuilds the paper (about 7 minutes) |
| `WORKLOG.md` | Chronological notes, including dead ends |
| `PACKAGE.sha256` | Pins. Check with `shasum -a 256 -c PACKAGE.sha256` |
| `milestone.json` | Local pending record. Nothing was sent to the registry |

## For a blind hostile review

Read the paper before `verify/AUDIT.md`. Please try to break these points first.

1. **Lemma 13.** Derive the identity for the x1 derivative of the shell potential from scratch, with signs. Check that the star drops out because the test function vanishes on it.
2. **Lemma 14.** One fast angle, slow time bounded, uniform on the support. Is the average of the force on the eccentricity vector computed with the right measure? Is the factor 1/3 right?
3. **Lemma 15.** Can the two parts of the shell always be placed as claimed for every M and every annulus? Is the order delta, eta, Lambda, kappa free of circularity?
4. **Lemma 10.** Self-adjointness for real exponents uses evenness in v. Is every element of the class really a function of energy and angular momentum?
5. **Section 4.** Uniformity of the remainder on the cone and the zero count in the variable t.
6. **Section 9.** Constants must not depend on the starting time -n. Check the support argument by comparison with the static flow, then the gain of one derivative in Step 2.
7. **Theorem 7 and Section 8.** Added last, in the final hour, and reviewed once. Check the sign of the logarithm below the edge, and for part (b) that no orbit of the star or of the connecting matter has a frequency at or below that of the mode.
8. **Corollary 6.** Check that the class of launches and the phase set are exactly those for which the conclusion is drawn.

## Next mathematical decision

The most useful open step is the fate of the solution h of Theorem 5 for t to +infinity. Its launch does not depend on any horizon, so a persistent force gap together with a bounded support would settle Rung 7 negatively. Two separate facts are missing.

* **Confinement.** No argument here keeps the support of h bounded for t > 0. For light exterior matter the energy of each particle is an adiabatic quantity only.
* **No settling.** In the computed radial example the oscillation saturates and shows no decay up to t = 3000. A proof would have to control trapping at the resonance. A C1 time periodic limit is not available in general (wall W3 in `DECISION.md`), so the natural limit object is a time periodic solution of lower regularity that h approaches weakly.

## A lead for the negative direction (heuristic)

Two observations suggest working with a light shell outside the star and not with the star itself.

* Exterior spherical matter exerts no force on the star. So the star cannot damp the shell, and the law of the shell may have zero slope where needed. Wall W3 then concerns the shell alone. By Theorem 7 such a shell can have an isolated undamped mode. Inside the shell only harmonics of order about omega/Delta and higher are resonant, and a narrow shell makes this order large.
* Keep only the main resonance of the unstable radial shell of Section 4 and zoom in on it, so that the law increases away from the resonance on both sides without end. In this model the total radial action is conserved besides the energy. Let K be the change of the particle part of energy minus omega times action. The law is smallest where this quantity per particle is largest, so K >= 0 for every rearrangement. K minus the field energy W of the perturbation is conserved. A launch with K - W = -e < 0 therefore keeps W >= e for all time. Such launches exist because the shell is unstable.

This is not a proof for the real shell, for two reasons. Its law returns to zero at its outer edges, where K can be negative. And the action is conserved only up to nonresonant terms. 

The particle code does not decide whether the balance holds (`verify/action_balance.log`, five runs on one shell). One run agreed to 2.5% of W from t = 400 to 800. With twice as many particles K - W is -21% of W at t = 600. A second estimator differs from the first by up to 41% of W after t = 500. The exact energy, which should be constant, drifts by more than W in every run. From t = 900 on K - W is negative in all runs with a small enough time step, which may be a real drift of the action. A code that conserves energy to a few percent of W is needed for this test.

An all-time bound for the drift of the action, including the matter at the outer edges, together with a bound for the support would give persistent motion. Neither is available. I also looked for an exact substitute. Besides the energy, the linear momentum and the distribution at each angular momentum, only the total angular momentum is exact. It does not help, because the star can take up angular momentum from any nonspherical pattern.

A cheaper target is a conditional statement with checkable hypotheses for one explicit shell. It would have to avoid assuming a decay rate.

## Boundaries

* No existing file, archive, audit, git state or registry was changed. All work is in this folder.
* The two-quadrupole reflections and `chains/` equation (45) were not touched.
* Companion results used only for comparison: `tumbling/paper` (Forward XVI) and `periodic_revision/paper`. No proof here depends on them.
