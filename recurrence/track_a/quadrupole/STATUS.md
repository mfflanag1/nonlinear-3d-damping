# Two extensions to the Track A review

Research drafts · 17 December 2026 · Author checks only

Start with [the full field](averages/main.pdf) and then [the quadrupole](paper/main.pdf). Each uses the included [seven-page companion](input/gap.pdf), identical to the original Track A packet. The two extensions are independent of one another. This supplement advances the first question in the earlier handoff. Keep the two archives separate.

## What is new

**All angular degrees.** Assume the stellar energy ceiling in (1) throughout the interval, and let δ bound the phase error in L². Two sufficiently long averages of the potential differing by a fixed fraction of δ in field norm require a signed change of order δ in a finite list of polynomial moments of stellar energy and vector angular momentum. Their spanning interval has length at least c/δ. The list depends on the fraction. The proof gives existence of the list without a degree bound. It permits arbitrarily late intervals and fast instantaneous fluctuations.

[Corollary 3 and Proposition 4](averages/main.pdf#page=4) identify a subsequential limit at inverse-amplitude time. Intermediate averages converge strongly to an even potential determined by the projected phase error. The instantaneous normalized field converges weakly in space-time. [Theorem 5](averages/main.pdf#page=5) shows that from zero projected initial data a nonzero limit requires a nonzero discrepancy in the quadratic term. The critical case of phase size comparable to the launch can have nonzero initial projection. No general uniqueness for nonzero data is claimed.

**Degree two.** The signed error in [the proof of Theorem 1](paper/main.pdf#page=5) is supported at angular momentum at most a constant times the bandwidth μ. The filtered force in a shrinking band at μ = ε^(1/18) has late upper bound C ε^(5/9) under the future ceiling and launch assumptions, including zero response of the filter at zero frequency. The gain uses the linear stellar flow derivative estimate in Lemma 3. The earlier fifth-power estimate would give only ε^(1/42) beyond the square root. The exponent is neither a time-decay rate nor asserted sharp.

## Independent review request

Work on copies. Check the input equations (4) and (5) and Lemma 4 in the companion, including the centered translation slice. Then try to break the following steps.

1. In the full-field paper test the two real analytic angular momentum intervals separately, including the surface-crossing region. Check the null set and the dependence on the oriented plane. The angular average of a spatial lift ignores orientation, while the phase average need not.
2. Recompute (7) and (8) with the gravitational sign. Check the compact approximation in phase L² before estimating any derivatives. Neither net has quantitative dependence on the tolerance.
3. Verify weak convergence and the order of limits in §5. Check the Taylor argument strictly inside the cutoff and the separate volume argument in the exterior. Look for an illicit product of two weak limits.
4. Check the zero-trace proof in §6 starting with the angular bracket. At each fixed positive J the stream has two square-integrable angular derivatives. No integrability of 1/J across the radial edge is invoked. Audit disintegration, the time extension and the local commutator at exponents 2 and 2.
5. In the quadrupole proof check the uniform edge slope, positivity of the smoothed cutoff, the fixed-time return derivative on both blocks, all powers of μ and the sign of the residual after the Poisson pairing. Retain the term involving the actual error in the thin region in phase space.

## Reproduction and controls

Run `sh verify/reproduce.sh` after extraction. The default Python is the project interpreter. Set TRACK_PYTHON for a different environment. Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3, TeX and Poppler were used. The replay checks the manifest, both byte-exact logs, three clean builds and matching PDF text.

* [Quadrupole code](verify/quadrupole.py) and [log](verify/quadrupole.log). Five Lane–Emden stars, nine energies each. Compare direct advances with the slope integral at J = 0 obtained by subtracting the constant inverse square root in the angle formula before taking the limit. The maximum sampled relative discrepancy was under 0.000003. A quadratic opening fails. For a smooth degree-two lift compare exact velocity cap volumes with the tangent-disk limit. Directly integrate all 36 variational entries between apocentres on nine selected orbits. The in-plane square and normal trace and determinant tests pass, while omitting the rotation fails.
* [Means code](verify/means.py) and [log](verify/means.log). A prescribed drive tests the two separate terms in the work identity on stellar trajectories. Rotation of a numerically integrated period distinguishes the plane mean from a spherical mean. A Cartesian ring torque agrees with the projected angular derivative and rejects a missing divisor. A scalar product control exhibits lost covariance. These are diagnostic examples. They do not establish self-consistent dynamics or rule out fast fluctuations.

## Next test

In (11) subtract the slow field from the instantaneous potential. Test its product with the normalized phase error against a polynomial velocity derivative on a slow time interval. Decide whether the signed integral tends to zero, even when the instantaneous field variance stays positive. Treat resonant equal-frequency pairs first. Controlling only the means cannot justify the substitution. The zero-data implication concerns a scaling limit. Time horizons beyond that scale, the common energy ceiling, and single-orbit relaxation or recurrence remain open.
