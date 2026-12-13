# Slow orbits at two radial scales

12 December 2026 · Supplement IV · Internal proof and self-audit

**Universal necessity is still open.** This stage gives new restrictions at the original C¹ regularity and proves the sharp criterion in degree four under several separate additional conditions. No counterexample to the full field estimate has been constructed.

[16-page manuscript](paper/main.pdf) · [TeX](paper/main.tex) · [Audit](verify/AUDIT.md) · [Handoff](HANDOFF.md) · [Checksums](verify/SHA256SUMS)

## What would a counterexample need to do?

Fix any isotropic Lane–Emden star with 1 < k < 7/2, without a point mass. Assume the outgoing perturbation is compact C¹, has zero invariant projection, is supported in the occupied energy sublevel and passes the companion’s positive-time free-field test with a divergent weight. The force rate is exp(−cΩ(t)), where Ω(t) = ∫₀ᵗ ds/L(1+s), L ≥ 1 is nondecreasing and C¹, xL′(x)/L(x) → 0, and ∫₁^∞ dx/(xL(x)) diverges.

* By the earlier releases a nonzero observation must have degree at least four.
* In degree four both slow families (−1,2) and (−2,4) must meet specified intervals of **squared** apocenters at every sufficiently small positive frequency. Near the center the endpoint ratio of these intervals tends to four. The test concerns closed projected supports, including their limit points.
* At each such frequency both families must reach angular momentum at least 4/5 − o(1) times circular momentum at their own energy on orbits whose excess energy is O(σ). This yields a sharp criterion for the rate if even one family stays uniformly below that fraction near the center. The number 4/5 is a necessary bound. Its optimality for the full problem is unknown.
* In **every even degree**, the first derivatives in angular momentum of all projected slow coefficients vanish at zero angular momentum for every interior energy. The same holds for second derivatives for C² data. These statements concern the projected slow coefficients. They do not require a gap in their supports.
* In degree four, if the profile is smooth near the central phase point and flat there, all angular-momentum derivatives vanish along one common short radial segment. This does not imply a support gap in C∞.

## What closes degree four in this supplement?

| Result | Additional sufficient condition for rigidity |
|---|---|
| Theorem 1 and Corollary 2 | The compulsory overlap fails along arbitrarily small frequencies. This includes the angular-momentum restriction above. |
| Proposition 3 and its extension | On a short frequency band the fourth longitude's amplitude on the specified overlap agrees with an expression admitting analytic or specified quasianalytic continuation in the outer turn. It need not agree outside that overlap. |
| Theorem 5 and Corollary 8 | Central smoothness and flatness, with quasianalyticity of the two slow coefficients as functions of angular momentum at zero for each sufficiently small fixed positive excess energy. No common radius of regularity is imposed. |

By the [companion correspondence](../paper/main.pdf), the integral is finite exactly when there is a nonzero perturbation field in the compact classical weak-return class with outgoing density in degrees 0–4 under these restrictions. It is also sharp for a visible outgoing degree four under the restrictions, with any other degrees allowed. A nonzero phase profile can be invisible. The claims do not exclude transient nonlinear coupling.

The two-scale test itself has a limit. Proposition 9 constructs smooth physical profiles in every even degree at least six whose first nonzero slow coefficients cancel in **both leading equations**. The full observed field fails the rate estimate in these examples. The cancellation only disproves sufficiency of the two leading equations.

## Dependencies and checks

The arguments use [the first](../threshold/paper/main.pdf), [second](../chords/paper/main.pdf) and [third](../apsis/paper/main.pdf) supplements. They do not use B1 at fixed energy, an excluded spectrum, a numerical sign hypothesis or a perturbative amplitude bound. The optional quasianalytic continuation step invokes [Fürdös, Theorem 7.4](https://arxiv.org/pdf/1805.11320v2). This is an internal mathematical draft without independent review or formal verification.

From `nonlinear_3d_damping/junction/` run `sh verify/reproduce.sh` and `nice -n 10 shasum -a 256 -c verify/SHA256SUMS`. Five scripts reproduce their logs. The four input releases remain unchanged.
