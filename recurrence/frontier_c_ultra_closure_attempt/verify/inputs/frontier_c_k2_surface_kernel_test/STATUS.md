# 15D · Two flight times and stationary selection at index two

19 December 2026 · Local analytic research draft · **C-NEG and Rung 7 remain OPEN**

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Self-audit](verify/AUDIT.md) · [Replay record](verify/build.log) · [Manifest](PACKAGE.sha256)

**Result proposed for review.** At pure \(k=2\), the kernel of the spherical two-trace reading on small crossing labels consists exactly of stationary opposite traces. Returning through the core equates the two stationary traces, so this kernel is trivial after return. Under pinning of the spherical force in \(r\le b=R-d\) and containment in the original stellar energy sublevel, a sufficiently small fixed \(d>0\) gives convergence to one stationary field. There is no margin on the outer turns and no angular momentum cutoff. The paper also gives quantitative estimates for a moving core. The hypotheses on the future are substantial.

## What changes at the power collision

* [Theorem 1](paper/main.pdf#page=2) separates all nonzero temporal frequencies for bounded measurable data. In the fifth-root variable the old powers include the coincidence \(4\cdot9=9\cdot4\). Two distinct simple zeros of the continued inward equation give imaginary shifts \(iP_j\) with \(P_j=(u_0+\ell/r_j^2)^5 b_j\) and \(b_j(0)\ne0\). Here \(u_0=2(E_c-e)\) and \(\ell=J^2\). The real fifth roots are joint coordinates.
* [Theorem 5](paper/main.pdf#page=9) proves injectivity for a single arbitrary finite signed or complex static measure in the small label box. The two constant legs enter through their sum. [Proposition 4](paper/main.pdf#page=7) identifies the noncrossing mean of a launch and compares the actual exterior flights. [Theorem 17](paper/main.pdf#page=27) gives an alternative proof of spherical selection using half-line data and finitely many continuations per moment.
* [Theorem 10](paper/main.pdf#page=14) separates the oriented reading for every polynomial spatial test on the same small box. Each measured coefficient is stationary in the kernel. The exact remaining identities are \(G_{+,j}+G_{-,-j}=0\). Parts of the distribution of orbital planes can be invisible. This is a density observation.

## How much motion of the core is covered

All dynamical results assume the stellar mass, a fixed height bound \(H\) and \(\operatorname{supp}f(t)\subset\{E_*\le E_c\}\) on the time interval used. Write \(G=F-F_*\), \(B_r=\{|x|<r\}\). The reference potential defines the comparison flow.

* [Theorem 12](paper/main.pdf#page=19) requires no pinning, decay, angular restriction or symmetry. For \(1<k<7/2\) its bounds (5.1)–(5.3) control the force of any transported subpopulation versus free transport, leakage from below the section, and one exterior visit. On intervals of length \(O(\sqrt d)\) the last force difference costs at most \(CH_g d^{5/2}\sup_s\|G(s)\|_2\), with \(H_g\) the height of the tag. The exponent is optimal for comparison under prescribed forces.
* [Theorem 13](paper/main.pdf#page=20) assumes \(\int_0^\infty (1+t)\|G(t)\|_{L^2(B_{b'})}\,dt<\infty\) for **each** \(0<b'<b\). The noncrossing population converges weakly to one mean over the two free angles, including large \(J\). Its force converges uniformly and in spatial \(L^2\). The stronger \(W^{1,2}\) hypothesis is used only for strong convergence of the transported profile.
* Under this same local \(L^2\) time moment, [Theorem 15](paper/main.pdf#page=24) at \(k=2\) gives one stationary spherical limiting force if the limiting noncrossing density is spherical on a fixed interior interval. This applies in particular to spherical force by averaging the solution over rotations. The limit is \(F_*\) when that density agrees with the stellar noncrossing density there. In general the limiting representative can differ from the star. With arbitrary interior mean, writing \(\Pi\) for rotation averaging, the bound is
  \[
  \lim_{T\to\infty}\sup_{t,s\ge T}\|F(t)-F(s)\|_2
   \le CHd^{5/2}\liminf_{t\to\infty}\|(1-\Pi)F(t)\|_2 .
  \]
  A positive right side still permits oscillation.
* [Corollary 16](paper/main.pdf#page=26) permits arbitrarily large allowed angular momenta in a nonspherical perturbation remaining in the thin binding layer \(E_c-h\le E_*\le E_c\) for all time. A gap in the changed population only at launch, \(Lh<\ell<L'h\) with \(L'>L+2R^2\), suffices for convergence to \(F_*\). This argument derives pinning from the persistent layer condition.

## Contract

Line 3 of [the contract](../angle_time/notes/CONTRACT.md) is reproduced verbatim below.

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Status of the test |
|---|---|
| 1. Classical three-dimensional gravity | The dynamical hypotheses use the attractive Poisson field with no point mass. Prescribed-force sharpness is a separate test. |
| 2. Fixed compact pure star | The trace inversion uses \(k=2\). The tagged bounds and scattering cover every fixed admissible star. |
| 3. Mass, center and momentum | Mass is matched. The estimates remain valid on imposing zero first moments. |
| 4. Arbitrarily small phase \(C^1\) launch | Small classical launches are allowed. No small-data family of waves is asserted. |
| 5. Connected positivity | The bounds apply if imposed and do not require it. |
| 6. One future box | Selection assumes containment in the stellar sublevel for all future times. A larger common box would be weaker. |
| 7. Two sequences with positive fitted distance | Excluded in the selection classes. The two identity fits already give a distance tending to zero. The diameter bound alone is insufficient in the general class. |

The argument supplies no nonstationary Poisson-closed wave. It does not derive core decay from launch localization or prove convergence on an open set of initial data. Changing the compensating cap sign in Stream A would alter the transport field.

Run `sh verify/reproduce.sh --with-inputs` here. All checks are offline. No computation enters a proof. The local [receipt](milestone.json) is unfiled and independent mathematical review is pending.
