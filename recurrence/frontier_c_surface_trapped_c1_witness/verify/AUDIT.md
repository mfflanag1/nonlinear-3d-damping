# Author checks for the surface obstruction

19 December 2026 · [Claim boundaries](../STATUS.md) · [Proof map](../HANDOFF.md) · Independent mathematical review pending.

## Logical checks

| Failure mode | Treatment in the draft |
|---|---|
| Replacing the contract by a vanishing sequence of upper bounds | A positive gap may depend on the datum. Only a zero fixed-orbit diameter or convergence precludes it. The missing-volume bound at positive volume and Theorem 2(a) alone permit a small gap. |
| Inferring immobility of the core from initial localization | The core hypothesis or the support of the entire difference is maintained through the future. The subtraction of the two transport equations uses unchanged bulk velocities at each time. |
| Inferring identical traces from a single observation of density | The two time shifts enter (2.6) separately. Lemma 3 reads an average of virtual excursions. Full trace recovery in Lemma 4 and Theorem 5 requires a second inversion and core return. |
| Continuing an inward fractional law through the surface | The outer loop requires an integer power or separated turns. Section 3 continues through the inner turns instead. Section 4 retains an explicit high-frequency loss. |
| Treating the two virtual excursions as the true one | Equation (2.8) bounds the difference of tail masses. In three dimensions (5.2) uses the two transported endpoint densities and a potential test. Angular momentum conservation is used only for the comparison motion outside the core. |
| Claiming a bare-gradient wave from a failed regularity test | Theorem 11 has an interior non-Dini cusp, an actual plateau and a separate shearing term. Pointwise cancellation under tangential reversal still forces exactly zero fitted gap. |

There is no numerical premise in this package. The seven [input fingerprints](INPUTS.sha256) identify the contract, two rigidity interfaces and the earlier orbital observation argument. The reference to the observation proof is methodological. The two-time inversion is developed in the manuscript.

## Diagnostic coverage

* [Exact program](exact.py) and [reference counts](exact.log) give 829 rational comparisons and 804 rejected controls. They check the mass Jacobian, cap cancellation, filled moment, sheet signs, short-flight scaling, fractional moment recurrence, the cubic coefficient \(2/135\), separation of moment orders and the change of spatial orientation under continuation. Controls include an incorrect phase prefactor, frozen spatial directions and an omitted curvature contribution.
* [Numerical program](numerical.py) and [reference counts](numerical.log) give 90 comparisons and 90 rejected controls. Checks cover fixed-step Lane–Emden profiles at five indices, two readings of mass, slope degeneracy, continuous root following, boundary-value parity, flux-weighted flight volume, the inverse-logarithmic cusp, shear and paired velocity angles. The quadratures use model functions. They do not simulate an all-time VP orbit or resolve a singular limit.

The reference build has 22 pages, 11 numbered mathematical statements and 23 labeled equations. Visual inspection included the opening and the final contract table.

## Offline procedure

From this package root run `sh verify/reproduce.sh --with-inputs`. Plain `sh verify/reproduce.sh` needs only this package and installed tools. The reference toolchain is Python 3.15.0 with its standard library, pdfTeX 1.40.29 from TeX Live 2026 and Poppler 26.02.0, plus the standard shell utilities. Fonts and packages must already be installed. TeX version or font changes may change the bytes.

1. Check the complete file set and SHA-256 digests against [the manifest](../PACKAGE.sha256). Cross-check the [local receipt](../milestone.json) and its evidence digests. The receipt covers every payload file except itself and the manifest. The manifest covers the receipt and omits itself. Paths in [INPUTS.sha256](INPUTS.sha256) are relative to the package root. With `--with-inputs`, read each predecessor fingerprint and check the exact quotation of line 3 in [STATUS.md](../STATUS.md).
2. Run the two diagnostic programs in isolated Python mode with bytecode disabled. Byte-compare their count logs. Every positive test must succeed and every deliberately incorrect variant must be rejected. A count measures individual comparisons, many on the same fixture.
3. In sequence, make two empty output directories and run three pdfLaTeX passes in each. Shell escape is disabled. Home, writable caches and scratch are inside the package. Compare the last two auxiliary files, reject final warnings, missing characters and bad boxes, then check the source modules, labels, cross references, citations and consecutive result and equation numbering.
4. Extract text and render every page to a small grayscale image. Reject empty pages, unresolved question marks and out-of-range anchors. Compare both build records to [build.log](build.log), both PDFs to [the shipped PDF](../paper/main.pdf) and the PDFs to each other by bytes. Recheck package integrity and the requested predecessor fingerprints. The temporary directory is removed on exit.

Separate scratch controls injected a final TeX warning and removed a label from an auxiliary file. The checker rejected each change. These controls never modified the shipped paper or any predecessor. The file digests establish local consistency. They provide neither signatures nor independent validation of a mathematical claim. No diagnostic, raster, receipt or digest enters a proof.
