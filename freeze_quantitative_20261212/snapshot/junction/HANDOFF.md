# Handoff after the two-scale tests

12 December 2026

The live question remains universal necessity of the Ingham integral in the compact nonnegative classical weak-return class. Start with [the manuscript](paper/main.pdf), [the self-audit](verify/AUDIT.md), [the frozen contract](CONTRACT.md) and [the previous handoff](../apsis/HANDOFF.md). The [companion](../paper/main.pdf) turns either a proof or an admissible visible counterexample for the free observation into a nonlinear result.

## Exact case still alive in degree four

For small positive σ there are two slow families and a possible conjugate pair at Δ = 3π/2. The nonradial pair can be removed by the ordered proof as soon as the **summed slow observation** vanishes on any open subband for all spatial tests. The full observation is already zero on the two spatial collars. At each admissible cut in either slow family the other must meet the closed interval specified by Theorem 1. In particular both must approach the center at j/jc ≥ 4/5 − o(1). Neither of the two first derivatives can carry a radial signal. The fourth amplitude cannot have the continuation from the overlap in Proposition 3 on an entire small band.

For smooth centrally flat profiles, each slow amplitude is flat in j at every energy of a common short segment. The remaining case allows nonzero functions flat in j and amplitudes with no declared higher regularity. An example of a radial envelope flat across j = 0 is exp(−1/j²). Multiplying by this envelope does not on its own evade Proposition 3, since the envelope is analytic on j > 0. To escape that proposition an additional failure of continuation is needed in the squared apocenter coordinate.

## Work to pursue

1. Study the two coupled real boundary equations with both actual amplitudes present on [B′,B]. In the notation of Proposition 3, write the right trace on the initial interval as a term determined by the analytic left trace plus a linear operator on the fourth amplitude. Its two contributions sample the argument b and the smaller argument θ(a₂(b)), asymptotically b/4. Their combination agrees there with an analytic germ even if neither term is individually regular. Determine whether the combined germ must continue with real values. An analyticity assumption on each separate term would lose the remaining case.
2. Test the opposite possibility by prescribing singularities on a single interval in log b and following their changes of scale under θ∘a₂. At a fixed small frequency a nonzero solution of the collar equations alone would only disprove a possible intermediate lemma. It would still need to assemble into a real C¹ profile through j = 0 with a positive-time rapid bound on the total field. No separate label estimate follows from that bound.
3. In odd degree five the core issue remains simultaneous nonradial families at ratios 3/5, 2/3 and 4/5 when the stellar range permits them. In arbitrary even degree first use the alternative after Corollary 2. The null example in Proposition 9 defeats any direct inversion from only the two leading equations in degrees ≥ 6. The exact coupled observables or additional scales are needed.

## Review priorities

* Check the second-kind continuation through the fold and the use of only two initial real equations. Verify orientation of the upper trace in the quasianalytic variant of Proposition 3.
* Check the common angular-momentum derivatives in Theorem 4 by direct differentiation in an apocenter frame. The signed momentum parameter varies initial velocity while holding energy fixed.
* Check that each low-order Taylor limit in Theorem 5 is identified on the **whole original energy segment**. The size of an analytic disk may deteriorate with derivative order. The energy segment cannot.
* Compare the three-family construction to a true counterexample criterion. It cancels two leading terms and has a detectable nonzero scalar observation at another frequency.

## Rebuild

From `nonlinear_3d_damping/junction/` run

```sh
sh verify/reproduce.sh
nice -n 10 shasum -a 256 -c verify/SHA256SUMS
for directory in .. ../threshold ../chords ../apsis
do
    (cd "$directory" && nice -n 10 shasum -a 256 -c verify/SHA256SUMS)
done
```

The earlier releases remain separate. This work did not update a registry, touch the radial project or use external model review. The optimal stretched-exponential range and general forward dynamics are still separate workstreams.
