# 20A · Scope and reproducibility audit

19 December 2026 · Local review record · [Manuscript](../paper/main.pdf) · [Status](../STATUS.md)

## Mathematical checks

* Recomputed the sign of the truncated virial inequality including exterior mass and the kinetic Hessian. The force of a radial positive mass cannot exceed the exterior monopole at the same mass. The reflection argument compares a translation with its opposite before using the stellar derivative. The modulus failure in the fixed-star test holds at each small norm and uses no common future box.
* Checked the regular invariant chart and the Taylor correction of the defining energy on a fixed occupied interior margin. The spherical positive time uses the full two-term error from the earlier cutoff paper, not its displayed aggregate power alone. An upper example with a genuinely moving initial interface is given only in defining-energy regularity.
* Traced the transported coefficient bound, the early height estimate, the fixed losses in the phase budget, the tangential oscillatory gain and the remainder after finite inversion. The exponential inverse price is subpolynomial only for the indicated gain exponent. The proof uses the fixed-degree nonvanishing recursion from the pinned work. The power remainder is essential. A read-only internal cross-check of the echo section identified a quantifier ambiguity, corrected in Corollary 7. The upper time holds for every static comparison. The lower interval uses existence of a single static comparison on that prefix.
* Checked the order of limits for exact radius, increasing delay and increasing gain. The strictly faster test needs only a single focus. At equality the fixed-radius arbitrary-target argument needs \(q\ge2-\zeta_*\). For the fixed star, the virial argument is separate. The Hardy crossing calculation concerns a prescribed ordered term and does not establish noncancellation in the coupled equation.
* The 47 [pins](INPUTS.sha256) include the contract and manuscript sources and guides for the six named predecessor packages. Their embedded mode exclusions, other analytic dependencies, and computer-assisted arguments are not independently validated. The mean-free full-ball threshold at general powers, optimal moving-well interval and all-time decision remain open.

## Finite controls

[Exact arithmetic](../diagnostics/exact.py) tests rational resonance delays, log exponents, frequency-budget endpoints, off-center simplex phases, a mass-preserving shell variation and a localized hydrostatic moment. The faulty computations change the age sign, drop a frequency gain, replace a normalization or omit the tangential Hessian. [Numerical calculations](../diagnostics/numeric.py) use quadratures, a Gaussian-localized Hardy transform with a reversed jump sign, scalar root finding and a shell discretization with a kinetic adjustment. The model density is a uniform ball. No diagnostic simulates the nonlinear stellar PDE. Both scripts also check the integrated two-visit bound and a control losing velocity localization.

## Offline replay

From this package run `sh verify/reproduce.sh --with-inputs`. The optional argument adds content verification of the read-only predecessor pins and checks line 3 of the contract verbatim in both Markdown guides. Without it, the local package and the specified input list are checked without opening predecessors.

* The verifier expects a closed tree. Only the three package subdirectories are allowed. The SHA-256 manifest lists every regular file except itself. It rejects duplicate keys, unknown paths, altered content, directory drift and symbolic links. There is no independent signature on a self-contained manifest.
* The local receipt binds every package file except the receipt itself and the manifest, avoiding circular hashes. Paths identify the original isolated workspace. The proposed lane and revision are provisional. Nothing is filed or synchronized.
* The standard-library Python checks run serially with assertions enabled. Their text must match [exact.log](exact.log) and [numeric.log](numeric.log) byte for byte. Both positive and deliberately incorrect variants are checked. The verifier also tests its parser with malformed inventories.
* Each replay creates two empty build directories within this package and removes them afterward. Three pdfLaTeX passes per directory use fixed time, disabled shell escape, stripped dates and no trailer ID. The second and third auxiliary files must agree. Final logs reject any warning, overfull or underfull box, missing character or undefined reference. The PDFs must both equal the distributed PDF byte for byte. Poppler checks fonts and extracted text and rasterizes every page to check nonblank content and margins. The summary must match [build.log](build.log). Both inventories are checked again after cleanup.
* The build environment used pdfTeX 1.40.29 from TeX Live 2026, Poppler 26.02.0 and Python 3.15.0. Use the same fonts and tool versions for byte replay. No package installation or network access is part of replay.

This is a reproducibility and internal consistency audit. Independent mathematical review is pending. The finite checks supply zero proof inputs. There is no submission or publication approval.
