# Internal review record

20 December 2026 · Frontier C · Local research draft

**Verdict.** No unresolved fatal, serious or local mathematical defect was identified in the final internal passes for the stated theorems. This is a same-family internal review. The reviewers participated in reconnaissance or diagnostics. No external assessment or release approval is represented. Rung 7 is open.

## Scope of the passes

| Built-in Codex reader | First adversarial pass | Follow-up |
|---|---|---|
| Filament | Checked the three orbit domains, frequency limits, Fourier estimates with a weak divergence source, compact force products, tests at launch, phase measure and Lie brackets. | Checked the regularity fixes and Sections 5–6. Recomputed the phase truncation, degree-three coercivity, both Haar factors, uniform weak limits and rigid fits. |
| Exterior | Checked the alternating spatial parity, stellar transmission, degree-three projection, signs in (3.6), dependence on \(J\), diagonal and transverse columns, and endpoint use. | Rechecked the angular clarifications, grazing term and true response. Independently obtained \(-p/15\) and \(3/15\) for the two torque terms. |
| Bare | Recomputed Poisson normalization, the two radial transforms, the weak cutoff and Jensen argument. Specifically tried the case of a nonzero one-sided trace at grazing. | Checked continuity at the upper endpoint, subsequence wording, the connected profiles and conditional physical signal. |

The first passes were sectional. Follow-up readings covered the assembled argument. The author checked the final wording and build after the follow-ups. The last changes made the lower cutoff explicit, specified both shell pairs and the window endpoints, and stated velocity parity in Section 6. The supplied source and PDF are identified in both the package manifest and the local receipt.

## Findings and dispositions

* **Regularity of tests at the surface.** An unrestricted smooth test description was too strong for the chart argument crossing \(R\). Section 2 uses compact \(C^1\) invariant tests and ambient approximation at fixed amplitude, with exact invariance of the actual test. The angular units are radians. The prelimit weak identity uses prelimit factors, and the unbound launch assertion is limited to the weak scaled launch.
* **Angular projection.** The two products involving the normal coefficient and the dipole use the antisymmetric body column along the periapse. This is now explicit before (3.9). The intervals for (3.8) are connected components, so the upper endpoint used in the argument is either a zero or the circular edge. The fourth-degree tide is retained. Its contraction is proportional to eccentricity and the other column would require \(J^4\) to be affine in \(e^2\).
* **Positivity and grazing.** The proof does not extend an occupied density by zero through an unknown boundary. The upper cutoff gives a nonpositive term in (4.7). If the square vanishes, the nested intervals force a fixed nonzero vector and the first derivative is bounded by a constant times the height. An interval continuing to grazing then makes the omitted term strictly negative. Equation (4.4) extends by the displayed \(L^2\) bound.
* **Question of quantifiers.** The true trajectory and the comparison profiles share an initial datum. The exact result assumes confinement and a phase \(L^2\) bound on a finite slow interval. The observed first derivative is a limit of window integrals. The sharp defect uses slow-time \(L^1\) of the physical equation. No interpolation in the observation index, convergence rate, point-mode exclusion or exchange of long-time and small-amplitude limits was accepted.

## Computational checks

The rational script performs 25 paired checks by exact polynomial integration and differentiation, including direct zonal tests at three angular momenta. The independent numerical script uses 12 pairs, including orbital integration, a radial reconstruction, quadrature for the variance identity and perturbed frames. Both scripts must reject their deliberately changed predictions before printing the stored success logs. None of their values supplies a proof hypothesis.

The replay stages only the source in each of two fresh directories. It runs pdfLaTeX three times per directory in series, compares the last two auxiliary files, inspects final logs and compares the two PDFs with each other and the stored one via cmp. The TeX Live description of the infwarerr package contains the literal phrase “Providing info/warning/error messages”. The detector distinguishes this package description from actual warnings. The tested toolchain is pdfTeX 1.40.29 from TeX Live 2026 and Python 3.15.0. Byte equality is tested with the installed toolchain, not promised across unrelated TeX versions.

The input archive supplies context and the operative contract. Its historical internal links may refer to other project files, which are unnecessary for the proofs and replay. Neither inventory authenticates itself against deliberate reissuance. The third-line source digest is additionally fixed in the replay script.

## Relocation and negative inventory controls

I compared the 34 input snapshots with the read-only local sources byte for byte, checked the package document links, and ran the serial replay in the original directory and a temporary isolated copy with spaces in its directory name. The two independent three-pass builds in each matched the archived 15-page PDF. In the copy I separately introduced an extra file and appended bytes to the PDF, the archived contract and the numerical log, restoring the copy between cases. Each of the four controls stopped at the expected inventory check. No control altered a predecessor.

The workspace clock changed from 06:46 UTC to 14:26 UTC between two drafting calls on 20 December. This record certifies the file checks only. It does not certify elapsed campaign time.
