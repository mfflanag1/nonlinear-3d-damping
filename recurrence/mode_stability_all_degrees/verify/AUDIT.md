# Verification and self-audit

Self-audit completed 17 December 2026. The scope is Theorem 1.1, the crossing controls in §4, and the numerical reductions in Appendix A. The proof has not been independently reviewed. No prior project results are imported.

## Reproduction

Run from the package root. Use Python 3.10 with the packages in `verify/requirements.txt`. The recorded runs used Python 3.10.14, python-flint 0.9.0, NumPy 2.2.6 and SciPy 1.15.3. Only python-flint is needed for the mathematical certificates. TeX Live 2026 with newtx, Poppler and shasum were available for the PDF build.

```sh
shasum -a 256 -c PACKAGE.sha256
PYTHON=python3 ./verify/reproduce.sh
(cd verify && MODE_ARB_BITS=224 python3 -B run_cap.py >cap224.log)
./verify/build_paper.sh
```

The local Python used for the recorded runs was `/Users/maxf/miniforge3/bin/python`. The reproduction scripts overwrite their own logs. Compare the signed inequalities and inertia counts when using a different library or TeX installation. The manifest identifies the delivered bytes before regeneration.

## Checks and dependencies

| File | What it verifies | Main failure to guard against |
|---|---|---|
| `profile_arb.py` | IVP tubes, surface and circular brackets, curvature sign change and paired inverse comparison | Cancellation at a double root or division by a vanishing density |
| `period_arb.py` | Monotone angular quadrature, radial upper correction 0.12/h | Extending a sampled bound through the singular endpoint |
| `dipole_arb.py` | Rectangular bound on −∂ₕ log T, one negative direction for the log-radius comparison | Treating static dipole coercivity as a gap estimate |
| `twist_arb.py` | Concavity and its strengthened circular-cutoff version via six monotone moments | Loss of accuracy on the diagonal, a missed boundary row |
| `radial_arb.py` | Upper form with invariant polynomials and an exact virial column, lower trial form, mixed-boundary shooting and symmetric inertia | Confusing the first finite-dimensional eigenvalue with an upper bound |
| `run_cap.py` | Assembles the common tests and requires the two reversed conclusions | Treating the failure to certify absence as evidence of existence |
| `controls.py` | Exact rank-one toy with embedded eigenvalue 1/2 | False inference from a pole or a zero numerator |
| `diagnostic.py` | Separate floating-point orbit integration and joint-trace example | Using agreement as an error estimate |
| `build_paper.sh` | Final TeX pass, PDF metadata and hashes | Unresolved citations, warnings or overflowing boxes |

### Arithmetic audit

- The working precision is set before constructing π, the star or the tests. Decimal parameters and nonintegral exponents are ball operations. The profile lookup selects an index with a float and then checks the cell endpoints with Arb. The continuous tests use covering intervals, analytic inequalities and remainder bounds.
- The IVP starts with integral bounds near zero. A fixed tube validates the Taylor remainder at each step. Near the surface the continuation uses a bound on the change in (ry)′ to bracket the root. Fractional powers are taken on positive cells or bounded from zero on a surface cell.
- I found that an outward hull of [0,h] can have a small negative lower endpoint. I changed the profile and A lookups to clip to r ≥ 0 before using monotonicity. The suite checks that the first radial cell covers y(0) = 1. All final logs were generated after this correction.
- The curvature test uses derivatives in squared radius. The exponent p = 2.51 control uses only the radial curvature and period tests. The six-moment argument uses p ≥ 3 and runs for the two benchmarks. In the twist test each fixed-domain row reaching the outer circular radius includes the larger coefficient from the dipole derivative. The code proves that the true endpoint lies in that row.
- The constants 0.12 and 0.16 are upper bounds for dynamical corrections. Integrating the singular h⁻¹ term introduces a factor 1/(k−1) in the velocity moments. This factor is present in the final radial and dipole code. No assertion uses an unweighted static upper bound on a gap.
- The radial shooting equations include the derivative of the highest Taylor remainder term at the order required for the velocity. Each step encloses the two solution components over the entire step before integrating the primitives. Signs are required at all mixed-boundary counting points. The Schur matrix must overlap its transpose, all congruence pivots must be separated from zero and the augmented matrix D₀ must be positive definite.
- Both precisions gave radial index pairs (1,1), (2,2), (2,2), (2,2) in the order in §4. The dipole comparison gave one zero for each star. The slope checks used 892 and 490 boxes. The twist checks terminated with 101896 and 267727 boxes including skipped empty regions. See [160 bits](cap.log) and [224 bits](cap224.log). A higher precision rerun checks numerical robustness of the same implementation. It cannot rule out a common error in the mathematical reduction.

### Analytic audit

1. Keeping the stated Poisson sign reverses the response when the forcing sign changes. The translation solution fixes the attractive convention. A positive paired form in the gap cannot produce an eigenvalue at −1.
2. The squared phase quotient uses ν². Discarding the factor everywhere would change the zero pair. The trace proof uses continuity and a local change of variables only in the interior. The radial and dipole edge tests integrate the singularity with the actual weight.
3. The paired period comparison uses both branches of the inverse potential. At k = 2 a comparison only with the central value of the inverse derivative fails near the surface. The separate left endpoint in Lemma 2.1 is necessary for this proof.
4. The integral estimate in §6 uses bounded derivatives of the normalized Cartesian flow, a factor 1/(b−a) for the inverse map, and a velocity integral in two dimensions. At a circular orbit n ≠ 0 has zero coefficient. At n = 0 the integration field must be tangent. The estimate does not replace a real-axis inverse by a bounded multiplier.
5. In §7 the metric is positive on the radial subspace with zero transport average. At a resonance the quotient is estimated by integrating from the zero trace. For levels outside a slice of fixed L, one uses either the circular zero or the factor h^(k−1) and the derivative of the lower endpoint with respect to L. The result bounds the total number without identifying it.

## Failed controls

| Deliberately wrong conclusion or test | Observed rejection |
|---|---|
| No gravitational radial gap mode at k = 1.01 | Static upper 0.96 and edge lower > 1.015 force a crossing |
| No gravitational radial gap mode at k = 3/2 and α = 1.35 | Scaled static upper 0.9855 and edge lower > 1.017 force a crossing |
| A nonzero smooth field cannot cancel every trace on a radial curve | The virial field does so exactly. A 0.01r² perturbation breaks the cancellation numerically |
| The toy quotient stays integrable after adding 1/7 to its numerator | Nonzero trace is rejected |
| Every in-band frequency must be discarded | Misses the constant eigenvector at 1/2 |
| Trace checking may be disabled | The mutation accepts a pole and the guard fails |

The toy is multiplication by x on (0,2) minus the rank-one operator generated by x−1/2. The test checks the exact eigenidentity and catches the three deliberate failures. See [controls](controls.log) and [diagnostics](diagnostic.log).

## Limits

The SciPy matrices are truncated spline compressions with sampled actions. They omit h > 0.998, use finite cosine series and have no validated discretization errors. The toy checks logic in a different model. Neither part certifies the bounded embedded regime. The paper build log is [here](paper.log). I inspected the rendered 14-page PDF. No approval for publication, submission or any outside communication is implied.
