# Author audit · 15 December 2026

[Paper](../paper/main.pdf) · [Scope](../STATUS.md) · [Review questions](../HANDOFF.md) · [Inputs](../DEPENDENCIES.md) · [Run checks](reproduce.sh)

This is an internal proof audit. No independent review, global existence simulation, interval certificate, priority claim or submission decision is implied. The analytical statements are in the manuscript. The checks below can detect particular errors and cannot establish the nonlinear asymptotic theorem.

## Proof checkpoints

* The signed field convention gives \(V_b'=b\), \(J=\partial_t F\), \(\partial_t U=-V_J\), and \(\mathsf L=-\mathsf C\mathcal D\). The actual transport derivative of the equilibrium law evaluated at the instantaneous potential is \(P_{U_s}V_{J(s)}\). These fix the sign in (33).
* At the two observation times use the flow property before replacing either test by its stellar version. The displaced weights \(P_{U_s}\) need a common negative margin on the finite measurement intervals, including unoccupied probes. The crossing argument works in either time direction. For the separate all-time estimates only speeds must be bounded.
* Derivatives of the polynomial in the moving test cost a constant depending on train length at the initial and terminal times. This loss is killed at the first limit. Inside the material integral the polynomial depends only on the height variable and angular momentum. The integrated error there has a common constant. Taking absolute values before summing the train would ruin this estimate.
* In the translated limit only fixed tests are used before density. The adjoint transfers a time polynomial to the same polynomial of free translations applied to a fixed vector. The time inverse is applied after a high-frequency projection, on the line. The proof never puts the entire translated field into time \(L^2\).
* The upper estimate restarts at an arbitrary time. The same original input is carried to each later window, and the replacement of its weight costs a phase \(L^1\) error. The energy-label comparison follows from transport and the two endpoint \(L^2\) bounds. Escaping matter is paid for by the exterior convex penalty. The vector-valued proof of (45) takes the input supremum before integration. It fixes the terminal field.
* A change of observation horizon depending on the prescribed divergent weight is allowed in Corollary 7. No one choice is asserted to work for all divergent weights simultaneously. The polynomial train does give simultaneous unweighted divergence for all fixed \(p<2\) in the stated range.
* The index is fixed throughout. The radial-edge derivative is at fixed energy, with respect to squared angular momentum, and includes only the radial edge and the neighborhood obtained by continuity. No sign on the entire action domain is used.

## Diagnostics with falsifying controls

| Script and result | Check | Control or limitation |
|---|---|---|
| [signs](signs.py) · [log](signs.log) | Circle norms, time translates, choice of larger energy and weak sequence norm through 2,000 recursion levels using binomial multiplicities. | A changed coefficient destroys complementarity. Unsigned addition loses the circle bound. Equal amplitudes lose the weak norm gain. |
| [height](height.py) · [log](height.log) | Centered differences of an oriented height integral with 64 translates, using periods at fixed angular momentum on four stars. | Freezing to the current orbital energy introduces a spurious slope. Omitting the interior term is detected. |
| [high](high.py) · [log](high.log) | A cyclic linear model with a singular constant mode, projected inverse and translation adjoint. | Reversing translation spoils the pairing. This is a finite model, with no stellar spectral inference. |
| [orbit](orbit.py) · [log](orbit.log) | Direct discrete frequency filtering of the orbital primitive and current, compared with the invariant and doubled-angle terms. | Halving the displacement changes the product by order one on the tested orbits. |
| [visible](visible.py) · [log](visible.log) | Free field projection vs independently integrated current over regular action rectangles. Positive signals and relative agreement within \(2\cdot10^{-11}\) on all four stars. | Undoubled harmonic changes the field by about 40 percent. These small rectangles do not test the whole disk or certify the high-frequency cutoff. |
| [kick](kick.py) · [log](kick.log) | Difference quotient of the dephased response to an imposed impulse versus the field of a translated source. Energy variation uses new turning points. | Reversing the shift fails. This models a pulse, leaving nonlinear realization to the analytical argument. |
| [reset](reset.py) · [log](reset.log) | Work quadrature vs endpoint difference on interior intervals in a prescribed evolving radial potential. | Replacing the moving weight by the stellar one fails. This is a characteristic identity test. |
| [radial](radial.py) · [log](radial.log) | Differentiation on a fixed chord, Abel integral, and a positive-angular-momentum secant with new roots at two energies for six indices from 1.02 to 3.35. | An extra power of the integration variable changes the result. The code uses a central series below radius 0.04 and floating-point tolerances. |
| [barrier](barrier.py) · [log](barrier.log) | Exact identities for both radial differential inequalities, the central expansion and ten Abel monomials. | A wrong damping coefficient and shifted Abel weights are detected. |
| [adjoint](adjoint.py) · [log](adjoint.log) | Time-dependent maximizing input computed by integration on sorted radial cells vs the continuum primitive Gram matrix for a finite collection of kicked orbits. | A single optimizing vector gives a smaller norm. A wrong radial measure disagrees at the level of the time-dependent rows. This is an imposed-kick diagnostic. |

## Corrections during development

1. The first height control used the ratio of errors at two times. The polynomial derivative gives a fixed contribution that can mask the growing term. The final test subtracts the rotated residuals and checks the exact spurious slope with a third time as a check.
2. The first radial computation directly subtracted order-one quantities to test a fourth-order zero near the center and produced tiny false negative values. The solver now uses the central expansion \(G=\nu(40-\nu)r^4/5040+O(r^6)\) there. The independent symbolic test verifies this coefficient. The Abel value is compared with the differentiated chord and a secant, including the vacuum edge.
3. An intermediate transcription of the scalar equation for \(D\) in Lemma 11 used \(\mu-3z/5\) in the damping term. Direct expansion gives \(\mu-z/5\), the version in the paper. The symbolic control includes the old coefficient.
4. The first wrong-measure test requested more than a 10 percent change in an aggregate norm. The change was about 9 percent. The final test compares the erroneous time profile directly against the exact Gram computation, with relative maximum defects above 0.2. The same check gives errors below \(2\cdot10^{-15}\) for the correct measure.
5. A preliminary proof handled only a band-filtered endpoint. The current proof compares the two actual transported stellar heights in phase \(L^2\) and uses a weighted frequency density near the moving vacuum. This gives (34) and (45) without filtering. The former filtered proof is unnecessary.

## Reproduction boundary

Use the strict runner from the paper directory. It recomputes all ten logs under warnings-as-errors, checks the manifest chain before and after, builds three times with shell escape disabled, rejects LaTeX warnings and bad boxes, and compares extracted PDF text. The helpers [star](star.py), [osc](osc.py) and [orb](orb.py) are included. The shared orbital tests use a smooth spline of a stellar potential on the necessary compact interval. The radial-edge test uses the stellar solver directly. All 20 pages were rendered for layout inspection, with selected pages also checked at higher resolution.
