# 16D · Verification and limits

19 December 2026 · [Result](../STATUS.md) · [Proof guide](../HANDOFF.md)

The evidence is a conditional analytic draft, eight TeX sources, a 26-page manuscript, two independent diagnostic programs and replay records. The paper has 11 numbered results and 44 labeled equations. The local review included internal Codex cross-reading and rendered page spot checks. Independent mathematical review is pending. The computations supply zero proof inputs. **Rung 7 remains open.**

## Premises and analytic checks

The 67 paths in [INPUTS.sha256](INPUTS.sha256) cover the contract, radial, dipole, quadrupole and higher-degree exclusion manuscripts, the two twist manuscripts, Release 28 v2, Shot 7 v2, the spherical cutoff construction, 15A and 15D. Section 1 states the occupied mode and linear response assumptions explicitly. The replay checks their source versions. It neither reruns a certificate nor asserts an independent verification of those premises. The local free echo calculation uses its own interior Hessian expansion.

| Point checked | Failure to guard against |
|---|---|
| Lemma 2 and Proposition 3 | A zero of resonant density alone gives insufficient phase integrability. Check the quotient at the center, vacuum, circle and radial edge. The translation pole is removed at output only. |
| Lemma 4 and Proposition 5 | The regular-action trace spends the derivative of the spatial field exactly once. Cutting the angular sum at the prepared degree would omit part of the response. |
| Section 4 | The corrected orbital azimuth controls radial sidebands. A fixed time translate sees both the degree-\(\ell\) field and the boundary displacement. Seven corrections fix the actual mass and first moments. |
| Equations (5.1)–(6.3) | Keep the comparison residual and estimate the error in unweighted phase space. The short-flight Jacobian uses the prescribed field. Control on support labels includes the cutoff. |
| Theorem 10 | At the spatial edge the density remainder has a weaker height bound than its force bound. The proof first uses the Hölder estimate, then the force estimate, with the cubic surface trace retained. |
| (8.1)–(8.11) | Track the sign of the attractive pairing and both orders in the single-profile test. The profiles depend on the delay and the dipole requires a moment correction. |

The long forward interval concerns a selected first-order direction with higher-order corrections and relatively open errors subject to the band and moment restrictions. The paired echo lower bound is for a free quadratic expression. The analysis does not give generic asymptotic damping, cancellation after the full collective response, or a nonlinear echo instability.

## Independent diagnostics

[Exact rational program](exact.py) · [Recorded output](exact.log)

* A two-line response with a translation mode tests the double zero and the centered output at five imaginary frequencies. The raw inverse grows quadratically in inverse frequency. Simply discarding an orthogonal component also differs from the centered answer.
* The scalar cutoff test covers 697 signed increments. The one-sided quadratic expansion fails at 72 crossings. A direct velocity-ball integral yields the signed cubic coefficient \(-1/3\) after removing \(\sqrt2\) at unit depth. Both signs detect an omitted interface term.
* Exact differences of the averaged quartic give the dimensionless determinant \(-12\). Suppressing its off-diagonal entry changes the result. Legendre polynomial recurrence and rational integration check degrees 1 through 12, the two quadrupole factors and the positive doubled azimuthal factors. A radial input into an odd degree and an insufficient incoming top degree fail the respective visibility tests.
* The exponent calculation tests the two norms of the cubic residual, the fourth-order ball and the shorter fixed-direction result. Using the crude lag bound instead of (6.2) reverses the required strict inequality.

[Independent floating-point program](numerical.py) · [Recorded output](numerical.log)

* Great-circle sampling on tilted planes followed by numerical orientation averaging tests degrees 1 through 4 directly. Decreasing the incoming degree by one removes the top harmonic. A separate Fourier sum exhibits the extra radial line caused by using an uncorrected angle.
* Direct sums over time offsets and a compact bump in a model with affine frequencies compare the doubled pairs for three vectors with a one-index mismatch. This tests phase geometry on an interior model. It is not a simulation of the star.
* A radial Newton quadrature checks that the signed density pairing tends to the negative field energy. The reversed sign fails. Velocity-ray quadrature recomputes the positive-part law on both sides of the moving threshold. Fourfold refinement reduces the quadratic approximation error by about \(64\) and the cubic one by about \(256\).

## Offline procedure

From the package root, run

```sh
sh verify/reproduce.sh --with-inputs
```

The wrapper runs [replay.py](replay.py) with isolated standard-library Python, bytecode disabled and warnings promoted to exceptions. The build environment used here has Python 3.15.0, pdfTeX 3.141592653-2.6-1.40.29 from TeX Live 2026 and Poppler 26.02.0. Byte comparison is tied to this toolchain, including installed fonts and TeX packages.

1. Check the exact local inventory, every [package hash](../PACKAGE.sha256), the local unfiled [receipt](../milestone.json) and its evidence, the TeX includes and the [input manifest](INPUTS.sha256). With `--with-inputs` also hash the read-only external files and compare line 3 of the contract with the TeX, status and handoff. Omitting the flag skips those external reads.
2. Run the two independent scripts and require empty standard error and byte equality to the recorded outputs. Each paired control must fail its proposed identity, sign, selection rule or strict estimate as specified in the script. The scripts raise an error if a required distinction disappears.
3. In two fresh directories inside the package, run [build.sh](build.sh) with shell escape disabled and a fixed epoch. Each build takes three passes. The last two auxiliary files must agree. Reject final TeX warnings, missing glyphs, unresolved references and bad boxes. Extract every page, rasterize at a common scale and check text and ink coverage, result numbering and reference labels. Require byte equality to both [main.pdf](../paper/main.pdf) and the [build record](build.log). Remove the temporary trees and recheck the inventory.

The receipt binds the evidence files. The package manifest also covers the receipt and omits only its own digest. The provisional lane identifier and base are local metadata. The procedure does not file the receipt or run any predecessor build. Pinning a manuscript identifies an input version without validating its mathematics. The automated page tests detect empty pages and common typesetting errors. They cannot certify the visual quality of every formula.
