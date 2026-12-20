# 17B · Author audit

[Decision](../STATUS.md) · [Proof guide](../HANDOFF.md) · [Manuscript](../paper/main.pdf)

The 24-page manuscript is a research draft. The 32 input hashes identify prior project sources used or checked. All earlier analytic inputs remain provisional. Outgoing solvability is assumed. Strict radiation is a separate hypothesis. No computer-assisted enclosure or calculation of a radiation coefficient enters the conclusions.

## Mathematical checks and limits

| Check | Failure to guard against |
|---|---|
| Orientation | With the upper boundary sign, a positive row has outgoing value \(M_p-2\pi i q_p\). The normalized unforced scattering matrix is \(1+2iQ_p\). The work uses the imaginary part of \(M_2r_*\) with both signs of the physical harmonic. |
| Theorem 1 | A temporal cutoff suppresses applied waves only. Full cylinder transports, including generated incoming rows above the cutoff, enter the boundary estimate. The work controls the unweighted energy. Both response estimates of Lemma 2 are needed to control the weighted one. |
| High derivatives | The auxiliary level \(R\) is independent of the temporal cutoff. A short interval integral, the anisotropic weight, and reselecting \(R\) are all needed for (2.16). The exponential restarts have a common radius on each fixed finite interval only. Dilation avoids differentiating moving discontinuities. |
| Proposition 4 | The singular denominator is comparable to \(h+J^2\) in the radial corner, with \(h=E_0-E\). Gain or loss of a thin strip there costs a logarithm. Smallness of a trace for \(k>1\) does not give its exact vanishing. The comparison at \(k=1\) concerns the linear field operator. |
| Theorem 5 | Only (E) is required in addition to the standing inputs. The first threshold remains unresolved. The point cutoff defect is estimated on a collar containing the stopped solution. The signed velocity integral in (3.6) precedes norm estimates. The residual alone is pushed forward. Return to the original density for the convex energy. |
| Proposition 6 | Strict increase of work implies physical modal loss between fixed endpoints under (E). The argument does not differentiate the physical approximation error. |
| Theorems 7 and 8 | Growth of the imposed error excludes the old test at sufficiently late endpoints. It has no implication for monotonicity of the actual work there. The signed replacement needs full incoming moments and constants independent of temporal cutoff. The error radius omits all other discretization errors. |

Priority for independent review is the response estimate in variation, the cutoff-independent continuation in (2.16)–(2.22), the signed slice modulus, and the point moment reconstruction (3.14). In the turnover argument check the nonzero overtone on the driven set, the factor from both angular signs and the boundary contribution in the trial error inequality. No positive trial margin on the star is reported. No conclusion on the damping time scale follows.

## Paired diagnostics

* [Rational checks](../diagnostics/exact.py) and [output](../diagnostics/exact.log) use a scalar response \(Q=1/(2-i)\) and an outgoing wave \(2+i\). The signed work per \(2\lambda\) is \(293/77\). Both a reversed jump and conjugating the wrong factor fail. Other checks cover range membership of a finite diagonal operator, dyadic threshold integrals, weighted divisor reindexing, cancellation of the shifted frequency and the lower envelope for the imposed error. The singular example accumulates a lower sum of 9 on 24 shells.
* [Synthetic transport](../diagnostics/flux.py) and [output](../diagnostics/flux.log) stream a single artificial ray, apply each crossing jump and use a unitary angular kick. The discrete square at time three is 4.839649, 4.834870 and 4.828614 for 32, 64 and 96 steps. The signed budget agrees within \(10^{-9}\). Reversing the jump violates the original budget. The cyclic angular lattice has no stellar label quadrature. It gives no evidence of a particular sign on the coupled star.

## Reproduction boundary

From the package root run `sh verify/reproduce.sh --with-inputs` offline. Use one package at a time. The archived environment used Python 3.15.0, pdfTeX 1.40.29 with TeX Live 2026, Latin Modern, and Poppler 26.02.0. Reproduction requires matching fonts, macros and PDF tooling. Different toolchain versions can change PDF bytes even if the source is unchanged.

[The checker](check.py) verifies complete [package coverage](../PACKAGE.sha256) and the [unfiled receipt](../milestone.json) before and after the run. It checks [input digests](INPUTS.sha256) and the exact third contract line in the main source, status and proof guide. It re-runs the Python tests, compares their logs byte for byte and requires a passing case and a rejected control in each. All scratch paths used for outputs are inside a temporary subdirectory of the package.

Two fresh builds run consecutively, each with three passes of pdfLaTeX and shell escape disabled. The second and third auxiliary files must agree. The final log must be free of warnings, bad boxes and missing characters. Each page must have text, visible ink and clear trim margins. The report must match [build.log](build.log) and both files must match [the archived PDF](../paper/main.pdf) byte for byte. The receipt binds every payload file other than itself and the outer manifest. The outer manifest also binds the receipt.

These checks cover identity, arithmetic examples, signs and document production. They cannot validate an infinite-dimensional estimate or independently certify a project input. No diagnostic is a proof input. Independent mathematical review is pending. Rung 7 is open.
