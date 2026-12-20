# Periodic shell rigidity through transported levels, v2

**Rung 7 remains OPEN.** This is a partial analytic result on the fixed-period exterior box. It neither settles the unrestricted bare-\(C^1\) periodic dichotomy nor constructs an exact nonstationary \(C^1\)-small shell. The v2 manuscript is pending independent review.

[Paper](paper/main.pdf) · [TeX](paper/main.tex) · [Proof checks](verify/AUDIT.md) · [Reentry notes](HANDOFF.md) · [v1 report](../independent_audit_c1_rigidity_transport_20261218/REVIEW_C1_RIGIDITY_TRANSPORT.md)

## v1 to v2 findings

The report on v1 found 0 F, 0 SG, 1 LRG, 0 FS and 4 ES. The table records the author's repairs. No new independent verdict is claimed. All eight results and 52 equations retain their numbers.

| Finding in v1 | Change in v2 | Where to check |
|---|---|---|
| B-1, LRG, signed estimate | Derived the fold convolution norms and weak derivatives, the shift at fixed inner turn including the collar, the translated peak sum, and each transferred term before and after dyadic summation. | Appendix A, pp. 32–36, especially (A.1), (A.2) and the proof of (2.2) |
| B-1, LRG, pole comparison | Specified the mixed sum norm and cutoff removal. Transferred the bracket in radial area, proved the momentum interpolation bound and treated the two slope scales including the endpoints and the order of limits. | §8.4, pp. 20–23, (8.8)–(8.9) |
| B-2, ES, external inputs | Made the two-transition application conditional on [Int], including Proposition 8. Derived the regular-annulus identities directly and identified the external prescribed-density comparison. | §§1.2, 8.5, 9 and 12 |
| B-3, ES, geometric exclusion | Added the power-law width hypothesis at one time section. | Abstract and Corollary 3 |
| B-4, ES, location of critical points | Stated the plateau and vacuum cases immediately after the theorem. | Theorem 1 and §12 |
| B-5, ES, attribution | Both uses point to the proof in Appendix A. Its opening lists [Gap] and [Int] together. | §§1, 2.1 and Appendix A |
| N-1 and N-2, diagnostic notes | Documented private scratch and optional input checks. Replaced the slope identity with finite differences of the return, added a nonquadratic chord test and used a discrete Kepler field mode. Added diagnostics for the two expanded proofs. | [Audit notes](verify/AUDIT.md) |

[Gap] and [Int] denote references 3 and 4 in the paper. The independent report applies to the first edition only. Its digest and the entire original package are pinned in [the input manifest](verify/INPUTS.sha256).

The problem is spherical attractive Vlasov–Poisson in a fixed exterior box about a stationary positive mass. All smallness statements are at fixed period. Spatial \(C^1\) includes the vacuum extension. All proofs are analytic.

## What is established in the draft

| Result | Scope | Conclusion |
|---|---|---|
| Theorem 1 and Corollary 3 | Every small nonstationary classical candidate, at any force amplitude | A resonance carrying positive signed response from its own field has at least two nearby genuine radial critical periodic points. A uniform power-law width bound on the active radial critical boundary at one time section suffices for exclusion. |
| Theorem 8 | Same unrestricted candidates | A necessary logarithmic integral involves the angular-momentum derivative of the mean law at fixed radial action. A common Dini modulus in that direction suffices for exclusion. There is no modulus condition on the action derivative. An ordered annular version uses the transported area law. |
| Theorem 2, §§3–6 | Selected smooth single-transition equilibria for every sufficiently large integer \(m\) | The first additional positive resonance is exactly \((m,m+1)\) at inner detuning \(w=m^{-2}\). The linear mode is genuine. The forced harmonic at order \(m+1\) fails its trace after the field is determined by Poisson. |
| Theorem 2(i), §§7–8 | Exact \(C^1\) annular rearrangements near any one of those equilibria | Local stationarity with no uniform edge modulus and no branch differentiability assumption. The two-transition application assumes [Int], including Proposition 8. |
| Theorem 7, §9 | For Theorem 2, or the two-transition case assuming [Int, Proposition 8], varying ordered level areas with a convergent \(C^1\) action law and uniform bounds on sufficiently many **pure** \(L\)-derivatives at fixed action | Local stationarity. The action slope may have genuinely non-Dini edges. An explicit inverse-logarithmic example is given. |
| Theorem 2(ii), §10 | Nearby exact solutions with a given uniform high derivative bound | Local stationarity without a rearrangement or tube-support assumption. The sufficient joint derivative index \(10^6(m+2)^4\) is deliberately large. No sharp regularity claim is made. |

The first result uses the radial gradient at **fixed momentum**. It does not prove that a periodic point must be hyperbolic. Regular fixed arcs are continued using a derivative in the momentum parameter, then ruled out over one full revolution by a nonzero work coefficient. A critical point may have trace two and may be in vacuum.

## What was selected in the construction

The single energy transition has strictly negative slope throughout one connected interval at every interior momentum of a single bump. A localized smooth variation inside the original layer and a weak overlapping continuation of the slope are allowed. A near-unit frequency is tuned and the units rescaled to a common physical period. The variation argument does not evaluate the trace for every preassigned cutoff. The order of limits first fixes \(m\), then localizes the variation, then makes the continuation sufficiently weak. All resulting populations gravitate.

The ratio \(m=w^{-1/2}\) is exact in the construction. No estimate on the size of the excluded neighborhood uniform in \(m\) is obtained. Local exclusion around the selected equilibria therefore does not furnish a neighborhood of the zero shell.

## Remaining obstruction

A general small shell may concentrate its active critical boundary near a rational frequency, with non-Dini variation transverse to it. Its intermediate levels need not be ordered essential circles everywhere. A trace nonzero after varying a law need not be nonzero at that law. With freely changing rough level areas there is no bound here on the mean mass and the reflected derivative term at the order needed to exclude such a solution. These are gaps in the universal argument, with no demonstrated dynamical counterexample.

## Reproduction

Run `sh verify/reproduce.sh --with-inputs` from this directory for the full serial offline replay. It checks the package inventory and the 18 read-only input hashes before and after, verifies the seven evidence hashes of the unfiled [local receipt](milestone.json), runs ten diagnostics and 33 designated failure cases, and compares the three-pass build of the 36-page PDF byte for byte. It also checks result and equation numbering and rejects final TeX warnings and bad boxes. Omitting the flag skips only the sibling hash checks. These tests do not establish the analytic conclusions.
