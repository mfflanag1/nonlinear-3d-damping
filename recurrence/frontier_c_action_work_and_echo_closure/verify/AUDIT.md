# 14B · Proof boundaries and reproduction

## Claims to audit

- Theorem 1 concerns a supremum on the cutoff ball with the explicit radial premise of 12A. The two-turn derivative in `paper/tails.tex` uses the opposite slopes of the outer turn and the inner turn along a frequency slice. Test the summability in the orbital harmonic before taking the causal inverse. The weighted free current in `paper/weighted.tex` must include both legs and the radial measure \(r\,dr\).
- The transported pairing uses a launch-based test at every time. In the tilt calculation, subtract the full linear evolution, including its stationary part. The shorter temporal blocks restart the transform only. Check the sign of the linear cross term, the cutoff widths \(N^{-1},N^{-4}\), and the \(N^{-2}\) bound on the divided far energy.
- The strict powers in the final block sum use \(N=\delta^{-9/149}\) and a width exponent \(5/9\). The argument leaves the endpoint and all larger powers open. The control on the full phase error is in flat \(L^2\).
- The support argument uses \(d\), the static double-pole correction and the virial of \(w^2|g|^2\) near the center. The all-origin force bound there is the one for the empty exceptional set. It uses radial exclusion. The signed endpoint law requires no such premise.
- A \(C^2\) observable has a sharp short-lag example on a true solution. A prescribed wave attains the large derivative of the causal correction. These distinct lower tests neither construct late echoes on one solution nor show a failure of (8.9). First contact includes the support closure. Rung 7 remains open.

## Independent diagnostics

`diagnostics/exact.py` has 3,783 exact rational comparisons and the same number of failed controls. Direct integrals in the height coordinate check the tilt, including the cutoff and exterior. Other checks differentiate an oscillator action at positive angular momentum, integrate a polynomial history kernel, balance the central and exterior passage estimates, reconstruct the three strict margins from individual block costs, and compare two formulas for a radial velocity moment.

`diagnostics/numerical.py` has 68 comparisons and 68 rejected controls. A moving oscillator with a time-dependent residual probes the signed derivative along an actual test trajectory. Separate controls drop each correction. Fourier experiments check the resonant residual and its differentiated multiplier. Direct height quadrature tests the far-strip cost. A separate finite difference of long radial integrals, including a diameter, checks the transfer of the shear derivative to time and endpoints. These are analytic test systems, without a simulation of long-time stellar dynamics.

## Offline replay

Run `sh verify/reproduce.sh --with-inputs` from the package root. Omit the flag for a stand-alone replay without reading adjacent projects. Requirements are a POSIX shell, Python 3 with the standard library, pdfLaTeX with the packages listed in the preamble, and Poppler's `pdfinfo`, `pdftotext` and `pdftoppm`. Byte comparisons target the local TeX Live 2026 installation and fonts. A toolchain change can change the bytes. The version, page and label counts and final PDF digest are in `verify/build.log`.

The script checks the file inventory, SHA-256 digests and evidence mapping before and after the run. It rejects extra files, symbolic links, missing paths and duplicate manifest rows. With the flag, it verifies each listed input and checks the literal third contract line in both decision notes. Inputs are read only. Context files in the input list do not become additional mathematical premises merely by being pinned.

The two diagnostic programs run in isolated Python processes and must reproduce both logs exactly. Each comparison requires its own deliberately incorrect control to fail. The programs read no manuscript values at runtime. They do not contribute proof inputs. The script then builds twice in separate fresh directories inside this package. It makes three passes per build, checks the final log, labels, text extraction and a grayscale rendering of every page, then compares each PDF byte for byte to the archived copy. Each build runs with shell escape disabled, fixed time and local cache paths. No network is needed.

`PACKAGE.sha256` hashes every packet file except itself. The unfiled receipt binds all contents except that manifest and the receipt itself to avoid circular hashes. The receipt uses the historical provisional lane identifier with base zero. No matching registry lane was confirmed, so reconcile the identifier and revision before any later filing. No filing, publication or review approval is implied.

**Scope of verification.** These tests check reproducibility and selected calculations. The manuscript and the analytic dependencies still require independent mathematical review.
