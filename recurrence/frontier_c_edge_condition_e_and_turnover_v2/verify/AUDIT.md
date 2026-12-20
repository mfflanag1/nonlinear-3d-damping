# Author checks · 18A v2

20 December 2026 · [Manuscript](../paper/main.pdf) · [Scope](../STATUS.md) · [Proof guide](../HANDOFF.md) · [Build record](build.log)

## V1 to v2 repair ledger

The [Gemini Neon report on 18A v1](../../independent_audit_frontier_c_18a_edge_work_gemini_20261219/REVIEW_FRONTIER_C_18A_EDGE_WORK.md) identified five internal gaps, one inherited gap, four formal slips and twenty editorial items. The [input pins](INPUTS.sha256) identify that report, the v1 PDF and its [manifest](../../frontier_c_edge_condition_e_and_turnover/PACKAGE.sha256). The report applies to those earlier bytes. **Independent review of v2 is pending.**

### Proofs and statements

| ID | Location in v2 | Repair and check |
|---|---|---|
| LRG-B1 | [Corollary 5](../paper/main.tex), [inputs](INPUTS.sha256), [wave data path](../wave/star.py) | Both analytic references and the actual diagnostic reads use 16B v2 and 17B v2. Checked the interpolation and window exponents below. Neither predecessor's v1 is a direct proof input. |
| LRG-A1 | [Theorem 6](../paper/work.tex), (6.4) | Applied the finite-interval bounds in the proof of 17B v2 Theorem 1, (2.22)–(2.23), to the applied coefficients and their angular derivatives. The slice has finite mass, and the bounded twist and characteristic energy estimate give a uniform quadratic tail. Integrating \(\sqrt{\vert y\vert }/(1+y^2)\) gives finite \(B_S\). The slow derivative gives finite \(A_S\). |
| LRG-A2 | [Sections 5](../paper/main.tex) and [6](../paper/work.tex) | The principal twist is nonzero almost everywhere. The twist, trace and product are essentially bounded by the 14A clock, twist and response estimates. Thus \(G>0\) implies \(0<\alpha<\infty\). Continuation covers the full waves and every exact cutoff \(D_0\ge2\). |
| LRG-A3 | [Theorem 7](../paper/work.tex) | Stated \(E_1(f-\tilde f)\le L_*y\) using the multiplier floor and weights at least one. The fixed \(L_*=(1-\gamma)^{-1}\ge4\) gives \(b_*^{\rm err}\ge256+8192J^2\). Only the exponent through the current time is spent. |
| LRG-A4 | [End of Section 7](../paper/work.tex) | For \(2n>D_0\), equality at degree \(n+1\) requires only signed fundamental inputs. Every arc except \((2,1)\) contributes \(O(s^{2n+4})\). The driven coefficient survives the cutoff, and the large-row positivity argument in 17B v2 Theorem 7 prevents its annihilation. |
| LRG-A5 | [Theorem 9 and trial class](../paper/defect.tex) | Spelled out the finite weighted norms for an infinite trial. The energy is finite at each time and \(I(\tilde M)\) locally square integrable through both endpoints. The exact counterparts follow from 17B v2 (2.12) and passage to the limit. The quadratic expression in the incoming difference is finite almost everywhere. |
| FS-A1 | [Theorem 2](../paper/edge.tex), [status](../STATUS.md) | Replaced the undefined width symbol by the explicit closed interval \(1\le k\le1+10^{-4}\). |
| FS-A2 | [Theorem 6](../paper/work.tex) | All finite windows in (6.3) start at arbitrary \(T\ge0\). |
| FS-A3 | [Theorems 6–7](../paper/work.tex) | Defined the unique positive equality root \(m_L\) in Theorem 6. Separated the estimate for every \(S>0\) from the sharpened version for \(S\ge1/8\). |
| FS-A4 | [Lemma 8](../paper/defect.tex) | Defined \(A_p=1-K(p\omega+i0)\), justified the complementary inverse on \(T_p^*g\), and retained the upper boundary value in both uses. |

### Exposition and implementation

