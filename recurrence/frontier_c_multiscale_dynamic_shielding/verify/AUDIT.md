# Author audit · 22B B

[38-page manuscript](../paper/main.pdf) · [Scope](../STATUS.md) · [Proof guide](../HANDOFF.md)

## Scientific checks

| Test | Result and remaining qualification |
|---|---|
| Class of launches | Canonical gap-mode map, decreasing spherical equilibrium, connected positive set, common negative enlargement and uniform resonant lower slope. A phase gradient permits inverse turn-separation growth of the energy derivative. No statement for arbitrary incoming phase data. |
| Early ceiling | On a bounded normalized loss subsequence, the forced limiting first harmonic determines a lower bound on the endpoint. Else the theorem controls the largest loss to date. The sharp constant requires the additional relative cap. The equality case is weighted by the pure multiplier. |
| Bare cutoff | The limiting equilibrium is obtained by removing the rounding first at fixed horizon. The integral for a fixed non-Dini envelope can stay bounded for a power-law outer width. Scaling its argument by that width restores the iterated logarithm. |
| Longer comparison | Uniformly distinguish \(g_1=g(1/\varepsilon)\), \(\Gamma=g(\varepsilon^{-1+\gamma})\), and \(g_R=g(R)\). The Abel choice gives \(TB/(RA)=\Gamma/g_R\le1\). At the Part 2 endpoint \(TA=c^{5/2}\). The modal repair is nonnegative and requires that small time constant. Part 3 removes it only under (P). |
| Spectral assumptions | The pure compressed inverse, positive radiation and earlier analytic estimates are provisional. Section 5 specifies separate edge and point estimates. Condition (E) is taken as an assumption independently of the 18A enclosure. No computer-assisted bound supplies a proof input. |
| Folded equations | The transformed time, velocity and phase density give \(g^{3/2}\) in the work. The weighted jump is positive on both half-lines. The limit keeps all higher harmonics. The time uniform upper estimate allows subsequent growth and cannot supply the missing autonomous fractional comparison. |
| Growing windows | In §7 the small-deficit stop bounds the full moving energy using the two averaged frequencies. The trace is initially allowed logarithmic growth. Only after improving the energy stop does the adaptive test give bounded fields. Near the circular end the phase-only estimate must retain the factor \(g^{3/4}\). The last identification uses local measures. |

[Exact arithmetic](../diagnostics/exact.py) compares a real block solve of an indefinite outgoing system to its reduced normal modes, tests flux and reversal identities, enumerates discrete slope signs, and checks the point-frequency cancellation, material exponents, cubic stopping powers folded rescaling, adaptive width exponents and the two carrier frequencies. [The log](../diagnostics/exact.log) records 34 comparisons and 34 rejected controls.

[Numerical diagnostics](../diagnostics/numerical.py) integrate regular, sign-changing and non-Dini collars on logarithmic coordinates. They also test a compact diagonal response, integrate a two-harmonic prescribed cylinder with distinct algorithms on both clocks, check folds, and integrate the two-sided compulsory kernel. The adaptive test norm and the zero and second carrier averages are tested on explicit intervals. [The log](../diagnostics/numerical.log) records 27 comparisons and 27 rejected controls. The model operators and prescribed mesh trajectories are separate from the stellar proof.

## Replay contract

From this directory run `sh verify/reproduce.sh --with-inputs`. The verifier is offline and serial. It needs Python 3 with its standard library, pdfLaTeX with the packages in the preamble, and Poppler's pdfinfo, pdftotext and pdftoppm on PATH. [The build record](build.log) identifies the TeX engine. Byte reproducibility is for a matching toolchain. An isolated copy can be renamed or placed under a directory containing spaces. No external project tree, package manager, network access or special home directory is needed.

* [INPUTS.sha256](INPUTS.sha256) addresses immutable snapshots below [inputs/](inputs/), preserving the recurrence-relative suffixes. The inventory itself is pinned in [replay.py](replay.py). With inputs, every snapshot is hashed again and line 3 is checked as a whole byte string in both status and guide. These texts document provenance and analytic dependencies. The predecessor manuscripts are not compiled or executed.
* [PACKAGE.sha256](../PACKAGE.sha256) contains every regular file except itself, including the snapshots, receipt, build record and diagnostic logs. Exact path sets, folders and row syntax are enforced before and after replay. Links, extras, missing files and changed bytes fail. [The local receipt](../milestone.json) binds the current working files by relative hashes, with the input inventory binding the snapshot bytes. Its revision is a placeholder and its review is pending.
* Each diagnostic runs with isolated Python and warnings as errors. Every comparison includes a deliberately incorrect alternative which must fail the same test. Replay compares both complete logs. The diagnostics are independent of the paper builds and supply **zero proof inputs**.
* Two fresh output directories are created inside the replayed package. Each receives three serial pdfLaTeX passes with shell escapes disabled. The last two auxiliary states must agree. The final log must be free of warnings, missing characters, bad boxes, duplicate labels and unresolved references. Replay checks extracted text and renders every page to grayscale, then requires both PDF files to equal the archive byte for byte. The temporary output is discarded.

The isolated replay test uses a renamed copy containing only the inventory and its listed files. Negative checks introduce an unlisted file, corrupt the contract snapshot, and alter a diagnostic log in that copy one at a time. Replay must fail in each case. These checks concern package integrity and reproducibility. They do not certify the scientific arguments.

Independent mathematical review remains pending. This is a local and unfiled research draft.
