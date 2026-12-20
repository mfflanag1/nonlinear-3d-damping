# 15D · Internal audit and reproduction

19 December 2026 · [Paper](../paper/main.pdf) · [Scope](../STATUS.md) · [Proof guide](../HANDOFF.md)

**Review status pending.** This is a self-audit. The claims are analytic. The scripts have zero evidentiary weight for existence, injectivity, convergence and the stated inequalities. In particular no computed orbit is used to choose a sign at the continued singularity. C-NEG and Rung 7 remain open.

## Checks on the proof

| Issue | Check in the manuscript | Limit |
|---|---|---|
| Real blowup and second zero | Lemma 2 bounds the free coefficients strictly on opposite sides of \(9/50\) using explicit inequalities and shows that the descending branch reaches zero at nonzero slope. | The sign change takes place in the analytic continuation of the inward equation. |
| Two-leg separation | Lemma 3 restores speed on each double circuit, with first residue at \(Q_j^5\). Theorem 1 tests the pushforward in frequency through two derivatives after smoothing. | The nonzero-frequency argument alone leaves the entire static ambiguity. |
| Static injectivity | Lemmas 6–8 construct arbitrarily large regular starting slopes, noncommuting returns, uniform estimates on partial words and a nonvanishing displacement at the chosen slope. Theorem 5 chooses one small box only after bounding all paths. | There is no quantitative conditioning estimate for recovering measures. |
| Oriented reading | Lemma 9 uses the exact return variation. Theorem 10 uses reversed conjugate circuits, the leading two-period polynomial and distinct real outer turns for the zero-frequency scaling ambiguity. | Only the measured combinations are identified. |
| Moving core | Lemma 11 differentiates the full Cartesian return. Theorem 12 stops interior paths at their first exit and bounds the discarded mass separately. Theorem 13 uses the first time moment on each smaller core. | Strong transported-profile convergence also uses the spatial derivative. |
| Self-consistency | Proposition 4 compares actual radial excursions. Theorem 15 uses one frozen radial field for both directions and all limits, and tests the true Poisson difference after subtracting its core constant. | The \(d^{5/2}\) lower scaling example is for a prescribed force. It is no wave construction. |
| Independent route for one launch | Theorem 17 filters the noncrossing population below the radial frequency floor and sends time to infinity at fixed finite order of the mixed difference. | Pinning or rapid core convergence is used here. No uniform control of growing continuation orders is claimed. |

## Paired diagnostic controls

[trace_checks.py](trace_checks.py) · [Output](trace_checks.log)

* Exact fractions locate the first collision within the first family at \(36/5\). A nearby rational power has no collision in that finite search. Polynomial arithmetic checks the two signed radial comparisons, changing one coefficient on each side to violate the test.
* A series recursion tests the first nonzero double-circuit residue, with the odd term removed as control. Composition through degree five tests the commutator at five rational rotation arguments and fails with the quartic defect erased. A zero-frequency scaled-label equality fails at nonzero frequency.
* A complex fourth-order Runge–Kutta calculation on a two-root contour uses 4096 circle panels. It compares the two periods with beta integrals, extracts the quartic defect by symmetrization and extrapolation, and compares the return derivative to the transported volume factor. Reversing one period, setting the defect to zero and changing the variation exponent fail. These are floating-point checks on one contour.

[flight_checks.py](flight_checks.py) · [Output](flight_checks.log)

* The two exact fourth differences give \(-72/343\). Reversing one shift fails. Additional fraction checks distinguish the strict band margin from its endpoint and the correct circular Jacobian from a sign reversal.
* Trigonometric sums test the two time directions of the frozen comparison. Using the same turn sign on both fails. A toy root formula separates scaled labels that would coincide if the scale were dropped.
* Midpoint quadrature at two turning pairs checks the subtraction of \(\pi\) in the apsidal angle against a \(2\pi\) control. A translated slab at three widths tests the force ratio power \(5/2\) against \(3\). These finite examples do not integrate a self-consistent star.

## Package record

There are 21 local hashes, [10 input pins](INPUTS.sha256), 31 pages, 17 numbered results and 34 labeled equations. The pins cover the contract, Stream A and the observation draft. They establish the exact versions used here. They carry no approval of those sources.

## Offline replay

From the package root run `sh verify/reproduce.sh --with-inputs`. The option checks each pinned read-only input and compares the third line of the campaign contract verbatim against the status and TeX source. Plain replay checks the local package without reading the predecessors. Neither mode writes an input or a registry. The script uses Python in isolated mode with bytecode disabled and warnings promoted to errors.

[replay.py](replay.py) requires an exact inventory, disallows symlinks and extra files and compares the evidence hashes in the local receipt. [PACKAGE.sha256](../PACKAGE.sha256) covers the receipt and all other package files except itself. The receipt binds every listed file except itself. Neither file vouches for independent review.

Each diagnostic is run in a new process. Standard error must be empty and standard output must match the corresponding log byte for byte. Each failing control is an intentional change in a finite calculation. The script fails if the control passes.

[build.sh](build.sh) uses three pdfLaTeX passes with shell escape disabled, a fixed source epoch, no PDF trailer ID or creation date and package-local temporary paths. The last two auxiliary files must agree. Any final warning, overfull or underfull box, missing character or undefined reference fails the build. Poppler counts, extracts and renders all pages. The replay checks for empty pages and missing references and compares the ordered result and equation labels with [build.log](build.log). It does this twice, sequentially, in separate fresh directories. Both PDF byte streams must equal [the distributed PDF](../paper/main.pdf). Scratch directories are removed on exit.

The recorded environment used Python 3.15.0 with its standard library, pdfTeX 1.40.29 from TeX Live 2026, Latin Modern and Poppler 26.02.0. PDF byte identity is a same-toolchain test. Changes of fonts, TeX packages or floating-point libraries may change bytes. There is no network or installation step.
