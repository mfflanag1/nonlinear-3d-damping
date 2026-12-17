# Proof review and reentry

Read [Theorems 1 and 2](paper/main.pdf) and §8 first. The comparison uses the absolute force deviation from the chosen star for the budget and the change after subtracting a time mean for the conclusion. Keep the reference frame fixed in the spatial estimates.

## What to try to break

1. In §2 check the period H, the correction B₁ and the half-turn identity against a radial flight. The chart extends over the center, the edge and across circular degeneracy at small energy. Only the chart at small angular momentum is needed. In the confined case the upper energy collar can be arbitrarily close to escape for the fixed family, with constants depending on that choice.
2. In §3 test the sum at zero frequency and at arbitrarily large plane index. Check the measure j dj dE, the bound on the spread of roots in (14), and the gain on a single speed band. Retain the angular weights. The two half-turns agree, so forbidden parities contribute zero. The upper bound is allowed to count more indices.
3. In §4 distinguish a label reaching the crossing set from a label inside the observation ball at a single instant. Test the dyadic sum on large impulses and the weighted residence argument. For hot labels verify that an orbit with large initial angular momentum cannot avoid early exterior detection and later reach the core. Use the effective energy barrier up to the first possible exit. Under uniform spatial confinement check instead the comparison forward from an interior hot visit.
4. In §5 redo the comparison with an adversarial time-dependent test concentrated in one restart interval. The source and test have separate rms factors. The initial error at a restart uses a global label estimate. Track which alternative includes the stellar response, and integrate the streaming derivative onto the fast average for that source. Its derivative is the precession frequency times the plane derivative. The bounded-angle and moving-axis terms still have to be included for the nonlinear source.
5. In §6 derive the coefficient D₁ of the second surface jet from the inverse mass equations. Test the possible leading cancellation, both sides of integer powers and the quotient by H. Check that the derivative cover extends through the exterior part of any fixed bound-energy collar. A numerical plot of the frequency derivative would be insufficient.
6. In §7 verify the invariant large-ratio projection before removing low speeds. At the longest time the detuning in (35) can grow like the plane index. Separate speeds with small derivative, bound their restricted image density, and check the final summability. In (31) the fourth term is essential when d²T grows.
7. In §8 take differences before rescaling. Send the family parameter to zero first at fixed dilation, fixed space radius and fixed interior interval. Check the harmonic remainder after the local Dirichlet solve. The stronger variance result uses the confined interior estimate and an integer number of periods. In the s = 1 argument use the enlarged radius as well as the longer observation time.

## Next mathematical question

Which residual forces can actually be supported away from the central crossing chart? For a confined periodic candidate with variance comparable to σ², (4) transfers that variance outside every allowed inner ball. A natural next test is to decompose an exterior annulus by energy and angular momentum, retaining both orbital frequencies and the mean-subtracted nonlinear response. A fixed-angular-momentum estimate degenerating toward radial or circular motion will need an overlap region with §3. Check whether stationary combinations of the two frequencies can supply the required exterior variance. A persistent oscillation of fixed shape under rotation alone would still fail the force-distance test.

The infinite-time question also needs a way to control late observations from the same initial datum. The proof uses the phase derivative at the start. One cannot assume it remains small at later restarts. For a negative result keep one uniformly confined datum at each tolerance and two sequences of times tending to infinity with an absolute force gap modulo rigid motions. For a positive result prove convergence to a single equilibrium shape.

## Reproduction

From this directory run `sh verify/reproduce.sh`. The script checks pins, repeats diagnostics and compiles in sibling scratch. See [audit](verify/AUDIT.md) and [inputs](DEPENDENCIES.md). The archive README gives the interpreter substitution for another machine.