| ID | Location in v2 | Change |
|---|---|---|
| ES-A1 | [Transfer](../paper/transfer.tex) | The clock lower bound cites Lemma 3 directly. |
| ES-A2 | [Dilation](../paper/homology.tex) | Odd parity in angle includes every positive sine index. |
| ES-A3 | [Dilation](../paper/homology.tex) | Separated the Rayleigh test from attainment. The independent clock Lemma 3 and trace estimate (3.6) justify the edge limit and compactness. |
| ES-A4 | [Normalization](../paper/main.tex) | Identified \(K=K^{(k)}\), the normalized angle average and \(d\mu=8\pi^2J(2\pi/\Omega)\,dJ\,dE\). |
| ES-A5 | [Profile](../paper/edge.tex) | Completed the square in the profile inequality. For negative \(Y_0\), use \(Y_0^5<0\), zero positive part and \(\rho_{\rm c}>-\eta/4\). |
| ES-A6 | [Clock, velocity and inertia](../paper/edge.tex) | Identified both endpoint sign checks, \(h^{k-1}\le1\), the integrated Bernoulli inequality and elimination of the original negative three-dimensional polynomial block. Its nodal Schur complement has index \(4-3=1\). |
| ES-A7 | [Transfer](../paper/transfer.tex), (4.3) | Used \(\vert \sqrt{s}-\sqrt{s_*}\vert \le\sqrt{\vert s-s_*\vert }\) before taking the geometric mean. |
| ES-A8 | [Transfer](../paper/transfer.tex) | Used a separate radial dummy variable and the local surface enclosure in Section 3.1. |
| ES-A9 | [Work](../paper/work.tex) | Restated the fixed nonlinear index range \(1<k\le1+10^{-4}\). |
| ES-A10 | [Work](../paper/work.tex) | Theorem 6 covers full waves and exact cutoffs. The physical conclusion uses the full system and fixed intervals. |
| ES-A11 | [Defect](../paper/defect.tex), [trials](../paper/trial.tex) | The index \(r\) names a reduced ray, with the label integrated separately. The uniform constant takes the essential supremum within each ray. |
| ES-A12 | [Lemma 8](../paper/defect.tex) | Integrated the sine bound by parts to average the inverse radius. Split at \(a=b/2\). The density cancels the squared \(b^{-1/2}\) cost even for \(b<p^{-3}\). |
| ES-A13 | [Proposition 11](../wave/obstruction.tex), [rational check](../wave/start.py) | The zero-based second entry exceeds \(1/100\). In increasing one-based order \(t_3>t_2>1/100\), so the first stencil suffices. |
| ES-B1 | [clock.h](../native/clock.h) | Checked nonnegative lower numerators in both the interpolant and curvature divisions before using C truncation. |
| ES-B2 | [clock.h](../native/clock.h) | The arithmetic right-shift assertion now tests the signed 128-bit product type itself. |
| ES-B3 | [balls.h](../native/balls.h) | Both Arb endpoint helpers check finiteness before extraction. |
| ES-B4 | [clock.h](../native/clock.h) | The comment follows the lower endpoint of the right-node enclosure. The one-unit subtraction covers upward middle-node rounding by the \(1/6\) derivative bound. |
| ES-B5 | [profile.h](../native/profile.h), [clock.h](../native/clock.h) | Matched the paper's \(\rho_{\rm c}\) and \(\eta=3/m\). Explained \(h(0,29)=Y(29)<0\) from the surface test and checked it directly. |
| ES-B6 | [Status](../STATUS.md) | Added \(D_0\ge2\) and integer \(m\ge3\) to the result table. |
| ES-B7 | [Guide](../HANDOFF.md) | Reconciled the stored decline \(2.15191\) with the flux decline \(1.80306\) and exit increment \(0.34885\), to displayed precision. |

### Upstream references checked against the revised TeX and PDFs

