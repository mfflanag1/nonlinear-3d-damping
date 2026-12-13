# Apsidal monotonicity and the unrestricted octupole

12 December 2026 · Research supplement III · Internal proof and audit

**The sharp integral threshold now extends to all angular degrees through three on every star in the requested range.** The proof does not assume axisymmetry or restrict the radial Fourier indices in any of those degrees. Universal necessity for arbitrary higher degrees remains open.

[Read the 14-page paper](paper/main.pdf) · [TeX](paper/main.tex) · [Self-audit](verify/AUDIT.md) · [Handoff](HANDOFF.md) · [Checksums](verify/SHA256SUMS)

## Main results

| Location | Result | Qualification |
|---|---|---|
| Theorem 1 | The angular sweep Δ during a full radial period has strictly positive partial derivatives in both squared turning radii on every occupied nonradial orbit. | Every 1 < k < 7/2, including circular orbits of positive radius and the energy cutoff at j > 0. Each derivative holds the other turn fixed. |
| Theorem 2 | The Ingham integral criterion is sharp for a visible outgoing octupole, and for a nonzero upper limiting fraction of the weighted late nonlinear field in degree three. | Other degrees can be present. The fraction uses weighted future L² norms. |
| Corollary 6 | Degree four has the same vanishing conclusion if the combined slow supports miss one sufficiently small radial action. | A zero trace does not imply this support gap. |
| Theorem 7 | On the divergent side a visible harmonic needs projected support of length at least c(1+ℓ)⁻² in each of j and Δ in one fixed frequency band. | Applies in all degrees. It yields an exact rate criterion for sufficiently narrow angular supports, with no degree cutoff. |
| Theorem 8 | In odd degrees, two nonconjugate labels must share a turn at **every** small positive frequency, with an additional ordering restriction. | The band is uniform in the degree. In even degrees the statement applies where the summed slow observation vanishes. |
| Proposition 9 | Smooth profiles with Oₕ(ℓ⁻²) widths attain every frequency at both support edges with any prescribed fixed multiplicity h. | Sharp for the support test. The examples fail the divergent rate, so they do not disprove universal necessity. |

## Meaning for nonlinear solutions

Consider the compact nonnegative classical solutions of the [companion correspondence](../paper/main.pdf) returning weakly in phase L² to the fixed isotropic Lane–Emden star, with perturbation force decaying in spatial C¹ at rate exp(−cΩ(t)). There is no point mass. Write Ω(t) = ∫₀ᵗ ds / L(1+s), with L ≥ 1 nondecreasing, C¹ and xL′(x)/L(x) → 0.

* If ∫₁^∞ dx / (xL(x)) is finite, the companion supplies visible solutions in each prescribed degree.
* If it diverges, the entire free density of the outgoing perturbation in degrees 0, 1, 2 and 3 vanishes at every real time. This combines Theorem 2 with the [first supplement](../threshold/paper/main.pdf) and the companion. If those are the only outgoing density degrees, the nonlinear field perturbation is identically zero. Invisible phase perturbations can remain.
* With other degrees present, transient nonlinear generation of low harmonics is compatible with the result. For L(x) = (1 + log x)ᵇ, b ≥ 0, the sharp condition for octupole visibility is b > 1.

Theorem 1 removes the limiting-index restriction of [the preceding supplement](../chords/paper/main.pdf). No B1 sign at fixed energy, spectral exclusion, small-amplitude bound or numerical orbit certificate is used. The new comparison theorem and its nonlinear application have been self-audited, with no independent referee or formal verification. The general forward problem and the optimal stretched-exponential range remain separate.

## Verification

From `nonlinear_3d_damping/apsis/` run `sh verify/reproduce.sh` and `nice -n 10 shasum -a 256 -c verify/SHA256SUMS`. The scripts and their inputs are listed in the audit. The three previous manuscripts stay pinned at their original locations.
