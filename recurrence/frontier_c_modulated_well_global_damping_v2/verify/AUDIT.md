# 15A v2 · Author checks

19 December 2026 · [Scope](../STATUS.md) · [Proof guide](../HANDOFF.md) · Independent review of v2 pending · **Rung 7 OPEN**

## Response to the v1 audit

The [review](../../independent_audit_frontier_c_15a_modulated_well_20261219/REVIEW_FRONTIER_C_15A_MODULATED_WELL.md) covers the preceding draft. Its four findings are addressed below. A source comparison during preparation matched all 12 numbered statement environments byte for byte after expanding the packet input. Of 47 numbered display environments, only (4.1) changed. The new estimate in Lemma 8 is unnumbered. All 66 labels are retained.

| Item | Revised location | Check |
|---|---|---|
| LRG-1 | [Lemma 8, p. 11](../paper/main.pdf#page=11), main.tex lines 870–883 | Apply (3.12) in time \(L^2\) and (4.11) in time \(L^1\) to both \(p\dot B_0\) and \(\chi\dot B_0 C\). |
| FS-1 | [(4.1), p. 8](../paper/main.pdf#page=8), main.tex lines 593–601 | Use \(\int_0^S\omega\|B\|_{\mathcal H}\le\sqrt S\,X_\omega\). The weight enters exactly once. |
| ES-1 | [Homology, p. 18](../paper/main.pdf#page=18), main.tex lines 1094–1103 | The standalone unnumbered section names Theorems 1 and 10. The next numbered identity remains (7.1). |
| ES-2 | [Section 3, p. 6](../paper/main.pdf#page=6), main.tex lines 472–476 and [Section 6, p. 14](../paper/main.pdf#page=14), packet.tex lines 8–12 | Distinguish \(Q\) as a well, a budget and a wave. Identify the local meanings of \(a,b,d,n,R,X,C\). |

**Local derivative.** In (3.12), the time \(L^2\) norms of \(L,B_0,B\) cost at most \(C\delta,\sqrt{h_*}X,X\) by (3.6) and (4.11). For \(A'q\) use \(\sup\|q\|_2\le Q\), the square-integrable decay of \(L'\) and (3.10) on at most \(1+h_*\) unit intervals. Up to fixed logarithmic powers this gives
\[
\|\dot B_0\|_{L^2(I;\mathcal H)}
\lesssim_{\log}\delta(\delta+\sqrt{h_*}X+X)+Q(\delta+\sqrt{h_*}Q)
\lesssim\delta^2.
\]
The power margin against \(Q\) is \(1/1000\). A second check is to interpolate the time norms of \(\dot B_0\) directly. Its pointwise estimate following (3.12) and (4.11) give \(\|\dot B_0\|_{L^2(I;\mathcal H)}^2\lesssim QX\), with margin \(9/20000\) after taking the square root. Simply integrating the pointwise bound costs \(\sqrt{h_*}Q\) and loses the estimate.

**Weighted prefix.** Since \(S\le T\) and \(X_\omega\le X\), the new term \(\delta\sqrt S\,X_\omega\) is bounded by \(C\delta^{5/2-a}\sqrt n\). The margin over \(\delta^2\) is \(4999/10000\). A constant weighted integrand attains equality in the Cauchy–Schwarz step. Its squared integral is 81 on \([0,9]\) for unit height. The erroneous extra weight at \(\lambda=1\) would give 9 in that test.

## Dependencies and claim boundaries

The [32 input fingerprints](INPUTS.sha256) consist of the 30 original predecessors plus the 15A v1 package manifest and review report. The original set includes the spherical cutoff analysis, the 14B signed work argument, the clock and spectral inputs and the campaign contract. The proofs continue to use the original pinned cutoff manuscript. The classical existence reference in the bibliography requires no network access during replay. The earlier computer-assisted exclusion, period comparison and edge bound have not been rerun. The local well construction uses the static gap. The power interval without the probe uses (R) among the spectral tests. The direct class and the visible probe import the additional linear premises.

The review's observations O-1 through O-4 still apply. Smallness is qualitative, the paper makes no comparison of priority or superiority, and the visible probe has size \(\delta^{20}\). No imported spectral or linear estimate is certified by this replay. Equation (2.7) on every stopped prefix remains the missing hypothesis for global damping.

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

- [Exact program](exact.py) and [record](exact.log) contain **33 paired checks**. The 29 original checks cover the doubled static primitive, scalar polarization, crossings in both directions at vacuum, exponent margins, ordered rectangles, scaling of mass and force, and selection of the delayed harmonics. Four new checks test the sharp weighted factor, the resulting power margin, the five powers in the local derivative bound and the time interpolation margin. Each check rejects a perturbed control.
- [Numerical program](numerical.py) and [record](numerical.log) contain **21 paired checks**. They compare an orbit mean and velocity derivative with oscillator formulas, test a delayed phase derivative and transverse cancellation, and compare the sine-integral formula with direct orbital coefficients. A two-row quadrature recovers the delayed factor at time \(2L\) and loses it at \(3L\). Each record reports a tolerance and a larger lower threshold for the control error.

The tests use finite models. They neither solve the stellar PDE numerically nor enclose a response operator. The paper has 20 pages, 12 numbered statements, 52 numbered equations and seven cited items.

## Offline replay

Run `sh verify/reproduce.sh --with-inputs` from the package root. The shorter `sh verify/reproduce.sh` uses the local files and skips external predecessor reads. Reference versions are Python 3.15.0 with its standard library, pdfTeX 1.40.29 from TeX Live 2026, Poppler 26.02.0 and standard shell tools. Fonts and packages must be installed. A different TeX installation may produce different bytes.

1. [The checker](check.py) requires a sorted, closed inventory and validates the hashes in [PACKAGE.sha256](../PACKAGE.sha256). The manifest includes the receipt and omits itself. The [local receipt](../milestone.json) binds every payload file except itself and the manifest, with review pending and filing disabled. The verifier checks the input list's own digest and count. With `--with-inputs` it rehashes the predecessor files relative to the package root and checks the verbatim third line of the campaign contract in the status, handoff and main TeX.
2. [The script](reproduce.sh) runs isolated Python with warnings promoted to errors and bytecode disabled, then compares both diagnostic logs by bytes. Each positive comparison has a failing control. Python model calculations, arithmetic, typesetting, hashes and rendering supply zero proof inputs.
3. Two empty build directories receive three pdfLaTeX passes apiece. Dates and PDF identifiers are suppressed, the epoch is fixed, shell escape is off and writable TeX paths and scratch stay under this package. The second and third auxiliary files must agree. Final warnings, bad boxes, missing characters, broken labels or citations and inconsistent numbering fail the replay.
4. Extract all page text, reject unresolved references and empty pages, then render every page in grayscale. Compare both build records with [build.log](build.log) and the two rebuilt PDFs with each other and [the distributed PDF](../paper/main.pdf) byte for byte.
5. Run the mutation tests below. Repeat inventory and requested input checks before the scratch tree is removed.

## Reproducible mutation controls

The checker works on a private copy inside the replay directory, with clean baseline checks before and after the mutations. The full run compares the output with [controls.log](controls.log). Each mutation must fail for its specified reason.

| Cases | Mutation and expected rejection |
|---|---|
| M1–M2 | Set \(u_0=1/1000\) or exchange \(2L,3L\). Run the changed diagnostic directly to test the phase loss or the delayed pulse. |
| M3–M5 | Insert a space in the source, add an extra file or alter a scratch copy of the contract. Check the package hash, closed membership or predecessor hash respectively. Local-only replay skips M5. |
| M6–M7 | Add an overfull box to the final log or drop the source label for (5.6). Check the diagnostic and label inventory. |
| M8–M10 | Add a final warning or change the theorem or equation index in the auxiliary file. Check the warning and both numbering sequences. |

M1–M7 mirror the v1 audit tests. M8–M10 complete coverage of the earlier scratch checks. The hashes establish local consistency. Independent mathematical review of v2 remains pending.
