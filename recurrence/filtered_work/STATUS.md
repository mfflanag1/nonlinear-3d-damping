# Nonlinear work in a stellar core

15 December 2026 · Proposed proofs · Independent review pending

[24-page research draft](paper/main.pdf) · [TeX](paper/main.tex) · [Review guide](HANDOFF.md) · [Checks](verify/AUDIT.md) · [Dependencies](DEPENDENCIES.md) · [Starting question](notes/CONTRACT.md)

**Part of the nonlinear term in [the companion's (54)](inputs/flux.pdf) now has a power saving for a single interacting solution. The full estimate and permanent confinement from the critical force norm alone remain open.** The new result is (S) on page 22. The full nonlinear term also admits two replacements, with errors decaying as a power. The replacements themselves have no established decay in general.

## Problem and scope

Use spherical classical gravitational Vlasov–Poisson in three space dimensions, a fixed isotropic Lane–Emden star of index \(1<k<7/2\), no point mass, bounded phase height and a fixed negative stellar energy ceiling. Only use the part \(I\) of a dyadic window \([N,2N]\) through a possible first crossing. The assumed bound is
\[
 \|F-F_*\|_{L^2(I\times\mathbb R_+,\,dt\,r^2dr)}
                       \le C_0 N^{-1}(\log N)^q .
\]
On a full window this gives root mean square error \(C_0 N^{-3/2}(\log N)^q\). The comparison uses the same star throughout. The paper assumes this estimate. It does not derive it from initial smallness.

In coordinates \(x=\Omega(E,\ell)\), radial angle \(\theta\) and \(z=N\ell\), where \(\ell\) is squared angular momentum, the target \(\mathcal B_N\) in (3)–(4) measures an angularly differentiated convolution of the nonlinear Duhamel integral. It uses one anchor per interval of length \(\sqrt N(\log N)^D\) and widths \(N^{-1}(\log N)^{-J_0}\), \(N^{-1/2}(\log N)^{-J_0}\). A crossing would force an inverse logarithmic lower bound on a selected scale, by the preceding paper under its guard assumptions.

## What the new estimates give

* **Theorem 8, pages 22–23.** Write \(d=N^{-1/2}\), use short blocks of length \(h_2\asymp d^{-1+\rho}\), \(0<\rho<1/100\), and put \(\tau=h_2d\). For an angular harmonic \(j'\) with \(d|j'|\) in band \(K\), at the end of each short block retain the transverse frequencies
  \[
             |\xi|\lesssim N K\,\tau^{31/32}.
  \]
  Here \(K=1\) includes the smaller harmonics. The error in (53) is bounded in weighted root mean square by \(C(\log N)^C M^C\tau^{1+3/32}\) for \(M=d^{-p}\) with \(p\) chosen small. It holds even for the transport discrepancy of bounded functions of the phase density. For the nonlinear integral, the retained part is small in the norm of (54) even with absolute values before summing the blocks. Very high angular bands are also negligible. The cutoff is applied **before** the long free rotation to observation. The example on page 24 explains why moving the cutoff past that rotation would change the result.
* **Theorems 1 and 3, pages 2–11.** The full integral can be computed to power accuracy from actual distributions at short block starts. Propagate an entire observation in the fixed star, compute the Poisson gravity of that free evolution, and integrate its signed work on each free target orbit near the center. Shift the target frequency by \(\Omega_E\) times this work. Sum the resulting signed changes before taking the norm. The construction uses no phase derivatives of the observations. It retains the nonlinear shift, whose quadratic error could accumulate at order one.
* **Theorem 5, pages 12–14.** In the replacement for a band of work \(K\), the source uses only \(|\xi|\le 2NK\tau^{31/32}\) of the phase measure density \(h/J\). The receiving distribution \(h\) is used only for \(NK\tau^{30/32}\le|\xi|\le 2N\tau^{-2}\). These statements concern the inputs before the specified physical cutoffs.
* **Theorem 6, pages 15–18.** If one may choose observations independently, even identical angular histograms at each energy and squared angular momentum, stellar angular means, positivity, small height perturbation and a smaller force budget on every free block permit a signed sum bounded away from zero. A displacement estimate rules out this construction for a single true solution. This tests a proposed proof method. It supplies no Vlasov counterexample.
* **Theorem 7, pages 18–21.** For each short interval independently, minimize a product of two measured spectra over a continuous range of earlier and later observation times. Both factors are measured at the chosen time. The delayed source must lie in the prescribed range of slopes \(\xi/j'\), with the receiving frequencies separated by a power. Equations (44)–(48) imply that \(\mathcal P_N\le C_0\tau d^{2\epsilon}\) on every scale through the first crossing suffices for permanent confinement with the force and guard hypotheses. This additional bound is unproved.

## Remaining gap

For \(K\) of order one, the untreated frequencies include \(|\xi|\) of order \(N\). A small change of stellar frequency can move their phase substantially. A proof must control their signed contributions after rotation, derive a sufficient bound such as (47)–(48) from the force hypothesis alone, or rule out the crossing by another argument. The calculation in (53) has no gain at this full transverse width.

Even a complete proof of the conditional confinement implication would leave the forward problem for an open initial class, or the construction of a single confined solution with a nonvanishing recurrent force gap. No claim here establishes relaxation for general three-dimensional data, a sharp nonlinear rate, or a counterexample to either. The numerical checks are diagnostics. There has been no independent proof verdict or publication action.
