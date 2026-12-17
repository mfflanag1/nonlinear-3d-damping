# Crossing a stellar energy barrier

15 December 2026 · Proposed proofs · Independent review pending

[23-page draft](paper/main.pdf) · [Source](paper/main.tex) · [Review guide](HANDOFF.md) · [Author checks](verify/AUDIT.md) · [Dependencies](DEPENDENCIES.md) · [Starting question](notes/CONTRACT.md)

**The critical force-only implication and Rung 7 remain open.** Earlier work required a pair of large spectral measurements on one scale. The new paper identifies a particular nonlinear transfer, puts two directions of propagation inside the **same small phase boxes**, and derives a geometric test for permanent confinement. That test allows arbitrarily rapid free winding. A second version uses only derivatives of a smoothed distribution.

## Scope

Use a classical nonnegative spherical gravitational Vlasov–Poisson solution in three space dimensions with bounded phase height, near a fixed isotropic Lane–Emden star of index \(1<k<7/2\) without a central point mass. The same solution must have a fixed negative stellar energy margin through a sufficiently large time \(A\). The first exit is the first occupied point to reach a higher fixed negative ceiling. A crossing by itself would say nothing about escape to infinity.

On \(N=2^i A\), stop \(I_N=[N,2N]\) at a hypothetical first exit. Compare to the **fixed star** using
\[
 D_I=\|F-F_*\|_{L^2(I_N\times\mathbb R_+,r^2\,dr\,ds)},
 \qquad d=N^{-1/2},\quad L=\log N.
\]
The baseline hypothesis \(D_I\le C_0 N^{-1}L^q\) corresponds to rms error \(C_0 N^{-3/2}L^q\) on full intervals. All observations may stop at the first exit. The time divisor is always \(N\), even on a truncated interval. No claim here derives the force hypothesis from initial smallness or replaces the star by a time-dependent fit.

## What the draft shows

* **Theorems 1 and 5.** A crossing needs at least \(N/L^C\) separated central passages on one scale. On each side of these events there are strong frozen predictions from the actual distribution. Each prediction needs many harmonics \(j\) near \(\sqrt N\), concentrated within powers of \(L\) of \(\xi=j(t_i-s)\). Here \(\xi\) is dual to the stellar orbital frequency \(x=\Omega(E,\ell)\). Equation (19) gives signed requirements on the nonlinear term (18) before and after a passage. Linear forcing and the remaining terms cannot supply them.
* **Theorem 6.** For arbitrary separated central readings, (23) reconstructs normalized mass changes using the same nonlinear term, with an error bounded by a positive power of \(d\) after summing absolute errors and dividing by \(N\). It uses a wider delay range and has a separate proof independent of the earlier maximal trajectory estimate.
* **Theorems 7, 9 and 10.** A crossing forces failure of a local approximation by translated angular profiles and requires radial velocity variation at least \(N/L^C\) in the stated average. Corollary 8 gives a sufficient test using the variation after removing a curved phase shift. No upper bound on an affine winding speed enters it.
* **Theorem 11.** In boxes with widths \(N^{-1}L^T\) in \(x\) and \(N^{-1/2}L^T\) in angle, both signs of \(j\xi\) must occur together. This uses the same time, squared angular momentum, frequency cell and angular interval. The readings and harmonics may differ. The affected tuples have measure at least \(1/L^C\) in (38). Equation (46) tests every direction inside each of these boxes.
* **Theorem 12 and Corollary 13.** The integrated absolute turning of level curves in scaled coordinates must reach \(N^{3/2}/L^C\), even for sufficiently accurate approximations in mean. An upper bound on the integrated number of tangencies to any one direction suffices instead. The direction count is invariant under affine shear.
* **Theorem 14.** After a specified convolution the scalar in (48) must have average absolute integral at least \(N^3/L^C\). A plane wave in any direction has zero scalar. Equation (53) gives a power saving for arbitrary bounded free data over a full interval. Equation (54) isolates the part of the interacting dynamics that is still uncontrolled.

## Three sufficient conditions for permanent confinement

Fix \(0<\epsilon<1\). For some \(\delta>0\) fixed for the entire future, allow the slower force rate \(D_I\le C_0 N^{-1+\delta}\). Impose **one** row on every scale through first exit. Use \(z=N\ell\), \(\ell=|X\times v|^2\), and integrate in \(ds\,dz/N\) over \(I_N\) and \(N^{-\epsilon/4}\le z\le N^{\epsilon/4}\). There is no division by the width of this \(z\) interval.

| Test | Sufficient upper bound | Reference |
|---|---|---|
| Integral of \(|\partial_w f|\) in physical radial phase area \(dr\,dw\) | \(C_0 N^{1-\epsilon}\) | (37) |
| Integrated absolute curvature of the levels of an approximant in scaled variables \((Nx,\sqrt N\,\theta)\) | \(C_0 N^{3/2-\epsilon}\) with averaged \(L^1(dx\,d\theta)\) approximation error at most \(C_0 N^{-\epsilon}\) | (45) |
| Integral of \(|H_\theta^2 H_{xx}-2H_x H_\theta H_{x\theta}+H_x^2 H_{\theta\theta}|\) in \(dx\,d\theta\) | \(C_0 N^{3-\epsilon}\) for the true law convolved at widths \((N^{-1},N^{-1/2})N^{-\epsilon/24}\) | (50) |

These are sufficient conditions on the evolving solution. No explicit numerical \(\delta\) is supplied. With velocity variation bounded by \(C_0 N^{2/3-\epsilon}\), \(0<\epsilon<2/3\), there is a proof independent of the companion's maximal path lemma.

**Unresolved step.** It would suffice to rule out the signed transfers in (19) or prove a power saving on the filtered nonlinear remainder of (54) under the baseline force bound. Fixed-width smoothing does not commute with the transport. Equation (52) applies directly only under smooth exact transport. Even a force-only confinement theorem would leave the initial-data damping and equilibrium-selection problem or the construction of a single confined recurrent field with an absolute gap. No independent proof verdict, priority claim or publication decision is attached to this draft.
