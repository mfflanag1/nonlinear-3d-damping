# Author audit · Shot 3 v2 · Outgoing orbits and the second harmonic

18 December 2026 · [Decision](../STATUS.md) · [Reentry](../HANDOFF.md) · [Paper](../paper/main.pdf) · [Inventory](../PACKAGE.sha256)

**Scope.** This is a local author audit of a research draft. No independent review is claimed. The results are analytic. The diagnostics are deterministic falsifiers and cannot certify stellar inequalities or asymptotic dynamics.

## Inputs and proof dependencies

[INPUTS.sha256](INPUTS.sha256) pins the 15 original context files, the 15 files of [Shot 3 v1](../../frontier_c_outgoing_and_fgr/STATUS.md) including its manifest, and the [v1 report](../../independent_audit_frontier_c_shot3_20261218/REVIEW_FRONTIER_C_SHOT3.md). The pinned Shot 1 source is unchanged. The optional context check also compares the operative text of line 3 of [the contract](../../angle_time/notes/CONTRACT.md#L3) against the manuscript, translating en dashes to the TeX spelling. The neighboring proof drafts are provisional.

* Sections 1–5 use [Shot 1](../../frontier_c_connected_oscillation/paper/main.tex) for the existence of the modified equilibria and the outgoing past history. The actual inputs are listed on pp. 1–2. The ejection construction only needs the equilibrium, its flat edge and a positive energy slope patch. The forcing calculation in §§7–9 uses the single-resonance band geometry and regularity of an assumed pure-star gap field. The periodic implication on p. 22 separately invokes Shot 1's Theorem 6. No earlier numerical gap or embedded-spectrum certificate is imported.
* The kinetic and compactness estimates follow the radial methods in [the material-level draft](../../levels/paper/main.tex). The cited [Lemou, Méhats and Raphaël paper](https://arxiv.org/abs/0904.2443) provides background on rearrangements. The manuscript proves its own cost and speed bounds. The spectral background is [Hadžić, Rein and Straub](https://doi.org/10.1007/s00205-021-01734-4). The endpoint primary-gap inequality is still unproved here.
* The proofs never consult the scripts, diagnostic logs or sampled frequencies. The real determinant inequality (8.6) contains the full trace-class tail. Its finite-dimensional analogue in the script is only a sign and normalization check.

## Sensitive steps checked in the draft

| Location | Check and limit |
|---|---|
| Theorem 1 | The negative compensator stays in the decreasing core. A common volume-preserving transport keeps that core disjoint from the added population. Only a vanishing volume of holes is available at a fixed depth. The price of the filling population is included. The little-oh estimates take the height to zero at fixed trim. |
| Theorems 2–3 | Work in the comparison potential has the radial factor \(\dot r\). The absolute time integral in the actual field has no all-time bound. The countably many possible inward and outward legs are treated by their durations. A large return has sublinear displacement. A ballistic escape contributes twice its mass-weighted squared speed in the averaged virial identity. |
| Theorem 4 | The initially negative-energy test state is unoccupied until a thin canonical tube populates it. It gains positive energy on the outward leg. Outer radial order is compared over a short fixed interval with an \(O(\sigma t^2)\) position error. Exact energy is restored by a disjoint interior perturbation. The initial ceiling for the tip tends to zero. No equality with the past wave-map orbit is asserted. |
| Theorem 5 | Uniform compactness of the transported depth is assumed. An orbit loop with a missed interior point violates simple connectivity of a positive-depth superlevel. The resulting order is by action at fixed angular momentum. The limiting potential is determined by a variance bound, contingent on the stated period condition. |
| Proposition 6 | The velocity probability contains a radial speed squared. Its variance term survives in the trial. A nonstationary variation of the completed square handles equality at the band edge. Improving the homologous quotient alone does not locate the band. |
| Theorem 7 and Propositions 8, 10 | Distinguish \(\ker P\) from \(\ker P\cap\ker T\). Keep the component \(i h_0\) and the term \(-T^*h_0\) in the real reduction. The exact dual test imposes a field constraint. Dense spatial traces alone supply no sign. The determinant uses a minus sign in its lower left block. |
| Lemma 9 | A uniform estimate for a zero trace needs control stronger than the boundary-value limit. Inactive cutoff slices are compared to a neighboring occupied interval before integrating in the inner turn. The proof does not assume transverse intersection for this estimate. |
| §8.1, L-1 | Riesz representatives arise as limits of measurable finite expansions. The rank-one trace norm is a product. The excess weight varies by \(O(h^\sigma)\) through a moving endpoint, and the common weight bounds the tensor change by \(O(\sqrt{\min(l_0,\tilde l_0)}h^\alpha)\). Subtraction on a symmetric strip leaves an integrable trace-norm bound \(C'R^2 \lvert x'\rvert^{\sigma-1}\). No operator-norm to trace-norm implication is used. |
| Theorem 11 and Corollary 12 | The finite-dimensional kernel is bounded by the imaginary form using paired harmonics. The time limit uses a rescaled folded spectral measure and tightness. The finite-energy part of the kernel controls the atom. A stronger bounded-response conclusion has its own hypotheses. These are statements about a prescribed forcing. |

## Offline diagnostics

[identities.py](identities.py) has a [recorded log](identities.log). All 5,040 permutations of seven phase cells test the rearrangement price, the sign of the transferred energy and the need for a core hole for deep placement. Other fixtures test shell self-weight and virial factors, the radial translation inequality, parabolic time, the work of a moving prescribed shell, velocity moments, and the Poisson-to-real-time factor of two. A prescribed shell or a finite permutation does not model the actual unstable manifold.

A rational fixture uses \(d=(2+x)(1-x^2)\) and \(\psi=(1,x)\) on \([-1,1]\). Symmetric integration of \(d\psi\psi^\top/x\) gives the three independent entries \(4/3,8/3,4/15\) by monomial integration. The five-node rule for the paired integrand reproduces these values and detects both freezing \(2+x\) and freezing \(\psi\). This checks the subtraction algebra only. The analytic trace-class bound, flat-edge estimate and spectral atom formula rely entirely on their proofs.

[response.py](response.py) has a [recorded log](response.log). Its stellar grid, Fourier brackets and complex causal solve are adapted locally from the pinned Shot 1 script. It uses scalar RK4 and Hermite interpolation, finite radial basis functions, truncated angular coefficients, fixed physical angular momentum when differentiating in action, and a single principal-value subtraction per sampled normalized momentum. The approximate principal mode uses the **assumed** radial onset. The real reduction, the constant dual test and a bordered determinant are checked against the complex answer or the Schur formula. The finite-matrix real solve in this screen assumes a nonsingular principal-value matrix. Manufactured singular systems separately test the visible real kernel, an invisible kernel and exact trace cancellation despite a nonzero bare trace.

The table reports the **finest diagnostic grid only**. Its numbers have no certified error.

| Kinetic index | Bare square | Complex and real dressed square | Constant dual quotient |
|---|---:|---:|---:|
| 1.01 | 1.64070 | 2.51073 | 2.41071 |
| 1.10 | 1.68701 | 8.49318 | 8.18228 |

At \(k=1\) the grid trial \((1,1,-1)\) gave 0.091024 against a sampled minimum of 0.100263 in squared angular frequency units. The Kepler upper comparison would wrongly accept even the homologous test in this screen. Other negative controls reverse the sign of the trace, the principal-value correction or the determinant border, or omit the virial derivative. None of these observations enters the proof.

## Replay protocol

From the package root run `sh verify/reproduce.sh`. Add `--with-inputs` in the original workspace to check the pinned neighboring files too. The offline replay uses standard-library Python in isolated mode with bytecode disabled, a serial shell wrapper, pdfLaTeX with shell escape disabled, and Poppler. The recorded toolchain was Python 3.15.0, pdfTeX 1.40.29 from TeX Live 2026 and Poppler 26.02.0. Different toolchains can change output bytes.

1. Verify the exact file inventory, SHA-256 digests, local unfiled receipt and its evidence bindings. The manifest omits itself. Output and caches are confined to a disposable child of the package. Thread limits are set to one and no network or third-party Python package is used.
2. Replay both diagnostics serially and compare logs byte for byte. A one-byte mutation must be detected in each comparison.
3. Build the PDF three times in the same fresh child. The first pass initializes references. The second and final transcripts and final TeX log must be clean. The build fixes the epoch and suppresses variable creation dates and trailer identifiers. The scanner also rejects synthetic warnings, overfull and underfull boxes, missing glyphs and hard errors.
4. Check 23 populated pages, selected page anchors, no unresolved markers, the exact v1 names and numbers of 12 results and 51 labeled equations. Require exact equality to the packaged PDF and reject a one-byte change. Recheck the package after scratch removal. The new proof pages 17 and 18 were inspected visually.

No shared registry was modified. The [milestone](../milestone.json) is evidence for local review only.
