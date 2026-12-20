# 22A · Equilibrium selection at index two · v3 repair record

20 December 2026 · [Paper, 34 pages](../paper/main.pdf) · [Status](../STATUS.md) · [Reading guide](../HANDOFF.md) · [Replay](reproduce.sh)

**Rung 7 remains OPEN.** Independent mathematical review of v3 is pending. The [local receipt](../milestone.json) is unfiled. No computation below is a proof input.

## V2-to-v3 repair ledger

**16/16 findings addressed.** The independent Gemini Neon report for v2 recorded 0 F / 0 SG / 3 LRG / 4 FS / 9 ES. The counts describe the predecessor. The links in the table identify the revisions in this package.

| Record | SHA-256 |
|---|---|
| Predecessor `frontier_c_k2_modulated_equilibrium_sharpness_v2/PACKAGE.sha256` | `eb56094b54c73abed8ed3df6f834291271197c0a4b95718852c1d8c5322cebe4` |
| Predecessor `verify/AUDIT.md` | `e5532a78b7016ac88d22e61ec50e96a4caed21e6cd7f05d153551160e2611f00` |
| `REVIEW_FRONTIER_C_22A_V2.md` | `fc5fa051856cea1c385dd643bca455bed70fba7a051429e7ce1a3a879509ac7d` |
| v3 [paper/main.pdf](../paper/main.pdf) | `ae8944a08626f9f97f596133e03941b82acee93ea6981af665da634138076301` |

The predecessor and its audit are provenance records. Replay uses the dependencies in [INPUTS.sha256](INPUTS.sha256).

