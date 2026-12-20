# 21B · Dynamic resonant shielding · v3 repair record

20 December 2026 · [Paper, 34 pages](../paper/main.pdf) · [Status](../STATUS.md) · [Reading guide](../HANDOFF.md) · [Replay](reproduce.sh)

**Rung 7 remains OPEN.** Independent mathematical review of v3 is pending. The [local receipt](../milestone.json) is unfiled. No computation below is a proof input.

## V2-to-v3 repair ledger

**7/7 findings addressed.** The independent Gemini Neon report for v2 recorded 0 F / 0 SG / 0 LRG / 1 FS / 6 ES. The counts describe the predecessor. The links in the table identify the revisions in this package.

| Record | SHA-256 |
|---|---|
| Predecessor `frontier_c_dynamic_resonant_shielding_v2/PACKAGE.sha256` | `33a37a6b32b9302a14cc374e057e96fa83115171777e6d566fe1ae29a9e20e86` |
| Predecessor `verify/AUDIT.md` | `29262225d0ea7a3e367c18725b8f63b6b447838544b28a5b21cadc4467d2a647` |
| `REVIEW_FRONTIER_C_21B_V2.md` | `e47ae7f9ee8fb3011af47133888e478b58b4140b855861178d74ee6877cc8699` |
| v3 [paper/main.pdf](../paper/main.pdf) | `84d0a1d1c5de735ea69ffc31588da3624dd650a53607eed3e983bf53bea7f87c` |

The predecessor and its audit are provenance records. Replay uses the dependencies in [INPUTS.sha256](INPUTS.sha256).

