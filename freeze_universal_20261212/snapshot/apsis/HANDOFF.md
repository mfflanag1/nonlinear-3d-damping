# Handoff after the apsidal comparison

12 December 2026

## Current conclusion

[Theorem 1](paper/main.pdf) proves both partial apsidal signs globally on the occupied nonradial orbit domain. Its proof uses an exact comparison and needs no B1. [Theorem 2](paper/main.pdf) and the preceding [two-family result](../chords/paper/main.pdf) now cover the full octupole for every kinetic exponent 1 < k < 7/2. The three input releases remain pinned. [The audit](verify/AUDIT.md) separates the exact checks from the numerical experiments.

The next problem remains universal necessity of ∫₁^∞ dx/(xL(x)) < ∞ for existence of a nonzero perturbation field in the compact classical weak-return class. A counterexample would be an admissible C¹ outgoing profile with a visible density and the full positive-time free-field estimate at a divergent weight. The [companion correspondence](../paper/main.pdf) would then give a nonlinear counterexample. A phase perturbation invisible to density, or a scalar projection with a fast history, is insufficient.

## First review targets

1. In Sections 3–4 check the shape logarithmic derivatives, the normalized total mass lower bound and the direction of the quadratic comparison. The sign uses all intermediate pairs on the inner-turn side.
2. In Section 5 check Lemma 4 at the energy cutoff and follow the normalized measure comparison through (15). Verify the logarithm coefficient algorithm in Lemma 5 by an implementation independent of SymPy if desired. The numerator of each tail is an ordinary polynomial at every remaining integer.
3. For the octupole, the local ordered proof uses the one-sided wavefront estimate and circular endpoint argument in Sections 2–4 of the preceding supplement. The new geometry satisfies their hypotheses. A separate review of those arguments would be valuable.
4. The angular localization proof relies on the monotonicity of H₁(α,0) from the first supplement. An audit should keep the x = 0, α > 0 limit distinct from the zero-energy center.

## First unsolved degree

In degree four the labels (−1,2) and (−2,4) have frequencies with leading scale proportional to j at the radial boundary. The nonradial pair at Δ = 3π/2 is now handled once the sum of the slow contributions is absent on a short positive interval. Proposition 6 of the [first supplement](../threshold/paper/main.pdf) provides that absence if the two closed action supports together miss even one point of the specified small radial segment. The outstanding case contains the entire segment. Zero boundary traces and even flatness do not supply a missing point.

At frequency σ, the pericenter squared of label (−d,2d) is asymptotic to σ²/(8d² ℱ(α)²) for excess energies α bounded away from zero, in the notation of Section 4 of that supplement. The two branches for d = 1 and d = 2 can contribute to the same radius. Their circular radii squared are instead of order σ/d. Study the coupled Abel operators on the zero-density collar keeping *both* scales. The single-label continuation argument determines an amplitude by one real exterior trace. With two labels the real trace is a sum and that step requires a new argument. The useful target is disappearance of the **summed observation** on a band, which could be weaker than injectivity for both amplitudes.

## First odd case and large degrees

For degree five the low-frequency list comes from 3/5, 2/3 and 4/5, subject to the actual range of Δ. Theorem 8 shows that, at every sufficiently small positive frequency, a putative witness must have either two distinct same-sign labels incident at a common turn or two opposite signs with the wrong order. In the second case the positive label has strictly smaller ratio. Analyze the transition of a singular covector under a change of turn y = F(σ,x),

    η_y = η_x / F_x
    τ_y = τ_x − F_σ η_y.

A passage to a same-sign family can lose the positive temporal component. A proof that ignores this loss does not extend the two-family theorem. At small frequency, fixed-turn derivatives of σ have sign m and size comparable with |m| in the j coordinate. This offers a way to compare losses between different labels. The parallel-family model in the preceding paper is a check against arguments that only use nonzero endpoint velocities.

Proposition 9 realizes every edge frequency with any prescribed fixed multiplicity in angular widths Oₕ(ℓ⁻²). Such examples defeat a strategy based only on demanding higher fixed multiplicity. They still have an obstruction in a scalar correlation. Any construction aimed at disproving universality needs the summed vector field rate, including all radii. The optimal stretched-exponential problem and general forward damping are subsequent workstreams.

## Reproduce

From `nonlinear_3d_damping/apsis/` run

```sh
sh verify/reproduce.sh
nice -n 10 shasum -a 256 -c verify/SHA256SUMS
(cd .. && nice -n 10 shasum -a 256 -c verify/SHA256SUMS)
(cd ../threshold && nice -n 10 shasum -a 256 -c verify/SHA256SUMS)
(cd ../chords && nice -n 10 shasum -a 256 -c verify/SHA256SUMS)
```

Generated scratch files stay in `work/`. The release does not depend on the radial tree. No registry update, push or external review was performed.
