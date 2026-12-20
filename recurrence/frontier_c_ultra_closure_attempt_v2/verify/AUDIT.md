# Screened Kepler clouds · Edition 2 · v2 repair record

20 December 2026 · [Paper, 19 pages](../paper/main.pdf) · [Status](../STATUS.md) · [Reading guide](../HANDOFF.md) · [Replay](reproduce.sh)

**Rung 7 remains OPEN.** Independent mathematical review of v2 is pending. The [local receipt](../milestone.json) is unfiled. No computation below is a proof input.

## V1-to-v2 repair ledger

**10/10 findings addressed.** The independent Gemini Neon report for v1 recorded 0 F / 0 SG / 0 LRG / 4 FS / 6 ES. The counts describe the predecessor. The links in the table identify the revisions in this package.

| Record | SHA-256 |
|---|---|
| Predecessor `frontier_c_ultra_closure_attempt/PACKAGE.sha256` | `97845f4097c85fba9fc826999701760c4bd1430b601ef709a2763724ac2d260e` |
| Predecessor `verify/AUDIT.md` | `1e6488d2a61cb7722ab63c12b10b0f52ae972353e0018be5339a97eae808d553` |
| `REVIEW_FRONTIER_C_ULTRA_DIPOLES.md` | `38470ea111ca9e59107345d7b12f229d76d62dabc69e81548431d71d0abd06c9` |
| v2 [paper/main.pdf](../paper/main.pdf) | `748b13aaaa04feb5e1c7a8dc7c8ed4aed066dc18e13bce7eee82adcf9206e0db` |

The predecessor and its audit are provenance records. Replay uses the dependencies in [INPUTS.sha256](INPUTS.sha256).

