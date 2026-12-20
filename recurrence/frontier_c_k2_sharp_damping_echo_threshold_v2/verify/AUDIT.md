# 20A v2 · Scope and reproducibility audit

20 December 2026 · Local review record · [Manuscript](../paper/main.pdf) · [Status](../STATUS.md)

**Rung 7 remains open.** The [20A blind report](../../independent_audit_frontier_c_20a_threshold_gemini_20261219/REVIEW_FRONTIER_C_20A_THRESHOLD.md) concerns v1. A separate Codex reading checked the targeted manuscript revisions. This record tracks the responses and reproducibility of v2. No new blind verdict is claimed.

## Response to the report

| Finding | Change and check |
|---|---|
| LRG-1 | [Corollary 9](../paper/main.pdf#page=14) uses the fitting constant \(c_f\) and both square-root window lengths. The quiet contribution is strictly below half the leading lower bound. Averaging handles the quadratic errors separately. |
| LRG-2 | [Theorem 8](../paper/main.pdf#page=13) first bounds the prefix conditional on two small operator costs. Neither \(c_1\) nor \(K_0\) uses \(r_*\) or \(L\). The cap is then fixed uniformly for \(L\ge1\), including the contact estimate. |
| LRG-4 | [Proposition 10](../paper/main.pdf#page=14) quantifies small \(\delta\), factors the Casimir remainder through zero and distinguishes \(\alpha_0(1/2+\xi')\le2c/3\) from \(\xi<\xi'\). |
| LRG-5 | [Row 3](../paper/main.pdf#page=18) requires fixed Gevrey order \(>1\). Compact analytic data give no finite upper horizon. |
| ES-1, ES-2, ES-3, ES-4, ES-5 | [Sections 1–2](../paper/main.tex) specify positive normalization, bound tests, phase Fourier convention, nonnegative classical solutions and \(J\). Section 6 gives the scalar transform before use. |
| ES-6, ES-7, ES-8, ES-9 | Ordered energies and small radii are explicit. The high-frequency comparison fixes \(T_*\). The table lists finite-order spaces for the static-fit test. The force norms are rotation invariant by construction. |
| ES-10, ES-11, ES-12 | [Section 4](../paper/echo.tex) fixes \(p>\rho>1\) and \(d=2\) where needed, uses the real zonal coefficient and cites 17C §3 for the frequency charts. The blind LRG-3 was reclassified as ES-12 in the final report. |
| ES-13 | [Replay](replay.py) checks the selected PDF, sources and every evidence path against literal package-relative names. A renamed copy with mirrored inputs uses the same command and unchanged receipt. |

## Scope of the calculations

The following points preserve the v1 proof guide. This revision checked the changes listed above and replayed the diagnostics. It does not certify the imported analytic results.

* Recomputed the sign of the truncated virial inequality including exterior mass and the kinetic Hessian. The force of a radial positive mass cannot exceed the exterior monopole at the same mass. The reflection argument compares a translation with its opposite before using the stellar derivative. The modulus failure in the fixed-star test holds at each small norm and uses no common future box.
* Checked the regular invariant chart and the Taylor correction of the defining energy on a fixed occupied interior margin. The spherical positive time uses the full two-term error from the earlier cutoff paper, not its displayed aggregate power alone. An upper example with a genuinely moving initial interface is given only in defining-energy regularity.
* Traced the transported coefficient bound, the early height estimate, the fixed losses in the phase budget, the tangential oscillatory gain and the remainder after finite inversion. The exponential inverse price is subpolynomial only for the indicated gain exponent. The proof uses the fixed-degree nonvanishing recursion from the pinned work. The power remainder is essential. Corollary 7 retains the distinction between the two static-fit quantifiers. The upper time holds for every static comparison. The lower interval uses existence of a single static comparison on that prefix.
* Checked the order of limits for exact radius, increasing delay and increasing gain. The strictly faster test needs only a single focus. At equality the fixed-radius arbitrary-target argument needs \(q\ge2-\zeta_*\). For the fixed star, the virial argument is separate. The Hardy crossing calculation concerns a prescribed ordered term and does not establish noncancellation in the coupled equation.
* The 47 [pins](INPUTS.sha256) include the contract and manuscript sources and guides for the six named predecessor packages. Their embedded mode exclusions, other analytic dependencies, and computer-assisted arguments are not independently validated. The mean-free full-ball threshold at general powers, optimal moving-well interval and all-time decision remain open.

## Finite controls

[Exact arithmetic](../diagnostics/exact.py) tests rational resonance delays, log exponents, frequency-budget endpoints, off-center simplex phases, a mass-preserving shell variation and a localized hydrostatic moment. The v2 checks include the Casimir identity at zero final height and a rational example with unequal window lengths and small fitting gain. The example rejects a quarter of the incoming norm. These are model constants. Other altered computations change the age sign, drop a frequency gain, replace a normalization or omit the tangential Hessian. [Numerical calculations](../diagnostics/numeric.py) use quadratures, a Gaussian-localized Hardy transform with a reversed jump sign, scalar root finding and a shell discretization with a kinetic adjustment. The model density is a uniform ball. No diagnostic simulates the nonlinear stellar PDE. Both scripts also check the integrated two-visit bound and a control losing velocity localization.

## Offline replay

From this package run `sh verify/reproduce.sh --with-inputs`. The optional argument adds content verification of the read-only predecessor pins and checks line 3 of the contract verbatim in both Markdown guides. Without it, the local package and the specified input list are checked without opening predecessors.

* The verifier expects a closed tree. Only the three package subdirectories are allowed. The SHA-256 manifest lists every regular file except itself. It rejects duplicate keys, unknown paths, altered content, directory drift and symbolic links. There is no independent signature on a self-contained manifest.
* The local receipt binds every package file except the receipt itself and the manifest, avoiding circular hashes. All paths in the receipt are relative to the package root. Absolute paths, traversals and duplicate evidence fail the exact comparison. The proposed lane and revision are provisional. Nothing is filed or synchronized.
* The standard-library Python checks run serially with assertions enabled. Their text must match [exact.log](exact.log) and [numeric.log](numeric.log) byte for byte. Both positive and deliberately incorrect variants are checked. The verifier also tests its parser with malformed inventories.
* Each replay creates two empty build directories within this package and removes them afterward. Three pdfLaTeX passes per directory use fixed time, disabled shell escape, stripped dates and no trailer ID. The second and third auxiliary files must agree. Final logs reject any warning, overfull or underfull box, missing character or undefined reference. The PDFs must both equal the distributed PDF byte for byte. Poppler checks fonts and extracted text and rasterizes every page to check nonblank content and margins. The summary must match [build.log](build.log). Both inventories are checked again after cleanup.
* The build environment used pdfTeX 1.40.29 from TeX Live 2026, Poppler 26.02.0 and Python 3.15.0. Use the same fonts and tool versions for byte replay. No package installation or network access is part of replay.

## Local evidence

The 18-page [PDF](../paper/main.pdf) has the digest in [build.log](build.log). Two fresh three-pass builds matched it byte for byte. The full serial replay with inputs passed in place and in a renamed copy with the 47 neighboring files mirrored. Its closed inventory has 16 payloads plus the manifest. The receipt binds 15 of them and is itself hashed by the manifest.

The relocated command exited 0 with empty standard error in a path containing spaces. Separate tests in a disposable copy rejected five malformed receipts after the receipt digest was recomputed. These used an absolute evidence path, a path containing a parent traversal, a duplicate entry, an absolute manuscript path and an escaping source path. The verifier also rejected changes to the PDF, the exact log and a mirrored input, and rejected an extra file. The copy was removed and all original hashes were checked again.

For provenance, the read-only v1 manifest has SHA-256 `7fac6cb5274f882866b4ced38ad0790733806e102e62141693ff9b039370f21c` and the v1 review has SHA-256 `c44a55cd659376a6427e970addef210b6b32f8640f5bc72526debd8574ec5f75`. These identify revision history. Replay uses only the listed inputs.

Independent mathematical review of the complete v2 manuscript is pending. The finite checks supply zero proof inputs. There is no submission or publication approval.
