# 11A verification record

This is an author-side record for an analytic research draft. Mathematical review is pending. No claim of release, endorsement or submission follows from the replay.

## Proof dependencies

[INPUTS.sha256](INPUTS.sha256) pins the contract, the status, handoff and paper of Shot 10B, the all-index geometry manuscript with its geometry and threshold sources, and the nonradial exclusion manuscript consulted for context. The new argument uses Shot 10B's orbital estimates, response, patch construction, block estimates, energy budget, characteristic work estimate and band coverage. It extends the two-branch geometry argument locally. No numerical constants from a stellar integration are inputs. Finite polynomial checks use formulas, rational tables and elementary comparisons in the paper.

## Checks with a different representation

* [exact.py](exact.py) integrates the spherical projection, checks the fourth Fourier coefficient, the absorption margins and the separate change of scale. It recovers the dipole Bernstein coefficients by exact collocation and rational elimination, independently of the monomial expansion in the manuscript. It checks the lower barrier residual, tangent moments, radius bound, paired weight, rounded endpoint inequalities and a Neumann conservation identity. The wrong projection, inflated margins, a stronger shift, the smaller endpoint bound and an incomplete invariant are controls.
* [numeric.py](numeric.py) compares a complex contour with the two real cuts, including the planar limit, and checks the high-momentum tail. It integrates Lane–Emden in logarithmic radius, checks a paired translation model of the rough remainder, and samples the chord and divisor integrals. The paired model is a diagnostic of scaling. The proof of the stellar lower bound uses the actual compressed kernel in Proposition 4.
* Pairing the two frequency signs removes the frame weight \(1/2\). An earlier calculation retained an extra half. The manuscript uses the unit-weight Parseval sum, the angular estimate of Lemma 14 and an explicit low-index bound. The final comparison uses \(1.524\times1.016<1.549<31/20\). The high-index estimate is separate.

Neither log is an input to a proof. Sampling does not certify a minimum, a resonance, or a trajectory.

## Offline replay

From the package root run

    sh verify/reproduce.sh --with-inputs

The scripts use POSIX sh, Python 3.10 or later with only the standard library, pdfLaTeX with the listed packages and Poppler utilities. PDF byte comparison requires the matching TeX installation. The local engine was pdfTeX 1.40.29. The scripts set the time and date deterministically, disable shell escape and work serially in a temporary directory below this package. No network or external model is used.

The replay checks closed inventory without symlinks, all local hashes, the pending receipt and every evidence digest. The input flag also verifies the eight external digests read-only and the complete contract paragraph in both sources. It reruns both diagnostics in isolated Python with warnings treated as errors and requires byte-identical logs. Three TeX passes are followed by a final log check for warnings, bad boxes, missing characters and unresolved references. It compares the whole PDF byte for byte, checks the ordered result labels and equation count, extracts all pages and renders each to grayscale with a nonblank check. Omitting the flag permits local replay without the preceding directories.

The replay checks mechanical consistency. It cannot decide mathematical validity or extend a finite clock. The receipt binds every package file except itself and the outer manifest. The outer manifest includes the receipt and excludes itself.
