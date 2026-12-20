# Author checks for the second-harmonic certificate

18 December 2026 · [Paper](../paper/main.pdf) · [Status](../STATUS.md) · [Reentry](../HANDOFF.md)

**Independent review pending.** This is a local computational and mathematical audit record. A successful replay verifies reproducible arithmetic and file integrity. Judging the mathematical reduction and implementation still requires reviewing the proof and sources.

## Replay

From the package directory run

~~~sh
sh verify/reproduce.sh --with-inputs --higher
~~~

Without options, replay is standalone and offline. The contextual option checks the four hashes in [INPUTS.sha256](INPUTS.sha256), reads the operative campaign contract and compares it to the manuscript. The higher-precision option repeats the native computations at 192 bits. The test platform uses arm64 macOS, Apple clang 17, FLINT 3.6.0 with Arb, Python 3.15, pdfTeX 1.40.29 from TeX Live 2026 and Poppler 26.02.0. The compiler expects the Homebrew headers and libraries under /opt/homebrew. Different toolchains can produce different printed intervals or PDF bytes.

All native runs call the FLINT single-thread setting and check it. The replay script also sets the BLAS and OpenMP thread limits. It uses Python in isolated mode with bytecode disabled and warnings promoted to errors. Scratch files, the home directory used by the build, TeX caches and compiler outputs are confined to a temporary directory under the package. The final inventory excludes the inventory itself. The unfiled receipt binds every other evidence file by digest.

## Proof dependencies

| File | What is checked |
|---|---|
| [multiplier.py](multiplier.py) | Rational tensor Bernstein signs, including the profile comparison, old coupled lower bound, cutoff estimate and the new orbital bound. Every subdivision uses rational midpoints. |
| [trial.c](trial.c), [balls.h](balls.h) | A 128-bit interval upper sum for the specified rational trial and the full index interval. The negative upper bound controls the real coupled frequency. |
| [orbits.h](orbits.h) | Arb exports, rational-profile divided differences, period and sine enclosures, bracket rules and signed 128-bit intermediate products. The comparison curvature is widened before use on the true star. |
| [slopes.h](slopes.h), [strip.c](strip.c) | Lower derivative in the squared outer turn and upper integrated density after changing to the frequency ratio. The bounds are uniform on the closed strip. |
| [static.c](static.c) | A tridiagonal system with six border rows. All scalar pivots are sign-separated. The negative count is six on every frequency interval. The three trace errors use whole short pericentre intervals. |
| [positive.c](positive.c) | An upper sum over all positive-pole cells. Scaling by the inner turn compensates the radial singularity. Close turns use analytic movement estimates. The direct residual is a norm on the continuum. |
| [assembly.py](assembly.py) | Rational aggregation of all seven slabs, constants in the small strip and tail estimates, and the paper table against [cap.log](cap.log). |
| [crosscheck.c](crosscheck.c) | Diagnostic only. 4096 pairs of signed fixed-point arithmetic tests and a separate Arb evaluation of the rational model curvature. These samples supply no continuum bounds. |

The finite enclosures consist of rational signs, a trial integral, orbital geometry bounds, seven inertia tests with penalty enclosures and seven first-harmonic excess sums. The baseline includes the entire angular tail by the analytic multiplier. The two-sided thin strip in Section 6 contributes at most \(8\cdot11\cdot4\sqrt{10^{-10}}=.00352\). The unpaired kernel in Section 8 has an additional factor \(1/2\). On the worst slab the rounded budgets give \(.565+.033+.0002+.281=.8792\) on the zero-trace space, and \(1.01(.565+4\cdot.033/3)+.281+.00352=.89961\) after the full correction.

The unsplit Schur bound covers every omitted spatial direction. The small spatial-vector estimate uses the reversed monotonicities of \(Q^{-1/2}\) and \(r^{-2}\), then \(b\ge1\) only on the strip. Neither the certified inertia nor the trial integral encloses the forcing column. No claim on the sign of the actual dressed residual is made.

## Controls and observations

* All seven inertia rows and seven excess rows were identical at 128 and 192 bits in the local calculation. Increasing Arb precision leaves the exported dyadic grid fixed.
* An overstated polynomial frequency lower bound fails. Lowering the trial target to .087 breaks the negative upper test. Requiring the derivative lower sum to exceed \(1/8\) fails. Omitting the three trace penalties breaks the inertia count. These are failed certificate tests and do not assert the opposite mathematical statements.
* The diagnostic rejects all 4096 displaced curvature values. Exact assembly rejects a wrong inertia index, an uncovered endpoint and a deliberately oversized response. A scalar response fixture detects omitted and reversed source corrections.
* The PDF has 16 pages, six numbered results and 34 numbered equations. Later TeX passes and the final log are checked for warnings, missing characters and box defects, with five injected controls. A rebuilt PDF and all recorded output files must match byte for byte. Each byte comparison includes a one-byte corruption control.
* Historical inputs remain read-only. The proof of the pure homogeneous result includes the needed crossing comparisons. The assertion about perturbations invokes the norm convergence hypothesis of Shot 6, Theorem 9. The optional exact-lift test uses Shot 4, Theorem 6. Earlier draft reviews do not constitute review of this package.