| Finding | Revision and reason | Source |
|---|---|---|
| FS-1 | Theorem 1(i) takes small positive \(\delta\). The positive minimum of \(f_*\) on \(\operatorname{supp}\psi\) absorbs the central subtraction. The bridge gives exactly \(\{E<e_b\}\) for the nonnegative \(C^1_c\) launch. | [main.tex L114](../paper/main.tex#L114) · [main.tex L357](../paper/main.tex#L357) |
| FS-2 | For the actual launch fields Theorem 1(ii) permits reducing both constants. First shrink \(\delta_S\) until the integrated comparison error is below \(c_S/2\), then keep \(c_S/2\). | [main.tex L128](../paper/main.tex#L128) · [main.tex L953](../paper/main.tex#L953) |
| FS-3 | The classical \(C^1\) diffeomorphism preserves connectivity. Volume preservation gives the integral identities in Section 2.4. | [main.tex L370](../paper/main.tex#L370) |
| FS-4 | Proposition 8 uses symplectic pushforward of \(X_B\) under the smooth Kepler flow for invariant \(B\in C^2\). Uniqueness for the \(C^1\) vector field gives commutation, and conservation of energy preserves the averaging period. | [main.tex L778](../paper/main.tex#L778) |
| ES-1 | The retuning of \(\lambda_3\) uses the fourth cloud’s radial integral in the first moment calculation. | [main.tex L334](../paper/main.tex#L334) |
| ES-2 | The density power \(k+3/2\) gives \(C^{2,1/2}\) regularity and Poisson gives \(U_*\in C^{4,1/2}\) across the surface. This justifies \(P_b(E)\in C^4_c\) and the complete \(C^1\) reference flow in Lemma 6. | [main.tex L347](../paper/main.tex#L347) · [main.tex L650](../paper/main.tex#L650) |
| ES-3 | Lemma 3 gives joint \(C^1\) regularity of \(\Psi(t,b)\) on finite intervals, uniqueness in the closed ball and the three quarter-unit errors summing to less than its radius. | [main.tex L486](../paper/main.tex#L486) · [main.tex L505](../paper/main.tex#L505) |
| ES-4 | Lemma 7 truncates the mean-anomaly Fourier expansion to \(\lvert j\rvert\le N\). | [main.tex L729](../paper/main.tex#L729) |
| ES-5 | In Theorem 12 the moving-coordinate density \(h(T)\) is evaluated at physical time \(t=T\), or slow time \(\tau=s\). | [main.tex L1123](../paper/main.tex#L1123) |
| ES-6 | Corollary 14 states the dependence of the truncation threshold through \(\eta,c\) on \(S\), the fixed initial phase box and the initial supremum bound. The proof reserves half the tolerance and half the lower bound. | [main.tex L1393](../paper/main.tex#L1393) · [main.tex L1435](../paper/main.tex#L1435) |

## Edition boundary

All ten changes concern the active [source](../paper/main.tex). The [archived first edition](inputs/edition1/STATUS.md) and its [own audit](inputs/edition1/verify/AUDIT.md) remain byte-identical. The first edition’s [manifest](inputs/edition1/PACKAGE.sha256) has SHA-256 `43a50b3d180123cd2b09ce8f2008becd8b1638e26bc9ef720f9cc86106881a28`. Replay checks this digest and every archived member.

## Analytical checks inherited from v1

The following notes record the checks on the preceding draft. The repair table above supplies the current qualifications.

1. **Admissible data and threshold order.** The singular dipole weight is a limit only. Section 2 cuts it off at a width \(\sqrt\delta\) and retunes the opposite moment. The fixed smooth version of Theorem 1 replaces the law in both fields and data, with a choice allowed to depend on \(S\). Section 7 gives one fixed smooth choice for every \(S\). Section 6 explicitly keeps the dipole coefficients nonzero for the initial-time estimate.
2. **Center and energy.** The centroid uses a compact spatial cutoff. The conserved momentum gives an error involving only the remote mass, with kinetic cost bounded by the convex comparison quantity. Unscaled uniform time continuity follows from the low and high frequency split using kinetic energy. The proof needs no position moment of escaped matter in the centering estimate. The virial test has a velocity cutoff. Its endpoints and local force error are taken at fixed cutoff, then the cutoff tends to infinity. Neither orbital stability nor a uniform future support bound is invoked.
3. **Recovering the original particles.** The exterior virial inequality saturates the first-order budget including the full cutoff energy. Where the stellar reference is bounded below, a particle from the tracked cloud either has small total density and hence positive cost, or belongs to a high-density portion of the tracked distribution with small mass. The transition layer is handled by its phase volume. Section 8 allows the excess over the tracked population to be small only in integral by clipping its initial density.
4. **Weak limits and the axes.** The rescaled field error pairs with the uniformly bounded phase \(L^2\) norm of the tracked cloud only on compact tests. Positivity and averaged tightness localize the limit. The zero Fourier row uses bounded variation and the other rows use a strip estimate with first derivatives of the inverse detuning. Self-adjointness of orbit averaging and volume preservation of the recovered flow are explicit. The resulting bound holds at each interior time. The cubic family uses moments recovering the rotated tensors themselves, avoiding a choice of rotations through a finite stabilizer.
5. **Outer-layer geometry.** The formulas involving the periapse are off circles. Averaging for the limit equation uses Cartesian coordinates through circles. On increasing eccentric distance, the apocenter constraint keeps the trajectory in the region of the speed and acceleration estimates. The squared residence integral has order at most \(z^{5/2}\) at exponent \(5/4\). Local absolute continuity supplies strictness. The supremum case in Corollary 11 uses the strict upper endpoint \(\beta<2\).
6. **Initial intervals.** In Theorem 12 the contradiction sequence has \(T\to\infty\) and \(s=\delta T\to0\). This makes the primitive endpoint error \(O(\delta s)=o(s^2)\). The two Haar contributions are \(-1/15\) and \(3/15\). The conclusion concerns an integrated distance from time zero. No late interval can be substituted into this derivative calculation without extra information.
7. **Cubic screen.** The coefficients \(15/8\) and \(-3/4\) use the eccentric-anomaly time factor. Pushforwards preserve the mass of each copy, so the two radial moment weights are \(L^3,L^{-4}\). Each subpair cancels its exterior cubic, leaving a pure regular harmonic in the gap. A general mixture of regular and decaying harmonics could have a zero derivative at the selected radius. Here its decaying coefficient is zero. Both full enclosing bands are used for the initial support localization. The finer support follows from the exact spatial identity. Positivity and compactness lift the accumulation sphere to phase support even at zero density. Finitely many great circles cannot cover that sphere.
8. **Finite truncation.** The retained components are the first \(N\) in each band. Half of the perturbation tolerance covers the discarded mass and half of the integrated distance bound covers the change in comparison fields. The initial height and box bounds include the launches. This is a perturbation statement at fixed \(S\).
9. **Logical limits.** A later observation far from the launch does not imply a second late observation near the launch. The common phase box at all future times is also unproved. The conclusions do not exclude convergence to a different equilibrium, answer the general bare-\(C^1\) periodic shell question or rule out all screened fields.

## Reproduction checks

The [rational probes](../diagnostics/exact.py) use polynomial integration, rational frame and moment identities, an integrated layer envelope and the two cubic cancellations. The [numerical probes](../diagnostics/numerical.py) include direct orbital quadrature, perturbed frames, radial transfer, the edge powers and ratios, and an independent eccentricity calculation. The suites retain the earlier checks and have 38 and 26 pairs respectively. Every control must disagree with the target before a success row is accepted. No diagnostic value enters the analytic statements.

The serial replay checks the entire inventory before and after, the exact contract line and the local pending receipt. It runs the diagnostic programs in isolated Python mode, checks their outputs byte for byte, and stages only the manuscript source for each of two fresh three-pass pdfLaTeX builds. It compares the last two auxiliary files, scans each final log and process output, then uses cmp on all three pairs of PDFs. The informational description of the TeX package infwarerr contains the literal text “Providing info/warning/error messages”. That description is removed before scanning for real warnings. This test uses pdfTeX 1.40.29 from TeX Live 2026 and Python 3.15.0. Byte equality on other toolchain versions is not guaranteed.

The outer manifest checks integrity relative to its own contents. It supplies no external signature.
