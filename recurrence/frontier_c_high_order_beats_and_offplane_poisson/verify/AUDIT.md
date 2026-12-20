# Verification scope for 13B

The [paper](../paper/main.pdf) has 25 pages, 13 numbered results and 44 labeled equations. The closed manifest contains 20 files. The 14 direct input hashes bind the campaign contract, the analytic geometry draft, 10B and 11A. These are provisional local inputs. The angular preparation, block comparison and apocenter chart retain the conventions of those drafts.

## Claims to audit mathematically

| Location | Check | Boundary of the conclusion |
| --- | --- | --- |
| Proposition 2 | Vary one rectangle edge, keep the eigenvalue gaps uniform, then freeze the labels when differentiating the preparation. Use the full polynomial speeds in the divisor | A new launch may use a different rectangle. The limiting pair and limiting positive speed difference are fixed |
| Theorem 3, Lemmas 4–5 and Proposition 6 | Remove the four tangent columns first. Check the two-sided weak norms, covariance of opposite orders, shell inverse, nonlinear graph sign and moving metric | Each fixed \(5<m<7\) costs a finite number of derivatives. The gain \(2-\beta\) vanishes at the endpoint |
| Section 6 | Verify the block tests on the regular patches, bootstrap of the total angular field, residual along all particles and cut-off first-moment tests | Fixed \(m\), then small fixed \(b>0\), then \(\delta\downarrow0\). One box through \(T_\delta\), finite train only |
| Theorem 7 and Corollary 8 | Preserve the diagonal Gram derivative under two-mode interpolation. Test both sides of the stellar block with the pushforward shear density and count whole phase lines | The axial equation on longitude magnitudes greater than two. No bounded inverse on arbitrary operators, pointwise claim or full fixed-patch graph follows |
| Theorem 9 | Include both factors \(P_2(0)\), test the central coefficient with the full static inverse, compare two radii | Loss of smooth normalized center matching at phases of nonzero directional moment |
| Lemma 10 and Theorem 11 | Subtract the shared trace, average the action correction over velocity azimuth, preserve the \(d\lambda/\lambda\) measure and match the two limits of Newton's formula | Requires an overlap condition. The noncancellation statement covers extra densities bounded in \(L^2\) at the normalized correction scale |
| Theorem 12 and Corollary 13 | Check the order of cutoff, mass compensation, polarization and convolution. At \(J=0\) the directional terms must cancel before convolution | Exact Poisson data separately for each pair of phases. Transport between these data is open |

The two timing arguments use different frequency selections. Only the detuned family is used in the longer dynamical theorem. The force comparison allows independent translations and rotations. Two sequences of times tending to infinity on the same orbit and an all-future common box are still missing for Rung 7.

## Diagnostic controls

* [beats.py](../diagnostics/beats.py) and [output](../diagnostics/beats.log) test the weak iteration exponents at \(11/2,6,13/2,55/8\), the fixed-line support and the endpoint loss. A rational detuning model checks the normalized divisor by a finite search. An order-\(\varepsilon^2\) detuning enters the shear band in the control. The exact matrix tests check the graph and time derivative of the metric. Reversing the cubic sign fails. A centered numerical derivative distinguishes the signs of the shear correction.
* [range.py](../diagnostics/range.py) and [output](../diagnostics/range.log) check preservation of the diagonal and its derivative in a rational two-center Gram model. A discrete principal value test has the predicted \(1/n\) commutator defect and reproduces the logarithm on the constant function. A Gaussian time pairing integrates to \(\pi\) within \(10^{-6}\). Reversing the sign fails. A separate dyadic sum checks the per-line scaling on ten sample sizes.
* [poisson.py](../diagnostics/poisson.py) and [output](../diagnostics/poisson.log) square an independent bivariate formal series on rational frames. The sampled coefficient is \(-31/576\), the sampled circle average is \(-41/4608\), and direct longitude integration gives zero monopole and axial multiplier \(27/224\). Omitting the squared normal term fails. A numerical resolvent contour approaches the coefficient with increasing momentum. A model carrying the same tail on the axis loses half its logarithmic coefficient if the overlap stops at \(\sqrt h\) in transverse velocity. A separate shell integration of the Newton kernel for a singular quadrupole agrees with the radial formula and rejects a reversed Poisson sign.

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
