# Forward XIX · Reentry after the first-return obstruction

[Status](STATUS.md) · [Paper](paper/main.tex) · [Audit](verify/AUDIT.md)

Read the [original remit](../../handoff/CODEX.md) and [XVIII handoff](../HANDOFF.md). Keep the entire previous packet intact. The baseline tag forward-xvii-audit-20261213 peels to 8a08350edbb137d532c1f3ef08351d71f1d4c939. Use `nice -n 10 sh handoff/check.sh` from the project root and `sh verify/reproduce.sh` from this directory. All scratch belongs under recurrence/work/. Keep one BLAS thread, reduced priority and the specified interpreter. No contact with the separate auditor, no model routing, pushes, registry writes or edits to other releases. If the independent XVI–XVII review arrives, use [intake](../../handoff/INTAKE.md).

## Where the first-crossing search now stands

Read Theorem 1 and Corollary 2 first. The force bound is global on each chosen time half and stronger than an \(L^2\) bound. A pure quadrupole branch that remains comparable to its linear extrapolation in that norm cannot undergo an exact reversal during the bounded trapping-scale interval. The comparison is uniform in the axial phase. The action and field tests in §8 use no finite-mode construction. Check the residue and force normalization independently before applying the modal test.

An essential difference from XVIII is that an approximate phase match is already costly. For a sequence of approximate matches the leading constraint comes from the time integral of work on the layer with width \(\delta\). Do not use exact scattering invariants for a nonzero jump. Equation (23) is an integrated convergence conclusion. The stronger equalities for individual trajectories are reserved for exact return.

## Highest-value next problem

Determine the actual size, duration and spatial regularity of the **first nonlinear departure** as streaming tends to zero. On a specified branch normalize the extrapolated seed at \(\delta^2\) and center time there. Track the quantities
\[
 M(t)=\sup_{r\le t} e^{-\delta r}\|F_f(r)-F_*\|_{\mathcal X},
 \qquad
 P(t)=\sup_{r\le t}e^{-\delta r}|\mathfrak a(f(r)-\bar f)|.
\]
Separate three possibilities.

1. Prove a uniform past bound on \(M(t)/|b|\) through a fixed positive fraction of the scale. A local unstable-manifold radius depending arbitrarily on \(\varepsilon\) cannot do this. The force norm of the linear eigenfunction is controlled by Lemma 8. For the nonlinear step try an integral equation for the averaged distribution in the resonant variable \(y\), coupled to the global quadrupole via the projected Vlasov equation of §7. Preserve the true trajectory reset in Lemma 3. The small denominator is differentiated once and costs order \(\varepsilon/\delta\) in integrated size.
2. If \(M/P\) grows, locate what carries the extra field. A time-coherent even nonradial component with physical carrier \(\delta\ll|\xi|\ll1\) still violates Theorem 10 for an exact pulse with the envelope. That theorem does not bound the sum of many individually small coefficients. It gives no direct exclusion at a fixed nonzero physical frequency.
3. If a much larger pulse emerges, a new scaling is needed. For \(B/\delta^2\to\infty\) the bound on motion in \(y\) in §5 no longer holds. Libration and separatrix crossing, tilted-plane changes and the derivative cost must be reanalyzed. A long nearly flat pulse also invalidates the integrated exponential bound. Neither case can be dismissed by extrapolating Corollary 2.

A useful alternative is to extend the field test below the carrier scale in all planes for a nonsymmetric exact orbit. When \(|\xi|=O(\delta)\) the normal may turn by order one. The signed one-plane calculation has no general three-dimensional replacement yet.

## What settling Rung 7 would still require

A no-loop result in this regime does not decide arbitrary fixed-data relaxation. If a candidate connection survives in a different regime, first test the exact phase residual of XVIII Corollary 9, then the crossing matrix (31) **in XVIII**, and derive a way of retaining previous absolute gaps while adding new ones. Sending a single delay to infinity can lose the second gap. Uniform compact support and one fixed datum are essential. The evidence in this packet is author-level and the local milestone receipt is pending.
