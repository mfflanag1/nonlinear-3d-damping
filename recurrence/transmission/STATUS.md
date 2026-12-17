# Angular momentum transmission and low frequencies near a stellar diameter

13 December 2026 · [Paper](paper/main.pdf) · [Source](paper/main.tex) · [Checks](verify/AUDIT.md) · [Next steps](HANDOFF.md)

**The XXII transfer has a written proof in this draft.** Read Theorems 1 and 2 with J = 1 in place of lines 463–479 of [XXII](../square/paper/main.tex), then use §8 for the primitive needed there. The pinned paper and independent report are unchanged. The new manuscript has not had independent review.

| Result | Assumptions and conclusion |
| --- | --- |
| Theorem 2 | Uniform prescribed incoming phase law, compact negative past collar, two-sided exponential force bound (1) and local strong future phase visits give exact transmission of energy and angular momentum magnitude near diameters. Sequences and phase limits may differ by band. |
| Theorem 1 | For imposed Hamiltonian perturbations with (1), the integrated angular momentum defect (2) suffices for vanishing of even nonspherical coefficients and squared force in shrinking bands. The strip width J may shrink with δ/J → 0. The tested physical frequencies and band widths must be o(J). |
| §8 | With exact transmission of both actions the outward primitive has vanishing integrated square in the iterated limit (25). |
| Proposition 5 | Assuming the XXV phase and work inputs, absence of zero-frequency force power gives the strict phase gain at B ≤ Kδ² without requiring B/δ² → 0. This assertion has additional inputs beyond Theorems 1 and 2. |
| §10 | For small total impulse and memberwise finite second moments, a determinant on two actions tests all reversing axes. A coherent pulse carrying almost all past impulse on an interval of length T with T times the impulse tending to zero forces a long delay before a possible crossing. Under (V), a single isolated two-sided pulse in this regime has no nonzero normalized smooth low-frequency test in the even nonspherical projection. |

The pulse tests use the weighted derivative as well as the force in the impulse. The delay result needs a coefficient bounded away from zero after normalization. The isolated-pulse conclusion assumes strong local visits. Neither resolves order-one deflection, a general return, a recurrent confined trajectory, or convergence for an open class. Rung 7 remains open.

Run `sh verify/reproduce.sh` from this directory. The combined pending milestone is in [circular_return](../circular_return/milestone.json). No publication or registry change was made.