* [16B v2](../../frontier_c_d5_sign_and_beyond_bounce_v2/paper/main.pdf) Section 1 sets \(N=2\lambda^2\), the canonical launch and the quadratic-subtracted coordinate. Theorem 3, (4.1), gives the two errors in (5.1) and the compressed sliding estimates. Lemma 4 uses (4.8) in the proof of (4.11).
* [17B v2](../../frontier_c_16b_multibounce_closure_v2/paper/main.pdf) Section 1 uses the same pericenter convention, phase measure, outgoing \(+i0\) and work. Proposition 4, (3.1), is the trace comparison. Theorem 1 supplies continuation. Theorem 5 replaces the point exclusion by (E) on the same fixed interval and retains \(0<\delta<1/10\). Theorem 2 here gives the zero kernel required for (E).
* In [16B v2](../../frontier_c_d5_sign_and_beyond_bounce_v2/paper/bounce.tex) and [17B v2](../../frontier_c_16b_multibounce_closure_v2/paper/spectrum.tex) the weights \(3/10,7/10\) give radial loss \(3/20+7/10=17/20\), amplitude power \(3/10+7/20=13/20\) and field power \(7/20\). Thus (3.9) feeds (3.13) with window power \(2-7/40=73/40\) and gain \(7/40-\delta>0\). This resolves the inherited interpolation defect.
* 16B v2 Proposition 2 supplies global finite cutoffs, (3.3) the incoming moment and (3.4) its restart. 17B v2 Lemma 2 supplies the row estimates, Proposition 6 uses (4.1)–(4.2) for the initial bound, Theorem 7 tests a generated overtone, and Theorem 8 uses (4.4)–(4.5) for the exponent and signed interval. Theorem 7 here retains the factor \(E_1=4\pi^2\mathcal H/\omega\).
* For Proposition 11, 16B v2 Section 2 uses turn **radii** in (2.4). Its field-independent bounds include \(b<3.2\), \(a_c>2\), \(w/w_0>1/2\) and [arc mass](../../frontier_c_d5_sign_and_beyond_bounce_v2/results/sign.log) below 35.47. Equation (3.3) applies with local index one. Neither the field-error gate nor Lemma 4 enters this rejection. The three data files read by the wave run now come from 16B v2.
* [Primal v2](../../frontier_c_primal_gamma_and_d5_cert_v2/paper/main.pdf) Theorem 1 is a separate comparison on \(1<k\le1+10^{-14}\) under its own premises. Its coercivity and positive \(G\) do not enlarge that sign interval. The edge proof and the reconstruction rejection do not require the primal bound.

## Internal assessment

Focused author review found **0 F / 0 SG / 0 LRG / 0 FS** remaining in the revised arguments and implementation. All 11 statements retain their scope. The two-sided restart counts disjoint half-axes and gives the limiting root \(1/\sqrt{12}\). The floor concerns matched work. The physical expansion takes the small-launch limit at fixed slow time. No signed physical rebound, exclusion of interior point spectrum or all-future confinement follows. **Rung 7 remains open.** This local package has no publication or submission approval.

## Offline replay

Run `sh verify/reproduce.sh --higher --with-inputs` from the package root. No package installation, network, shared index write or external review is part of the replay. The wrapper uses a temporary tree here, redirects home and tool caches, and runs every stage serially. The default rechecks the 128-bit enclosure, exact start samples, rational identities and both PDF builds. The input flag adds the predecessor pins and the complete sampled wave regeneration. The higher flag adds a 192-bit native build, its controls and a byte comparison.

The native checker targets 64-bit macOS, a C compiler with signed 128-bit products and arithmetic right shift, Homebrew FLINT with Arb in `/opt/homebrew`, and the system nm and otool. Python 3.15 drove the verification. The separate sampled diagnostic used Python 3.10.14, NumPy 2.2.6 and SciPy 1.15.3 in the local miniforge environment. `WAVE_PYTHON` can select a matching interpreter. It also uses a locally compiled complex FFT kernel. The TeX stage uses pdfLaTeX, Latin Modern, the AMS packages, mathrsfs, mathtools, microtype, geometry, fancyhdr, booktabs, enumitem, xcolor, PGFPlots 1.18 compatibility and hyperref. Poppler provides pdfinfo, pdftotext and pdftoppm. Binary64 fingerprints and PDF bytes can depend on the numerical libraries, fonts and compiler versions.

## What is enclosed

- [native/check.py](../native/check.py) compiles [edge.c](../native/edge.c) at each selected precision with signed overflow traps and without fast math. The code sets `flint_set_num_threads(1)` and checks the result before and after the enclosure. No platform transcendental calls occur in the certificate. The undefined symbol allowlist is checked against `nm -u`. The `otool -L` allowlist admits only FLINT and libSystem. The checks concern the executable's direct imports. They make no claim about transitive internals of these libraries or the separate wave diagnostic.
- [edge.log](../native/edge.log) records genuine outward enclosures. Arb tables for the orbit comparison and angular endpoints are converted to dyadic intervals of unit \(2^{-40}\). Directed integer division, multiplication and square roots then bound each entire angular panel. Exact FLINT integer Bernstein tests enclose the profile residual. The two radial integrals, excess ratio, tail bounds and negative pivots have output rounded outward in units of \(2^{-24}\). The displayed mass bound uses the same grid. The precision comparison is on these enclosures, slacks and counts. Internal Arb midpoint and radius objects can differ.
- The corner uses 1,097 rectangles and the bulk 1,039. The edge multiplier uses both height and angular momentum. There are 1,362 interior radial cells. Each uses 99 ordinary bins and a final integrated cap. Elimination keeps all three moment columns and their tail penalties. At threshold 0.94 the negative pivots are nodes 307 and 770 and moments 0 and 1. The collocation-free interpolation bound includes the squared mass cost \(20/(9\cdot256^2)\).
- The transfer proof uses analytic bounds with a common rank-one subtraction. Only the direct spectral proof, including the dilation and clock inequalities, is a native enclosure. [identities.py](../diagnostics/identities.py) checks 24 frequency-strip separations, reverse scattering signs, exact simplex moments, the triangular-test integrals, conditional tolerance arithmetic and 23,409 commutators independently of the C routines.

