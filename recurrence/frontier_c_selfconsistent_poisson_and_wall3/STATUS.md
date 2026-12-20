# Frontier C · Shot 10A

19 December 2026 · [Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Author audit](verify/AUDIT.md) · [Reentry](HANDOFF.md) · [Contract](../angle_time/notes/CONTRACT.md)

**Rung 7 remains OPEN.** This is an analytic draft pending independent proof review. The results concern classical spherical gravitational Vlasov–Poisson with no point mass near the fixed pure compact isotropic star of kinetic index \(1<k<7/2\), including \(3/2\) and \(2\). The examples match mass and have connected positivity and zero center and momentum. We use \(\mathcal E_n=\|(1-K_0*)^n U\|_{\mathcal H}^2\), with \(\|U\|_{\mathcal H}^2=\|\nabla U\|_2^2/(4\pi)\).

## Decisions

| Question | Result in this packet | Limit |
|---|---|---|
| Can the prescribed accelerator train be its own field? | [Equations (4.1)–(4.5) and Theorem 6](paper/main.pdf#page=7) quantify the ordinary current reaction and exclude the fixed compact profile on separated windows, even to small relative root error. | A correction of comparable cost, or profiles losing their low frequency component, remain possible. There is no general self-consistent exponent below \(1/2\) or matching lower example here. |
| Do negative launch energies and phase smallness ensure confinement? | [Proposition 2 and Theorem 3](paper/main.pdf#page=3) give all-time potential control without a future box and a connected escaping family with both initial energies strictly negative everywhere on the support. | The binding margin of the escaping particles tends to zero. Diffusion starting at the fixed stellar cutoff \(e_c=-M/R_*\) is unresolved. |
| Can the future box be certified from a field measurement? | [Theorem 7 and Lemma 8](paper/main.pdf#page=9) use a stopped integral. For \(E_*\le-2a\) initially, small \(\sum_i(\int_i^{i+1}\mathcal E_n)^{1/3}\) gives \(|x|\le M/a,\ |v|\le\sqrt{2(-a-U_*(0))}\) forever. Start measurements at \(n\). | A sufficiently small integral with weight \((1+t)^2\log^b(2+t)\), \(b>2\), suffices. No such smallness is inferred from arbitrary \(C^1\) launches. |
| Is there a uniform quadratic square-cost bound near all nearby equilibria? | [Theorem 9](paper/main.pdf#page=11) gives counterexamples. For each fixed member of an arbitrarily close family, the self-consistent linearized cost is at least \(cT\). Actual nonlinear waves of size \(\varepsilon\) have cost at least \(c\varepsilon^2T\) for \(T_0\le T\le c_0\varepsilon^{-2/5}\), with support control through \(T+n\). | The lower bound at the last horizon is \(c'\varepsilon^{8/5}\). It tends to zero. Infinite nonlinear cost on one launch, a bound based only on distance to the pure star, and confinement beyond the window are undecided. |
| Can the signed grazing test handle moving intervals? | [Lemma 13](paper/main.pdf#page=20) gives \(O_{P,r}(d^{3/2}\log(2/d))\) at strict quadratic contacts for arbitrary motion and coalescence. [Theorem 16 and Corollary 17](paper/main.pdf#page=23) exclude compact normalized first-exit directions at generic fields of a nonconstant continuum, and exclude norm-differentiable absolutely continuous field arcs. | This assumes the harmonic-sweep transfer property on subpassages. Singular continua with no compact directions and invisible laws at a fixed field remain open. |

The projected estimate [Lemma 12](paper/main.pdf#page=17) is important for the nonlinear lower bound. The background is transported by the actual flow. Comparing its orbital projection with that of the equilibrium costs the \(5/8\) power of its rearrangement energy. This closes a finite-window estimate even when the energy law has a plateau. The argument uses no spectral claim about the pure star and no mixed response derivative.

## Relation to the contract

The negative example in Theorem 3 violates future confinement. The oscillatory lower bound uses varying launches on finite windows. Neither supplies a positive absolute force gap modulo rigid motions along two late sequences on one confined orbit. The paper does not prove convergence to an identified equilibrium on a stated open set. A field singleton alone would leave a question about the mean law.

The [Shot 9 paper](../frontier_c_sub_half_passage/paper/main.tex) and [Shot 8 v3 status](../frontier_c_complete_cubic_echo_v3/STATUS.md) are provisional project inputs. The geometry here starts from the explicit transfer assumption (8.5). The critical-union result at the half power does not give that assumption.

## Reproduction

Run `sh verify/reproduce.sh --with-inputs` here. Omitting the flag checks the packet without its five predecessor files. The script checks the [manifest](PACKAGE.sha256), runs 375 exact and 63 numerical comparisons with one false control each, and compares two clean builds against the stored 25-page PDF. The final pass has zero warnings. Numerical tests supply no proof input. The [local milestone](milestone.json) is unfiled. No shared registry or earlier packet was updated.
