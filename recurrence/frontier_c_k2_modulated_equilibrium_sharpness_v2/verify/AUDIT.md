# 22A v2 · Local audit and replay

20 December 2026 · Analytic research draft · Independent v2 mathematical review pending

## V1-to-v2 repair ledger

The final blind-then-unblinded review of 22A v1 reported 0 F, 0 SG, 3 LRG, 4 FS and 12 ES. The table tracks all 19 final items. The independent verdict applies to v1 alone. The entries below record the author's v2 repairs and focused internal checks.

| Read-only baseline | SHA-256 |
|---|---|
| 22A v1 `PACKAGE.sha256` | `c0583068b8c533949a8516ae415c4c0a5cea0dc6796f56d8da3123077d8a9f35` |
| 20 December 2026 `REVIEW_FRONTIER_C_22A_MODULATED_SHARPNESS.md` | `9b5592c02c1ada3fdcb1090c7811e172b89125134c07eee101b418619211dd41` |

The baseline identifiers are for provenance only. Replay uses the local files. Line numbers below refer to v2. The item IDs follow the final report, including its gaps in numbering.

| Item | V1 issue | V2 repair and location |
|---|---|---|
| LRG-1 | The summary omitted the uniform profile bound needed for the transported derivative. | [linear.tex 227–235, 395–396](../paper/linear.tex#L227) includes \(\|h_j\|_\infty\lesssim\delta\) for \(0\le j\le2\) from [Stream B, Lemma 5](inputs/frontier_c_spherical_cutoff_damping_v2/paper/result.tex#L183). The derivative now reads \(D\dot g=-p(h_2+DL_1)\). |
| LRG-3 | (1.3) tied height to the launch radius before the chain and bootstrap applications. | [main.tex 168–183](../paper/main.tex#L168) takes arbitrary small \(\epsilon=\|f-f_*\|_\infty\) at fixed margins. The uniform \(C^{1,1}\) bound controls \(\|f-\varphi(E_P)\|_\infty\) by \(C\epsilon\) in both variation integrals, as in [15A, Proposition 3](inputs/frontier_c_modulated_well_global_damping_v2/paper/main.tex#L290). This covers (5.1) and \(M=K\delta\) in Theorem 13. |
| LRG-5 | Proposition 7 left the contraction domain implicit. | [selection.tex 225–228, 243–249](../paper/selection.tex#L225) identifies nearby compact spherical equilibria in the admissible well regime. Cubic projection error forces cubic distance to the unique stellar fixed point and contradicts the quadratic energy deficit. |
| FS-1 | Missing small-radius quantifier. | [Theorem 1, main.tex 138–142](../paper/main.tex#L138) specifies all sufficiently small \(\delta>0\). The zero launch remains separate. |
| FS-2 | The cutoff maximum appeared to leave a second branch. | [residual.tex 467–475](../paper/residual.tex#L467) uses \(K=\delta^{-2}T^{-3/2}\gtrsim\delta^{-1/2}n^{-3}>1\) on both ranges. Both \(T^3KQ^3\) and \(Q/K\) have size \(\delta^4 T^{3/2}\) for \(Q=\delta^2\). |
| FS-3 | Missing Hölder factor in (6.4). | [amplification.tex 216–232](../paper/amplification.tex#L216) separates frequency signs. The factor \((N/m^2)^{1/4}\) gives a seminorm sum bounded by \(CN^{1/4}\sum m^{-3/2}\) up to the cutoff. The supremum norms cost a logarithm. |
| FS-4 | Uniform suppression below \(\sqrt N\) was implicit at positive Taylor orders. | [amplification.tex 373–396](../paper/amplification.tex#L373) saves half of \(e^{-z}\) before each block supremum. All orders together cost \(O(e^{-\sqrt N}\sum_{j\ge0}(4h_0)^j(1+j)^2)\) for \(h_0\le1/8\). The remaining \(O(h_0)\) coefficient is absolute, so \(C_0\) can be fixed first. |
| ES-1 | Unused third time derivative in the input list. | [linear.tex 227–235](../paper/linear.tex#L227) lists only \(j=0,1,2\), covering the primitive and the dyadic proof. |
| ES-2 | A zero initial boundary was estimated as a nonzero error. | [residual.tex 436–438](../paper/residual.tex#L436) uses \(W_0(0)=0\) and the zero terminal lag. Only the differentiated factors incur the stated cost. |
| ES-3 | The time integral of \(B_2\) needed a summation argument. | [residual.tex 567–575](../paper/residual.tex#L567) uses dyadic Cauchy–Schwarz in (2.4), summing \(\delta^2 u^{-1/2}\log(2+u)\) and adding the first unit. It also records the factor \((\delta T)^2\) after absorption. |
| ES-4 | The cost of taking the bounded part in the time norm was implicit. | [residual.tex 237–241](../paper/residual.tex#L237) integrates the phase norm for a uniform field bound and pays \(\sqrt T\) for \(\mathcal X\) throughout the subsequent splits. |
| ES-5 | An unnecessary orbit supremum comparison obscured the increment bound. | [selection.tex 52–58](../paper/selection.tex#L52) uses the positive lower bound of \(\Pi w^2\) only on the launch patch. Invariance directly bounds the increments by \(C\|L'\|_\infty\|wJ_Z\|_2\). |
| ES-6 | Testing the phase expansion with \(C^1\) functions needed justification. | [selection.tex 167–175](../paper/selection.tex#L167) proves the uniform bound for smooth spherical tests and passes to \(C^1\) by smooth approximation and rotation averaging. |
| ES-7 | The three error ratios were presented for only one time range. | [selection.tex 195–211](../paper/selection.tex#L195) uses them in both. Below \(3/2\) the three powers are \(2-\beta,2-\beta,3/2-\beta\). At and above \(3/2\), \(\beta g(\beta)<2\) and the outer terms admit the stated logarithmic divisor. |
| ES-8 | Chain length and prefactor were implicit in Proposition 8(ii). | [returns.tex 26–31](../paper/returns.tex#L26) states fixed integer \(d\ge2\) and sufficiently large fixed \(C\). The first failure stays at \((dL+M)/(d-1)+o(L)\) on that family. |
| ES-9 | Delay, short intervals and the horizon prefactor needed explicit conventions. | [Theorem 9](../paper/amplification.tex#L19) uses exactly \(L=\delta^{-1}\log^{p_X+\eta}(1/\delta)\) as in its proof. For [Lemma 11](../paper/amplification.tex#L492) the time \(L^2\) bound suffices on intervals of length at most four. [Section 8](../paper/comparison.tex#L40) fixes sufficiently large \(C\). |
| ES-10 | Uniformity in \(K\) and general continuous tests were implicit. | [transfer.tex 76–78, 104–106](../paper/transfer.tex#L76) uses \(M\le1\) and \(M^\alpha D_i^{2/3-\alpha}\lesssim M^{2/3}\). [Lines 132–136](../paper/transfer.tex#L132) average each test over simultaneous \(SO(3)\) rotations before taking the orbit mean. |
| ES-11 | The direct import list did not name two internal lemmas. | [main.tex 189–195](../paper/main.tex#L189) names Stream B Lemmas 10–11 inside the proof of its Theorem 4, used in the interior comparison for (3.15). This is blind LRG-2(a). |
| ES-12 | The first-range summary omitted the log-free dynamic field norm. | [residual.tex 43–46](../paper/residual.tex#L43) explicitly includes \(\|B\|_{\mathcal X}\lesssim\delta^2\) from [Stream B, Theorem 4](inputs/frontier_c_spherical_cutoff_damping_v2/paper/result.tex#L55), used in (4.2). This is blind LRG-4. |

Blind LRG-2(b) was retracted. The two frequency signs used for the mean shear already belong to Stream B Lemma 1. The growing construction continues to use its own estimates uniform in the chain length.

### Focused internal review

Compared the numbered statements and source labels with v1. Nine statements are textually unchanged. The other four changes concern the radius in Theorem 1, the well domain in Proposition 7, the prescribed chains in Proposition 8 and the exact delay in Theorem 9. The ordered 13 results, all 75 labels, the horizon powers and the \(L^{10^{-6}}\) separation remain in place. The proof still takes \(j_*=\lfloor h_0N\rfloor\asymp\log L\). The weighted contraction is used for the errors, while the signal comparison uses the normalized final profile.

Checked the imported estimates against the bundled proofs, rederived the cutoff and dyadic bounds, and checked the order of the supremum and Taylor summation in Lemma 10. Additional finite spot checks covered 1,501 rational rates from 1 to \(5/2\) in increments of \(1/1000\) and Taylor orders 0–200 at \(h_0=1/8\), \(N=64,256,1024,4096\). These one-time checks do not replace the analytic bounds. The packaged diagnostic programs and all 39 input files are byte-identical to v1.

## Reproduction

From the root of a copy containing only this package, run

    sh verify/reproduce.sh --with-inputs

The runner uses POSIX sh, Python 3 with only its standard library, pdfLaTeX and the Poppler commands pdfinfo, pdffonts, pdftotext and pdftoppm. The build here used Python 3.15.0, pdfTeX 1.40.29 from TeX Live 2026 and Poppler 26.02.0. The TeX dependencies are listed in [main.tex](../paper/main.tex), including Latin Modern, microtype and the AMS packages. Install the toolchain and fonts locally before an offline replay. Paths may change freely. Byte equality of a typeset document presumes compatible TeX binaries, format, packages and fonts.

All package lookups are relative. The working tree must be writable for the two temporary build directories. No parent lookup, network request, external review, other project package or shared service is required. Inputs are bundled here. Temporary build data are created under the package and removed at the end. Do not redirect the console to a file inside the package since the closed inventory will reject an extra file.

| Check | Acceptance |
|---|---|
| Inventory | [PACKAGE.sha256](../PACKAGE.sha256) lists every regular file except itself. The runner fixes the file and directory sets, rejects links, nonregular entries, duplicates, unsorted lines and malformed hashes, checks each digest, and repeats the check after replay. |
| Receipt | The local draft has pending review, no filing or queue request, a relative manuscript path, and a hash for every other package-specific file. The input digest list binds the source snapshots. |
| Inputs | With the flag, [INPUTS.sha256](INPUTS.sha256) must have the 39 named files in sorted order. Each digest must equal the file digest and the package entry. The copied files and input manifest match the v1 snapshot byte for byte. Replay validates those frozen versions. |
| Contract | Third physical line of [the contract](inputs/angle_time/notes/CONTRACT.md), compared byte for byte as a complete line exactly once in [status](../STATUS.md), [handoff](../HANDOFF.md) and [the manuscript source](../paper/comparison.tex). |
| Diagnostics | Execute both programs serially with Python isolation, warnings as errors and bytecode writes disabled. Compare entire outputs to [exact.log](exact.log) and [numeric.log](numeric.log). Each positive check must pass and its altered control must fail. |
| PDF | Build twice from empty directories with three passes each, fixed epoch and clock, no shell escape, no ambient project inputs and no trailer ID or creation date. Require stable auxiliary data on passes two and three and clean final logs in both builds. Compare the two PDFs and [the distributed PDF](../paper/main.pdf) as bytes, then compare [build.log](build.log). |
| Layout | Check all 13 numbered statements in order, 33 pages, no Type 3 bitmap fonts, no unresolved references, text retaining the open decision, and a nonempty raster with clear edges on every page of each build. The author also inspected page renderings during preparation. |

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

No spectral certificate, computational period comparison or full predecessor proof was independently validated. The source snapshots document the stated imports. They do not recursively discharge every hypothesis of those manuscripts. Independent mathematical review of this revision, including the single-observation argument, phase matching and stopped criterion, remains pending. Priority checks are listed in the [reading guide](../HANDOFF.md).

The sharp logarithms are unknown. There is still a power gap for rates above \(3/2\) on the high finite-order balls. No upper scale is obtained for fixed-radius Gevrey data. All-time confinement and convergence are conditional on a stopped estimate on every prefix. The delayed returns are on changing launches and have vanishing absolute size. Rung 7 remains open. The local [receipt](../milestone.json) is unfiled and conveys no publication or submission approval.
