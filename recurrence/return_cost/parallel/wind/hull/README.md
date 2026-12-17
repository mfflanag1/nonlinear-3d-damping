# Velocity oscillations in a fixed stellar annulus

Start with [Folds in a fixed annulus at every late observation](local.pdf) ([source](local.tex)). The three manuscripts are local research drafts. Their analytic arguments require independent review.

## Principal claim

Theorem 1 uses the small launches of [A stellar force minimum that never recurs](../inputs/folds.pdf), Theorem 2. The force is spherical throughout. The transported phase law may be the simultaneous rotation average. The reference is a compact isotropic Lane–Emden star of index between 1 and 7/2, without a point mass. The sorted comparison has a strictly positive potential signal. Section 1 specifies the allowed perturbations and phase box.

At every sufficiently late time $T$, a set of radii and squared angular momenta of uniformly positive measure has at least $cT$ disjoint radial velocity intervals with endpoint phase values separated by a fixed $\delta>0$. All measurements fit in a fixed compact box. No common radius bound is assumed. Both derivative signs occur at a fixed discrepancy from launch. At any sufficiently close visit in phase norm each velocity half-line separately has this property. The selected lines may change with time.

For the sorted comparison itself, let $\Delta(T)$ be the excess of the squared force distance to the reference over its launch value. The resulting bound on a fixed compact phase box $D$ is

$$
\Delta(T)\int_D |\partial_w g(T)|^2\,dr\,dw\,d\ell\ \ge\ c T^2 .
$$

It holds at all late times, including arbitrarily sparse visits. The estimate allows a return sequence with sufficiently large gradients.

## Proof map

* [Velocity folds at every late observation](main.pdf) ([source](main.tex)) supplies the setup and Lemma 2. A minimizer with initial angle fixed and final angle free must start on a different material level on part of a chart. This paper also gives an independent estimate integrated over all radii, using the corrected action of [A gradient cost for each return to a stellar force minimum](../main.pdf). See its [period correction](../ERRATUM.md).
* The proof in [the compact annulus paper](local.pdf) uses the minimizer construction from the first paper. Its Lemma 2 compares physical chord angles on and off the chart. Lemma 3 groups hits of an arc on a ray by the gaps between hits of another material level. A long winding requires many alternations between separated heights. Sections 4–5 turn small counts into a common angular rate on a strip, contradicting the number of reversals forced by strict twist.
* Section 6 removes the visit hypothesis. Lemma 4 proves continuity of the limiting rates of minimizers by exchanging two lifted crossings. A strict corner improvement also covers a crossing with a tie. In Lemma 5 a nonconstant rate on an outer collar would force an intact material oval if the compact counts were too small. Only under this contradiction hypothesis is the inner material disk trapped.
* [A power bound for the growth of velocity folds](power.pdf) ([source](power.tex)) supplies the uniform argument using two ordered differences of minimizing paths. Theorem 6 of the compact annulus paper gives bounds by powers of the launch signal. It uses all radii at arbitrary times, a fixed compact interval at sufficiently close visits, and a time-density estimate for the compact test. The fixed-launch theorem at every late time on a compact interval does not claim uniform powers.
* Corollaries 7–8 cover all line directions, comparison with other profiles of controlled variation, and fractional seminorms. Section 8 also transfers the velocity oscillations to the unaveraged solution. Section 9 covers the additional launches of Theorems 8 and 10 of the earlier force-minimum draft. Theorem 9 gives a gradient cost at the full radial streaming maximum, including conditional means at fixed squared angular momentum. This uses the recentering estimate in §10 of that draft and the strict comparison in §2 of [Visits](../inputs/visits.pdf).

## Scope and checks

The argument does not give uniform confinement of all material particles, locate folds at the zero-height free boundary, or decide convergence of the force. Its phase comparison with another observation requires a variation bound on that observation. It gives no separation of arbitrary late force readings. Rung 7 remains open.

Run `nice -n 10 sh verify.sh` from this directory in the local project environment. It runs [finite controls](check.py) and builds all three PDFs with [build.sh](build.sh), keeping intermediates under the matching work directory. [The saved log](checks.log) includes control cases for reversed tilt order, ties, disjoint oscillation intervals, narrow peaks, and the conditional kinetic-energy identities. The checks do not certify the proofs.
