# 17D · Analytic and reproducibility audit

19 December 2026 · [Scope](../STATUS.md) · [Proof guide](../HANDOFF.md) · [Manuscript](../paper/main.pdf) · [TeX](../paper/main.tex)

The evidence is a 16-page analytic draft with seven numbered results, two finite diagnostic programs and an offline replay. Independent mathematical review remains pending. The diagnostic values supply **zero proof inputs**. **Rung 7 remains open.**

## What to check in the proofs

| Location | Review point |
|---|---|
| Theorem 1, pp. 1–2 | Fix the pure star once. Choose a new datum for each \(\delta,T\). The dipole has coefficient \(\delta\), the frequency splitting equals \(\delta\) and the band mass depends separately on \(T\). The positive set extends beyond the core. |
| Lemma 2, pp. 2–3 | The transported nonnegative component has a changed height law of size \(b=A+B_0\). Separate the \(O(b^2)\) cost before invoking equimeasurability. The weak limit in the remaining case must be orthogonal to the energy projection. |
| Lemmas 3–4, pp. 4–5 | Differentiate the cycle return at fixed elapsed time. Use bounded turn derivatives in Cartesian variables. Apply geometric screening only to nonzero longitudes and only inside the separated ball. The odd comparison has a reflection symmetry absent from the full forcing. |
| Sections 3–4, pp. 6–8 | Preserve the mass subtraction and bridge. Close the two force estimates on the common box. In the fixed-degree row the exponentially small mass compensates for the possible growth of the projected transport error in absolute size. Keep the Hölder modulus of the stellar edge derivative. |
| Section 5, pp. 9–10 | Measure the actual distribution in an annulus separated from the core. The test error from displacement must include the band mass. Check the great-circle factor, nonzero first radial harmonic, nonaxisymmetry at the peaks and the separate argument for translations. |
| Propositions 5–7, pp. 10–15 | The window estimate uses free transport. The phase lower bound assumes a fixed nondegenerate interior limiting trace on a common radial band. The commutator tests use arbitrary transverse vectors in a specified norm. These are different hypotheses and none gives a universal obstruction to nonlinear persistence. |

All estimates used for the main assertion are developed in the manuscript apart from classical global evolution and standard analysis. The [input inventory](INPUTS.sha256) identifies the contract and read-only local sources for the comparisons and origins of the arguments. Pinning a version confers no mathematical validation. An additional local reading checked the projection, energy budget, phase scaling, radial weak limit and polar compression. The manuscript awaits independent review.

## Rational checks and adverse controls

[Program](exact.py) · [Output](exact.log)

* Direct cosine and sine moments integrate 33 tilted great-circle tests. The independent Legendre recurrence gives the same answers. Omitting the projection fails every one. A separate polynomial integral checks the norm and finite \(d^{-7/4}\) scale at 32 even degrees.
* Rodrigues coefficients give 210 forbidden Newton harmonics, 14 first nonzero coefficients and seven finite tails. Keeping the axial component or leaking a low longitude breaks the corresponding tests.
* Rational Laurent coefficients of the unexpanded tridiagonal product test 24 longitude and power choices. Shifting the Hardy power changes the coefficient. Assuming strict positivity at and above the critical power fails. A finite matrix model also rejects imposing the tangent constraint on \(y\) alone without the corresponding constraint on \(\mathcal A y\).
* In an exact orthonormal frame a tilted quadrupole gives nonzero torque and a time contrast. The isotropic controls vanish.
* Five adverse power allocations lose an orbit, spread, launch, screening or observation margin. The zero power margin in the successful screening balance requires a sufficiently large degree prefactor \(C_0\). No numerical value of that prefactor is inferred.

## Independent floating-point checks

[Program](numerical.py) · [Output](numerical.log)

* Twelve returns in a central quartic model compare Cartesian Runge–Kutta evolution and its first variation against radial quadrature with a fixed-time correction. Dropping the half-turn or period derivative fails. The model includes nearly radial, circular and central samples.
* Two anomaly integrations test the Kepler moment. Integration over tilted planes and in-plane angles tests sectoral pairs at degrees \(2,6,12\). The narrow packets separate over five periods. A single rotating wave lacks the beat, a broad packet dephases and removal of a Jacobian or circle factor fails.
* Direct Newton quadrature for a smooth shell checks four interior radial means. The degree-14 to degree-2 ratio rejects a uniform interior strength in this test. A separate weak plane integral checks the radial torque against an angular derivative. A constant response cancels, and deleting the radial derivative changes the result.
* At longitude two, the extrapolated Jacobi row on a smooth label envelope has positive, near-zero and negative signs at powers \(4,5,6\). This row does not test the full variational inequality. The analytic proof uses degree packets and two orthogonality conditions.

Neither program simulates the self-consistent long interval. In particular the arbitrary choice of \(T\), the nonlinear transport bounds and the infimum over rigid motions rely on the analytic estimates.

## Serial offline procedure

From the package root run

```sh
sh verify/reproduce.sh --with-inputs
```

The recorded toolchain uses Python 3.15.0, pdfTeX 3.141592653-2.6-1.40.29 from TeX Live 2026 and Poppler 26.02.0. Exact PDF comparison also depends on installed fonts and TeX packages.

1. [The wrapper](reproduce.sh) invokes [the replay](replay.py) with isolated Python. Verify the [local inventory](../PACKAGE.sha256), the [unfiled receipt](../milestone.json), its evidence and the input list. With `--with-inputs` also hash the external files and check line 3 of the contract verbatim in the TeX, status and handoff. No predecessor build runs.
2. Execute the two independent diagnostics and compare with [exact.log](exact.log) and [numerical.log](numerical.log). The controls are built into each script. The replay fails if a required distinction disappears or recorded bytes change.
3. Make two clean local [builds](build.sh) using three pdfLaTeX passes per build and a fixed epoch. Require stable auxiliary files, no final TeX warnings, bad boxes or missing glyphs and byte identity to the shipped [PDF](../paper/main.pdf). The [build report](build.log) records the page and label checks and the digest. Text extraction and raster checks detect empty pages and some typesetting errors. They do not certify the mathematics.
4. The replay uses package-local temporary build directories. The external packages and contract are read only. The local receipt has no filing, submission or publication effect.
