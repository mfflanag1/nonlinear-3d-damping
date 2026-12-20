# 15A · Author checks

19 December 2026 · [Scope](../STATUS.md) · [Proof guide](../HANDOFF.md) · Independent review pending · **Rung 7 OPEN**

## Dependencies and claim boundaries

The [30 input fingerprints](INPUTS.sha256) identify local documents, including the spherical cutoff analysis, the 14B signed work argument, the clock and spectral inputs and the campaign contract. The classical existence reference in the bibliography requires no network access during replay. The earlier computer-assisted exclusion, period comparison and edge bound have not been rerun. The new mathematics is analytic conditional on the listed inputs. The local well lemma uses the static gap. The power interval without the probe uses (R) among the spectral tests. The direct class and the visible probe import the additional linear premises.

| Potential mistake | Check in the draft |
|---|---|
| Treating an action projection as an imposed solution | Proposition 3 constructs a nearby fixed point in field energy, then recovers uniform force control. The projected law matches the actions in that same potential. |
| Differentiating a family of singular charts | The proof of (2.6) changes the source at frozen \(P\), transfers one derivative to the mean, and uses the contraction for finite differences. |
| Confusing the exact modulated residual with the remainder \(q\) | Only \(f-\Pi_P f\) has zero \(P\)-mean by definition. Theorem 1 uses \(q=f-f_*-g\) and proves the cubic accuracy of the static coordinate in field energy. |
| Losing the mean or the moved edge | The derivative of \(B_0\) is retained, as is the second static term of (4.9). The quadratic positive part has a Lipschitz first derivative. No uniform high derivatives of the moving boundary are used. |
| Counting \(e^{\lambda T}\) as a constant | Take \(M\) large in \(\lambda=M\delta\), then \(Mc<a/2\). Use the separate phase budget and the strict \(17/20000<1/1000\) margin. |
| Losing central or zero-height labels | The true flow is stopped at support contact. Residence and the integrated uniform force improve the stop on the closed support, including the center and boundary. |
| Hiding a change in size in the power result | In Section 6 both \(d=\delta^{5/4}\) and the phase \(C^1\) scale \(\delta\) are displayed. The main packet has a rapidly small free field. The visible signal has scale \(\rho=\delta^{20}\) and a smaller tolerance. |
| Inferring an obstruction for the autonomous solution from a test kernel | Proposition 12 uses independent localized tests. The frozen identity (7.1) includes other contributions. Their sum remains untreated at infinite time. |

## Finite checks

- [Exact program](exact.py) and [record](exact.log) contain **29 paired checks**. They cover the doubled static primitive, scalar polarization, crossings in both directions at vacuum, exponent margins, ordered rectangles, scaling of mass and force, and selection of the delayed harmonics. Controls include deleting a time triangle, changing a homology exponent and reversing the resonance ratio.
- [Numerical program](numerical.py) and [record](numerical.log) contain **21 paired checks**. They compare an orbit mean and velocity derivative with oscillator formulas, test a delayed phase derivative and transverse cancellation, and compare the sine-integral formula with direct orbital coefficients. A two-row quadrature recovers the delayed factor at time \(2L\) and loses it at \(3L\). Each record reports a tolerance and a larger lower threshold for the control error.

The tests use finite models. They neither solve the stellar PDE numerically nor enclose a response operator. The paper has 20 pages, 12 numbered statements, 52 numbered equations and seven cited items.

## Offline replay

Run `sh verify/reproduce.sh --with-inputs` from the package root. The shorter `sh verify/reproduce.sh` uses the local files and skips external predecessor reads. Reference versions are Python 3.15.0 with its standard library, pdfTeX 1.40.29 from TeX Live 2026, Poppler 26.02.0 and standard shell tools. Fonts and packages must be installed. A different TeX installation may produce different bytes.

1. [The checker](check.py) requires a sorted, closed inventory and validates the hashes in [PACKAGE.sha256](../PACKAGE.sha256). The manifest includes the receipt and omits itself. The [local receipt](../milestone.json) binds every payload file except itself and the manifest, with review pending and filing disabled. The verifier checks the input list's own digest and count. With `--with-inputs` it rehashes the predecessor files relative to the package root and checks the verbatim third line of the campaign contract in the status, handoff and main TeX.
2. [The script](reproduce.sh) runs isolated Python with warnings promoted to errors and bytecode disabled, then compares both diagnostic logs by bytes. Each positive comparison has a failing control. Python model calculations, arithmetic, typesetting, hashes and rendering supply zero proof inputs.
3. Two empty build directories receive three pdfLaTeX passes apiece. Dates and PDF identifiers are suppressed, the epoch is fixed, shell escape is off and writable TeX paths and scratch stay under this package. The second and third auxiliary files must agree. Final warnings, bad boxes, missing characters, broken labels or citations and inconsistent numbering fail the replay.
4. Extract all page text, reject unresolved references and empty pages, then render every page in grayscale. Compare both build records with [build.log](build.log) and the two rebuilt PDFs with each other and [the distributed PDF](../paper/main.pdf) byte for byte. Repeat inventory and requested input checks before the scratch tree is removed.

In separate local scratch tests, the checker rejected an injected final warning, a deleted label, an altered theorem index and an altered equation index. Those controls never touched a predecessor. The hashes establish local consistency. They do not authenticate the mathematical claims or establish independent review.
