# Handoff for the forward problem

## Scope and provenance

Work is isolated under nonlinear_3d_damping/beyond/. No changes to the previous manuscripts, pinned releases, radial project or registry are part of this release. The read-only Forward XII manifest digest is dec2d4083a11fea9dfb911faebead491a262b5aea22142ef1190bc092b2d72fa. All mathematical results here are provisional pending outside scrutiny.

Read secular/main.tex first. Its central result depends on the generalized Antonov inequality, global classical existence, and the arguments given there. It does not require the proposed radial response or return estimates in paper/main.tex. The localization paragraph at the end is the only claim in the secular paper using the latter.

## Verification

Run `sh verify/reproduce.sh` from this directory. It checks the manifest, reruns seven programs serially, compares the logs byte for byte, builds each PDF three times, rejects warnings and box errors, and compares layout-preserving extracted text. It creates a new private working directory under work/. The exact log comparison targets this installed Python and numerical stack. The PDFs can differ in build metadata.

## Decisive independent audit

1. In XIV verify the normalization of the generalized Antonov inequality in Appendix A, the compactness of the centered potentials and the six first moment constraints on every fixed-block limit.
2. In Lemma 4 attempt to retain an embedded eigenvector pair with eigenvalues of opposite signs. Check the domains of both skew generators in the bounded central difference argument, especially the bilinear transpose. Confirm norm approximation by compact observations on the full energy space.
3. Verify passage from fast blocks to the weak nonlinear limit at arbitrary slow times, conservation across traces and the extension to angular tests singular in Cartesian variables at j = 0. The factor j in phase volume is essential.
4. Attempt to invalidate Proposition 5 for a prepared sequence with a thin phase boundary defect. Confirm the sign and the factor two in the conserved identity and coercivity on the centered complement.
5. Verify the quadrupole observation including the static response in equation (12), the cubic moment change and the diagonal argument for an open set of fixed smooth directions. The neighborhood is relative to the ten linear constraints.
6. Audit XIII separately. For the localization application prioritize Theorem 14 and Lemmas 15–16. Verify the uniform polynomial losses near the radial and circular edges, the two angle coordinates on enlarged boxes and the source estimates. For the spherical extension prioritize the filtered resolvent and the positive-width nonresonant band.

## Next mathematical target

The remaining fixed-amplitude problem concerns one solution beyond every bounded multiple of ε⁻¹. Repeating the compactness argument at later starting times does not fix the error at the next scale. A useful next result would be a quantitative estimate comparing the orbit population to its nonlinear slow transport over increasing slow times. Before using uniqueness, resolve the 1/j loss in the feedback of low-angular-momentum planes. The L² transport commutator in XIV treats a prescribed velocity and by itself does not prove uniqueness of the coupled equation.

A second approach would seek a genuine recurrent self-consistent trajectory with a varying cubic quadrupole moment. A rotating equilibrium alone will not violate the rigid-frame criterion. Any claim of a fixed-amplitude obstruction must exhibit a single admissible solution at arbitrarily late times or supply a separate implication proving this.
