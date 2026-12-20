# 19C · Verification and mathematical review boundary

[Manuscript](../paper/main.pdf) · [Reentry](../HANDOFF.md) · [Source pins](INPUTS.sha256) · [Inventory](../PACKAGE.sha256)

## Reproduction

Run from the root of the 19C package on a machine with POSIX sh, Python 3, pdfLaTeX with the listed packages, Poppler and the standard comparison utilities.

~~~sh
sh verify/reproduce.sh --with-inputs
~~~

The [driver](reproduce.sh) is offline. It relocates scratch, home and TeX caches to a new directory under this package, disables shell escape and uses isolated Python without bytecode. The full command checks the 16 relative input pins and the third line of the contract at both ends. Without the switch it checks the local bundle only. Run one replay at a time. Do not keep other files in the bundle during a replay.

[The checker](check.py) enforces closed membership and rejects symbolic links. The sorted inventory hashes every regular file except itself, including the local unfiled receipt. The receipt hashes all contents except itself and the inventory. The checker separately fixes the input-list digest. These checks detect drift from the recorded state. They do not authenticate authorship. The checker and shell driver adapt the pinned index-two verification code.

Two fresh builds each take three passes with a fixed UTC epoch. The second and third auxiliary files must agree. Each final log is screened for warnings, unresolved or duplicate references, errors, missing characters and bad boxes. Synthetic bad messages test this screen. Each PDF must match the packaged bytes, the other PDF, and the [build transcript](build.log). The checker also compares source and auxiliary labels, numbered statements, equations, references and citations, extracts text, and rasterizes every page. The target has 19 pages, 11 numbered statements, 34 numbered equations and 50 labels. Toolchain, font or numeric library changes can affect byte comparisons. Do not regenerate a baseline to silence a failed comparison.

## Diagnostic separation

All four programs use the Python standard library. They read no TeX, manuscript estimates, predecessor tables or precomputed numerical input. The replay compares their outputs with their saved transcripts. No assertion supplies a proof input.

| Check | Independent calculation | Paired failing controls |
|---|---|---|
| [Exact arithmetic](exact.py) · [log](exact.log) | Rational beta moments in two orders for 36 cases. Integer kernel division. Differentiate the two-dimensional adjugate directly and compare with the two-sided inverse coefficient. Recover input ages on the ordered simplex and compare them with the adjoint product and its closed form in 684 cases. | Shift the density power by one, reverse a sign, drop an inverse, omit a time Jacobian, ask for a further nonzero link after harmonic one, or widen the action interval and admit an extra ray. |
| [Interior](interior.py) · [log](interior.log) | For the analytic toy orbit \(r=1/(2+\cos\theta)\), compare rational Chebyshev moments and sine identities for odd harmonics 5 through 49. Average the leading bracket in physical angle and compute enclosed mass directly. Quadrature of the square-root turn checks its complex phase. Test the multiplier cost at two times. | Flatten the angular measure or displace the multiplier. Replace the turn by an inverse square root, charge a homogeneous cost, or assume unit cost for propagation. |
| [Transform and time integrals](numerical.py) · [log](numerical.log) | Integrate the Gaussian-localized Hardy model on the two real half axes with \(\lvert z\rvert=u^4\). Compare signed frequencies at six indices. Integrate a scalar Gaussian Volterra kernel directly in physical time for five downshifts and four input powers. Compare successive end values at 160 and 320 with the predicted powers and constants. | Conjugate the lip, shift the exponent, or delete all secular time factors. The latter destroys the fifth growth at index three. |
| [Physical orbit](orbit.py) · [log](orbit.log) | Integrate Lane–Emden at \(k=2,2.5,3,3.25\) on meshes 0.005 and 0.0025, interpolate the potential, bracket the turns and integrate physical radial time. Compare one-sided local frequency differences and surface slopes. | Exchange binding energy and energy or omit the velocity-volume increment \(3/2\). |

The toy orbit has no asserted stellar realization. The Volterra quadrature tests a scalar model, with no self-consistent inverse. The physical orbit experiment gives floating-point local samples with no enclosure, no test of every intersection and no spectral validation.

## What to audit mathematically

* In [Section 2](../paper/interior.tex) check the high-frequency radial derivative at fixed orbit frequency, the lower Fourier band edge of the localized crossing, and uniformity over arbitrarily many pulses. The estimates concern separate operators with a supply of fresh low waves.
* In [Section 3](../paper/threshold.tex) check the quarter-power trace error at the radial corner, the paired regularity at the remaining slices, and preservation of spatial test classes through the regular inverse. Only a local inverse at the tested frequency is required for the new linear observation. The additional global assumptions apply to the comparison with the sharp full force rate.
* In [Section 4](../paper/cascade.tex) check the time Jacobian in the transpose, the zero potential harmonic, the rapidly decreasing tails in both harmonic indices, and the uniform errors at the causal boundary. The output for actual linear input is observed on a smooth macroscopic time window. A pointwise assertion for that input or a new inverse at each step would require additional arguments.

The local analytic references and their assumptions remain provisional. Independent review is pending. A successful replay establishes reproducibility only. Rung 7 remains open.
