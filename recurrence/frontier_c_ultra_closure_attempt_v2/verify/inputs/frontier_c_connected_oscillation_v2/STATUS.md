# Frontier C · Connected oscillations inside the star · v2

18 December 2026 · Shot 1 · Analytic research draft · Independent review of v2 pending

[Paper](paper/main.pdf) · [TeX](paper/main.tex) · [Handoff](HANDOFF.md) · [Author audit](verify/AUDIT.md) · [Replay](verify/reproduce.sh) · [Manifest](PACKAGE.sha256)

## Decision

**Rung 7 remains OPEN.** The confined solutions in Theorem 1 oscillate on one fixed launch for arbitrarily late times, with contrast comparable to \(e^{-\gamma t}\). Their forces converge. There is no recurring absolute positive gap and no convergence theorem on an initial-data open set.

The reference is a fixed pure isotropic compact Lane–Emden star, \(1<k<7/2\). The system is classical attractive three-dimensional Vlasov–Poisson with no imposed field. The [original contract](../angle_time/notes/CONTRACT.md) is unchanged. Its gap may depend on the launch but must be independent of the observation index.

## Findings from v1 to v2

The [independent review of v1](../independent_audit_frontier_c_shot1_20261218/REVIEW_FRONTIER_C_SHOT1.md) reported **0 F / 0 SG / 3 LRG / 0 FS** and eight exposition items. The table records the author's repairs against that report. The author has no remaining open F, SG, LRG or FS item in this list. Independent assessment of the [revised manuscript](paper/main.pdf) is pending.

