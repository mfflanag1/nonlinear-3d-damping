# 11B verification record

This author-side record covers an analytic draft with independent review pending. It gives no release or submission approval.

## Scope of inputs

[INPUTS.sha256](INPUTS.sha256) pins the campaign contract and both the status and manuscript source for each of Releases 42, 45 and 50. The analytic gap, orbit geometry and regularity used here come from Release 45. The boundary estimates, singular compression and forced energy law are from Release 50. The sign convention is compared across all three. The computer-assisted inequalities in Release 42 and any future v6 certificate are excluded. The only positive-sign hypothesis includes compatibility of the outgoing equation and a nonzero trace. Those properties are not checked by the replay.

## Author checks and controls

* [exact.py](exact.py) computes a complex work identity in a rational model with noncommuting metric and frequencies. It rejects omission of the cross term and identifies the energy normalization converting the trace square to the amplitude coefficient. It checks the frequency interval, the active third harmonic by convolution, the observation exponent, the reciprocal scalar identity and a fixed-angular-momentum rearrangement. Omitting the cumulative mean or extrapolating the power estimate gives a failing control.
* [numeric.py](numeric.py) integrates a Lorentzian spectral example and compares the independent time transform. It recovers the third fast harmonic by discrete Fourier projection after differencing a strip integral. Runge–Kutta integration in logarithmic time checks the scalar decay and cost formula. A complex source with nonzero phase drift tests the full detuning integral against its Plancherel value. Direct velocity integration checks the surface power against a beta integral.
* All model coefficients in these diagnostics are illustrative. No stellar sign, nonlinear remainder bound, orbital confinement or asymptotic is inferred from them. In particular the scalar integration sets the defect to zero. The actual star retains an explicit defect in Theorem 3.
* The scale order is essential. The growing nonlinear window \(T=o(\varepsilon^{-2/7})\) is much shorter than \(\varepsilon^{-1}\). The obstruction concerns a particular profile at and beyond that next scale. The work limit on the scale \(\varepsilon^{-2}\) applies to the specified retarded component. The autonomous damping and logarithmic cost remain open.

## Offline replay

From the package root run

    sh verify/reproduce.sh --with-inputs

The scripts use POSIX sh, Python 3.10 or later with only the standard library, pdfLaTeX and Poppler. Exact PDF comparison requires the matching TeX installation. The local engine was pdfTeX 1.40.29. The replay is serial and uses only package-local scratch space. It fixes dates and time zone, disables shell escape and uses no network or external model.

The replay checks closed inventory without symlinks, file hashes and every pending receipt evidence digest. The input flag verifies all seven external files read-only and checks the full third line of the contract in the source and status. Both diagnostics run in isolated Python with warnings treated as errors. Their output must match the stored logs byte for byte. Three TeX passes are followed by checks for final warnings, bad boxes, missing characters and unresolved references. It compares PDF bytes, checks ordered result labels and equation count, extracts every page and renders each with a grayscale nonblank check. Local replay without predecessors is available by omitting the flag.

The evidence receipt omits itself and the outer manifest. The manifest covers all other files including the receipt. These are consistency checks. They do not replace independent proof review.
