# 15C · Internal audit and reproduction

19 December 2026 · [Paper](../paper/main.pdf) · [Scope](../STATUS.md) · [Proof guide](../HANDOFF.md)

**Review status pending.** This internal check covers the argument and packaging. The earlier local analytic estimates remain provisional inputs. None of the finite examples, rational identities evaluated by scripts or numerical runs enters a proof. A successful replay does not certify the mathematics. C-NEG and Rung 7 remain open.

## Checks on the proof

| Issue | Check in the manuscript | Boundary of the result |
|---|---|---|
| Full stellar response | The form in Section 1 is inverted on the occupied star. Only the outer factors of \(G_l\) are compressed. The axial density estimate uses the label derivative of the actual degree-two response. | The active perturbation is prepared on regular interior patches. |
| Small divisors | The rational detuning is larger than the axial shear per phase index up to \(2K\). The fixed iterations use the projected spectral gap, and the remaining iterations lose two weak angular derivatives each. | The rectangles vary across launches. The argument never takes \(\beta=2\). |
| Uniform estimate | Proposition 2 retains the inverse gain on the top shells. In Lemma 3 the cap, bad derivative set, radial turns and rectangular boundary terms are accounted for separately. Theorem 5 retains the entire diagonal and the projected orders. | The uniform result gives \(m=7.01\) independently of the time-integrated route. |
| Sharper graph products | Lemma 6 uses four derivatives from angular \(H^2\) to \(L^2\) and the last inverse on shells comparable to \(K\). The metric calculation needs the products \(C X_{\rm tail}\) and \(X_{\rm tail} C\) in this order. | No fourth derivative on the unweighted space is assumed. |
| Time smoothing | Lemmas 8–10 count overlap at fixed Gram longitude after the phase square sum. The retarded product uses a dyadic decomposition with the final small triangles. The middle observation restricts input longitude and output degree together. | The bound is integrated along the solution. No operator-norm improvement to order ten is claimed for the entire tail. |
| Projected low orders | The two primitives in Theorem 7 use covariance and \(H/K\to0\). The projected homogeneous derivative is differentiated once. The measured source is never differentiated. | No free smoothing of the compressed magnitude-two orders is invoked. |
| Lift and rigid fits | The full polynomial is used for the individual work estimate. Mass tests control translations, and the sum of the two extracted quadrupoles tests all rotations. | Every launch has only a finite controlled interval. |
| Bare phase gradient | The logarithmic cusp has a genuine density signal. The odd and even fiber tests use spatial \(L^6\) for the field error, allow a logarithmic central Hessian and require a varying squared orbit mean. | No gradient smallness at late times follows from the contract. |
| Exact inverse | Theorem 11 constructs a single datum using frequency-separated label tests, with arbitrary fixed compact corrections included. | The rank-one datum is distinct from the measured stellar right side. The lower threshold sufficiency is axial and uncompressed. |

For the longer estimate the margins are \(42\omega\) in the mixed product, \(97\omega\) in the metric error, \(1+96\omega\) in the double primitive and \(100\omega\) in the work estimate, where \(\omega=(10-m)/100\). The first two and the last vanish at the endpoint. No infinite-order limit is taken.

## Paired diagnostic controls

[beat_checks.py](beat_checks.py) · [Output](beat_checks.log)

* Exact fractions check the fixed support, derivative sublevel estimate, three integration-by-parts exponents and residual margin \(7/4000\) for the first route. Doubling the support, setting \(\beta=2\) and retaining only the unaveraged bound fail the respective tests.
* An exact derivative matrix degenerates at colliding or zero speeds. A rational block calculation rejects reversed cubic and metric signs.
* Angular quadrature tests the adjoint pairing against the incorrect sum of shifts. A midpoint rule tests the triangular primitive against a constant weight.

[kato_checks.py](kato_checks.py) · [Output](kato_checks.log)

* At seven rational values from \(7.01\) through \(9.99\) the script checks parameters, graph counts, intermediate observations and energy margins. Controls include six descents at the medium threshold, \(m=10\), and above nine the loss of one threshold, one primitive or the improved graph estimate. These are finite tests of the inequalities, with no evolution performed at the indicated orders.
* A cancelling two-component map tests the need for an input restriction. Exact double integration by parts gives \(368/35\) versus \(464/35\) after omitting the source. A rational count tests overlap with and without a band cap against a zero-width window. The dyadic time split misses 48 of 64 outputs if the leaves are omitted.
* A finite Fourier calculation gives a time mean square of \(63.48611359\) both by quadrature and by grouping equal frequencies. Dropping the coherent terms gives \(31.38882275\).

[radial_checks.py](radial_checks.py) · [Output](radial_checks.log)

* The exact order-two resonance, quadratic latitude maximum, compact fiber primitive, sphere moments and signed temporal pairing all have corrupted controls. The pairing is \(-1/225\).
* Logarithmic strip quadrature compares \(\gamma=1/4\) with \(1/8\). A two-speed quadrupole integral and centered difference agree with the angular strength derivative, excluding a constant-strength control.

## Package record

There are 22 local hashes, [29 input pins](INPUTS.sha256), 32 pages, 14 numbered results and 60 labeled equations. The pins cover the campaign contract, relevant 10B, 11A and 13B sources, the surface and exterior scope checks, and supporting geometry. They establish versions without asserting independent verification of prior research.

## Offline replay

From the package root run `sh verify/reproduce.sh --with-inputs`. The option checks each pinned read-only input and compares the third line of the campaign contract verbatim against the status and TeX source. Plain replay checks the local package without reading the predecessors. Neither mode writes an input or a registry. The script uses Python in isolated mode with bytecode disabled and warnings promoted to errors.

[replay.py](replay.py) requires an exact inventory, disallows symlinks and extra files and compares the evidence hashes in the local receipt. [PACKAGE.sha256](../PACKAGE.sha256) covers the receipt and all other package files except itself. The receipt binds every listed file except itself. Neither file vouches for independent review.

Each diagnostic is run in a new process. Standard error must be empty and standard output must match the corresponding log byte for byte. Each failing control is an intentional change in a finite calculation. The script fails if the control passes.

[build.sh](build.sh) uses three pdfLaTeX passes with shell escape disabled, a fixed source epoch, no PDF trailer ID or creation date and package-local temporary paths. The last two auxiliary files must agree. Any final warning, overfull or underfull box, missing character or undefined reference fails the build. Poppler counts, extracts and renders all pages. The replay checks for empty pages and missing references and compares the ordered result and equation labels with [build.log](build.log). It does this twice, sequentially, in separate fresh directories. Both PDF byte streams must equal [the distributed PDF](../paper/main.pdf). Scratch directories are removed on exit.

The recorded environment used Python 3.15.0 with its standard library, pdfTeX 1.40.29 from TeX Live 2026, Latin Modern and Poppler 26.02.0. PDF byte identity is a same-toolchain test. Changes of fonts, TeX packages or floating-point libraries may change bytes. There is no network or installation step.
