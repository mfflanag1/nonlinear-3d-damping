# 19A v2 · Audit of the preparation and the two limits

20 December 2026 · [Paper](../paper/main.pdf) · [Claims](../STATUS.md) · [Proof guide](../HANDOFF.md)

**Rung 7 remains open.** Both diagnostic programs supply zero proof inputs. The new arguments are provisional. The [build record](build.log) lists the result labels and their page numbers.

## Response to the v1 report

The [19A blind report](../../independent_audit_frontier_c_19a_vrr_nutation_20261219/REVIEW_FRONTIER_C_19A_VRR_NUTATION.md) concerns v1. A separate Codex reading checked the revised local estimates and strip widths. No new blind verdict is claimed.

| Finding | Change and check |
|---|---|
| LRG-1 | [Section 7.A](../paper/transfer.tex) derives (7.1) from a degree-wise energy bound, Jensen on the input, and two turning strips plus the bulk on the output. The proof sums the angular derivatives, bounds the gradient logarithmically, constructs the transport by iteration and differentiates its flow in the labels. All constants here may depend on the compact patch. |
| LRG-2 | [Lemma 7](../paper/auxiliary.tex) gives explicit root and chart bounds. [Lemma 9](../paper/prepared.tex) counts the two derivatives in the smoothed bracket and fixes the order of the Fourier, resonance and time scales. The work estimate needs only one derivative of the truncated profile. [Corollary 13](../paper/interior.tex) gives the pure-edge replacements. |
| LRG-3 | [Section 6.D](../paper/main.pdf#page=14) bounds the diameter of the preimage of a spatial ball in velocity. The dyadic sum costs \(O((b_0+\lvert t-s\rvert)^{-2})\). Spatial integration and the outer annuli give one power back before the time integral in (6.8). |
| ES-1, ES-2 | The interior precesses rigidly. The stationary exterior supplies the relative orientation. \(W_\tau\) denotes the pattern, \(W\) the error potential in the comparison. The pure launch uses \(\ell,\mu,\Xi_\delta,d_{\rm log}\) for the angular and depth cutoffs, shift and logarithmic exponent. |
| ES-3, ES-5 | The source retains the exact contract line in a nonprinting block. [Section 10](../paper/main.pdf#page=25) states the mathematical decision. Subsections now carry letters, so §8.A and (8.1) are distinct. Lemma 4 explicitly cites Lemma 3 before deriving (3.3). |
| ES-4, ES-6 | The circular deletion has width \(h^2\) in \(J^2\), and the energy deletions have width \(h^2\). Their label measures, like that of \(J<h\), are \(O(h^2)\). The two-annulus proof in Corollary 13 credits the motivation and uses no prior mode exclusion. |
| ES-7 | The [exact diagnostic](exact.py) now differentiates the rotated harmonic and forms the spherical bracket independently. It rejects the three changes below at each of three labels. |

## Mathematical review points

These are the checks from the original proof guide, retained to make the dependencies explicit. The v2 checks are listed above.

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

[Exact arithmetic](exact.py) and [log](exact.log) use rational polynomial integration on a rectangle whose threshold stays inside the integration range. The transformed fourth derivative has an explicit monomial expansion. Apply the cylindrical Laplacian directly to those monomials and compare all coefficients with the result of the phase differential operations. Dropping the mixed term fails. A three-population Green model tests exterior cancellation and three nonzero torque denominators. Removing the third population spoils the cancellation. For each label, form \(Q_\tau\) from the two rotated coordinates, differentiate \(a_i\) in time with \(\cos\tau\,\partial_{\sin\tau}-\sin\tau\,\partial_{\cos\tau}\), and compute \(\omega\cdot(\nabla a_i\times\nabla H)/J\). The residual vanishes coefficient by coefficient. Reversing the spin, dropping the odd term and omitting \(1/J\) each leave a nonzero residual at \(\omega=(1,2,2)/3\), \((\cos\tau,\sin\tau)=(3,4)/5\). A finite symmetric Poisson map tests the linear defect identity against omission of the polarized term. A vector triple product checks the radial energy sign.

[Numerical probes](numerical.py) and [log](numerical.log) use a softened central test well for direct and subtracted azimuthal integrals, finite-difference cylindrical sources integrated by the Newton kernel on the symmetry axis, a spherical fourth-moment rule with sampled rotations, and quadrature of a weighted orbit primitive. The radial pendulum uses a split integration compared with elliptic quadrature for both signs of the potential. Paired changes remove the half turn, cylindrical curvature or exterior component, or reverse the primitive or precession. The test potentials and the finite matrix are examples for identities. No sampled rotation search certifies an infimum. No diagnostic estimates an exponent or constant needed by the proof.

## Offline reproduction

Run `sh verify/reproduce.sh --with-inputs` from this package. Python 3.10 or newer with the standard library, a pdfLaTeX installation with the packages named in the source, and Poppler's `pdfinfo`, `pdftotext` and `pdftoppm` are required. The run uses no network, shell escape or package installation. Offline means all source dependencies are installed locally. Byte identity is tested against the bundled PDF on the current toolchain. Different fonts or TeX versions may change bytes.

1. Check the exact file set, reject symlinks, verify [the inventory](../PACKAGE.sha256), and check that the unfiled [receipt](../milestone.json) binds the same evidence. The manifest covers every payload except itself. The receipt covers the other payloads except that manifest to avoid a circular digest. All evidence names and source locations must match literal package-relative paths.
2. With `--with-inputs`, verify the hashes in [INPUTS.sha256](INPUTS.sha256) and compare the third line of the contract verbatim to the manuscript source, status and handoff. Without the flag the pin list is checked locally and the neighboring files are not needed.
3. Run both independent Python programs with isolated imports, bytecode disabled and warnings treated as errors. Compare their complete standard output with the reference logs and reject output on standard error.
4. Build in two fresh local directories in succession. Each build runs three passes with fixed dates, a suppressed PDF trailer ID and a local cache. Reject unstable auxiliary files, final warnings, underfull or overfull boxes, missing characters and unresolved references. Extract and rasterize every page, test text and ink coverage, check result numbering and compare the PDF and [build report](build.log) to the stored bytes.
5. Clean only the temporary replay tree and recheck the inventory.

## Local evidence

The [25-page PDF](../paper/main.pdf) retains 13 labeled results and 26 labeled equations. Two fresh three-pass builds matched it byte for byte. The full serial replay passed in place and in a renamed copy with the ten neighboring inputs mirrored. Python 3.15.0, pdfTeX 1.40.29 from TeX Live 2026 and Poppler 26.02.0 were used. The closed inventory has 23 payloads plus the manifest. The receipt binds 22 of them and is itself covered by the manifest.

The relocated command exited 0 with empty standard error in a path containing spaces. Separate tests in a disposable copy rejected five malformed receipts after the receipt digest was recomputed. These used an absolute evidence path, a path containing a parent traversal, a duplicate entry, an absolute manuscript path and an escaping source path. The verifier also rejected changes to the PDF, the exact log and a mirrored input, and rejected an extra file. The copy was removed and all original hashes were checked again.

For provenance, the read-only v1 manifest has SHA-256 `88e4e22e69308503170ac671f0ef07140baf5d2ca3025a43102b3ea32e8a6a38` and the v1 review has SHA-256 `ef103c7bfb83a348b5d4b499ac326f0df98f8e6c26f0700e5b8d1da33c1a09f9`. These identify revision history. Replay uses only the listed inputs.

The dated local record is a pending proposal. There is no filing, submission or release authorization. These checks do not constitute peer review, a proof certificate, a simulation of the full dynamics or a check of an infinite-time limit.
