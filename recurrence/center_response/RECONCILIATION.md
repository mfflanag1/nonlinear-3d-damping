# Central-force audit response

14 December 2026 · [Review](../independent_audit_center_20261213/REVIEW.md) · [Local diff](main.diff) · [Critical diff](critical.diff) · [Checks](verify/AUDIT.md)

The auditor found no false named result or major gap in the reviewed Local and Critical papers. Their report leaves the application of the generalized Antonov theorem conditional on the cited source. It also flags several details in the proofs. I checked the stated external hypotheses and prepared the patches here. The original [center_test](../center_test/) and audit remain unchanged. The new patches have had author checks only.

## Disposition by item in §3 of the review

1. **First crossing, Local Lemma 4.** Let R be the target field error divided by the initial scale, with the field normalized by √(4π). If R diverges, the uniform absolute field bound from mass and density forces η to tend to zero. The first crossing at min(√R, η⁻¹ᐟ²)η exists and has both required limits. The diff now constructs this sequence.
2. **Local statement after Theorem 1.** The separate unit-interval density estimate in 3D now explicitly requires d ≥ η²ᐟ³. The limit in the theorem already imposes this restriction eventually. The spherical bound has no such restriction.
3. **Near escape, Local §6.** The new unnumbered lemma proves the extension to all bound energies. A fixed split outside the surface isolates the exact Kepler period. Both corrections and their energy derivatives are bounded uniformly in squared angular momentum by the simple inner roots. The frequency Jacobian then gives the factor ω²ᐟ³ on the squared norm of a slice. Conditional orthogonality and the summable weighted harmonic series give a uniform time trace. Removing the cutoff uses convergence at each time and Fatou. The original theorem numbering is unchanged.
4. **Critical Theorem 4.** The long intervals there come from a diagonal argument. Their lengths have no quantitative growth rate in the small parameter. The text already said this. No rate has been inferred here.
5. **Critical Theorem 5.** The second alternative now explicitly includes the zero level. In the first, equality is understood almost everywhere. No condition is needed on the null set of exceptional energies.
6. **External hypotheses.** See the source checks below.

## Source checks

* In [Lemou, Méhats and Raphaël, Theorem 1.2](https://arxiv.org/pdf/1007.4095#page=3) the law may be taken as 4πa(e₀−E)₊ᵏ. It is continuous, is strictly decreasing and C¹ below the cutoff, and defines a nonzero compact steady state with the authors' normalization. Their potential is U*. In [formula (3.8)](https://arxiv.org/pdf/1007.4095#page=15) the factor (E−U)₊¹ᐟ² in the spatial integral is exactly the velocity coarea weight up to a constant canceled by normalization.
* [Proposition 3.6](https://arxiv.org/pdf/1007.4095#page=20) acts on all homogeneous H¹ potentials. Its quadratic form is nonnegative and the only null directions are derivatives of the equilibrium potential under translation. Pairing with V, the projection removes the mixed term since p is constant at each energy. The factor 4π in the phase density gives ∫p(V−P_E V)² ≤ ‖∇V‖₂²/(4π). The equality statement follows by polarization and the identified kernel. Degree two is orthogonal to the three translation modes. This supplies the form and kernel used here. I checked the statements and normalizations, without reproving the external paper.
* [Bohun, Bouchut and Crippa, equations (1.1)–(1.6) and Theorem 1.1](https://cvgmt.sns.it/media/doc/paper/2591/vlasov-poisson.pdf#page=2) explicitly give the classical global result attributed there to Pfaffelmoser for nonnegative compact C¹ data in three dimensions, zero background, with the attractive sign allowed. Setting ω = −1 and multiplying f by 4π produces the force in Local. Compactness at each fixed time does not imply a common support at all times. Their later low-regularity result for repulsive data is not used. I could not access the original [1992 publisher article](https://doi.org/10.1016/0022-0396(92)90033-J) directly. The explicit classical statement in the co-cited source suffices.

## Scope and reentry

The results concern simultaneous limits. Neither the original papers nor these repairs give an infinite sequence of force gaps for one fixed datum. Separately, the [periodic construction](../periodic/STATUS.md) has a direct proof and uses neither paper. This review confers no independent verification on that new construction. Additional items marked as read only in the original audit, including specific analyticity arguments, retain that status. A reviewer should start with the revised trace lemma and the original §4 frequency-slice disintegration.

From this directory run `sh verify/reproduce.sh`. It verifies checksums and the nine original diagnostics, tests the revised slice calculation, applies the patches to temporary copies and rebuilds both PDFs with text pins. The work stays under the sibling work directory. No source, audit file, or release is replaced.
