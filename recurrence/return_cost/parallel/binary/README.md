# An exterior companion forces a change of shape in a live stellar system

Local mathematical draft, 16 December 2026. [Manuscript](main.pdf) · [Source](main.tex) · [Checks](check.log)

The original single-solution recurrence problem remains open. This draft tests a dilute companion in a fixed annulus beyond the initial star. It gives a departure at every companion mass in the tested class. It does not produce a second late shape or exclude persistence with a changing primary.

## Main results

Take a common phase box, a centered solution of stellar mass, a primary initially equal to a nearby rescaled polytrope, and a transported exterior population of mass $m$ with initial velocity Lipschitz bound $\delta$. Allow a bridge of phase height $O(m)$ through both regions. The exterior population stays in the annulus and leaves an angular gap on every great circle. The hole positions may change arbitrarily and can instead be tested in phase space on Kepler ellipses. The exact hypotheses, including a larger primary class, are on pp. 1–3.

* **Theorem 1, pp. 2 and 7–8.** Persistence through $m^{-1/3}$ requires $m\le C\delta^3$. At every mass, persistence through $T=K\sqrt{\delta/m}$ requires a lower bound $c(m/\delta)^{5/4}$ on the time-averaged global $L^2$ force distance to the nearest force shape seen through $c/\delta$. The nearest time, translation and proper rotation can be chosen anew. This excludes rigid rotation and short relative periods. A sufficiently light localized companion and longer relative periods remain possible.
* **Corollary 7, p. 8.** For separation from the launch alone the primary may have arbitrary internal structure and dynamics, provided at launch its force is close to a monopole on the enlarged annulus. An exactly screened nonspherical primary suffices. No period, orbital stability or subsequent separation from primary particles is assumed.
* **Equation (13), p. 9.** The exterior force pays a fixed cost on every later window of a specified length if the population persists. This compares to the central monopole alone. It does not require later phase derivatives.
* **Theorem 8, pp. 9–12.** At mass comparable to $\delta^3$, persistence to times $T$ with $m^{1/3}T\to\infty$ requires all limiting normalized launch populations to live on finitely many energy shells. Each shell has bounded surface density. Almost every label in the limit must couple through its orbital work to an actual stellar mode at an integer multiple of its mean motion. The possible frequencies form a countable set. The proof does not assume absence of embedded eigenmodes, nor establish any such mode.

## Proof dependencies

The manuscript is standalone. It uses ordinary Sobolev estimates, local compactness, elementary Kepler mechanics, and interpolation and Hilbert space facts. There is no hypothesis from earlier project drafts, simulations, external proof review or numerical spectral data.

1. Lemma 2 uses the phase gap to limit occupied speed length on each velocity ray, sorted by the integrated force error on the actual particle. Lemma 3 combines this with the initial velocity slope, giving a bound on the phase square integral and spatial density without later velocity derivatives.
2. Lemma 4 proves a coercive energy inequality for a centered primary using mass and one nonlinear Casimir. Equation (8) contains the two-constraint matrix. Its negative determinant handles the entire stellar index range. The center removes the dipole kernel.
3. Lemma 5 proves separation through any fixed multiple of $m^{-1/3}$ by controlling every primary particle on the provisional interval. Lemma 6 gives a density bound on every interval starting at launch. Theorem 1 only needs early control of the primary for its force comparison. Its later estimates test the total force and retain the cloud self-force.
4. The spectral extraction uses Lemmas 2–5 and the true work integral. Any surviving harmonic solves the weighted linearized equation. Orthogonality in the positive constrained energy form gives countability. No exchange of an infinite-time and a small-mass limit is required.

## Reproduction

Run from the project root with the approved niceness and single-worker limits.

    nice -n 10 sh recurrence/return_cost/parallel/binary/reproduce.sh

The [script](reproduce.sh) writes intermediate output under recurrence/work/return_cost/binary, checks the build log, and refreshes the manuscript PDF and the local check log. [check.py](check.py) tests the Gram determinant at 49 rational indices, powers in the prefix estimate, the role of the velocity slope, homogeneous-ball interpolation, and signed work on a simple orbit. It also checks the auxiliary precession calculations of [RESERVE](RESERVE.md). None of these diagnostics verifies the nonlinear theorem. The final run passed with a warning-free 12-page PDF.

[Earlier working notes](EXPLORATION.md) keep the initial estimates, the intermittent-gap variant, and a broader radial comparison problem. For the current statements use the standalone manuscript. The work is local and has not been independently reviewed.
