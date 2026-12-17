# Delayed relaxation of a compact star

14 December 2026 · Research manuscripts · Author checks only · Independent review pending

[Rate obstruction, 10 pages](rate/main.pdf) · [LaTeX](rate/main.tex) · [Orbital clocks, 19 pages](paper/main.pdf) · [LaTeX](paper/main.tex) · [Review guide](HANDOFF.md) · [Checks](verify/AUDIT.md) · [Proof inputs](DEPENDENCIES.md)

## What this would settle

Theorem 1 of **Delayed relaxation of a compact star** gives a negative answer to the uniform inverse-square rate question for initial phase \(C^1\) neighborhoods, even after requiring one common compact phase box at all future times. The argument applies at each fixed compact isotropic Lane–Emden star with \(1<k<7/2\), without a point mass. The claim is a proposed proof, subject to review of the manuscript and the identified inputs.

Choose one finite window length \(H>0\). There are solutions \(f_i\) and delays \(T_i\to\infty\) with

\[
 T_i^2\inf_D\left(\int_0^H
 d(F_{f_i}(T_i+s),D)^2\,ds\right)^{1/2}\to\infty .
\]

The fit allows any one spatial \(L^2\) field per window and fresh rigid motions at each time. The result excludes a uniform \(t^{-2}\) or \(t^{-5/2}\) bound even with a common waiting time and without a smallness factor.

* The data preserve the original mass and Hamiltonian, have zero center, momentum and spin, and have connected positive phase sets. Every member stays in the same fixed phase box for the entire future. The phase error tends to zero in \(C^1\) uniformly through the observation window. Phase supremum and force \(C^1\) errors tend to zero uniformly over the entire future.
* The proof uses spherical force. An angular momentum factor removes every axis of phase symmetry while leaving the force unchanged. The theorem imposes neither stellar areas for each positive level on angular momentum slices nor control in arbitrary higher norms.
* At each fixed packet amplitude the force actually converges to the stellar field at a stretched exponential rate with a datum-dependent constant. Each launch is placed \(L/\sqrt\varepsilon\) before a pulse of order \(\varepsilon\). For every fixed \(L\) the estimates close as \(\varepsilon\) tends to zero. The product of delay squared and pulse size is of order \(L^2\). A diagonal gives the divergence.

**The qualitative part of Rung 7 remains open.** These are different data. Their absolute pulse sizes go to zero. They give no fixed positive late gap on one orbit, no failure of datum-dependent decay, no convergence theorem for an open initial class and no conclusion for evolving nonspherical forces in general.

## What the second paper adds

**Orbital clocks and confinement in a compact star** concerns a different set of estimates. Its initial size is the square root of a relative convex energy. The conclusions below do not enter the rate theorem.

* Theorems 1–2 track a regular packet in the potential shifted by its stationary first variation through the onset of a fold of the energy levels. The forward theorem needs a continuous leading mode with regular scattering profile and no leading point component. The focusing construction uses a specified law strictly before the fold. It also allows vanishing errors in the paper's scaled energy distance. The time variable here is \(\varepsilon t\).
* Corollary 7 predicts the focusing force from the initial law and its measured potential. Theorem 8 exhibits a filtered pulse predicted too early by the unadjusted linear theory. It can have a nonvanishing scaled error at any fixed phase \(C^1\) tolerance. No positive lower bound uniform in the tolerance is asserted.
* Theorems 9 and 11 use a one-sided limiting force history and a band with at most two overlapping harmonics. The minimum energy and the sharp launch gradient through the fold are attained by laws with the stellar positive set and exact slice areas. Before the fold, vanishing local \(L^2\) phase gradients require strictly more energy by (40). A strict gap also holds through a short interval beyond a finite fold. Neither finite measurement inversion nor a global post-fold law follows.
* Theorem 3 gives a common support box through \(c_0\varepsilon^{-6/5}/\log^2(2/\varepsilon)\) for the full spherical energy class with a fixed negative initial margin. Each particle's stellar energy changes by \(o(1)\) over little-oh of that scale starting at any time with the specified negative margin. This improves the exponent \(47/45\) in the earlier paper. The proof still incurs a cumulative cost at fixed amplitude.

## Review and reproduction

The archive includes both prior proof inputs. Run the [strict runner](verify/reproduce.sh) with sh from this directory on a fresh extraction using the interpreter described in the archive README. The twenty diagnostics are checks of formulas and mechanisms. None proves the continuum estimates. No peer review, priority, submission or public release is asserted.
