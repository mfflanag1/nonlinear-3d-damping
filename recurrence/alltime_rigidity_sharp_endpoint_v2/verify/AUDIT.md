# Verification notes · Release #31 v2

18 December 2026 · Local analytic checks · Independent v2 assessment pending

[Paper](../paper/main.pdf) · [Findings by source line](../DIFF_V1_TO_V2.md) · [Exact checks](analytic.py) · [Recorded output](analytic.log) · [Build checks](guard.py) · [Replay](reproduce.sh)

The independent report on v1 recorded 0 F, 0 SG, 1 LRG, 0 FS and 5 ES. The author’s v2 assessment leaves none of the reported issues open. The computations below check exact identities, signs, powers and preservation of the statements. The proofs of regularity, compactness, transport and the nonlinear estimates are in the manuscript. No independent v2 certification or formal proof is claimed.

## Local proof review

**Period through the circle.** The measure in the period formula contains \(\partial_v\iota\) for the inverse \(y=\iota(v,z)\). A \(C^{1,\beta}\) inverse alone leaves only \(C^\beta\) control of that integrand. Write \(F=P''\) and \(M=\int_0^1(1-s)F(z+sx)\,ds\). At fixed \(x,z\) the product rules for \(s(1-s)F(z+sx)\) and \((1-s)F(z+sx)\) give

\[
 xM_x=-\int_0^1(1-2s)F(z+sx)\,ds,\qquad
 xM_z=\int_0^1 F(z+sx)\,ds-F(z).
\]

Both right sides are \(C^{1,\beta}\) jointly, with no division by \(x\). Thus \(xM\) and \(x\sqrt M\) are \(C^{2,\beta}\). The \(x\) derivative of the latter is \(\int_0^1 F(z+sx)\,ds/(2\sqrt M)\), uniformly positive. The parameterized inverse has the required two derivatives. Reflection of the angular integral gives evenness in \(R\). At \(R=0\) the period reduces to \(2\pi/\sqrt{P''(z)}\). Uniform convergence of normalized averages identifies any compact \(C^2\) subsequential limit of the mass map.

**Ordered response.** For a pair \(s<t\) the first dyadic split separating the points determines a unique rectangle up to null boundaries. The sum of rectangle areas at generation \(\nu\) is \(T^2/2^{\nu+2}\). At fixed generation disjoint output supports and disjoint input intervals give the squared bound. At short scales the operator costs decrease by \(2^{-1/2}\) per generation. The mean mass term uses the separate projected-indicator argument. This reasoning does not bound a differentiated second iterate.

**Vacuum corner.** In (7.3), \(w\lesssim b_e(a)-a-x\). At \(k=3/2\) the inner integral without the weight is bounded by \((\pi/2)s^{-1/2}\). The comparison in §7.2 gives quadratic contact \(s\asymp(c_e-a)^2\) at a resonant circle and \(b_e-a\lesssim c_e-a\). Retaining the weight therefore gives a bounded inner cost. A countercheck sets \(s=L^2\), \(d_e=L\) and \(0<L<1\). Without the weight, restricting to \(0<x<s\) gives at least \(1/(6L)\), which diverges on integration over \(L\) near zero. The exact comparison moment is \(319/315\) and strict decrease gives \(u_c<315/319\). The \(k=2\) argument uses the Abel coefficient \(63/256\). At \(k>2\) the squared quotient costs at most a fixed multiple of \(C^{k-2}/(k-2)\). The restriction \(k<7/2\) of the background family remains in force.

**Density and cutoff.** The energy strip estimate controls the pushforward of bounded velocity volume by Lebesgue measure in energy. Mollification thus passes through the Hessian term with an \(L^1\) second derivative, even for \(1<k<2\). For the fixed boundary at \(k=2\), a short flow and its inverse preserve null sets locally. Continuity of the second flow derivative and the gradient makes the additive Hessian term continuous. A uniformly invertible congruence preserves the gap in limiting essential oscillations.

**Half-plane.** Apply Cauchy–Schwarz to a single input to obtain the tail \(O(L^{1/2-\sigma})\). Fix \(L\) before the chart, harmonic and angular truncations. The phase error is controlled by \(|m|L\sup_\tau\|\Omega_\tau-\Omega_0\|_\infty\). Continuous finite-delay Hilbert–Schmidt approximations admit operator-valued step approximations. On \(\Re z\ge0\) the scalar transform of a step on \([u,v]\) extends through zero with value \(v-u\) and decays at most as \(2/|z|\). The integrated approximation error controls the supremum norm on this half-plane. The paired sign in (9.1) and the static \(3/4\) estimate address injectivity. The spectral premise is needed for the nonzero imaginary boundary.