## Failure tests

| Alteration | Required detection |
|---|---|
| Divide the profile tolerance by ten | An exact Bernstein sign check rejects it. This is a failure of that proof test. |
| Replace the angular momentum coefficient .002 by .005 | An upper enclosure contradicts it on the occupied squared turns \((2,20.75)\). |
| Replace the finite element threshold .94 by .82 | The bordered form has five negative pivots. The one-exception argument fails for the majorant. |
| Remove the field square or use the uncorrected dilation at .100 | Disjoint velocity-square enclosures or a negative excess. |
| Drop the moving middle node or the off-diagonal mass term | Independent rational divided differences and Simpson integration disagree. |
| Inject a direct sine import or an extra math library into a test transcript | The corresponding binary audit rejects the altered record. |
| Change conjugation, omit the outgoing jump, delete a simplex derivative, count free data twice or divide the commutator constant by four | Exact fixtures disagree or violate the proposed bound. |

## What the wave computation tests

[wave/replay.sh](../wave/replay.sh) regenerates [reference.log](../wave/reference.log) and the entire plotted [work.dat](../wave/work.dat). It checks the first row against the 16B v2 principal table, compares the FFT step with an independent dense Fourier transform, and balances crossing work against stored norm and both cumulative exits. Removing overtones, changing the outgoing sign, reversing the kick or feedback sign, setting the twist to zero, erasing exits and setting all omitted feedback to zero are detected by the specified tests. A refined cutoff of 24 includes 63 rays and 103 branch entries with all their coupled label arrays. It also probes rows 26 through 32 at even indices.

Only the dyadic **prescriptions** and their rational start checks enter the rigorous rejection in Proposition 11. [start.py](../wave/start.py) tests the polynomial inequalities and rejects interchanged or copied time samples. The small positive measure and twist estimates there use the narrower field-independent assumptions from 16B v2 Section 2. Trial generation reproduces the exact [start.dat](../wave/start.dat) from the first two principal tables. None of the floating stellar solves, quadratures, omitted feedback probes, refinement comparisons or detuning exits bounds the continuum error. Proposition 10 gives a separate analytic construction on a short implicit interval.

## Archive checks

The 65 pins in [INPUTS.sha256](INPUTS.sha256) cover the contract, standing research manuscripts, guide documents, numerical inputs and reference code. They identify versions and do not certify their mathematical conclusions. The verifier demands verbatim line 3 of the campaign contract in both guides and the manuscript. The closed local manifest includes the pending unfiled receipt. Every local file except that receipt and the manifest itself is evidence-bound. Both inventories are checked again at the end.

Two clean three-pass builds must stabilize their auxiliary files and produce the archived PDF bytes and [build record](build.log). The final TeX logs must have zero warnings, bad boxes and missing characters. Labels and citations are checked. All pages are rasterized and checked for ink, readable extraction and clear trim margins. Selected pages including the plot were visually inspected. Internal checks are complete only for the specified tests. Independent proof and enclosure review of v2 remains pending.

### Serial replay record

On 20 December 2026 the full offline command exited 0. All 38 package hashes, 37 receipt bindings, 65 read-only inputs and the contract passed before and after replay. Both binaries passed the 65-symbol import check, linked directly only to FLINT and libSystem, and used one FLINT thread. The 128-bit and 192-bit transcripts matched the archive byte for byte, including every pivot and interval record. All three native failure modes exited 2 at their prescribed checks at each precision. The five exact diagnostic suites passed. Seven wave mutations and two start mutations were rejected. The sampled tables, plotted data and diagnostic logs reproduced exactly. Both clean three-pass builds matched the 23-page PDF byte for byte with 51 distinct labels, eight bibliography entries and zero final warnings, bad boxes or missing characters. See [the exact PDF digest](build.log), [native transcript](../native/edge.log), [algebra tests](../diagnostics/identities.log) and [wave record](../wave/reference.log).
