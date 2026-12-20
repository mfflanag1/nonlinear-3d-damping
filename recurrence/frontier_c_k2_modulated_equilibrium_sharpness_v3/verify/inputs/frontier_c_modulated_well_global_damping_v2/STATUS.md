# Frontier C 15A v2 · Instantaneous stellar equilibria

19 December 2026 · Analytic research draft · Independent review of v2 pending · **Rung 7 OPEN**

[Paper](paper/main.pdf) · [Main source](paper/main.tex) · [Power interval](paper/packet.tex) · [Proof guide](HANDOFF.md) · [Audit](verify/AUDIT.md)

## Decision

There is a direct extension beyond \(c/\delta\) at \(k=2\). The full leading class of the spherical cutoff paper reaches \(c\delta^{-1}\log(1/\delta)\). A separate oscillatory family reaches \(\delta^{-4/3}\). Both constructions specify the initial data without a backward solve. In both results every support label stays in a single compact phase box through the stated horizon.

**Global damping and C-POS-HIGH remain open.** The instantaneous well exists, has controlled variation and identifies a candidate limit if an integrable residual force bound holds. We have no such bound on every stopped interval for a fixed open launch class.

## Changes since the reviewed draft

The [v1 audit](../independent_audit_frontier_c_15a_modulated_well_20261219/REVIEW_FRONTIER_C_15A_MODULATED_WELL.md) identified four items. In [Lemma 8](paper/main.pdf#page=11), (3.12) now controls the local time \(L^2\) norm of \(\dot B_0\) for both source terms. In [(4.1)](paper/main.pdf#page=8), Cauchy–Schwarz gives \(\sqrt S\,X_\omega\) on the prefix. Both estimates retain strict power margins. The [homology argument](paper/main.pdf#page=18) has its own heading covering Theorems 1 and 10. Sections 3 and 6 explain which symbols change meaning.

All 12 numbered statements and their hypotheses are unchanged. The [author checks](verify/AUDIT.md) document the repairs, 54 paired diagnostics and ten replayable controls. They give no effective smallness threshold for \(\delta\).

## Scope and inputs

Fix one pure compact isotropic star \(f_*=\varphi(E)=a_*(e_c-E)_+^2\) in the three-dimensional spherical gravitational equation. The comparison uses the transported defining energy \(f=\varphi(\mathcal E)\). All neighborhoods below are relative to the fixed mass surface in the indicated spherical defining-energy space, with fixed support margins. No conclusion about openness in the entire phase \(C^1\) space is intended.

- (R) excludes nonzero real-frequency spherical generator modes on the occupied band in \(L^2(p^{-1}dz)\), \(p=-\varphi'(E)\). The analytic causal and free estimates are imported as specified on pages 1–2 and 6–7.
- The fixed-direction result and the visible probe also use the earlier paired and central period signs, bottom-edge form bound and conditional smooth linear theorem. The direct proof uses the cutoff paper's initial \(c_0/\delta\) estimate.
- The static gap is separate from (R). The local well construction and its conditional global implication do not need the dynamic exclusion.
- All earlier research results remain provisional. The new proofs use no numerical estimates. This package does not validate a spectral certificate.

## Forward estimates

Write \(\|V\|_{\mathcal F}=\|r V'\|_{L^2(dr)}+\|V'\|_\infty\). This controls both requested spatial force norms.

| Launch | Time | Bound on that interval |
|---|---|---|
| [Theorem 1](paper/main.pdf#page=2). Annular mean-zero \(H=h(\mathcal I)\) of \(H^{13}\) size at most \(\delta\), \(\mathcal E(0)=E-H+u\), \(\|u\|_{W^{3,\infty}}\le\delta^2\) | \(c\delta^{-1}\log(1/\delta)\) | \(\|U_f-U_*\|_{\mathcal F}+\|U_f-P\|_{\mathcal F}\le C\delta(1+t)^{-17/25}\) |
| [Theorem 10](paper/main.pdf#page=14). Oscillatory packet of height \(d=\delta^{5/4}\), phase \(C^1\) size comparable to \(\delta\), error less than \(\rho=\delta^{20}\) | \(\delta^{-4/3}\) | \(\|U_f-U_*\|_{\mathcal F}\le C\delta^{12}\le C'd(1+t)^{-3}\) under (R) |
| Same packet with visible perturbation \(\rho p H_1\), error less than \(\rho^2\) | \(\delta^{-4/3}\) | \(\|U_f-U_*-\rho L_1\|_{\mathcal F}\le C\rho\delta^{1/24}\) and \(\|U_f-U_*\|_{\mathcal F}\le C'\rho(1+t)^{-1/32}\) |

In the last row the initial force has size comparable to \(\rho\) for a suitable probe. The principal packet has very small free field. Its angular momentum frequency varies with \(\delta\), and the tolerances are thin. The power interval exceeds even the inverse packet height. It gives no power gain for an arbitrary fixed leading direction. A mass-preserving scaling transfers both examples to a homologous comparison star with an order-\(\delta\) static displacement.

## Modulation and the missing estimate

[Proposition 3](paper/main.pdf#page=4) constructs the unique nearby solution of \(P=U_{\Pi_P f}\). Its stationary distribution \(\Pi_P f\) has the instantaneous action law of \(f\) in that well. The residual \(f-\Pi_P f\) has zero orbital mean there. In Theorem 1 the initial displacement and total variation in field energy norm are \(O(\delta^2)\). The static coordinate \(B_0\) used in the proof tracks \(P-U_*\) to \(O(\delta^3)\) in that norm.

[Corollary 4](paper/main.pdf#page=5) would give all-time confinement and an equilibrium determined by the limiting label actions if, before contact or height exit, one proved \(\|U_f-P\|_{\mathcal F}\le C\delta(1+t)^{-\beta}\) for some \(\beta>1\). The resulting force bound to the limit would be
\[
 C'\big[\delta(1+t)^{-\beta}+\delta^2(1+t)^{1-\beta}\big].
\]
This identifies the weak limit of the projected laws under the hypothesis. It makes no assertion of phase convergence for the unaveraged solution.

[Section 7](paper/main.pdf#page=18) retains the lag times the derivative of the orbital clock acting on the dynamic force. [Proposition 12](paper/main.pdf#page=19) isolates linear growth in the lag for two independent localized field tests, even after removing the mean. The self-consistent sum may have further cancellation. This calculation does not establish a physical instability.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment |
|---|---|
| 1. Isolated classical equation | Spherical dynamics in three spatial dimensions, zero external mass. |
| 2. Pure reference | One fixed star at \(k=2\). |
| 3. Mass and drift | Exact mass constraint and both vector moments zero. |
| 4. Launch topology | Phase \(C^1\) error tends to zero. |
| 5. Positivity | Connected positivity follows from the small defining-energy perturbation and transversality. |
| 6. Common box | Uniform for the indicated finite intervals. The entire future remains open. |
| 7. Forward decision | No established convergence on an open class or infinite pair of late sequences on a single orbit. |

Run `sh verify/reproduce.sh --with-inputs` from this directory. The [manifest](PACKAGE.sha256) covers the distributed files. The [receipt](milestone.json) is local and unfiled.
