# Next attack on universal necessity

Read [Theorem 10](paper/main.pdf), then Theorems 1 and 3, Proposition 8 and [the self-audit](verify/AUDIT.md). The previous handoff for degree four is [here](../junction/HANDOFF.md).

## Decision problem

For one star and one sufficiently high degree choose \(I=[A,B]\) in the small positive central square. Let \(d(\sigma)\) denote the dimension over meromorphic frequency germs of analytic spatial tests with the following property. For every interior chord \((a,b)\) through this frequency and allowed label, the equation
\[
 \int_a^b \frac{v(\omega_{nm}(a,b),s)
  \cos(m\chi-\omega_{nm}(a,b)\tau)}
 {\sqrt{(s-a)(b-s)Q(a,b,s)}}\,ds=0
\]
holds as a germ in **both** endpoints. The frequency in the integrand moves with the endpoints. A kernel at one point can be larger than this space. In particular \(1/s\) at zero frequency does not establish a persistent identity.

If \(d\) is constant on the real axis, the construction gives a visible counterexample to the divergent-weight implication. A single change does not prove necessity. For generic endpoints it is enough to rule out a change across the following list for positive frequencies.

1. At \((A,A),(A,B),(B,B)\), follow the new or disappearing label.
2. At a stationary interior diagonal, only a one-sided local maximum can be missed. The sign follows from the transverse derivative in the squared difference of the two radii. Open straight-side tangencies have both signs on the interior and do not cause a change.
3. Only finitely many labels occur on bounded bands. For fixed degree and sufficiently large frequency the ratio \(\Delta_y/T_y\) is bounded on the compact square and the level maps are decreasing. The diagonal end values then give the only possible events.

## Concrete routes

* Near a missed vertex the bigger space of analytic tests has a finite basis extending through the event. Pair each member with the entering label as an analytic function of the two turning radii on the interior side. To rule out a loss it suffices to prove these functions vanish. On a noncircular corner this is a two-variable Taylor test. At a circular corner, use mean and difference coordinates and the regularized angle in the arcsine integral. Track the harmonic index before taking any limit. The first nonzero coefficient may occur at very high order.
* A different sufficient condition follows from the proof of Theorem 10. If all the local meromorphic spaces embed in one global even real analytic finite-rank family of spatial tests with locally independent frames, the same weighted projection works on that larger family. Extending a local annihilator as an arbitrary smooth function does not meet this condition.
* A computational experiment should target a specific extra label and a contraction-based compact equation from Lemma 7. The bounds would have to include all spatial Taylor tails. Ordinary discretization of the chord matrix confounds very small singular values with exact identities. At high frequency smooth spatial tests can have extremely small orbit coefficients by cancellation. The scripts here do not infer rank from a floating-point matrix.
* The conditional proof needs only a single star and degree. The algebraic identities for the normalized cubic star make it a natural starting example. The degree cutoff in Lemma 5 is existential. A numerical example in a small degree needs its own certified covering paths before invoking the reduction.

## Reproduction

From this directory run

```sh
sh verify/reproduce.sh
nice -n 10 shasum -a 256 -c verify/SHA256SUMS
for directory in .. ../threshold ../chords ../apsis ../junction
do
    (cd "$directory" && nice -n 10 shasum -a 256 -c verify/SHA256SUMS)
done
```

The earlier five releases stay pinned. No changes to the radial project or any registry are required.