| v1 finding | v2 disposition and location |
|---|---|
| L-1 · varying stellar domains | [Proposition 3, pp. 4–5](paper/main.pdf#page=4) normalizes the squared turns on one triangle, proves Hausdorff convergence of the occupied regions and Hilbert–Schmidt convergence of the lifts, and brackets both possible first-crossing cases strictly below the edge. |
| L-2 · uniform trace at resonance | [Theorem 6, pp. 10–12](paper/main.pdf#page=10) bounds both legs through the radial endpoint, proves the weight vanishes at each moving slice endpoint and obtains a common exponent \(\min(k-1,1/16)\). Subtraction works in operator norm and on the moving deleted strip. |
| L-3 · two derivatives at turning points | [§3, pp. 7–8](paper/main.pdf#page=7) treats simple roots, the double root and the center, including the analytic inverse and arcsine moments. The Poisson argument covers the velocity ball at \(k=1\). The canonical-flow integral gives the stated remainder. |
| ES-1 · pencil error | [Equation (6.3), p. 18](paper/main.pdf#page=18) now retains the derived \(O(\kappa\lvert\zeta\rvert^{1/2})\) term alongside \(O(\lvert\zeta\rvert)\). |
| ES-2 · internal citations | [References, p. 25](paper/main.pdf#page=25) identify the internal documents and point to the exact [input inventory](verify/INPUTS.sha256). Their provisional status is unchanged. |
| ES-3 · width dependence | [After (6.5), p. 19](paper/main.pdf#page=19) identifies the Hessian contribution \(\kappa/w_0\) from the layer with its amplitude. Nonlinear estimates use fixed positive width. |
| ES-4 · angular derivative | [§8, p. 23](paper/main.pdf#page=23) gives the full-star averaging estimate, the block bound and its restriction to the rectangle. The cited block formula is in §2 of the pinned source, the profile construction in §3. |
| ES-5 · degenerate steady orbits | [Lemma 12, p. 20](paper/main.pdf#page=20) counts the terms in both triangular matrix powers, handles arbitrary elapsed times uniformly and extends by fixed-time continuity. |
| ES-6 · spectral claim | [Proposition 3, p. 3](paper/main.pdf#page=3) states the positive Fredholm essential spectrum with its underlying space. |
| ES-7 · phase flattening | The summary below now states the exclusion even on arbitrarily thin sets in a fixed regular interior subarc. |
| ES-8 · evidence strength | The [author audit](verify/AUDIT.md) separates seven normalization records from the other 22 inherited comparisons. It documents the scope of six new exact model checks. |

All 14 numbered results and 38 numbered equations retain their v1 identifiers. The replay checks the complete [label ledger](verify/v1-numbering.txt).

## What the draft proves

**Inside the original positive set, for every allowed \(k\)** · [Theorem 1, pp. 1–2](paper/main.pdf#page=1) and [proof, §§5–7](paper/main.pdf#page=15)

* For every finite \(N\) and tolerance, two smooth equilibria have the same mass as the reference, the same spatial density as each other, and the same connected positive set as each other. One is decreasing and isotropic. The other has at least \(N\) growing radial modes with different growth rates, frequencies arbitrarily near the original lower radial frequency, and a change of energy slope in a thin binding layer. Both supports are compact subsets of the original stellar positive set. This construction changes the reference density slightly. The matching of the two new densities is exact.
* The layer particles turn inside the isotropic core. The core response is retained. A signed isotropic correction cancels the density of the added population at every radius. The smoothing width can be exponentially small. Only the phase \(C^1\) error is small uniformly in that width.
* Any selected growing exponent gives a nonlinear past asymptote. Time reversal gives a classical forward orbit confined inside the original star for all \(t\ge0\). The number of cycles per decay time can be arbitrarily large. The late force contrast goes to zero on each member. The outgoing future is uncontrolled.

**At the pure star** · [§§2–4](paper/main.pdf#page=2)

* The band width satisfies \(\Omega_c>2\Sigma\), with \(\Sigma\) an angular frequency. The positive Fredholm essential spectrum on the radial zero-orbit-mean space is \([\Sigma,\infty)\). Embedded eigenvalues remain possible. If a radial gap mode exists it satisfies \(\Sigma/2<\omega<\Sigma\). Every higher harmonic intersects at least one regular interior family. Only the first orbital harmonic resonates at \(2\omega\).
* Equation (2.3) characterizes the limiting lowest frequency ratio as \(k\downarrow1\), with the edge assigned when no strict crossing occurs. A strict crossing at the endpoint, a closed-form value and existence throughout \(1<k\le1.1\) are **unproved here**. Two much shorter intervals in [Track B](../track_b_alltime/STATUS.md) use computer-assisted inequalities. The wider [earlier scan](../fable_existence/STATUS.md) is floating point. Neither is a proof input here.
* A periodic continuation with the specified leading principal field must change the original positive set and incur initial phase-gradient error at least \(c\eta^{k-1}\) at field amplitude \(\eta\). For \(1<k<2\) this rules out launch differentiability at zero on that amplitude scale. It permits \(C^1\) convergence.
* The interior return identity (3.6) holds under (3.1) without a Dini bound. On a fixed compact regular interior subarc a phase \(C^1\)-small adjustment cannot flatten the stellar slope even on an arbitrarily thin set. The field itself could still supply the cancellation.
* Equations (4.1)–(4.2) include the induced second field and the correction from changing phase coordinates. Corollary 7 gives an exact solvability criterion for an integrable quadratic harmonic. Theorem 8 gives growth of the squared corrected energy norm divided by time tending to \(2\lambda\Gamma(h)\) in the forced quadratic equation, assuming the boundary field inverse exists. **Neither that inverse nor strict positivity of the coefficient is established for the star.** No nonlinear radiation law, smooth-branch exclusion in general, or exact breather follows.

**Three-dimensional slow beating** · [§8](paper/main.pdf#page=23)

For the specified two-mode data the pure two-speed field path is impossible even with hidden phase components and a fresh rotation. Under the stated symmetry and conserved sphere laws, two sizable quadrupole observations force a positive integrated loss from their two full degree-two copies over the following beat. This permits later locking as well as repeated restoration. No infinite-time lifting to the physical flow is asserted.

## Contract audit of the constructed forward orbit

| Clause | Finding |
|---|---|
| Unforced attractive 3D system, fixed pure star | Exact, in spherical symmetry |
| Matched mass, center and momentum | Exact by mass scaling, equimeasurability and symmetry |
| Phase \(C^1\) launch error below the tolerance | Even the supremum throughout the future is below the tolerance |
| Connected positivity and compact support | The positive set is diffeomorphic to a connected sublevel. Support stays inside \(\{E<E_0\}\) |
| One compact phase box independent of time and tolerance | Any fixed closed box containing \(\{E\le E_0\}\) works |
| One fixed launch per tolerance and two unbounded sequences | Equation (1.5) gives antiphase observations on the same solution |
| Absolute positive spatial \(L^2\) force gap modulo independent fits | **Fails.** The optimized and unshifted distances agree. The entire late diameter tends to zero |

## Evidence

Run `sh verify/reproduce.sh --with-inputs` from this directory. The replay verifies the local manifest and 36 read-only inputs, reproduces the logs and compares a clean 25-page rebuild to the shipped PDF byte for byte. The [inherited comparisons](verify/identities.log), [six model checks](verify/limits.log) and [three-resolution spectral screen](verify/response.log) are offline diagnostics only. The [audit](verify/AUDIT.md) records their limitations. The [local receipt](milestone.json) is unfiled. No registry, release, submission or external review action was taken.
