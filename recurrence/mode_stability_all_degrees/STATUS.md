# All-degree mode stability · 17 December 2026

**Partial theorem. Complete absence of embedded modes is open.** The manuscript gives analytic arguments with computer-assisted hypotheses for both isotropic compact stars. The proof and programs have been self-audited. Independent mathematical review is pending.

## Scope

The phase weight is −G′, the transport generator is v·∇ₓ + ∇y·∇ᵥ, and the Laplacian is div grad. With ΔΨ = 4πα∫g dv the gravitational forcing is −𝔴 DΨ. The plus forcing printed in the brief reverses the response sign. Equation (1) treats gravity as σ = 1 and the literal system as σ = −1. The gap crossings and translation test concern gravity. Both signs have the exclusions below at α = 1.

The normalization is y(0) = 1, 4π∫G dv = yᵖ, p = k + 3/2. Frequencies are positive. Conjugation covers negative frequencies. The table refers to field-carrying modes only. A threshold can be an endpoint of an individual band even when other bands overlap it.

| Degree | Positive orbital continuum | Open gaps | Embedded | Thresholds |
|---|---|---|---|---|
| 0 | [w₀, ∞) | (0,w₀) excluded | At most finitely many modes counting multiplicity. Absence open | w₀ excluded. Internal thresholds open within the remaining range |
| 1 | [w₁, ∞) | (0,w₁) excluded | Open in a bounded interval strictly above w₁ | w₁ excluded. Internal thresholds open within the remaining range |
| 2 | (0, ∞) | None | Open in a bounded interval separated from zero | Internal thresholds open there |
| ≥ 3 | (0, ∞) | None | All sufficiently large degrees excluded. Lower remaining degrees open in a bounded interval | Excluded for sufficiently large degree or frequency. Others open within the remaining range |

There exist η > 0 and M < ∞ such that any mode has ℓ + ω ≤ M, with ω ≥ wℓ + η for ℓ = 0,1 and ω ≥ η for ℓ ≥ 2. Neither constant has been evaluated. The remaining set is bounded in degree and frequency. Its cardinality in nonradial sectors is unknown.

## Proved analytic

- Equations (8) and (9) derive the squared numerator ν², the measure, and the paired response. Regular interior resonances force a zero trace. Only elliptic regularity and continuity of the field are assumed after solving Poisson.
- Proposition 3.1 gives a nonconstant radial function −2y − ry′ − ω²r²/2 in the joint kernel of **all** resonant traces. Its Poisson residual is 3ω² − ρ. It also gives a necessary virial identity for self-consistent gravitational modes.
- The complete-square bound (12) reduces a singular radial upper estimate to a one-dimensional index. The dual trial bound (14) detects true crossings. In degree one a codimension-one estimate and the translation test exclude a second crossing.
- Proposition 6.1 proves large-degree and large-frequency decay of the real field operator under uniform invertibility of the frequency derivative and the stated orbit regularity. The proof uses a logarithmic integration by parts with boundary terms and dyadic summation. Section 7 proves radial finiteness under the period and static bounds. Application to these stars uses the checks below. A purely analytic verification of those profile conditions was not obtained.

## Proved CAP (Arb)

The interval inputs to Theorem 1.1 passed at 160 bits and again at 224 bits. These are enclosures and index tests for the specified differential equations, subject to the mathematical reductions and the implementation in this package.

| k | w₀ enclosure | w₁ enclosure | Upper bound on radial edge norm | Upper bound on second dipole eigenvalue |
|---|---|---|---|---|
| 3/2 | (0.2126, 0.2128) | (0.03846, 0.03847) | 0.95 | 0.99 |
| 2 | (0.1286, 0.1289) | (0.01095, 0.01096) | 0.80 | 0.99 |

- The longest radial period occurs at zero binding energy and zero angular momentum. The dipole minimum occurs at the largest allowed circular orbit, strictly inside the surface. The angular bands overlap in all degrees from two onward.
- The frequency Jacobian is nonsingular on the closed action region. This quantitative sign check supplies a qualitative cutoff. No finite scan in degree is used.
- Both radial controls reverse the no-mode conclusion for gravity. For k = 1.01, α = 1 the static norm is ≤ 0.96 and the edge lower test exceeds 1.015. For k = 3/2, α = 1.35 the static norm before scaling is ≤ 0.73 and the scaled edge lower test exceeds 1.017. Compactness and continuity in the open gap give a mode in each case.

## FP diagnostic

The independent SciPy calculation with 52 nodes per action coordinate gives radial edge estimates of 0.79974207 and 0.64386246. The control at k = 1.01 gives 1.35232977. The trace test samples 15 points on one resonant curve at k = 3/2. The maximum absolute trace is below 2 × 10⁻¹³, while the smallest absolute trace after adding 0.01r² exceeds 0.014. These estimates are excluded from the proof.

## Still open

Resolve simultaneous field closure and phase integrability in the bounded region above. The trace constraint alone fails even with every radial harmonic. No embedded eigenmode for either benchmark has been constructed. No conclusion about nonlinear relaxation, the full unprojected zero kernel, or submission readiness follows.

Read [the manuscript](paper/main.pdf), [the audit](verify/AUDIT.md) and [the handoff](HANDOFF.md).
