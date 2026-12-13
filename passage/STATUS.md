# Forward XVII · Long passages near a counterrotating star

13 December 2026 · Proposed manuscript proofs with author checks · Independent review pending

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Audit](verify/AUDIT.md) · [Handoff](HANDOFF.md) · [Manifest](verify/SHA256SUMS)

## What changed for Rung 7

The local transition from an incoming orbit to an outgoing orbit can be constructed with the exact conservation constraints. A genuine global return in the opposite direction is subject to additional individual-particle and phase-space restrictions. **A single forward-confined solution with persistent changes of gravitational force of fixed positive size is still missing.** No claim of qualitative damping for all confined data is made either.

The setting is the three-dimensional gravitational Vlasov–Poisson equation without a point mass. At each compact Lane–Emden star with kinetic index \(1<k<7/2\), consider the nearby streaming equilibria \(G(E)+\varepsilon w(E,j)L_3\), with \(j=|x\times v|\), smooth compact interior action weight, and total angular momentum zero. They have exactly the stellar density. All field comparisons allow arbitrary translations and rotations at each observation.

| Result | What it gives | Scope |
|---|---|---|
| Theorem 1 | An exact nonlinear solution follows any chosen incoming and outgoing exponential tails through a visit of duration \(2T\), with \(C^1\) error \(O(e^{-cT})\) on both halves | The midpoint is a Hamiltonian rearrangement of the equilibrium with exactly the same energy, center and momenta. The construction accepts fully three-dimensional tails. The solution varies with \(T\). |
| Equation (5) | For a reversed pair the two endpoint force shapes coincide exactly. The intermediate force stays a fixed positive distance from that endpoint shape at the midpoint for all sufficiently large \(T\). | Particles stay confined throughout the passage. There is no support bound after the passage. A nontrivial application uses the instability in Forward XVI. |
| Proposition 3 | Every nonzero orbit issuing at a fixed fast exponential rate must leave a small neighborhood. A globally small full orbit has a quadratically suppressed projection on the fast subspaces. | The neighborhood depends on the spectral cut. Leaving it may involve derivatives or support. |
| Theorem 4 | One arbitrarily small, all-future confined classical solution has infinitely many late intervals, each containing a growing number of approximate repetitions of two-mode motion. Each period has force-shape diameter asymptotic to \(\sqrt{2}\) times the entire perturbation norm, which is nearly constant during that run. | The run sizes tend to zero more slowly along a subsequence than every exponential. One can still impose any chosen subexponential upper envelope in phase \(C^1\). The normalized shapes escape every strongly compact set, even modulo rotations. |
| Theorem 5 | Any symplectic map identifying two distributions in the indicated class of streaming polytropes must preserve stellar index and scale, radial action, angular momentum magnitude and the size of the streaming weight at each action. | Allows the rotation axis to depend on the actions. Applied to a rapid connection it gives zero net work and zero net change in \(j^2\) separately on each occupied orbit. The passage through the middle can be large. |
| Theorem 7 | In every finite dimension there is a parameter box of equilibria with identical fields, energy, momenta and phase histograms, even with conditional histograms and spin fixed at each stellar energy. The sum of the two phase \(C^1\) visit errors is at least a constant times parameter separation. | Holds for any two times on any classical orbit. No temporal decay, amplitude or uniform confinement hypothesis on that orbit. The coefficient depends on the box. This is a phase-space exclusion. All the target fields coincide. |

## Why these results fit together

The two ends of a long passage can be adjusted independently because smooth interior Hamiltonian variations reach the entire finite-dimensional projection at any fixed nonzero spectral cut. The first variations of energy and axial spin vanish. Four extra directions supply a regular zero of their two quadratic constraints. A two-ended integral equation then produces a classical trajectory, including control at the moving vacuum edge.

In the opposite direction, a sufficiently rapid global connection would identify the two distributions by a single symplectic scattering map. The orbital cycles of the distribution viewed as a Hamiltonian determine the particle actions. For two scalar populations of opposite spin, this forces agreement up to a common sign of the streaming, equivalent to a rotation. For certain families even visits without asymptotics are separated by the actions of periodic trajectories of this auxiliary Hamiltonian.

These arguments allow a return to the same equilibrium. They also allow convergence in force with increasingly fine phase structure. The one-solution result gives strong changes in shape **relative to a shrinking signal**. The two-endpoint result gives a fixed signal **with changing data**.

## Dependencies

The spectral existence and small-frequency input for the nontrivial passage examples and Theorem 4 come from [Forward XVI](../tumbling/STATUS.md), a separate unrefereed project manuscript. The local matching theorem takes the two exponential tails as given. It needs only the stellar flow bounds and the spectral splitting away from the unit circle. The global rigidity and phase separation theorems use orbital geometry and symplectic transport and require no instability claim. None of the arguments uses a numerical certificate or a global apsidal derivative sign. See the audit for precise inputs and limitations.