| Finding | Revision and reason | Source |
|---|---|---|
| FS-1 | After (5.16), \(l_t=l_t^{\rm per}-l_0^{\rm per}e^{-i\omega t}\). The quadratic correction has only \(0,\pm2\omega\), leaving the homogeneous shift \(-\varepsilon^2 l_0^{\rm per}e^{-i\omega t}\) in \(z_{\rm proj}\). The carrier offset, including \(-2\varepsilon^3\operatorname{Re}l_0^{\rm per}\), cancels exactly in \(\lvert z_{\rm proj}(0)\rvert^2-\lvert z_{\rm proj}(t)\rvert^2\). The remaining discrepancy is \(O(\varepsilon^4+\varepsilon^2 M)=o(A^2)\). For the pure comparison the finite-time bound on \(M\) gives \(o(\varepsilon^4 H_0)\). The introduction and Section 7 state the loss comparison. | [orbit.tex L410](../paper/orbit.tex#L410) · [orbit.tex L422](../paper/orbit.tex#L422) · [main.tex L186](../paper/main.tex#L186) · [consequences.tex L26](../paper/consequences.tex#L26) |
| ES-1 | The strict sign of \(F_E\) is restricted to the interior bump support. The derivative vanishes at the stellar cutoff. | [main.tex L164](../paper/main.tex#L164) |
| ES-2 | Section 2 consistently uses \(Q\) for the turn factor and \(q_2(u)=q(\sqrt u)\) in the Abel inversion, through the recovered identity. | [range.tex L358](../paper/range.tex#L358) · [range.tex L404](../paper/range.tex#L404) · [range.tex L419](../paper/range.tex#L419) |
| ES-3 | Lemma 5 gives the turn and period Lipschitz proof before the derivative estimate, including cancellation at double turns. The contour argument obtains the Hessian of \(U_{C_t}\) from radial Poisson and the uniform absolute velocity integral, specifying the edge and interior bounds used. | [response.tex L220](../paper/response.tex#L220) · [response.tex L238](../paper/response.tex#L238) · [contour.tex L31](../paper/contour.tex#L31) · [contour.tex L90](../paper/contour.tex#L90) |
| ES-4 | The real smooth frequency cutoff \(\chi\) is even, so conjugation reflects the two frequency pieces. | [contour.tex L38](../paper/contour.tex#L38) |
| ES-5 | The two remaining costs \(O(\varepsilon^2 M^2)\) and \(O(B_0 M(\varepsilon^2+M))\) fit the differential bound using \(L_H^2\ll Hg^{-\rho}\). Fix \(C_0\) before imposing \(C(C_0)H^{-2/5}<H^{-1/4}/4\) to keep the Gronwall coefficient uniform. | [orbit.tex L301](../paper/orbit.tex#L301) · [orbit.tex L357](../paper/orbit.tex#L357) |
| ES-6 | Equation (4.7) uses \(O(hA^2)\) for \(0<h\le1\). Squaring the slice bound and integrating over width \(2h/H\) accounts for the full factor of \(h\). | [contour.tex L71](../paper/contour.tex#L71) · [contour.tex L182](../paper/contour.tex#L182) |

## Coordinate check

The earlier v1-to-v2 ledger remains in the predecessor audit identified above. Its turn comparison in smooth invariants is preserved. The current loss comparison concerns the difference between two observations on one orbit.

As a separate algebra check, use the unit phases \(u+iv=(1+it)/(1-it)\) with \(t=j/7\), \(-20\le j\le20\). For the two amplitudes \(10^{-2},10^{-3}\) and two real shift coefficients \(2/3,-2/5\), all 164 rational cases retain a nonzero constant carrier offset. Adding the remainder \(\varepsilon^2(u-1+iv)\) leaves a difference in losses of at most \(4\varepsilon^4\). This finite check isolates the subtraction. The uniform estimate is in the proof after (5.16).

## Analytic checks

| Check | Derivation and failure avoided |
|---|---|
| Resonant order | The linear equation for \(S\) cancels the complete order-\(\varepsilon\) field in the moving Hamiltonian. The first line at \(2\omega\) is quadratic. The separatrix calculation uses a potential excursion \(4\varepsilon^2|q|\). |
| Exact lift vs adjoint range | Theorem 4 first solves the constrained projection with the pure lift. In (2.3) the negative half has weight of order \((\ell_*-t)^{3/2}\). Equation (2.4) gives the bounds on the derivatives of \(q\). In the reverse Abel integral the factor \(-2\sqrt z/\rho(z)\) compensates for the forward \(-1/(2\pi\sqrt z)\) and the substitution \(u=t^2\). Reflection at zero is needed for the bounded multiplier. |
| Circular limit | The numerator of (3.5) vanishes on the diagonal. Differentiating \(\Omega_E\) may cost \(1/(b-a)\). In the mode density the gap solution supplies \(DS=O(b-a)\). In (6.4) use the squared sine estimate and the turn volume factor. |
| Regularity of the shifted family | The Newton integral gains two derivatives from density to field. The isotropic inverse preserves the resulting interior norm. The order-four period identity (2.6) avoids a third derivative of the period. The auxiliary high norm in the Schauder proof is allowed to depend on both widths. |
| Sign and source | Subtract the regular and odd slice factors before taking norms. The large real part in \(1-K_z\) is positive, and the source contains the same factor with opposite sign. The scalar error in (3.9) multiplies the whole dressed trace. Changing just the operator would leave the wrong limiting field. |
| Finite resolution | The comparison is integrated on the upper line, with poles of width \(1/H\). Remove the cutoff only after estimating the vector-valued Cauchy transform. The \(L^2\) kernel mass is \(2\pi t\), and the two conjugate harmonics cancel the one-half in the real quadratic energy. |
| Thin core | Equation (4.7) controls the thin part of the relative dual error. The background power costs \(k-1>0\). The remaining variation away from the core is estimated by \(1/|y|\) and the geometric error. An initial lower bound of order \(-C(M^2+A^2)\) alone would be insufficient. The proof uses the polar at \(b\), giving the completed field square and an error of order \(g^{-2\beta}A^2\). |
| Nonlinear evolution | The fixed-\(J\) primitive (5.9) differentiates only the lower endpoint, time factor and numerator. The absolute velocity estimate survives composition with the canonical map. Test the order-\(\varepsilon\) field terms with \(Z-wb\). A bound by \(\varepsilon M^2\) alone loses the coefficient at bounce. The launch contour is raised on its flat central interval before Gronwall. |
| Uniform lower bound | Equations (6.4)–(6.6) use the average of the reciprocal over the height segment. For a segment of length \(d_1\ge |y|/2\), the interval \([-3d_1,3d_1]\) suffices. Two localized tests recover the two required trace pairings. This avoids multiplying an error in changing stars by an unbounded logarithm. The first hitting argument estimates a maximum, never a monotonicity statement. |
| Bounce comparison | The early threshold and the growing-horizon threshold use the pre-bounce pure law. The pure upper passage bound for a small fixed multiple of \(\varepsilon^3\) also uses the maximum bound with zero perturbation. Only the pointwise slow-time ratio (7.2) invokes the separate autonomous comparison in 18A. |
| Slope and exit | The factor \(-\Omega_E\) cancels the change of variables in (7.8). A single integration by parts incurs \(r^{-3/2}\) in kernel norm. At the limiting radius, (7.9) is essential. For (7.10), the integral in width of the change in the entrance indicator is bounded by the displacement error. The slice limit retains both edges and divides by the full width. |
| Limit order | Claims (1.6)–(1.9) are uniform absolute estimates, endpoint asymptotics and a first-passage comparison respectively. The threshold in (1.9) is \(o(\varepsilon^2)\). Neither a full damping-time extension nor permanent core destruction is claimed. |

## Reproducible finite checks

Run `sh verify/reproduce.sh --with-inputs` at the package root. The 24 original sibling paths in [INPUTS.sha256](INPUTS.sha256) are read only. The runner needs Python 3, pdfLaTeX and Poppler (including pdffonts). It writes temporary files only under this root. Each of the two independent three-pass builds must match [paper/main.pdf](../paper/main.pdf) byte for byte. The closed manifest covers 22 entries, including the local receipt with 21 evidence hashes.

* [Exact arithmetic](../diagnostics/exact.py) uses rational beta moments in both directions, an indefinite compressed matrix solved in real and imaginary components, the period multiplier differences, the width exponents, translated intervals, the attractive field square and adjoint test signs. The [log](../diagnostics/exact.log) records 250 checks with 163 rejected paired controls. During development the first diagonal test caught the use of a half-integer beta weight where the differentiated monomial has integer power. The final test integrates that polynomial against the remaining square-root weight by a finite binomial sum.
* [Numerics](../diagnostics/numerical.py) compare inverse frequency integration to the causal time integral, vary the rounding at two logarithmic scales, integrate a displaced pole, evolve a scalar continuum by its memory kernel and recompute the energy by phase quadrature. A separatrix and a translated interval supply independent scale tests. Direct differentiation and the dual integral agree for three pole widths. A separate boundary calculation inverts two functions of detuning at each angle and compares the exit fraction with the angular integral. The [log](../diagnostics/numerical.log) records 41 checks with 34 rejected paired controls. A coarse grid misses the narrow off-axis peak. The final diagnostic integrates on the flat shoulder around that peak with the exact complex logarithm on each half-plane, and uses Simpson quadrature outside. The continuum is a separate rank-one example with discontinuous shoulders, no numerical Lane–Emden claim.
* [Replay](reproduce.sh) runs serially offline. It checks the exact local file set, rejects symlinks and duplicate rows, checks the archived evidence and manifest before and after, and optionally hashes all 24 read-only inputs including the full contract. Both Markdown records and the manuscript source contain the exact third line once each. Two fresh three-pass builds each stabilize the auxiliary file. The final logs have zero warnings, missing characters or bad boxes. Each of the 34 pages is text-checked and rasterized. Type 3 fonts are rejected. The package also compares the five reported table rows to the recomputed log and checks the order and numbering of the ten statement labels. See the [build record](build.log).
* The receipt is local, unfiled and pending. The scope identifier and revision are historical placeholders for an isolated packet. No shared records were updated. No independent review of the v3 PDF or submission approval is implied.
