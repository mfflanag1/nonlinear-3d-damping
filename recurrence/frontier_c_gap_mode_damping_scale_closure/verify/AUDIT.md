# 15B · Author checks

19 December 2026 · [Scope](../STATUS.md) · [Proof guide](../HANDOFF.md) · Independent review pending · **Rung 7 OPEN**

## Dependencies and claim boundaries

The [44 input fingerprints](INPUTS.sha256) identify read-only versions of the stellar inputs, the multiharmonic 14A analysis, 13A, the angle-time estimates and the campaign contract. The matching and autonomous statements take the cited provisional arguments as inputs. Solvability of (1.3) is assumed throughout the matching and force-train results. Strict radiation separately requires \(G>0\). The new argument has no numerical or computer-assisted proof step. It does not evaluate the stellar outgoing coefficient.

| Potential mistake | Check in the draft |
|---|---|
| Dropping other resonances when isolating \(\Omega=2\omega\) | Treat all reduced ratios on a larger clock interval. Put multiples on the same cylinder and use the detuning product estimate (3.5) for distinct ratios. |
| Assigning a uniform Lipschitz constant directly to the vacuum weight | Lemma 2 integrates the frequency slice first. The factor \(b-a\) compensates for the endpoint on the circular cutoff. Lemma 3 uses \(k-2>-1\) with fixed \(k>1\). |
| Differentiating a pole against the unknown force | In (5.1) the derivative holds the height fixed. Angular momentum is conserved and the inverse graph removes the leading diagonal clock shift. Coercivity uses equimeasurability of the true solution. |
| Mistaking the approximate field for an observable | Use the averaged error equation and (6.2), then the kernel-column bound. State the result in the kernel complement and on the full trace, for each fixed line. An instantaneous expansion of the full field is open. |
| Claiming accuracy of the square from an unweighted phase estimate alone | Expand the convex cost, keep the vacuum term and apply the absolute displaced-edge estimate. The cross term costs \(\varepsilon^{15/8+3/2}\). Use the slice lemma again for the diagonal squares. |
| Interpreting positive work as a signed fifth-order correction | Equation (6.3) uses \(r_*^2\) with its phase. Equation (6.4) includes the first overtone. The algebraic two-channel example makes both tests vanish with positive outgoing norm. It does not describe a physical stellar operator. |
| Passing the earlier time barrier on the continuum estimate alone | In (8.3) the material projection error is still multiplied by the occupied discrete amplitudes. Theorem 13 retains their integrated size. Theorem 15 uses a different unverified hypothesis excluding radial thresholds. |
| Treating many cycles as a future sequence | The common box and the fitted train have finite horizons. Smooth approximation is chosen for each horizon. The graph may fold and the present energy bound grows exponentially in slow time. |

## Finite checks

- [Exact program](exact.py) and [record](exact.log) give **47 paired checks**. They test inverse-graph jets, enumerate the five unit-step paths with signed partial sums, integrate monomials on the constrained simplex and test the fundamental and overtone moments. They check the trace and work exponents, endpoint logarithms and the strict margins in Theorem 15. Controls include dropping the simplex Jacobian, changing the number of paths and removing gains in exterior and projection estimates.
- [Numerical program](numerical.py) and [record](numerical.log) give **31 paired checks**. A prescribed cosine pendulum is integrated together with its angle variation. Comparisons test the invariant, the first fold at a fixed point and finite differences. Further tests solve a two-channel scattering example, compare the outgoing primitive to quadrature and test separation of distinct rational rays. Incorrect signs, deletion of a term and omission of denominators must fail by more than the stated tolerance.

A comparison count includes repeated fixtures. These calculations do not approximate the full autonomous star, establish a stellar spectral sign, rule out a threshold mode or settle trapping. The paper has 30 pages, 15 numbered statements, 41 numbered equations and six cited items.

## Offline replay

Run `sh verify/reproduce.sh --with-inputs` from the package root. The shorter `sh verify/reproduce.sh` uses the local files and skips external predecessor reads. Reference versions are Python 3.15.0 with its standard library, pdfTeX 1.40.29 from TeX Live 2026, Poppler 26.02.0 and standard shell tools. Fonts and packages must be installed. A different TeX installation may produce different bytes.

1. [The checker](check.py) requires a sorted, closed inventory and validates the hashes in [PACKAGE.sha256](../PACKAGE.sha256). The manifest includes the receipt and omits itself. The [local receipt](../milestone.json) binds every payload file except itself and the manifest, with review pending and filing disabled. The verifier checks the input list's own digest and count. With `--with-inputs` it rehashes the predecessor files relative to the package root and checks the verbatim third line of the campaign contract in the status, handoff and main TeX.
2. [The script](reproduce.sh) runs isolated Python with warnings promoted to errors and bytecode disabled, then compares both diagnostic logs by bytes. Each positive comparison has a failing control. Python model calculations, arithmetic, typesetting, hashes and rendering supply zero proof inputs.
3. Two empty build directories receive three pdfLaTeX passes apiece. Dates and PDF identifiers are suppressed, the epoch is fixed, shell escape is off and writable TeX paths and scratch stay under this package. The second and third auxiliary files must agree. Final warnings, bad boxes, missing characters, broken labels or citations and inconsistent numbering fail the replay.
4. Extract all page text, reject unresolved references and empty pages, then render every page in grayscale. Compare both build records with [build.log](build.log) and the two rebuilt PDFs with each other and [the distributed PDF](../paper/main.pdf) byte for byte. Repeat inventory and requested input checks before the scratch tree is removed.

In separate local scratch tests, the checker rejected an injected final warning, a deleted label, an altered theorem index and an altered equation index. Those controls never touched a predecessor. The hashes establish local consistency. They do not authenticate the mathematical claims or establish independent review.
