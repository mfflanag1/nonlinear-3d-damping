# 17C · Analytic and reproducibility audit

19 December 2026 · [Status](../STATUS.md) · [Proof guide](../HANDOFF.md) · [Manuscript](../paper/main.pdf) · [TeX](../paper/main.tex)

The draft contains 15 numbered results in 37 pages. **Independent mathematical review is pending. Rung 7 remains open.** The verification programs supply zero proof inputs. The causal inversion, geometric and comparison inputs are explicitly provisional. The all-degree occupied mode assumption on p. 2 has no numerical substitute here.

## Mathematical checks for review

| Location | Critical point |
|---|---|
| [Theorem 1 and Corollary 2](../paper/jeans.tex) | Energy-only test functions close the even static gap. The moment Gram matrix uses unperturbed weights. The derivative of each test against a zero discrepancy vanishes. Convergence to a specified Jeans law requires the integrable residual before both stops. |
| Proposition 3 and Section 2.2 | The tangent is prescribed on the whole band. The test of stationarity divides by the square of the amplitude only after subtracting the exact skew pairing. The moving-axis argument takes fixed physical time first. |
| [Lemma 4](../paper/slices.tex) | The high fast-index gain concerns an operator on each frequency line. Keep the coarea divisor, the count of nearly tangent circular resonances, both turn cutoffs and the mixed derivative. The rotation coefficients are summed after angular orthogonality. |
| [Proposition 5](../paper/rough.tex) | Keep the Cartesian derivative of the return angle as a matrix integral. The small central fiber estimate uses the starting coefficient of the parallel rotation. An unweighted average across the former boundary enters (4.5). |
| [Theorem 6](../paper/cascade.tex) and [Lemma 7](../paper/strongerr.tex) | Fix the gain before making the delay large. Retain the angular complement of the response equation, the invariant term and the dependence of the partition on spatial frequency. The limiting iteration uses strong convergence of time translates. |
| Lemmas 8–9 and Corollary 10 | Angular signs alone cannot rule out cancellation by the inverse. Check the lower singular-value estimate using a Volterra right inverse on a strict subinterval. The derivative with respect to the old amplitude in (5.20) has one direct term, with compact right factors for every other derivative. Degree-one launches alone have only the strict obstruction. |
| [Theorem 11](../paper/general.tex) | Only spatial force \(L^2\) is asserted for arbitrary smooth centered mean-free directions. The positive time weight uses the mode-summed Hölder modulus. The phase bound uses equimeasurability and excludes translations by exact first moment. |
| [Proposition 12 and Theorem 13](../paper/long.tex) | Check the separate invariant output and the ray whose azimuth is nonzero. The two ray exponents sum to two. The mean of the initial error is measured in unweighted phase \(L^2\) on the enlarged band. For a full quadratic error without this test the time norm loses \(\sqrt T\). |
| [Theorem 14](../paper/moving.tex) | The moving center controls a localized position moment. Keep the kinetic tail and the unpropagated exterior field in the block equation. The commutator proof uses angular charts of constant area density. The compact-label assumption for (8.5) comes after proving preservation of the squared norm at each label. |
| Corollary 15 | Distinguish transversality of two annuli with spin from the pure quadrupole second variation. For the latter the second orbit reaches above the entire first patch. Its radial range can overlap the first patch. The degree-four test is supported above the first. The limiting force converges in slow time mean square, sufficient for two windows. |

A local second reading examined the angular, phase, tail and centering estimates. The material remains a proposed proof. Reproduction does not certify any theorem. The long finite intervals and the force expansion on a fixed slow interval do not imply convergence on an open set or a recurrent orbit with two unbounded sequences.

## Diagnostics and adverse controls

* [Rational identities](exact.py) · [output](exact.log). Twenty-four evaluations of a shell quotient in a smooth test potential reject deletion of the curvature term. Sphere moments give the torque \(16/15\) and a maximum squared correlation \(3/4\) over 81 rational axes including a maximizer. Projection of \(z^2(x^2-y^2)\) leaves squared residual \(16/2205\). Uniform rotation gives zero fourth-degree pairing. The derivative of the regular phase agrees at 192 rational samples, with 108 nondegenerate frozen-numerator controls. Checks at the endpoints of the frequency ranges use the limiting budget \(u_0=1/200\). The adverse splits, horizons and rates fail those estimates only. The block and tail exponents are checked separately.
* [Floating-point geometry](numerical.py) · [output](numerical.log). Finite differences of a Cartesian rotation agree with quadrature of its derivative at 15 momenta and times, including zero momentum. Freezing the axis fails. Thirty-six frequency-line samples reject removal of the angular twist. A transported sphere observable is paired with both the spin and even parts. Independently integrating an axial shear gives the degree-four coefficient \(-16\) in the second derivative, with rigid rotation as a null control.
* [Rational echo tests](echo_exact.py) · [output](echo_exact.log). Direct circle extraction is compared with the Jacobi formula for 45 visible and 45 forbidden coefficients. Polynomial integration checks the connection recurrence and 80 higher branches. Omitting normalization, changing the weight or discarding branches fails. The 198 time transfers include wrong signs and missing ages. The dipole check concerns only the first proportional step. Twenty-five beta-integral moments test Abel composition against incorrect powers.
* [Floating-point echo tests](echo_numeric.py) · [output](echo_numeric.log). Cartesian great-circle integration checks 27 overlaps and the quadrupole diagonal \(2/7\). The opposite longitude sign cancels. Gaussian Fourier integrals in a two-frequency model compare the correctly timed pulse to wrong age, opposite sign and a nonparallel direction. A flat Abel kernel with exponential cutoff tests a model of the energy factors, including their omission.

The examples test finite identities, bookkeeping of powers and model integrals. None solves the nonlinear initial value problem, constructs a spectral certificate or measures a PDE approximation error on a growing interval.

## Offline procedure

From this package run

```sh
sh verify/reproduce.sh --with-inputs
```

1. [The wrapper](reproduce.sh) launches [the replay](replay.py) in isolated Python. Check exact file membership, [the package hashes](../PACKAGE.sha256) and [the unfiled receipt](../milestone.json). Check the hard-coded read-only source list against [INPUTS.sha256](INPUTS.sha256). With the flag, hash each source and compare contract line 3 verbatim against the manuscript, status and handoff. No predecessor is built or changed.
2. Run all four programs with warnings promoted to errors. Require the recorded output bytes and empty standard error.
3. Run [the three-pass build](build.sh) twice in separate fresh package-local directories. Each build uses a fixed epoch, pdfLaTeX without shell escape, and local scratch and cache paths. Require matching final auxiliary files, zero final warnings, bad boxes and missing glyphs, rendered ink and extracted text on all pages, and the numbered results. Compare the [build record](build.log) and [PDF](../paper/main.pdf) byte for byte each time. Check the inventory again after cleanup.

The recorded toolchain is Python 3.15.0, pdfTeX 3.141592653-2.6-1.40.29 from TeX Live 2026 and Poppler 26.02.0. PDF identity depends on local fonts and packages. The report ties result labels to pages. It cannot check that the estimates cited at those labels are correct.
