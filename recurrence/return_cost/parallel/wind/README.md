# Counting returns to a stellar force minimum

[Manuscript](main.pdf) · [Source](main.tex) · [Period correction](ERRATUM.md) · [Control output](checks.log)

Research draft, 16 December 2026. The common hypotheses are in §1. This is a necessary condition for approximate recurrence in the spherical-force problem. No motion with recurrent force or uniform bound on future support is constructed.

## Results for one launch

* **Theorem 1.** Uniform phase distance from launch stays strictly positive at late times. A phase $L^2$ near return forces phase defects of fixed height on a set of angular rays of fixed positive measure, with both derivative signs.
* **Theorem 2.** Each sufficiently separated near visit adds a fixed amount to a lower bound on weighted phase variation at subsequent observations. In particular for sorted launches near their scalar force minimum, $\Delta(T)\|\nabla_{r,w}g(T)\|_2^2\ge c n^2$ throughout the future after visit $n$. Here the derivative norm covers all radii on a fixed positive momentum interval. No bound on future support is assumed.
* **Theorem 3.** A sublinear sequence of terminal variations forces a vanishing time mean of weighted order reversals and of chart exits for the tested label band. The theorem does not ensure such a sequence.
* **Theorem 4 and Corollary 5.** Total variation in radial velocity alone is at least $c n$ after visit $n$. The count remains valid when line-crossing multiplicities are capped at the observation time. With common confinement one may optimize the direction of projection on each oval, and sets of measure at least $c n/T$ have at least $c n$ crossings.
* **Theorem 6.** For launches with an initial radial velocity translate in a fixed finite-dimensional span of interior smooth profiles and optional homologous expansion, the count applies to near maxima of the energy in a best fit from this span. It permits sign changes and different fitted profiles at different visits.

[Terminal order](TERMINAL.md) has a separate proof of the fixed-height estimate. [Repeated visits](REPEATED.md) is an earlier version with an extra hypothesis removed in the manuscript.

## Inputs and verification

Use the local manuscripts named in the bibliography. The finite backward inversion depends on the fold proof through §7 of *A stellar force minimum that never recurs*. Section 3 of the new manuscript addresses a nonzero period in the earlier §§11 and 13. The period sign for the excursion estimate uses *Twist of the stellar frequency map for isotropic Lane–Emden equilibria*, §3, continued into vacuum. No earlier file has been changed. Independent mathematical review remains open.

From this directory run `nice -n 10 sh verify.sh`. The script checks the process priority and one-thread settings, uses the specified Python interpreter with bytecode disabled, and builds three passes with pdfLaTeX. It rejects warnings and box errors. Scratch files go to the designated work directory in this tree. The script updates the local PDF and diagnostic log.

The controls in [check.py](check.py) are independent finite tests of the following proof steps.

1. The spurious $2\pi J$ period grows with the number of turns. A moving reference cancels it.
2. Time averages in an integrable model with strictly concave energy match (6), including equal and almost equal actions. The lower bound can fail for an inner action chosen too large.
3. Swapping the signed labels in the wrong order may increase cost. Contact can require an extra variation after sorting.
4. Real-line quadrature on four slits recovers the normalized Cauchy transform before the final scaling by its mass. An unweighted single interval has endpoint divergence.
5. The pair charge is compatible with holes. A decreasing selector could fit reversed ranks exactly, invalidating the argument.
6. A downward jump in the projected anchor position leaves no gap when the overall increase is strict. Reversing the jump or using too short an angular interval fails the test.
7. The projected variation of a spiral remains large under truncation. Many extra narrow teeth alone do not pass that test.
8. A small amount of matter far from the center can dominate the moment of inertia. The projection detects it even when the streaming energy itself is unchanged.

These checks are not an evolution of a self-consistent star and certify no asymptotic estimates.
