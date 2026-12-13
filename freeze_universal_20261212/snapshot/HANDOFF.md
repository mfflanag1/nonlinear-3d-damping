# Handoff for the three-dimensional manuscript

**12 December 2026**

The canonical files are [paper/main.tex](paper/main.tex), [paper/main.pdf](paper/main.pdf), [STATUS.md](STATUS.md) and [verify/AUDIT.md](verify/AUDIT.md). All paths below are relative to this directory. The manuscript is self-contained apart from classical Cauchy theory and standard background tools. It imports no estimates from the radial manuscript and no numerical constants.

## Read in two independent passes

**Final states.** Read Sections 2–5, especially the determinant sublevel estimate (4), the common normal derivative (14) and the summation in Section 5. The late operator is small because its source profile has zero torus mean and two spatial observations produce cancellation. The inverse by itself can grow polynomially. Section 6 separates the actual nonlinear field, the free observation and the summed temporal boundary value.

**Initial data.** Start with Proposition 4 and the spherical calculation at the beginning of Section 6. Continue with Sections 7–10. The lower bound does not rely on the nonlinear final-state construction. The key probe is the gradient of (I − M₀)V. V has small radial support and its corrected version may be nonlocal. This matters whenever the result is described in a talk or abstract.

| Place | What to check |
|---|---|
| Section 2 | Analyticity at the double-root and circular limits, and the separated simple-root chart at the nonanalytic corner. Only a finite-order sublevel estimate is used. |
| Section 3 | The odd kernel includes transport invariants. Three translation modes occur in the even first-order equation. The odd boosts generate their secular motion. Check which inner product carries the factor 1/(4π). |
| Section 4 | Fixing both three-vectors determines the velocity locally away from a focus. A single free tangent direction does not remain. Check the delay sublevels before multiplying by the Fourier count, then check the inverse chart estimates before the one-dimensional operator estimate. |
| Section 5 | Take the terminal limit at each fixed time first. Only then invert and apply the growing weight. The Lipschitz argument for the Newton kernel handles the moving vacuum in Cartesian variables. |
| Section 6 | The visible dipole is a condition on outgoing density. Theorem 6 uses a ratio of weighted tail norms of the actual force. The full-spectrum construction has no promised rate. |
| Equations (37)–(41) | The constant static term is removed by the resolvent identity. The logarithm is obtained by subtracting the real-width integral before passage to the limit. The affine ambiguity disappears against a test supported away from time zero. |
| Equations (42)–(44) | Separate the nonlinear comparison, the odd-velocity trace and the Abel inversion. The signed averages use a zero-integral time test. The order of limits is essential. |

## Relation to the other work

The companion text `../full_3d_damping/interacting/UNCONDITIONAL.md` addresses the quadrupole. Its Section 5 leaves the other even sectors to a later argument. Theorem II of `../full_3d_damping/interacting/EVEN_ELL_GE4.md` explicitly assumes the B1 certificates for its projected input. The new Theorem 10 addresses that input independently. The central observation sees only small angular momentum. A finite-order estimate bounds the other resonances in the approach to the static limit. Varying the central observation and inverting the radial Abel transform preclude an invisible nonzero annular input. This does not establish B1 itself or remove its role in unrelated arguments.

The radial v2 critique was handled separately following permission to revise the radial tree. See `../nonlinear_radial_damping/verify/REFEREE.md`. The initial pin was checked twice by the parallel Codex worker. Its staging artifacts, pre-revision copies for changed files, patch and final manifest are in `work/radial_revision/`. The 3D proof uses no radial patch or build output. Other research directories were left unchanged.

## Next mathematical question

For each degree the divergence half of the rate argument gives two open radial collars on which every scalar density history is zero. The main missing step would propagate this vanishing to intermediate radii, or exhibit an infinite superposition supported in observation on the intervening annulus. The obstacle is cancellation among the different action curves over one temporal frequency. A gap for each individual channel does not imply one for their sum. The example after the collar proof realizes the full line for one smooth spatial observation at sufficiently high degree. Any proposed extension should confront that example and distinguish the one-sided boundary value in Proposition 8 from the two-sided spectral density.

For the forward problem, the explicit coefficient in (43) suggests studying its kernel. A useful next test is whether zero radial trace and zero static projection permit improved decay on a genuinely invariant nonlinear class. The present estimates say nothing about leading terms on that kernel.

## Rebuild and integrity

```sh
sh verify/reproduce.sh
shasum -a 256 -c verify/SHA256SUMS
```

The first command writes comparisons in `work/reproduce/` and leaves the shipped PDF unchanged. It expects the specified Miniforge installation, pdfLaTeX and Poppler. The second command checks the selected deliverables against the final local manifest. It does not cover scratch files. No remote job, external model call or repository push is required.