| Finding | Revision and reason | Source |
|---|---|---|
| FINAL-LRG-1 | Theorem 9 keeps the stated deadline \(L\). The free delay is \(L_{\rm c}=(1-h_0)L/2\). Since \(j_*\le h_0N\) and \(M=o(L)\), the entire last window follows \(t_{\rm in}>0\) and ends by \(L/2+o(L)<L\). The launch remains \(o(\delta)\) and the normalized gap exceeds \(L^{10^{-6}}\). The test of (7.1) uses the same window. | [amplification.tex L19](../paper/amplification.tex#L19) · [amplification.tex L45](../paper/amplification.tex#L45) · [amplification.tex L752](../paper/amplification.tex#L752) · [transfer.tex L159](../paper/transfer.tex#L159) |
| FINAL-LRG-2 | For Proposition 8(i),(iii) first fix a small radius cap independent of delay. The uniform incoming \(O(b^2)\) estimate of 20A v2 gives quiet error divided by \(b\) of order \(O(L^{-c_0}+b)\). Then take \(L\) large in terms of \(C\) for (i), or let it diverge at fixed \(r_0\) for (iii). | [returns.tex L48](../paper/returns.tex#L48) |
| FINAL-LRG-3 | Lemma 3 fixes \(C_0\) and requires sufficiently small \(C_0\delta>0\) in (2.5), keeping the full collar in negative energy and in the strict frequency derivative band. | [linear.tex L43](../paper/linear.tex#L43) |
| FINAL-FS-1 | For (3.8), \(S(-t)e(t)\) is mean-free with bounded variation in \(L^2\). The other factor is \(a(t)\) itself with bounded variation in \(L^\infty\). | [residual.tex L169](../paper/residual.tex#L169) |
| FINAL-FS-2 | The growing-chain row of Table 2 and the corresponding status table both impose \(1\le\beta<q\). | [comparison.tex L69](../paper/comparison.tex#L69) · [STATUS.md L55](../STATUS.md#L55) |
| FINAL-FS-3 | Proposition 8 calls the rigid-motion examples upper tests for the horizons. | [returns.tex L37](../paper/returns.tex#L37) |
| FINAL-FS-4 | Proposition 12 states \(\beta\ge0\), sufficiently small positive \(\delta\), and the local well premises in addition to the height bound and negative margins. | [transfer.tex L8](../paper/transfer.tex#L8) |
| FINAL-ES-1 | Section 3.1 extracts the loss-free height estimate from the two path powers and \(g=O(\delta)\). Absorb \(T\delta^2J\) for \(J=\int_0^T\lVert R\rVert_{\mathcal H}\) to get \(J=O(\delta)\), quadratic variation and the cubic well error. | [residual.tex L64](../paper/residual.tex#L64) |
| FINAL-ES-2 | Inside the separated backward tube, mollify \(q-z_b\) in phase and use interior \(H^1\) regularity for convergence of the commutator. Volume preservation passes the characteristic identity to the limit. | [residual.tex L325](../paper/residual.tex#L325) |
| FINAL-ES-3 | Extend tests with bounded \(C^1\) norm on the invariant band, then average over rotations and mollify. The triangle and local Sobolev estimates bound \(pN(V(s_d)-C_2^\infty)\) in \(L^2\) by \(O(d^3)\). | [selection.tex L168](../paper/selection.tex#L168) · [selection.tex L192](../paper/selection.tex#L192) |
| FINAL-ES-4 | The surface term divides the current coefficient \((DZ)_m\) by \(im\Omega\) to recover \(Z_m\) for \(m\ne0\). | [residual.tex L342](../paper/residual.tex#L342) |
| FINAL-ES-5 | For (6.4), the supremum sum is bounded by \(\sum m^{-2}\log(2+m)\). The boundary Hölder estimate extends jointly by the Poisson kernel’s finite quarter moment. Lemma 10 integrates the continuous product across turns before using Fubini for its integrable derivative. | [amplification.tex L225](../paper/amplification.tex#L225) · [amplification.tex L243](../paper/amplification.tex#L243) · [amplification.tex L316](../paper/amplification.tex#L316) |
| FINAL-ES-6 | The radial premises identify 16D and 17C in the bibliography. Isometry and the triangle inequality in both directions transfer the \(o(b)\) error to the fitted infimum. | [returns.tex L19](../paper/returns.tex#L19) · [comparison.tex L116](../paper/comparison.tex#L116) · [returns.tex L88](../paper/returns.tex#L88) |
| FINAL-ES-7 | Fix \(\hat x,\nu\) in \(\Omega(r,y)\) and integrate \(L_1'\) from the boundary. Record \(V(0)=0\) by uniqueness, state the \(r^{-1/2}\) current estimate and use \(T\delta^{9/2}=O_{\rm log}(\delta^{7/2})\). Choose \(c(\eta)\) after \(\eta\). Proposition 7 specifies cubic energy and \(\mathcal H\)-potential tolerances. | [linear.tex L92](../paper/linear.tex#L92) · [linear.tex L303](../paper/linear.tex#L303) · [residual.tex L182](../paper/residual.tex#L182) · [residual.tex L385](../paper/residual.tex#L385) · [residual.tex L545](../paper/residual.tex#L545) · [selection.tex L23](../paper/selection.tex#L23) · [selection.tex L237](../paper/selection.tex#L237) |
| FINAL-ES-8 | The sections separate the uses of \(d,h_0,V,C_0,z,\rho,\lambda\). The cone argument uses \(d_{\rm err}\) for its relative error. | [main.tex L208](../paper/main.tex#L208) · [amplification.tex L45](../paper/amplification.tex#L45) · [amplification.tex L429](../paper/amplification.tex#L429) · [amplification.tex L654](../paper/amplification.tex#L654) |
| FINAL-ES-9 | Scale \((a_0,b_0,u_0)=\theta(1/10000,1/1000,3/2000)\). The four phase losses have maximum \(17\theta/20000<b_0\), with \(2u_0>b_0\) and \(u_0/2>a_0\). All four rough margins stay positive. Keep \(1/128\) in the short-delay estimate, fix \(M\) large, then choose \(M\sqrt c<a_0/2\). | [residual.tex L49](../paper/residual.tex#L49) |

## Deadline and margin checks

The earlier v1-to-v2 ledger is preserved in the predecessor audit identified above. Its ES-9 choice of an exact deadline also required a shorter construction delay. FINAL-LRG-1 supplies that step in both the growing-chain proof and the stopped criterion.

A separate rational check evaluated the phase losses and rough margins for \(\theta=j/100\), \(1\le j\le100\). Nine examples combining three choices of \(h_0\) and three chain lengths placed the old last center past the deadline and the rescaled center with room for the full window. The proof handles the limiting parameter ranges.

## Reproduction

From the root of a copy containing only this package, run

    sh verify/reproduce.sh --with-inputs

The runner uses POSIX sh, Python 3 with only its standard library, pdfLaTeX and the Poppler commands pdfinfo, pdffonts, pdftotext and pdftoppm. The build here used Python 3.15.0, pdfTeX 1.40.29 from TeX Live 2026 and Poppler 26.02.0. The TeX dependencies are listed in [main.tex](../paper/main.tex), including Latin Modern, microtype and the AMS packages. Install the toolchain and fonts locally before an offline replay. Paths may change freely. Byte equality of a typeset document presumes compatible TeX binaries, format, packages and fonts.

All package lookups are relative. The working tree must be writable for the two temporary build directories. No parent lookup, network request, external review, other project package or shared service is required. Inputs are bundled here. Temporary build data are created under the package and removed at the end. Do not redirect the console to a file inside the package since the closed inventory will reject an extra file.

| Check | Acceptance |
|---|---|
| Inventory | [PACKAGE.sha256](../PACKAGE.sha256) lists every regular file except itself. The runner fixes the file and directory sets, rejects links, nonregular entries, duplicates, unsorted lines and malformed hashes, checks each digest, and repeats the check after replay. |
| Receipt | The local draft has pending review, no filing or queue request, a relative manuscript path, and a hash for every other package-specific file. The input digest list binds the source snapshots. |
| Inputs | With the flag, [INPUTS.sha256](INPUTS.sha256) must have the 39 named files in sorted order. Each digest must equal the file digest and the package entry. The copied files and input manifest match the v2 snapshot byte for byte. Replay validates those frozen versions. |
| Contract | Third physical line of [the contract](inputs/angle_time/notes/CONTRACT.md), compared byte for byte as a complete line exactly once in [status](../STATUS.md), [handoff](../HANDOFF.md) and [the manuscript source](../paper/comparison.tex). |
| Diagnostics | Execute both programs serially with Python isolation, warnings as errors and bytecode writes disabled. Compare entire outputs to [exact.log](exact.log) and [numeric.log](numeric.log). Each positive check must pass and its altered control must fail. |
| PDF | Build twice from empty directories with three passes each, fixed epoch and clock, no shell escape, no ambient project inputs and no trailer ID or creation date. Require stable auxiliary data on passes two and three and clean final logs in both builds. Compare the two PDFs and [the distributed PDF](../paper/main.pdf) as bytes, then compare [build.log](build.log). |
| Layout | Check all 13 numbered statements in order, 34 pages, no Type 3 bitmap fonts, no unresolved references, text retaining the open decision, and a nonempty raster with clear edges on every page of each build. |

The manifest is an integrity check with no independent signature. The package assumes trusted local code and toolchain. The runner tests seven malformed manifest cases and six simulated TeX log defects. The two fresh builds are strictly sequential and do not share auxiliary files.

In the v2 relocation check, the complete inventory was copied into a separate nested directory whose path contained spaces and whose parent contained no precursor packages. The full command passed there. Additional tests on that disposable copy rejected a truncated PDF, a duplicate package entry, an altered input manifest, a changed source snapshot, an extra regular file and a symlink. The verbatim test caught a one-digit change independently of the digest checks. Making a negative control equal the true expression in each diagnostic program separately produced the required failure. These mutation tests describe the assembly audit. The standard replay leaves packaged files unchanged.

## Diagnostics have zero proof weight

- [exact.py](../diagnostics/exact.py) runs 20 rational pairs. It uses two three-point orbit means, a mass-to-field matrix and independent phase and field elimination. It checks the energy sign, variance, projection, homology and product rule, then tests the power comparisons, lowering times, weights and work exponents. Alterations include reversed signs, omitted terms, an unpolarized response and equality at a strict endpoint.
- [numeric.py](../diagnostics/numeric.py) runs 18 floating-point pairs. It integrates the dimensionless index \(7/2\) spatial Lane–Emden profile at two resolutions and tests virial balance including the Newton tail. Direct angular quadrature on a surrogate eccentric orbit checks both legs and the large-harmonic normalization. Separate sums test the shear coefficient, the weighted maximum and the weight telescope. Controls omit the exterior, reverse a phase or normalization, or alter a scalar. Each tolerance separates the reference error and the control error.

These tests do not simulate the nonlinear Vlasov evolution, validate a spectral certificate, bound an infinite product, certify a decay exponent or establish a first failure time. No numerical value is used to choose a proof constant.

## Analytic dependencies and outstanding review

| Source snapshot | What the argument uses |
|---|---|
| [Stream B v2](inputs/frontier_c_spherical_cutoff_damping_v2/paper/main.tex) | Fixed causal estimates, the period and occupied-mode premises, smooth linear transfer at the edge, residence, free current, unit force and direct material-boundary estimates. |
| [15A v2](inputs/frontier_c_modulated_well_global_damping_v2/paper/main.tex) | Local mean and well contraction, variation, projection on actions, homology and rough-source arguments. The all-time premise of its Corollary 4 is not assumed in a finite-time claim. |
| [16A](inputs/frontier_c_echo_cancellation_vs_cascade/paper/main.tex) | Short-delay estimate and weighted closure. The direct extension scales the three small budget losses together as described on pages 9–10. |
| [20A v2](inputs/frontier_c_k2_sharp_damping_echo_threshold_v2/paper/main.tex) | Launch class and its transfer, exact fixed-star benchmark, focused wave, finite chains and independent rigid fitting estimates. |
| [16D](inputs/frontier_c_nonradial_3d_damping_k2/paper/main.tex) and [17C](inputs/frontier_c_nonradial_3d_echo_and_modulation/paper/main.tex) | Radial restrictions of the analytic premises retained by the 20A v2 transfer. The new growing chain uses its own length-uniform estimates. |

No spectral certificate, computational period comparison or full predecessor proof was independently validated. The source snapshots document the stated imports. They do not recursively discharge every hypothesis of those manuscripts. Independent mathematical review of this revision, including the single-observation argument, phase matching and stopped criterion, remains pending. Priority checks are listed in the [reading guide](../HANDOFF.md).

The sharp logarithms are unknown. There is still a power gap for rates above \(3/2\) on the high finite-order balls. No upper scale is obtained for fixed-radius Gevrey data. All-time confinement and convergence are conditional on a stopped estimate on every prefix. The delayed returns are on changing launches and have vanishing absolute size. Rung 7 remains open. The local [receipt](../milestone.json) is unfiled and conveys no publication or submission approval.
