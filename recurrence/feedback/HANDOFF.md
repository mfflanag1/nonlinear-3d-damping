# Referee guide and next mathematical step

Read the [paper](paper/main.pdf) and [input ledger](DEPENDENCIES.md). All results in this packet await independent review. The two examples answer different questions.

## Shortest path to the uniform-rate obstruction

Start with §14, Theorem 15, especially (47)–(48). Its proof needs the geometry, initial symmetries and surface bounds in §§2–4, the frequency division part of §6, the work identity (34), and the response and alignment arguments in §§12–13. The power-counting obstruction there does not need the changing-coordinate construction in Lemma 9 or the second variation in Lemma 11. Read the definition of the angular components in §§8 and 11.

1. Recompute the Jacobian (7), the sign of the frame rotation and the gain in the energy derivative of the position at fixed q. Check the case k close to one. Verify the two-observation estimate on true paths, the weighted convexity bound near the star's edge and both estimates for the truncated Newton gradient. In §14 the initial radial corrections are away from this edge.
2. Verify the two-parameter mass and energy correction and the additive O(λ²) loss in the comparison inequality. The limit used to prove it is taken with λ/Y tending to zero. The degree-four initial projection of the changed core is exactly zero. Check that choosing A large before c small is consistent with every bound, particularly the coefficient of the free current.
3. In §14 differentiate the first averaged approximation. Its first derivative error in L² is O(ζ), enough for the source estimate because ζ ≤ η. The signed remainder starts at zero. Use the energy flux b times the field, estimate the near part by the supremum of the remainder and verify the endpoint extension. The work coefficient Tζη² equals c.
4. Recompute the direct tide using physical time on a Kepler ellipse. Distinguish the angular degree from frequency in the orbit plane. In (43) check the completeness of the stellar invariant tests, the sign of the projection and the normal derivative jump in (44). The test in (45) is a gradient of compact support. The applied harmonic pairs to zero, leaving a measurement of actual core density.
5. In §13 allow even an arbitrary nonnegative target of the right mass. Check why it cannot use two distant copies under translation. Verify the common lens argument and the transfer from weak averages to selected good times after deleting a set of vanishing measure. In the degree-two case a large negative reading in the low window also separates the fields. The bound uses the minimum of the even Legendre polynomial strictly above −1.

## Additional attacks for the nonlinear response

* In Lemma 9 check the primitive before the inverse averaged flow, including energy dependence. Only the angle-independent map pushes the regular source and test in the estimate. The full map pushes the signed remainder. Check the energy drift (29) at fixed physical position, the change of volume form, both endpoint extensions and the cancellation of the angular Fourier factor. The energy divisor and work saturate different inequalities in (6).
* In Lemma 10 check degree zero, two and four in (33). The change to the comparison current immediately after (35) is needed for continuity. Suppressing its oscillating part by size alone misses a full factor of T.
* In (39) take the exact finite-width first variation out before taking the grazing limit. In (40) hold axial momentum fixed when changing angular momentum. Derive the coefficient from a tilted orbit independently.
* In (41) distinguish the degree-four Newton field from its fourth in-plane harmonic. Verify the absence of a second division by nine, the mixed kernel coefficient 8/(105π²) before the cusp factor and the two time convolutions. Check the cubic error for smooth narrow strip probabilities. At k = 3 verify the absence of a second variation in the quadrupole.

## Reentry

The quantitative target is now the behavior for ζ = Tλ/b of fixed positive size. In the first construction the new comparison coordinates handle the leading drift in J and frame. Energy differentiation in §15 still costs ζ b d/(T r⁴) at frequency width r², while work costs Tζr². In the direct-tide example a first averaged approximation also needs ζ ≤ η. Treating the full interior force as a rapidly changing error is now wasteful if its dominant part follows (43). Try to estimate the response remaining after subtracting a time-dependent solution of that projected equation. Weak convergence alone gives no such estimate. Check the derivative of this subtraction near zero orbital frequencies before inserting it in a modified energy.

A result at fixed ζ on a fixed slow interval would still leave two tasks. Prove a common phase box for all future time, and exhibit a positive gap at arbitrarily late times on one orbit, or establish convergence for a precise open class. Increasing N while changing data cannot accomplish either task. The finite-window rate obstruction only concerns classes that contain these data.

Run `sh verify/reproduce.sh` in this directory or follow the portable archive instructions. Use a fresh copy for independent tests. The local receipt is pending. No registry write, release or external review is part of this packet.
