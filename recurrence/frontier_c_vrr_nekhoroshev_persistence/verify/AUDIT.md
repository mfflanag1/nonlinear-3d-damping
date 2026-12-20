# 20B · Scope and reproducibility audit

19 December 2026 · Local review record · [Manuscript](../paper/main.pdf) · [Status](../STATUS.md)

## Mathematical checks

* Traced the normalization of the static Riesz kernel and the two factors of \(P_\ell(0)\). Between separated actions the nonlocal part of the first polarization correction has an extra inverse angular power. Fourth derivatives of the resulting pair function are summed only away from parallel normals. The diagonal pair in the atomic law is treated by exchange symmetry in weak tests. There is no assumed pointwise value for a singular self-force.
* Checked conservation of the total spin vector and the orientation factor in the reduced equations. Nonconstant squared cosines are recovered by three equivariant degree-two observations. The period derivative is reduced twist. No estimate on transverse kinetic frequencies is inferred.
* Checked the exact convex minimum at the positive-part square, weak limits of normalized defects, and the cancellation involving the \(pV_g\) term after the time derivative of the mean. An internal read-only cross-check of the energy argument prompted explicit slack in the cutoff for the exterior mass estimate. The normal derivative in velocity costs \(|x|/J\), so its truncated squared integral grows logarithmically. The integrated linear pairing uses a small-divisor strip estimate in measure. It would not give a uniform inverse for a single label.
* Checked the two-visit bound using the true force modulus. This supplies confinement on the stated prepared intervals separately from the energy estimate. The growing-cycle proof requires changing the angular width. The pure initial quadrupole proof instead measures the negative second variation in a fixed projection. The distinction is essential for interpretation.
* Checked the radial-shell Jacobian, incidence test, velocity reversal and sign of the local torque. The shell lower bounds use a fixed visible mean. The limiting layer transport assumes extra bounds. It supplies no estimate of a net radiative flux.
* The 24 [pins](INPUTS.sha256) are the contract and the guides and TeX sources of 17C, 16C and 17D. The static gap and geometry are hypotheses from the completed work. The bare comparison also assumes its linear exclusion and analytic bounds. Those inputs were not independently validated. Smooth all-time persistence and any sharp force lifetime remain open.

## Finite controls

[Exact rational tests](../diagnostics/exact.py) compare the full spin brackets to the reduced derivatives, a quartic twist sign, a great-circle torque primitive, a finite screened Newton model and the quadrupole projection. [Numerical tests](../diagnostics/numeric.py) compare an independent nine-coordinate Runge–Kutta evolution to the period integral, bare azimuthal quadrature to a Legendre sum, great-circle quadrature to directional differences and a periodic skew identity to its integral. Changing the Gram factor spoils the return. Omitting polarization spoils the pairing. A rigid rotation has zero curvature in the projected norm while the shearing test has negative curvature. Both scripts also check two-visit localization. These are model calculations, with no fitted stellar coefficient or trajectory supplied to a proof.

## Offline replay

From this package run `sh verify/reproduce.sh --with-inputs`. The optional argument adds content verification of the read-only predecessor pins and checks line 3 of the contract verbatim in both Markdown guides. Without it, the local package and the specified input list are checked without opening predecessors.

* The verifier expects a closed tree. Only the three package subdirectories are allowed. The SHA-256 manifest lists every regular file except itself. It rejects duplicate keys, unknown paths, altered content, directory drift and symbolic links. There is no independent signature on a self-contained manifest.
* The local receipt binds every package file except the receipt itself and the manifest, avoiding circular hashes. Paths identify the original isolated workspace. The proposed lane and revision are provisional. Nothing is filed or synchronized.
* The standard-library Python checks run serially with assertions enabled. Their text must match [exact.log](exact.log) and [numeric.log](numeric.log) byte for byte. Both positive and deliberately incorrect variants are checked. The verifier also tests its parser with malformed inventories.
* Each replay creates two empty build directories within this package and removes them afterward. Three pdfLaTeX passes per directory use fixed time, disabled shell escape, stripped dates and no trailer ID. The second and third auxiliary files must agree. Final logs reject any warning, overfull or underfull box, missing character or undefined reference. The PDFs must both equal the distributed PDF byte for byte. Poppler checks fonts and extracted text and rasterizes every page to check nonblank content and margins. The summary must match [build.log](build.log). Both inventories are checked again after cleanup.
* The build environment used pdfTeX 1.40.29 from TeX Live 2026, Poppler 26.02.0 and Python 3.15.0. Use the same fonts and tool versions for byte replay. No package installation or network access is part of replay.

This is a reproducibility and internal consistency audit. Independent mathematical review is pending. The finite checks supply zero proof inputs. There is no submission or publication approval.
