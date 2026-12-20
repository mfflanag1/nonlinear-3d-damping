# 22A · Local audit and replay

20 December 2026 · Analytic research draft · Independent mathematical review pending

## Reproduction

From the root of a copy containing only this package, run

    sh verify/reproduce.sh --with-inputs

The runner uses POSIX sh, Python 3 with only its standard library, pdfLaTeX and the Poppler commands pdfinfo, pdffonts, pdftotext and pdftoppm. The build here used Python 3.15.0, pdfTeX 1.40.29 from TeX Live 2026 and Poppler 26.02.0. The TeX dependencies are listed in [main.tex](../paper/main.tex), including Latin Modern, microtype and the AMS packages. Install the toolchain and fonts locally before an offline replay. Paths may change freely. Byte equality of a typeset document presumes compatible TeX binaries, format, packages and fonts.

All package lookups are relative. The working tree must be writable for the two temporary build directories. No parent lookup, network request, external review, other project package or shared service is required. Inputs are bundled here. Temporary build data are created under the package and removed at the end. Do not redirect the console to a file inside the package since the closed inventory will reject an extra file.

| Check | Acceptance |
|---|---|
| Inventory | [PACKAGE.sha256](../PACKAGE.sha256) lists every regular file except itself. The runner fixes the file and directory sets, rejects links, nonregular entries, duplicates, unsorted lines and malformed hashes, checks each digest, and repeats the check after replay. |
| Receipt | The local draft has pending review, no filing or queue request, a relative manuscript path, and a hash for every other package-specific file. The input digest list binds the source snapshots. |
| Inputs | With the flag, [INPUTS.sha256](INPUTS.sha256) must have the 39 named files in sorted order. Each digest must equal the file digest and the package entry. The copies were compared with the corresponding read-only originals at assembly. A later replay validates the frozen versions. |
| Contract | Third physical line of [the contract](inputs/angle_time/notes/CONTRACT.md), compared byte for byte as a complete line exactly once in [status](../STATUS.md), [handoff](../HANDOFF.md) and [the manuscript source](../paper/comparison.tex). |
| Diagnostics | Execute both programs serially with Python isolation, warnings as errors and bytecode writes disabled. Compare entire outputs to [exact.log](exact.log) and [numeric.log](numeric.log). Each positive check must pass and its altered control must fail. |
| PDF | Build twice from empty directories with three passes each, fixed epoch and clock, no shell escape, no ambient project inputs and no trailer ID or creation date. Require stable auxiliary data on passes two and three and clean final logs in both builds. Compare the two PDFs and [the distributed PDF](../paper/main.pdf) as bytes, then compare [build.log](build.log). |
| Layout | Check 32 pages, no Type 3 bitmap fonts, no unresolved references, text retaining the open decision, and a nonempty raster with clear edges on every page of each build. The author also inspected page renderings during preparation. |

The manifest is an integrity check with no independent signature. The package assumes trusted local code and toolchain. The runner tests seven malformed manifest cases and six simulated TeX log defects. The two fresh builds are strictly sequential and do not share auxiliary files.

For the relocation check, the complete inventory was copied into a separate nested directory whose path contained spaces and whose parent contained no precursor packages. The full command passed there. Additional tests on that disposable copy rejected a truncated PDF, a duplicate package entry, an altered input manifest, a changed source snapshot, an extra regular file and a symlink. The verbatim test caught a one-digit change independently of the digest checks. Making a negative control equal the true expression in each diagnostic program separately produced the required failure. These mutation tests describe the assembly audit. The standard replay leaves packaged files unchanged.

## Diagnostics have zero proof weight

- [exact.py](../diagnostics/exact.py) runs 20 rational pairs. It uses two three-point orbit means, a mass-to-field matrix and independent phase and field elimination. It checks the energy sign, variance, projection, homology and product rule, then tests the power comparisons, lowering times, weights and work exponents. Alterations include reversed signs, omitted terms, an unpolarized response and equality at a strict endpoint.
- [numeric.py](../diagnostics/numeric.py) runs 18 floating-point pairs. It integrates the dimensionless index \(7/2\) spatial Lane–Emden profile at two resolutions and tests virial balance including the Newton tail. Direct angular quadrature on a surrogate eccentric orbit checks both legs and the large-harmonic normalization. Separate sums test the shear coefficient, the weighted maximum and the weight telescope. Controls omit the exterior, reverse a phase or normalization, or alter a scalar. Each tolerance separates the reference error and the control error.

These tests do not simulate the nonlinear Vlasov evolution, validate a spectral certificate, bound an infinite product, certify a decay exponent or establish a first failure time. No numerical value is used to choose a proof constant.

## Analytic dependencies and outstanding review

| Source snapshot | What the argument uses |
|---|---|
| [Stream B v2](inputs/frontier_c_spherical_cutoff_damping_v2/paper/main.tex) | Fixed causal estimates, the period and occupied-mode premises, smooth linear transfer at the edge, residence, free current, unit force and direct material-boundary estimates. |
| [15A v2](inputs/frontier_c_modulated_well_global_damping_v2/paper/main.tex) | Local mean and well contraction, variation, projection on actions, homology and rough-source arguments. The all-time premise of its Corollary 4 is not assumed in a finite-time claim. |
| [16A](inputs/frontier_c_echo_cancellation_vs_cascade/paper/main.tex) | Short-delay estimate and weighted closure. The direct extension scales the three small budget losses together as described on page 9. |
| [20A v2](inputs/frontier_c_k2_sharp_damping_echo_threshold_v2/paper/main.tex) | Launch class and its transfer, exact fixed-star benchmark, focused wave, finite chains and independent rigid fitting estimates. |
| [16D](inputs/frontier_c_nonradial_3d_damping_k2/paper/main.tex) and [17C](inputs/frontier_c_nonradial_3d_echo_and_modulation/paper/main.tex) | Radial restrictions of the analytic premises retained by the 20A v2 transfer. The new growing chain uses its own length-uniform estimates. |

No spectral certificate, computational period comparison or full predecessor proof was independently validated. The source snapshots document the stated imports. They do not recursively discharge every hypothesis of those manuscripts. Internal Codex cross-reads covered parts of the direct and growing-chain estimates. The new estimates as a whole, including the latest single-observation argument, phase matching and stopped criterion, still require independent mathematical review. Priority checks are listed in the [reading guide](../HANDOFF.md).

The sharp logarithms are unknown. There is still a power gap for rates above \(3/2\) on the high finite-order balls. No upper scale is obtained for fixed-radius Gevrey data. All-time confinement and convergence are conditional on a stopped estimate on every prefix. The delayed returns are on changing launches and have vanishing absolute size. Rung 7 remains open. The local [receipt](../milestone.json) is unfiled and conveys no publication or submission approval.
