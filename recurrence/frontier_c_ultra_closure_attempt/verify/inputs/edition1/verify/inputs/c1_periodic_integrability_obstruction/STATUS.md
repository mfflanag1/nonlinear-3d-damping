# Periodic exterior shells and radial integrability

**Partial analytic resolution, 18 December 2026. The universal bare \(C^1\) dichotomy remains open.** No exact nonstationary self-gravitating \(C^1\)-small shell has been constructed here. No universal exclusion is claimed. This is an internally checked research draft, pending independent mathematical review.

All conclusions concern a fixed period, a fixed exterior box, and a positive static central mass. The size is the physical \(C^1_{x,v}\) norm of the shell including its zero extension. The linear mode, the nonlinear obstruction, and the prescribed-field example have different hypotheses.

## Results in the manuscript

| Result | Conclusion | Scope |
|---|---|---|
| Theorem 3 and Corollary 4, §2.3 | The positive signed response must concentrate near failure of strict radial energy slope. A uniform one-sided Dini test only near this set gives rigidity. | All force amplitudes. The signed estimate is proved in Appendix A. |
| Corollary 5, §2.4 | Rigidity without a derivative modulus if the active critical set has polynomially controlled transverse width. At the exponential force scale this set must track a rational frequency within exponentially small distance over a positive length of inner turning labels. | The critical set includes all labels with a zero of the fixed-angle energy derivative at any phase. It can have interior. The width hypothesis is additional. |
| Theorem 1, §§2–3 | Near the same resonance, a small exact shell requires slope zeros near the center and open families of regular essential invariant circles on many detuning scales. Equations (3.1)–(3.2) hold at every rational rotation in these bands. | For this band count, \(a_F\ge e^{-B_0/\varepsilon}\) along a small sequence. The circles need not cross the center. |
| Theorem 2(i) and Proposition 8, §§4–5 | A family of arbitrarily small smooth equilibria has an exact fundamental linear mode. Its self-consistent quadratic field violates the trace at \(m=1,n=2\). | Two deliberately placed energy transitions at the same momenta. Both enter the Poisson equation. |
| Theorem 2(ii)–(iii), §§6–9 | For exact periodic perturbations confined as in (1.4), \(a_F\le e^{-c_w/\delta}\) if nonstationary, where \(\delta\) is distance to the fixed equilibrium. With the uniform slope condition (1.5) near band edges there is local stationarity at all amplitudes. | No differentiable branch assumption. Constants may degenerate with the equilibrium width \(w\). Condition (1.5) allows non-Dini variations inside regular bands. |
| Proposition 12, §10 | Positive compact prescribed density of constant shell mass, static central star, nonstatic force, transported smooth test population and complete twist foliation coexist. The density mismatch is explicit. | The test population supplies only part of the density. The remaining source has no transport law in this construction. |

## What prevents a full conclusion

A radial periodic point at period \(q\) must be tested with the derivative of the **iterate** \(P_{t,L}^q\). The matrix condition concerns \(\nabla_{r,p}S\) at fixed \(L\). A nonzero angular momentum derivative alone is insufficient. Even regular essential annuli can surround a nearly flat resonant layer. The first transition in §4.2 shows that positivity and stationarity permit exponentially aligned edges. The second transition in §5 supplies a resonance that arbitrary shells can avoid.

The single-transition approximate profiles of the preceding project remain consistent with the new results. They do not solve the full nonlinear periodic problem. The package does not establish a sharp modulus threshold, a lower amplitude bound for exact solutions, or an extension to connected stars.

## Verification

The draft uses analytic arguments throughout. The seven serial diagnostics and 22 deliberately altered controls have no role in the proof. Run `sh verify/reproduce.sh` from this directory for an inventory check, the diagnostic suite, a fresh three-pass typeset, the final warning check and byte comparison. See [the audit](verify/AUDIT.md) for the main mathematical checks. The local receipt is unfiled. No release or submission is implied.
