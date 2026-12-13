# Forward II — slow evolution of orbital planes

12 December 2026 · Manuscript claims after author self-checks · Independent review pending

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Checks](verify/AUDIT.md) · [Review guide](HANDOFF.md)

## What changes for the forward problem

The candidate theorem starts with a nonlinear Cauchy solution near each compact isotropic Lane–Emden star, \(1<k<7/2\), without a central mass. It requires no scattering hypothesis, spectral exclusion, computer-assisted bound or sign of the precession derivative.

* **Theorems 1 and 2.** With zero momentum, bounded data, relative convex energy \(O(\epsilon^2)\) and a bounded limiting population of orbital planes, the projected perturbation on \(\tau=\epsilon t\) solves a closed nonlinear transport equation in the limit. The potential comes from the stellar response to that population. Time averages over growing physical windows of shrinking slow length track that potential modulo translations. The slow limit is subsequential in general. It is unique for an initial population supported away from \(j=0\), and under the separate comparison criterion of Proposition 6. Initial quadratic energy at its constrained minimum gives uniform strong convergence along the subsequence with a constant first-order translation correction, without a radial-edge cut or inversion symmetry.
* **Lemma 5 and Proposition 7.** The stationary second moment of the fast motions contributes zero torque. The residual field in local mean square can live only in the closed span of translations and genuine nonzero-frequency linear eigenfields. The point spectrum has not been excluded.
* **Theorem 8.** On an open dense set of smooth compact interior directions satisfying the moment constraints, the integrated squared error relative to any fixed alternative field on \([0,T/\epsilon]\) is at least \(c\epsilon\). This remains true after removal of time-dependent linearized translations.
* **Theorem 9.** On a nonempty relatively open set of such directions the shape changes at order \(\epsilon\). There are two separated positive slow-time intervals. Every field in the later interval differs from every field in the earlier one by at least \(c\epsilon\) in gradient energy norm even after arbitrary translations and rotations. A pure degree-two slow field initially develops degree four. Approximation and the minimum-energy argument transfer this separation to ordinary fixed smooth rays.

The topology for directions in the last two results is the relative test-function topology with zero mass, center, momentum and total angular momentum variations. Neither assertion is about density of good or bad solutions at a fixed amplitude. The ninth theorem excludes even an amplitude-independent \(o(1/t)\) estimate uniform along those rays relative to a single shape allowed to move rigidly. In particular the usual uniform \(t^{-2}\) and \(t^{-5/2}\) proposals fail in that setting.

## Limits

This does not decide relaxation of each small datum as time tends to infinity, rates with unrestricted amplitude-dependent constants, or modulation that changes the reference shape. For general unprepared data time averages leave open instantaneous fast oscillations. See [Forward III](../rotating/STATUS.md) for a separate pointwise result through a logarithmically growing slow interval. The [original forward paper](../forward/STATUS.md) is unchanged.
