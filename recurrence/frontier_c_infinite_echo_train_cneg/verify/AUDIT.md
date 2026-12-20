# 17A · Author audit

[Decision](../STATUS.md) · [Proof guide](../HANDOFF.md) · [Manuscript](../paper/main.pdf)

The 16-page manuscript is a research draft. The 20 input hashes identify the project sources used or checked. The occupied radial exclusion (R) at index two is a premise wherever invoked. The energy and direct tail arguments do not depend on it. No numerical proof is added.

## Mathematical checks and limits

| Check | Failure to guard against |
|---|---|
| Proposition 2 | All signed labels use the same nonlinear flow. Re-solving the prefix would also change the forcing of the old matter. The direct tail bound says nothing about that indirect effect. |
| Lemma 3 | A phase box can cross zero stellar energy. Keep the local observation, the factor of frequency in each bound-orbit coefficient and the single transit for nonnegative energy. Differentiating the time convolution has an endpoint term. |
| Theorem 4 | Use the supremum of sums of squared increments over finite partitions. A uniform bound on the coordinates does not bound this variation. Keep the variation of the static coordinate and its contribution to the moving source. |
| Theorem 5 | The linear energy term vanishes by each packet's orbit mean. The residual energy is negative, of size half the squared field displacement. A positive limsup against the star allows convergence to another static field. |
| Theorem 6 | Take fixed small height before increasing the index. The comparator is the future linear response. The earlier interval gives an actual two-time distance only on a vanishing scale. The preparation includes an energy correction. |
| Lemma 7 and Proposition 8 | Remove the small determinant set in the delay variable. The integration by parts preserves both tested radii. The time-reversed defining energy has the minus sign in (3.10). The difference estimate keeps the second solution's field on the phase difference. |
| Extraction | Bilinear testing uses the negative test frequency and positive incoming transform. The translated third test pays a loss in smoothing. Its gain exponent is \(\beta/560>\beta/1000\). The old second harmonics have an additional possible center \(L-L_i\) at the fourth test. They require a separate split. |

Priority for independent review is the localized transposed inverse in (3.14), the restrictions of the future integral in (3.15)–(3.16), and the through-escape estimate (2.1). A separated sequence of independent finite launches cannot be used to iterate Theorem 9 of 16A. There is no upper bound on the full nonlinear variation for all small raw launches, no common future box proved for those launches and no claim of slower-than-polynomial two-time decay.

## Paired diagnostics

* [Rational identities](../diagnostics/exact.py) and [output](../diagnostics/exact.log) check the static subtraction and moving source, the forward centers for lengths 2 through 11, the two reverse centers, the large-apocenter exponent, the delay powers for 199 sample orders, the virial shift and the interpolation margin. Controls alter signs, omit a term or increase a power. In 48 dimensions, unit rows have fixed square sum one while the moving diagonal has sum 48 and sampled squared variation 94. This detects a false use of a fixed-vector observation bound on a changing vector.
* [Numerical windows](../diagnostics/windows.py) and [output](../diagnostics/windows.log) compare a two-variable Gaussian integral with its transformed value. Ages 96 and 64 give centers 64 and 48 and pairings 107.6158314 and 50.7305894. Changing the frequency step suppresses the pairing. A translated uniform ball gives cross integrals 1.199995, 0.996361 and 0.333330 on the finer grid. Using the unit-shell value at zero fails. These tests contain no self-consistent stellar solution.

## Reproduction boundary

From the package root run `sh verify/reproduce.sh --with-inputs` offline. Use one package at a time. The archived environment used Python 3.15.0, pdfTeX 1.40.29 with TeX Live 2026, Latin Modern, and Poppler 26.02.0. Reproduction requires matching fonts, macros and PDF tooling. Different toolchain versions can change PDF bytes even if the source is unchanged.

[The checker](check.py) verifies complete [package coverage](../PACKAGE.sha256) and the [unfiled receipt](../milestone.json) before and after the run. It checks [input digests](INPUTS.sha256) and the exact third contract line in the main source, status and proof guide. It re-runs the Python tests, compares their logs byte for byte and requires a passing case and a rejected control in each. All scratch paths used for outputs are inside a temporary subdirectory of the package.

Two fresh builds run consecutively, each with three passes of pdfLaTeX and shell escape disabled. The second and third auxiliary files must agree. The final log must be free of warnings, bad boxes and missing characters. Each page must have text, visible ink and clear trim margins. The report must match [build.log](build.log) and both files must match [the archived PDF](../paper/main.pdf) byte for byte. The receipt binds every payload file other than itself and the outer manifest. The outer manifest also binds the receipt.

These checks cover identity, arithmetic examples, signs and document production. They cannot validate an infinite-dimensional estimate or independently certify a project input. No diagnostic is a proof input. Independent mathematical review is pending. Rung 7 is open.
