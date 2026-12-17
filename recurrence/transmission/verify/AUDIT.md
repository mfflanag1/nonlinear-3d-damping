# Author checks for the transmission manuscript

13 December 2026. Independent review is pending. The [catch-up report](../../../independent_audit_catchup_20261213/REVIEW.md) identifies the transfer at XXII lines 463–479 as unverified. Its digest is in inputs.sha256. Its verdict does not cover this paper.

## Mathematical checks

- Theorem 2 separates the two uses of endpoints. Uniform past transport gives the incoming value G(E) on the inactive strip. Local strong convergence in the future is used only to make the outgoing value constant on each regular two-torus. The maps are differentiated only where the corresponding end is regular. The initial rectangle has one width comparable with J, and vector drift costs o(J). The continuation uses extrema over the normal sphere and exact loop periods. Radial labels follow by continuity.
- Sections 3–7 reproduce and adapt the sphere, circle and shell arguments of XIX and XX. Condition (2) is tested in a bounded momentum box using dz/δ², in a drifting window with dz/(jδ), and once on the growing range of scalar speeds. Transmission is passed through endpoint squares before any division by a limiting amplitude. The center is reached by continuation in fixed interior energies. The spatial upgrade uses the joint null space, compactness and finite-rank approximation.
- The proof of (25) uses exact action transmission. The outward tails, the large angular orders and the iterated cutoff limit are separate. Section 9 invokes XXV Proposition 3, Lemma 4 and the comparison and work estimates. The extra compactness is for a rotation of the potential, after removing the radial work term. No common modulus for the radial derivative of the radial force was assumed.
- In §10 the conjugation also flips the normal. Using both plane senses is needed for both signs of frequency. A hole of width M times the impulse in physical frequency costs O(MTI) after scaling. No bound uniform in the translation of the history is required for its second moment. The true orbit test (30) has no free-flight approximation. Proposition 8 uses a free comparison only on the selected window.

## Reproduction

The runner checks the input and package digests at both ends, compares four new and five inherited logs byte for byte, builds three times without shell escape and compares layout-preserving text with the shipped PDF. All builds use isolated scratch. The scripts are numerical diagnostics without interval certification.

| New test | What would fail |
| --- | --- |
| defect.py | A Cartesian angular kick is measured on near-zero and drifting polar boxes. Omitting the polar correction makes both limits look small. |
| work.py | The ordered triangle and the suffix-square identity are evaluated separately on forced Lane–Emden paths. Freezing the variable coefficient misses a nonzero term. |
| crossing.py | Two grid sizes integrate true backward characteristics under an imposed rotating quadratic potential. The determinant is about 0.00032471. A common phase passes and dropping conjugation fails. The sample actions are illustrative and are not certified to lie in the asymptotic strip of a nonlinear solution. |
| delay.py | Fourier inversion with both plane senses reconstructs a one-sided coefficient across three delays. Keeping a single sense leaves a bias of order 0.1. |

The inherited tests cover the rotor, averaging, shrinking bands, weighted restriction and terminal work. The most important unchecked tasks are an independent reading of §§3–7 and verification of all nonlinear estimates imported by §9. These diagnostics cannot certify those arguments or a solution of the coupled equation.
