# Verification scope for 13A

The [paper](../paper/main.pdf) has 23 pages, 17 numbered results and 49 labeled equations. The closed manifest contains 20 files. The input manifest contains 13 read-only files from the campaign contract, Releases 45 and 50, and 11B. The analytic dependencies are provisional. The source of the projection, quadratic correction and quartic primitive is 11B. Its earlier nonlinear tracking window is used for comparison only.

## Claims to audit mathematically

| Location | Check | Boundary of the conclusion |
| --- | --- | --- |
| Lemmas 2–4 | Canonical signs, radial current, Fenchel inequality, Casimir tests with \(J^2\), compact Newton form, mixed work cancellation | Stopped in a fixed enlarged sublevel until the confinement argument |
| Lemmas 5–6 | Fixed-position velocity slices at turning and circular orbits, principal value in field norm, composition by the moving frame, both pole regularizations | Requires the outgoing solution of the compatible boundary equation |
| Theorem 1 and Propositions 7–8 | Endpoint energy coefficient \(2\lambda G(h)\), periodic cubic cancellation, no short period and absolute fitted gap | The signed asymptotic requires \(T\to\infty\) and \(\varepsilon^2 T^{5/2}\to0\). The longer persistence theorem gives a finite train |
| Propositions 9–10 and Theorem 11 | Fixed-chart averaging in both time directions, flux at negative infinity, triangular area of the positive-part remainder, libration and rotation periods | Assumptions on an imposed field. First take the strip limit on compact sets. The mixing limit belongs to the resolved equation |
| Lemma 12 through Proposition 14 | Integrated paths, jump subtraction, unitary identity, Abel injectivity at the lower turn | Tests a specified matching rule. The additional source is uncompensated in that rule |
| Lemma 15 through Corollary 17 | Circular period derivative, finite detuning order, corrected energy, distribution of maximal excursions, growing frequency cutoff | Additional time spectrum, regularity, variation and remainder hypotheses on the actual field |

The pointwise positive-part remainder in Proposition 10 has triangular area \((\xi-X_0)^2/2\) as a function of threshold. The kinetic calculation keeps the full orbital mean. At no step does preservation of that mean alone imply an asymptotic signed work law. The autonomous solution on \(I(0)T\gtrsim1\) and the two all-future checks of Rung 7 remain open.

## Diagnostic controls

* [energy.py](../diagnostics/energy.py) and [output](../diagnostics/energy.log) use a rational skew transport with noncommuting field to reproduce the mixed work derivative \(1733/42840\). Omitting the mixed field fails. Exact power comparisons test the finite pole, Abel pole and sample truncation margins. A Gaussian frequency integral agrees with a triangular time convolution at three times. Doubling the convolution fails. A rotating particle integration checks the corrected energy. Dropping its oscillatory term gives a detectable drift.
* [pendulum.py](../diagnostics/pendulum.py) and [output](../diagnostics/pendulum.log) enumerate sign paths and integrate monomials on a simplex using fractions. The first two coefficients in units of \(i\pi\) are \(1/48\) and \(-1/720\) at unit twist and carrier. Two rational scalar scattering models have opposite work corrections. Sample circular series inversions also check the period polynomial.
* The direct backward orbit checks use distinct observations. Counting crossings of action zero gives \(0.97843\) for the integrated deficit at unit bounce time, while the boundary flux gives \(0.97845\). A zero mean would miss both. Fourth-order Runge–Kutta integration with three Gaussian detuning cutoffs gives moment ratios between \(0.990\) and \(0.999\) of the leading terms at the sampled times. Both a linear-only replacement and the reversed signs fail. These are tests of the model, with no error certification for a stellar solution.

## Reproduce the evidence

From the package root run

```sh
sh verify/reproduce.sh --with-inputs
```

Use a single process per package and run the two replays in sequence. The scripts use the installed Python standard library, pdfLaTeX, pdfinfo, pdftotext and pdftoppm. The reference environment has Python 3.15.0, pdfTeX 1.40.29 from TeX Live 2026 and Poppler 26.02.0. Other font, package or engine versions can change PDF bytes. No network call, external model, package install, registry write or shell escape occurs in replay.

1. [replay.py](replay.py) checks a closed inventory, rejects symlinks, duplicate hash rows and unlisted files, and verifies [PACKAGE.sha256](../PACKAGE.sha256). The package manifest covers every file except itself. The local receipt binds every listed file except itself, with original absolute paths and byte hashes checked against this copy. These are integrity checks with no external signature.
2. With the flag, the replay verifies every direct file listed in [INPUTS.sha256](INPUTS.sha256) and the full third line of the campaign contract in both the status and manuscript source. Omitting the flag skips reading the neighboring packages. The manifest also pins the predecessor's own input manifest. This does not recursively replay the predecessor or validate its proofs.
3. The diagnostics run one by one with Python isolation, bytecode disabled and warnings promoted to errors. Standard output must reproduce the stored logs byte for byte, with no standard error. The scripts are independent of TeX. No log, sampled sign, quadrature tolerance or rational calculation is read by a manuscript build or used as a proof hypothesis.
4. [build.sh](build.sh) compiles three passes in a fresh temporary directory under this root, using a fixed epoch, omitted PDF dates and trailer ID, local caches, UTC and disabled shell escape. It rejects warnings, missing characters, unresolved references and bad boxes on the final pass. The replay compares all PDF bytes, verifies the result label sequence and labeled equation count, checks extracted text and renders every page to check for blank output. The temporary directory is discarded. The rendered page grids were also inspected during preparation.

The [receipt](../milestone.json) is unfiled and pending. Its historical lane identifier and provisional base revision zero require reconciliation before any future filing. The evidence concerns a local research draft. No independent mathematical review, publication approval or submission is recorded.
