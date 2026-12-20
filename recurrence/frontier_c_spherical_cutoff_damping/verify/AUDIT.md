# Author checks for finite-time damping

19 December 2026 · [Claim boundaries](../STATUS.md) · [Proof map](../HANDOFF.md) · Independent mathematical review pending.

## Premise audit

The eleven [input fingerprints](INPUTS.sha256) identify read-only documents. The causal inverse uses the analytic proofs in Shot 12A and Shot 7 v2, with (R) from the occupied radial exclusion manuscript. The direct launch argument additionally assumes the period comparison and the upper edge bound from the same certification at index two, and invokes conditional Theorem A of the smooth linear manuscript. The prepared argument needs (R) among the computational premises. The rapid-damping reference provides context on packets and the index-\(3/2\) obstruction. The external classical existence and Kepler comparison references are bibliographic and require no network access for replay. Hash comparisons do not rerun any predecessor certificates.

## Logical checks

| Failure mode | Treatment in the draft |
|---|---|
| Taking high derivatives across the cutoff as if the density were analytic | Transport a defining function. Use the quadratic positive-part remainder on both sides and the velocity slab for (3.5). The high Sobolev condition applies to the direct leading direction at launch. |
| Dropping the static average | Polarize \(\Pi q\) in (2.18) and keep its variation. The correction in (2.35) cancels two static terms. |
| Replacing a lag by the output time or averaging just one derivative | Split \(t-s\) at an intermediate time in Lemma 2. The two free estimates act on separate fields. Lemma 6 controls a half derivative of the free current on the entire band. |
| Assuming one can stop after finitely many echoes | The Duhamel equations retain the unknown field and the derivative of the true remainder. Absorption uses small \(\delta T\) in Section 2 and the exponential weight in Section 3. |
| Losing a zero-height particle at the edge | First contact is on the closed support. The absolute work estimate uses the true trajectories through contact and improves the slack. |
| Assuming the prepared solution equals a free solution after \(L\) | Only the comparison changes its evolution. The forward field includes the entire free tail, and (3.9)–(3.10) evolve the tested difference. |
| Inferring global decay from longer preparation | The allowed radius decreases as \(e^{-4N}\). The backward estimate requires \(\delta(1+L)^{1-\gamma}\) small in Corollary 14 or \(\delta\log(e+N)\) small in Theorem 15. Proposition 16 explicitly assumes two further infinite-time estimates. |

## Diagnostic coverage

* [Exact program](exact.py) and [reference counts](exact.log) give 2,610 rational comparisons and 421 rejected controls. These include the \(8/105\) coefficient, moving sign changes of the scalar law, the cut-time identity, varying profile increments, independent jets for the transport correction, the two-ball kernel, the time and height margins and finite convolution costs. Mutations omit the material derivative, alter the sign of the correction or lose a derivative gain.
* [Numerical program](numerical.py) and [reference counts](numerical.log) give 87 comparisons and 69 rejected controls. They check the index-two profile and mass, moving velocity integrals, a nested frequency level in a model well, a varying-radius kernel, a retarded impulse, a free Fourier trace, a scalar inverse response and finite interval smoothing. These are finite model tests. They do not enclose an operator norm, evolve the full star through the claimed horizon or certify a radial spectrum.

The reference build has 27 pages, 16 numbered mathematical statements and 60 labeled equations. The last page summarizes the launch classes, their restrictions and the distinct roles of the premises.

## Offline procedure

From this package root run `sh verify/reproduce.sh --with-inputs`. Plain `sh verify/reproduce.sh` needs only this package and installed tools. The reference toolchain is Python 3.15.0 with its standard library, pdfTeX 1.40.29 from TeX Live 2026 and Poppler 26.02.0, plus the standard shell utilities. Fonts and packages must already be installed. TeX version or font changes may change the bytes.

1. Check the complete file set and SHA-256 digests against [the manifest](../PACKAGE.sha256). Cross-check the [local receipt](../milestone.json) and its evidence digests. The receipt covers every payload file except itself and the manifest. The manifest covers the receipt and omits itself. Paths in [INPUTS.sha256](INPUTS.sha256) are relative to the package root. With `--with-inputs`, read each predecessor fingerprint and check the exact quotation of line 3 in [STATUS.md](../STATUS.md).
2. Run the two diagnostic programs in isolated Python mode with bytecode disabled. Byte-compare their count logs. Every positive test must succeed and every deliberately incorrect variant must be rejected. A count measures individual comparisons, many on the same fixture.
3. In sequence, make two empty output directories and run three pdfLaTeX passes in each. Shell escape is disabled. Home, writable caches and scratch are inside the package. Compare the last two auxiliary files, reject final warnings, missing characters and bad boxes, then check the source modules, labels, cross references, citations and consecutive result and equation numbering.
4. Extract text and render every page to a small grayscale image. Reject empty pages, unresolved question marks and out-of-range anchors. Compare both build records to [build.log](build.log), both PDFs to [the shipped PDF](../paper/main.pdf) and the PDFs to each other by bytes. Recheck package integrity and the requested predecessor fingerprints. The temporary directory is removed on exit.

Separate scratch controls injected a final TeX warning and removed a label from an auxiliary file. The checker rejected each change. These controls never modified the shipped paper or any predecessor. The file digests establish local consistency. They provide neither signatures nor independent validation of a mathematical claim. No diagnostic, raster, receipt or digest enters a proof.
