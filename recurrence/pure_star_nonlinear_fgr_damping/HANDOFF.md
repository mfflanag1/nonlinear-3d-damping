# Reentry for 11B

The [status](STATUS.md) distinguishes an initial loss, the work of an imposed source and the nonlinear question. The latter is open. The hypotheses and units are in Section 1 of the [paper](paper/main.pdf). All predecessor files are read-only.

## Where to start

1. [amplitude.tex](paper/amplitude.tex) derives the projection through a moving energy cutoff. The density correction \(C\) has an integrable edge singularity. Do not include it among weighted phase vectors. The retarded vector starts at zero. Its energy derivative must be combined with the derivative of \(\operatorname{Re}(v,d)_w\). Check the conjugations with inner products linear in the first variable. The mode normalization determines the numerical feedback coefficient.
2. [spectrum.tex](paper/spectrum.tex) uses strict separation from the energy boundary. A zero first trace gives a uniformly square-integrable divided field, including at the moving circular endpoint. Compactness then leaves only finitely many eigenvalues locally. For compatible forcing the possible atom at \(\lambda\) is absent from the driven vector. This is local spectral information. The phase space of arbitrary perturbations is larger.
3. [tracking.tex](paper/tracking.tex) transports an energy displacement. Factor out the inversion and excess rotation over each radial period before differentiating the long flow. The Taylor remainder integrated over all binding energies at fixed displacement has zero signed integral. This gains a half power for the source in Poisson. For \(L=1+T\) the phase and coordinate error is at most \(C(\varepsilon^{k+1}+\varepsilon^{k+3/2}L+\varepsilon^3 L^{7/2})\). The last term requires \(T=o(\varepsilon^{-2/7})\). The derivative estimate uses \(\varepsilon L^3=o(1)\). All limits are at fixed \(k>1\).
4. [layer.tex](paper/layer.tex) compares the frequency strip of width \(\varepsilon\) with the exact equation. The unshifted wave has an uncancelled third fast harmonic. After a spherical canonical change the positive-part test at fixed \(J\) still forces a discrepancy. In Proposition 9 the limiting strip accounts for all the weighted norm by Plancherel and compactness, which allows complex time-dependent forcing. Separate the work of this component from the remaining signed work before drawing any conclusion about damping.

## First unresolved estimate

A useful target is the cumulative error of Proposition 10 with \(I=|a|^2\). Control the quantity

\[
 \sup_{0\le t\le T}
 \frac{\left|\int_0^t \mathcal E(s)I(s)^{-2}\,ds\right|}
      {I(0)^{-1}+2\Gamma t}
\]

by a term tending to zero for \(I(0)T\to\infty\), while keeping the projection and the solution in their domains. Even fixed nonzero values of \(I(0)T\) are unresolved. Test a moving resonant distribution together with its induced cumulative mean. An absolute estimate relying on an unshifted retarded wave of error \(o(\varepsilon^2)\) contradicts Theorem 7, and a simple canonical displacement with no mean compensation conflicts with Theorem 8. Neither obstruction settles the sign of the signed feedback. The steady examples in Section 9 show the importance of choosing the launch or modulating the background.

If a future v6 calculation becomes available, check compatibility, the trace measure and normalization against Sections 1–2 before using it. A positive coefficient would remove the sign hypothesis within its verified scope. It would leave the nonlinear feedback estimate above. The present proof uses no computed sign or coercivity bound.

## Evidence

The [audit](verify/AUDIT.md) describes the serial replay and controls. The [receipt](milestone.json) follows the historical local lane identifier and a provisional zero revision. It requires reconciliation before any filing. Independent mathematical review is pending and no publication step is authorized. Rung 7 stays open.
