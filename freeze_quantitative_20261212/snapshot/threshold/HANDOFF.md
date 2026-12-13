# Handoff for the universal threshold

12 December 2026

## Start here

Read Sections 1, 6 and 7 of [the supplement](paper/main.pdf) and Section 6 of [the companion](../paper/main.pdf). All new files for this stage are under `nonlinear_3d_damping/threshold/`. No external audit or git operation was used. The parent release and radial tree were left alone during this stage.

## A precise remaining problem

Fix one degree ℓ ≥ 3 and one real spatial harmonic Y. Is there a real admissible C¹ outgoing profile with nonzero free density in Y, whose summed observed field satisfies the positive-time rate for some divergent L? The correspondence makes such a profile a nonlinear counterexample. To rule it out, it suffices to prove vanishing for every harmonic separately. There is no need for estimates uniform in ℓ for that reduction. Visibility concerns the outgoing density. A nonlinear field can contain a degree that is absent from its free limit.

Write σ = nν + mμ with radial angle frequency ν = 2π/T and longitude frequency μ = Δ/T. At fixed σ only finitely many pairs are possible for a fixed degree. In squared radius s, each regular arc contributes an integral of its amplitude times

```
cos(mχ − στ) / sqrt((s − a)(b − s)Q(s)),      a < s < b.
```

There are two coupled endpoints and the same amplitude occurs at both. The signs of the endpoint cosines are 1 and (−1)^n. Coarea should be used only on regular charts. Testing in a frequency band avoids dividing by a vanishing gradient. Treat the sum before taking the one-sided temporal boundary value in Proposition 8 of the companion. Giving separate decay to the individual amplitudes would change the problem.

## What a divergent-weight witness would require

1. The density coefficient is confined to a fixed interior annulus for all real free times. Its time zeros as an entire radial function are discrete. Each polynomial radial moment is analytic in a strip.
2. At each actual support boundary every frequency occurs among the supported turns. The energy and period projections satisfy Theorem 5 even on the short band used there. The same band cannot be supported by a tiny period interval just because the longitude indices cover many radial spacings.
3. In odd degree both boundaries require a supported nonradial resonant turn. In even degree the same is necessary unless the union of slow supports contains a whole initial segment at j = 0. This is a closed-support statement. In particular a zero trace on that line need not remove the line from the support.
4. At each free time some finite velocity moment escapes the indicated local spatial derivative scale. The visible density coefficient itself escapes that scale except at isolated times. None of these requirements contradicts C¹ regularity by itself.
5. A single scalar Fourier transform with full support proves little. Theorem 5 excludes profiles in arbitrarily narrow period boxes with that property. Proposition 7 shows that even full coverage by turning orbits at both boundaries is insufficient for the rate.

## Mathematical checks most likely to pay off

**First test the true high-degree obstruction.** Use a regular rectangle in squared turning radii with both partial derivatives of Δ nonzero. The edge variation argument of Proposition 7 supplies many channels at every frequency. Keep the real-valuedness relation between opposite indices. A counterexample needs the entire radial observation to have the rate after summing over channels. Producing a positive scalar spectral density proves neither the required vector estimate nor the action regularity. If imposing time symmetry to simplify a construction, the two-sided derivative requirement on the summed spectrum is legitimate there.

**For a rigidity proof, study what the two endpoint equations determine jointly.** On a common crossing interval with zero observation, Proposition 6 gives analytic continuation of the sum. It needs the absence of partial crossings on that interval. If turns fill it, the real part contains exterior integrals of several unknowns. The continuation of one unknown in Section 5 then ceases to be justified. Any proposed propagation theorem needs to address the rectangular construction, the support restrictions and the one-sided estimate simultaneously.

**For an independent proof review**, check the covariance comparison of two different measures in Section 3, the endpoint perturbation in Section 4 and the order of continuation and real trace extraction in Section 5. The turning test and temporal moment arguments can be reviewed independently of the Lane–Emden slope computation.

## Other targets

For the stretched-exponential question first fix the data scale and the norm being optimized. The companion already treats individual packets and gives a necessary and sufficient test on the positive-time transform of the summed observation. Those results do not determine an optimal general data-to-rate exponent. For forward evolution the companion gives finite-horizon lower bounds. It remains to identify which conditions on initial data can persist and yield a forward upper bound. This stage prioritized the universal threshold.

## Reproduction

From this directory run

```sh
sh verify/reproduce.sh
nice -n 10 shasum -a 256 -c verify/SHA256SUMS
(cd .. && nice -n 10 shasum -a 256 -c verify/SHA256SUMS)
```

The first command uses the requested Miniforge Python and one process at a time, sets the numerical thread counts to one, suppresses bytecode and writes comparisons under `work/reproduce/`. It requires the parent `verify/star.py` for the two orbit diagnostics and a local pdfLaTeX and Poppler installation. The shipped PDF is unchanged. The hash lists cover selected deliverables and exclude scratch products.
