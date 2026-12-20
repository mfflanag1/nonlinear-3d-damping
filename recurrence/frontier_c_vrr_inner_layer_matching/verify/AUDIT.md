# Author audit · 22B A

[23-page manuscript](../paper/main.pdf) · [Scope](../STATUS.md) · [Proof guide](../HANDOFF.md)

## Scientific checks

| Test | Result and remaining qualification |
|---|---|
| Large-\(R\) trace | \(B\) uses the negative adjugate term and \(K\) includes the line potential. The frame numerator produces a logarithmic absolute tail after integrating the planar measure. The low-energy extension is not unique. |
| Actual error | The physical variable is \(\delta g\), so an \(O(h^{1+c})\) error in \(g\) becomes \(O(h^{3+c})\). The support stop is tested with the gradient of the residual. The terminal slow time \(h^{1-c}\) goes to zero. Static and geometric inputs in §1 remain assumptions. |
| Slow projection | The chart seam, physical velocity reversal and parity of the first radial primitive are used before the second limit. The projected flux is determined by endpoint populations. Taking the stronger field convergence or the strong even population alternative is essential. |
| Scalar tail | Direct Haar moments give \(\langle Q\rangle=-7S_2/30\). The second-test coefficient is \(-89 S_2\dot S_2/6300\). An initial normalization used \(144\) for \(S_2\dot S_2\) at \(A=\dot A=\operatorname{diag}(-1,-1,2)\). The product is \(6\cdot12=72\). The corrected analytic calculation is in §4 and the rejected coefficient remains a control. |
| One cycle | In §§5–6 the Hamiltonian is prescribed. The physical volume, tag, energy and frequency of cycles give four factors of \(h^2\), followed by the decorrelated displacement factor \(h^2\). This yields \(h^{10}=\delta^5\) in mean power. There is no inferred autonomous dissipation rate. |
| Action through critical levels | The contour definition extends smoothly where the separated integrals change intervals. Nonresonance is used almost everywhere, with no uniform divisor bound. The strong return uses a passive scalar and a prescribed radial normal form. The autonomous result for an arbitrary population is the conditional marginal identity (7.4). |
| Work window | Near a chosen radial energy the example has a cubic frame average \(16/945\) and signed variance integral. This term applies to excess work with a changing selection of particles. |

[Exact arithmetic](../diagnostics/exact.py) uses rational matrix differentiation and the two columns of a unit-quaternion rotation, integrating polynomial monomials on the three-sphere. This checks frame moments independently of the conditional circle calculation. It also checks the axial disk moment, signs and polar oscillator normalization, separated resolvent, projected cancellations and the cubic zonal moment. [The log](../diagnostics/exact.log) records 24 checks and 24 rejected alternatives.

[Numerical diagnostics](../diagnostics/numerical.py) use a split Hamiltonian integrator including the rotating-frame step, reverse the cycle, integrate angular frames by separate quadratures, differentiate the measured high-energy balance, and compute the primitive variance by true-period quadrature in the nonlinear polar oscillator. Two real periods agree with a separate contour quadrature on either side of the angular separatrix and at the collision, where the root and pole cancel. An independent frame calculation checks both signs of the moving-window integral. [The log](../diagnostics/numerical.log) records 20 comparisons and 20 rejected alternatives. These finite tests do not simulate an autonomous star or numerically select a population.

## Replay contract

From this directory run `sh verify/reproduce.sh --with-inputs`. The verifier is offline and serial. It needs Python 3 with its standard library, pdfLaTeX with the packages in the preamble, and Poppler's pdfinfo, pdftotext and pdftoppm on PATH. [The build record](build.log) identifies the TeX engine. Byte reproducibility is for a matching toolchain. An isolated copy can be renamed or placed under a directory containing spaces. No external project tree, package manager, network access or special home directory is needed.

* [INPUTS.sha256](INPUTS.sha256) addresses immutable snapshots below [inputs/](inputs/), preserving the recurrence-relative suffixes. The inventory itself is pinned in [replay.py](replay.py). With inputs, every snapshot is hashed again and line 3 is checked as a whole byte string in both status and guide. These texts document provenance and analytic dependencies. The predecessor manuscripts are not compiled or executed.
* [PACKAGE.sha256](../PACKAGE.sha256) contains every regular file except itself, including the snapshots, receipt, build record and diagnostic logs. Exact path sets, folders and row syntax are enforced before and after replay. Links, extras, missing files and changed bytes fail. [The local receipt](../milestone.json) binds the current working files by relative hashes, with the input inventory binding the snapshot bytes. Its revision is a placeholder and its review is pending.
* Each diagnostic runs with isolated Python and warnings as errors. Every comparison includes a deliberately incorrect alternative which must fail the same test. Replay compares both complete logs. The diagnostics are independent of the paper builds and supply **zero proof inputs**.
* Two fresh output directories are created inside the replayed package. Each receives three serial pdfLaTeX passes with shell escapes disabled. The last two auxiliary states must agree. The final log must be free of warnings, missing characters, bad boxes, duplicate labels and unresolved references. Replay checks extracted text and renders every page to grayscale, then requires both PDF files to equal the archive byte for byte. The temporary output is discarded.

The isolated replay test uses a renamed copy containing only the inventory and its listed files. Negative checks introduce an unlisted file, corrupt the contract snapshot, and alter a diagnostic log in that copy one at a time. Replay must fail in each case. These checks concern package integrity and reproducibility. They do not certify the scientific arguments.

Independent mathematical review remains pending. This is a local and unfiled research draft.
