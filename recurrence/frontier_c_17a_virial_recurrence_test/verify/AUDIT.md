# Author checks · 18B

## Reproduction

From the 18B root, run `sh verify/reproduce.sh --with-inputs`. The replay is offline and serial. It uses Python 3 with its standard library, pdfLaTeX with Latin Modern, AMS, microtype, geometry, fancyhdr, enumitem, mathrsfs, mathtools, booktabs, xcolor and hyperref, and Poppler's pdfinfo, pdftotext and pdftoppm. The archived build used the available macOS installation and Python 3.15. Exact PDF identity requires matching TeX, font and compression versions.

[check.py](check.py) creates one temporary tree below this package, redirects home, caches and scratch there, and removes that tree on exit. It checks the local closed file inventory and the evidence map before and after. [INPUTS.sha256](INPUTS.sha256) pins ten read-only files, including the 17A analytical input, its transfer proof, 16A status and the campaign contract. The flag also verifies the verbatim contract line in both guides and the manuscript. The local receipt is pending and unfiled. The manifest includes the receipt and excludes only the manifest itself. The receipt covers every other file except those two.

Twice, in disjoint clean build directories, the verifier runs three passes with shell escape off, controlled date and empty trailer ID. It checks stable auxiliaries, unique labels, exact citation coverage and a final log free of warnings, bad boxes and missing glyphs. It compares the PDF bytes with the archive and checks [build.log](build.log). Every page is checked for text, ink and clear trim margins. These checks complement a visual inspection of selected mathematical pages.

## Diagnostics and rejected alternatives

Each program runs in an isolated interpreter and must reproduce its paired text log exactly. The outputs are small checks on formulas. They cannot prove the analytic limits.

| Program | Checks | Negative controls |
|---|---|---|
| [exact.py](../diagnostics/exact.py) | Rational signed phase moment, radial dilation, angular primitive, window derivative and quadratic cutoff layer | Opposite sign, lost factor of two, missing enclosed mass, reversed primitive, backward correction and wrong boundary exponent |
| [spatial.py](../diagnostics/spatial.py) | Exact cell integrals for a signed enclosed mass, moving test, sign changes, 625 signed segments and an inverse-age model | Missing inner contribution, missing moving term, endpoint-only sign argument and false factor three |
| [passage.py](../diagnostics/passage.py) | Mixed period derivatives by polarization, dyadic radial sums and two nested time integrals | Varying angular momentum, ignoring the logarithmic cost and using the crude density at the improved horizon |
| [windows.py](../diagnostics/windows.py) | Independent root perturbations at four regular orbits of a polynomial well, chart volume balance, free-band quadrature and a rotating vector | Denominator reversal, frozen Jacobian, reversed delays and bounded endpoint displacement as a variation bound |

## Review boundaries

The main proofs are analytical. No calculation verifies (R), propagates Definition 4 or follows a nonlinear trajectory indefinitely. Linear observation through escape energy is the 17A input as stated on page 2. The \(3/4\) static gap uses monotonicity of density and the odd orbital primitive. The compactness argument chooses its smallness threshold after fixing a finite window. Its constants are qualitative. Theorem 9 excludes even a regular tail for the nonzero interior raw perturbations it covers. Corollary 10 does not override this exclusion.

The review here includes internal mathematical cross-checks. Independent review of the analytical inputs, limiting arguments and conclusions is pending. The result supplies neither an all-future box for the constructed family nor the two-time contract decision. No external review or shared filing was performed.
