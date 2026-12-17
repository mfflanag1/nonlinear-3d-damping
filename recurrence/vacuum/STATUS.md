# Stationary vacuum frequencies and later phase reversal

13 December 2026 · Author drafts pending independent verification

**Rung 7 is open.** The forward question concerns one fixed small datum and one uniformly confined star for all future time. These arguments study a two-sided family of excursions and a separate test at any candidate reversal time. They give no example of repeated absolute force gaps and no theorem of relaxation for an open class.

## What the particle test detects

[Main paper](paper/main.pdf) · [source](paper/main.tex)

For a regular orbit on the open energy cutoff let x* be a positive channel frequency stationary in angular momentum at fixed energy. Let m be the first nonzero tangential order and λ = k − 1 + 1/m. Moving into the occupied actions increases the frequency locally in the normal direction. A definite contact has a local minimum along the cutoff as well. Integrated power always uses scaled Fourier measure dη/(2π), with physical frequency x = δη.

* **Theorem 1** uses energy transmission on true particle paths that start in a fixed neighborhood and below the cutoff by at least Cδ. Return to the incoming distribution suffices. Visits confined to low angular momentum alone do not give this input here. Assuming the finite-frequency conclusion of XXVI, the unweighted orbit coefficient at the contact has vanishing integrated power on each shrinking inward frequency interval, also within any bounded multiple of δ on the other side. The conclusion covers both sides if the boundary frequency drops on a neighboring arc. This works throughout 1 < k < 7/2. The field itself could still have power invisible to this coefficient.
* **Lemma 3** is a separate one-dimensional rigidity result. For a real, mean-zero, finite Fourier force decaying exponentially in time, equality of initial and final asymptotic momentum for every angle and an open interval of time-zero momenta forces the entire force to vanish. No smallness is required. The passage back to the star uses an estimate over a whole frequency band in Lemmas 4 and 5.
* **Theorem 2 and Corollaries 6 and 9** concern definite contacts of λ ≥ 3/2, allowing regular resonances at the same level, with no simultaneous center, corner, circular stationary or other exceptional meeting in that degree. They assume earlier signed-response and phase estimates. The exterior side is excluded even without future visits. Axial order zero is excluded on both sides. With the energy transmission above, a surviving signal would need a strictly positive first-order shift and a corresponding isotropic kernel vector invisible at every contact. Injectivity on each such eigenspace would exclude it. We have no general proof of that injectivity.
* **Without local transmission**, a positive first-order shift must already have zero trace at every contact with λ < 2. A zero first-order shift needs a visible component at λ = 3/2. The thin-layer estimate of Lemma 8 is what rules out a zero shift above that endpoint. Corollary 7 separately allows λ > 1 for exterior exclusion when there are no regular meetings.

The hypotheses include the incoming weakly streaming law, δ comparable to ε³, and a two-sided force and spatial regularity envelope of size at most Kδ² exp(−δ|t|). Results apply per fixed star, level, degree and order. Dependencies include the as yet incompletely checked XXII–XXVI arguments and the regular-chart part of [the circular paper](../outward/paper/main.pdf).

## What a later reversal would cost

[Four-page note](paper/branch.pdf) · [source](paper/branch.tex)

Choose a sufficiently early point of a fixed growing branch of XVIII, with amplitude A₀ and growth rate δ. A one-sided time test uses a wider detuning range than the earlier two-action test. It suppresses constant and affine later linear responses down to cutoff tails. At any subsequent exact axial reversing crossing, either the two tested nonlinear source integrals have combined absolute cost at least cωA₀/δ, or the peak of the force error plus its spatial gradient on the observation ball is at least cA₀/δ². The test is uniform in the elapsed time. The initial threshold depends on the streaming strength. The note does not show that both alternatives stay small, and the second involves a gradient.

## Reproduction

From this directory run `sh verify/reproduce.sh`. The runner checks pins before and after, recomputes the four local diagnostics and three inputs, and compares extracted PDF text after clean three-pass builds under ../work/vacuum/. See [audit](verify/AUDIT.md) for limitations and [handoff](HANDOFF.md) for the next decisions. The receipt is local and pending. No publication or registry change is made.
