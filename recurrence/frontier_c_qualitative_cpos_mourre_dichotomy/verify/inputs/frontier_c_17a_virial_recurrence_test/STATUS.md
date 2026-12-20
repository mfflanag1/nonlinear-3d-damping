# Frontier C 18B · Virial tests for raw stellar echoes

19 December 2026 · Analytic draft at kinetic index two · Independent review pending

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Author checks](verify/AUDIT.md) · [Inputs](verify/INPUTS.sha256)

## Decision

**Rung 7 remains open.** Every confined raw launch with \(q>0\) already passes the necessary infinite 2-variation test of 17A under its linear estimates. The exact moment that forces this growth also counts a static displacement. A second, localized test detects persistent force changes. The draft realizes any prescribed finite sequence of signs relative to the virial level. It leaves the infinite sequence at a fixed positive size on the same orbit undecided.

Here \(U\) is the actual potential, \(A=U-U_*\), \(D_*=\|U_*\|_{\mathcal H}\), \(q=\|A(0)\|_{\mathcal H}\), \(B_q=(D_*^2+2q^2)^{1/2}\) and \(d_q=B_q-D_*\). A raw perturbation has zero mean on every stellar orbit and compact negative stellar energy support. For this class the moment of inertia has second derivative \(V=\|U\|_{\mathcal H}^2-B_q^2\).

## What is proved

| Result | Hypotheses and conclusion |
|---|---|
| [Theorem 1](paper/main.pdf#page=3) | On any interval of length \(H\ge2\) in a fixed box, the moving coordinate of 17A (2.3) obeys \(V_2(C)^2\ge cH(d_q-C_2/H)_+^4\). The proof tests the source against \(-x\cdot v\). A nearby equilibrium outside the raw class has the same order in time and fourth power of its field displacement, with zero two-time force distance. |
| [Theorem 2](paper/main.pdf#page=5) | Under confinement the limiting fitted force diameter is positive exactly when a single fixed dyadic radial cell has a nonvanishing late range of its measured signal. The signal uses increments of \(C\) against a moving test. |
| [Theorem 3](paper/main.pdf#page=5) | At any fixed finite list of sufficiently separated times through \(T\), choose signs independently. One raw launch realizes signed deviations at least \(c_m\delta\) with \(\delta\le \delta_m(1+T)^{-5/2}/\sqrt{\log(2+T)}\) and phase cost \(O_m(\delta(1+T))\). It allows countably many additional packets and \(q>0\). These are timed incoming pulses with a controlled nonlinear error. |
| [Definition 4](paper/main.pdf#page=10) and [Theorem 5](paper/main.pdf#page=11) | In a specified near-stellar class of evolved solutions set \(G=\|(1-\Pi_U)f\|_2\), with instantaneous orbit mean \(\Pi_U\). The integrals of \(G^2,V^2\) and the squared deviations at separated samples are bounded by \(C(G(t_0)^{3/2}+G(t_1)^{3/2})\). |
| [Theorem 9](paper/main.pdf#page=15) | A nonzero small raw perturbation on a fixed regular interior patch obeys \(G\ge c\eta^2\) during each such interval and can stay in that class for at most \(C/\eta\), where \(\eta^2=\int h_0^2/p\) and \(p=-\varphi'(E)\). This can be loss of phase regularity. Particle escape and repeated field peaks do not follow. |
| [Corollary 10](paper/main.pdf#page=18) | On these intervals the squared 2-variation of the virial norm error on arbitrary partitions has the same endpoint bound as in Theorem 5. Total field variation costs at most \(C(\sqrt{G(t_0)}+\sqrt{G(t_1)})\). On a regular half-line the phase law and field would tend to a stationary limit at rate \(O(1/t)\). Theorem 9 excludes that half-line for the indicated nonzero raw packets. |

There is also an upper bound on the original 17A pair \(\mathcal B=(B_0,C)\) over every interval \(I\) in the box,

\[
 V_2(\mathcal B;I)^2 \le C\sup_I\|\mathcal B\|
                  \int_I\|A(t)\|_{\mathcal H}\|\partial_w h(t)\|_\infty\,dt .
\]

Thus a uniform bound on the evolved radial velocity derivative gives at most linear growth of the squared variation. The launch norm alone supplies no such bound.

## Dependencies and limits

(R) excludes nonzero occupied spherical generator frequencies in the space with weight \(1/p\). It and the observation and free transport estimates in the pinned 17A manuscript are explicit inputs. The static norm bound \(3/4\) is proved directly. No numerical spectral inference or dynamical simulation enters the proof. The regularity class includes higher derivative and support requirements in a moving orbital chart. Initial phase \(C^1\) smallness gives no such propagation. Neither the finite departure construction nor its countable extension proves a sequence of fixed-amplitude revivals.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Status for the constructed launches |
|---|---|
| 1. Dynamics | Classical spherical three-dimensional gravitational Vlasov–Poisson with no external mass. |
| 2. Reference | One pure, compact, isotropic star at \(k=2\). |
| 3. Moments | Orbital projection fixes mass. Spherical symmetry fixes the two vector moments. |
| 4. Initial topology | Phase \(C^1\) cost tends to zero. |
| 5. Positivity | Perturbations lie strictly inside the occupied band. The initial positive set is unchanged. |
| 6. Confinement | Common box through the selected finite horizon only. |
| 7. Decision | Alternation at a horizon-dependent scale only. No persistent two-time gap on a single launch and no convergence theorem on an open set. |