## Exact verification

| [analytic.py](analytic.py) lines | Checks | Coverage |
|---|---:|---|
| 31–79 | 23 | Both integration-by-parts identities for arbitrary symbolic \(F\), boundary terms, Taylor remainder, integrated cubic test, inverse and period identities |
| 80–118 | 20 | Label Jacobian, measure, two-sign jump, exponent threshold, log budget, chirp and interpolation powers |
| 119–130 | 7 | Crossing parity, parity-breaking control, dyadic area, tail ratio and Dini logarithm |
| 131–156 | 15 | Weighted corner, unweighted divergence, logarithmic and \(k>2\) integrals, Abel term |
| 157–205 | 24 | Exact \(319/315\), reciprocal, comparison identity, central series, resultant, branch signs, rational endpoint bounds |
| 206–243 | 16 | Smooth chain rule before passage to weak limits, strip exponents, Hessian congruence, transversality and radial powers |
| 244–273 | 18 | Delay tail, phase error, step transform, mode pair, Picone identity, cusp coefficient and harmonic core |
| **Total** | **123** | Exact comparisons and counterchecks |

## Dependencies

The following read-only sources are identified relative to `recurrence/`. The replay is self-contained and uses no source outside the package.

| Source | SHA-256 | Role |
|---|---|---|
| `alltime_shell_rigidity/paper/main.tex` | `038a4be88ff61c16b05516cafc2719f3712dad1d26651cbcf94743d2fea21e65` | Original Release #30 [AS], §§3, 6, (6.1), Proposition 7 and related chart estimates |
| `independent_audit_alltime_shell_and_recurrence_20261218/REVIEW_ALLTIME_SHELL.md` | `0b4e84b8dfd747b2f3f7a4f3b72ca6f8a137d4905c611fec65a5d5edd4868fd5` | Cross-model review of [AS]. Its two local requests concern the point-mass buffer and Lemma 8. |
| `radial_embedded_exclusion/paper/main.tex` | `e729397a4ebc50642ae3e4e8eb7745f3858f0276d177026435d7026b8c25c380` | [RE] convention and comparison identity. The computer-assisted exclusion remains a separate premise. |
| `general_k_analytic_stability/paper/main.tex` | `48b974f2fce21c158716d861200c679bb1af5eae508b64ac094e749a3e973f4c` | [GK] units and occupied-space convention |
| `fable_phase3/paper/main.tex` | `e466a83aac900f226da0661b32bc1b920be2d119824203cf167499b01423db2a` | [P3] Proposition 11 harmonic-core construction |

The quoted master estimate (8.6) combines [AS] (3.7) and (6.3), with harmonic tails from (3.6). The comparable and radial factors use (6.8)–(6.14). The new cutoff proof changes \(\sqrt\eta\) to \(\eta^\theta\) in the upper term. It chooses \(\lambda>5/12\) just below \(1/2\) and \(\sigma>1/2\) with \(\sigma-\lambda<\theta/12\). No exponent from a different theorem is substituted here.

## Replay and preservation

Run `sh verify/reproduce.sh` from the package root. Set `PYTHON` if needed to select an installed interpreter with SymPy. This build used Python 3.10.14, SymPy 1.14.0, pdfTeX 1.40.29 from TeX Live 2026 and Poppler 26.02.0. The shell limits common thread pools before import, runs each process in sequence and keeps scratch and cache paths under the package. The four numerical v1 diagnostics were left in the original directory and were not run.

The unmodified source in the isolated copy first rebuilt to the original PDF bytes. The [guard](guard.py) uses fingerprints from its exact theorem-like environments and its numbered math blocks, joined in order with one linefeed. There are 15 result statements and 29 unchanged numbered math environments carrying 32 equation numbers. Equation (7.3) has its own new fingerprint. The compiled list of 58 label-number pairs matches v1, and the four original citation numbers remain unchanged. These comparisons cover statements and displays, while the [line map](../DIFF_V1_TO_V2.md) describes the proof revisions.

The driver compares the exact log, runs three pdfLaTeX passes with shell escape disabled and inspects the final log. The scan includes lowercase pdfTeX destination warnings and excludes the informational `infwarerr` package banner. Extracted text verifies all equation numbers on the expected pages. The 23 pages were also rendered for visual inspection. The replay requires byte equality with the stored PDF, checks the full manifest and evidence hashes before and after the run, and cleans the temporary tree. A different TeX toolchain can produce different PDF bytes.
