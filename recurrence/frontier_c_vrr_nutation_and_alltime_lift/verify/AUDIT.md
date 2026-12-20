# 19A · Audit of the preparation and the two limits

19 December 2026 · [Paper](../paper/main.pdf) · [Claims](../STATUS.md) · [Proof guide](../HANDOFF.md)

**Rung 7 remains open.** Both diagnostic programs supply zero proof inputs. The new arguments are provisional. The [build record](build.log) lists the result labels and their page numbers.

## Mathematical review points

| Step | Check performed in drafting | Limit |
|---|---|---|
| Source premise | Read [17C's actual theorem](../../frontier_c_nonradial_3d_echo_and_modulation/paper/moving.tex) with its [framework](../../frontier_c_nonradial_3d_echo_and_modulation/paper/main.tex). Its occupied mode hypothesis is explicit. | The new preparation argument is needed even at \(k=2\). |
| Exterior potential | Compare the cylindrical Laplacian to the integrated signed phase density. Check the support inequality and the nonzero projection separately. | A smooth compact potential on a torus alone would not prove realization by a function of \(E,L_1\). |
| Interior rotation | Check the unit jump of the radial Green function and the pointwise sign in (4.1). The exterior component distinguishes two positions of a rigid quadrupole. | The full angular solution lives on the enlarged band. The interior part by itself has zero fitted contrast. |
| Coercivity and time evolution | Re-expand the shifted convex minimum with test \(B-V-(1-P_m)W\). Check the \(\int pW\dot A\) term against Poisson reciprocity. Verify that the fast derivative hits a prescribed test. | Small initial defect is essential. The proof does not cover general smooth means plus an arbitrary fast error. |
| Work | The spatial kernel product integrated in phase costs \(C/(b_0+\lvert t-s\rvert)\). Count intervals of length comparable to \(\log^{-1/2}(1/\delta)\) as well as the square root of the kernel logarithm. | This proves a support stop cannot occur through the horizon. It does not control the integral on a fixed infinite orbit. |
| Scale order | Fix slow duration, regular cutoff and auxiliary star before the physical perturbation. For the pure case use a separate initial profile at each delay. | No common linear bound in the total launch \(C^1\) distance for the repeated train. |
| Actions | The first change and the upper bound have matching \(\sqrt\delta\) size. The limiting pendulum describes individual labels with the auxiliary index fixed. | A bounded intermediate oscillation is compatible with either late confinement or later loss. |

## Independent finite checks

[Exact arithmetic](exact.py) and [log](exact.log) use rational polynomial integration on a rectangle whose threshold stays inside the integration range. The transformed fourth derivative has an explicit monomial expansion. Apply the cylindrical Laplacian directly to those monomials and compare all coefficients with the result of the phase differential operations. Dropping the mixed term fails. A three-population Green model with a known kernel tests exterior cancellation and three nonzero torque denominators. It fails when a population is removed or the spin is reversed. A finite symmetric Poisson map tests the linear defect identity against omission of the polarized term. A vector triple product checks the radial energy sign.

[Numerical probes](numerical.py) and [log](numerical.log) use a softened central test well for direct and subtracted azimuthal integrals, finite-difference cylindrical sources integrated by the Newton kernel on the symmetry axis, a spherical fourth-moment rule with sampled rotations, and quadrature of a weighted orbit primitive. The radial pendulum uses a split integration compared with elliptic quadrature for both signs of the potential. Paired changes remove the half turn, cylindrical curvature or exterior component, or reverse the primitive or precession. The test potentials and the finite matrix are examples for identities. No sampled rotation search certifies an infimum. No diagnostic estimates an exponent or constant needed by the proof.

## Offline reproduction

Run `sh verify/reproduce.sh --with-inputs` from this package. Python 3.10 or newer with the standard library, a pdfLaTeX installation with the packages named in the source, and Poppler's `pdfinfo`, `pdftotext` and `pdftoppm` are required. The run uses no network, shell escape or package installation. Offline means all source dependencies are installed locally. Byte identity is tested against the bundled PDF on the current toolchain. Different fonts or TeX versions may change bytes.

1. Check the exact file set, reject symlinks, verify [the inventory](../PACKAGE.sha256), and check that the unfiled [receipt](../milestone.json) binds the same evidence. The manifest covers every payload except itself. The receipt covers the other payloads except that manifest to avoid a circular digest.
2. With `--with-inputs`, verify the hashes in [INPUTS.sha256](INPUTS.sha256) and compare the third line of the contract verbatim to the manuscript source, status and handoff. Without the flag the pin list is checked locally and the neighboring files are not needed.
3. Run both independent Python programs with isolated imports, bytecode disabled and warnings treated as errors. Compare their complete standard output with the reference logs and reject output on standard error.
4. Build in two fresh local directories in succession. Each build runs three passes with fixed dates, a suppressed PDF trailer ID and a local cache. Reject unstable auxiliary files, final warnings, underfull or overfull boxes, missing characters and unresolved references. Extract and rasterize every page, test text and ink coverage, check result numbering and compare the PDF and [build report](build.log) to the stored bytes.
5. Clean only the temporary replay tree and recheck the inventory.

The dated local record is a pending proposal. There is no filing, submission or release authorization. These checks do not constitute peer review, a proof certificate, a simulation of the full dynamics or a check of an infinite-time limit.
