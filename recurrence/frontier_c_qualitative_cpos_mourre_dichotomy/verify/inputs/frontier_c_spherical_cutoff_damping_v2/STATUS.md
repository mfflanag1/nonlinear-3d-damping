# Finite-time nonlinear damping at a moving stellar boundary

19 December 2026 · Stream B v2 · Conditional research draft · **Global C-POS-HIGH and Rung 7 remain OPEN**

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Self-audit](verify/AUDIT.md) · [Build record](verify/build.log) · [Manifest](PACKAGE.sha256)

**Outcome.** At \(k=2\) the direct forward result controls the spatial \(L^2\) and uniform force errors through \(c/\delta\). A separate class prepared by solving backwards reaches \(c\delta^{-1}\log(1/\delta)\) with a fourth-order tolerance in the defining energy. Thinner neighborhoods permit longer windows. No row supplies infinite time for one fixed launch. The star in the estimates is a finite-time comparison. Its identification as a terminal equilibrium for these launches remains open.

**Conditions.** Both routes use the unrefereed occupied radial mode exclusion (R) and causal inverse. The direct argument also uses the static gap explicitly and invokes a conditional linear theorem. Its index-two application relies on the unrefereed transfer argument in [Section 2.2](paper/main.pdf#page=5) of this manuscript.

## Contract

Line 3 of [CONTRACT.md](../angle_time/notes/CONTRACT.md), verbatim

> Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

## What the estimates mean

Write \(f_*=\varphi(E)=a_*(e_c-E)_+^2\), \(E=|v|^2/2+U_*\), \(e_c<0\). The problem is spherical gravitational Vlasov–Poisson in three dimensions with no point mass. The defining energy \(\mathcal E\) solves exact transport, with \(f=\varphi(\mathcal E)\) and the interface \(\mathcal E=e_c\). Work in fixed negative bands with slack. Require the stellar mass. The data are centered and have connected positivity and \(O(\delta)\) initial phase \(C^1\) distance. Each conclusion includes confinement of **every support label** in a common compact box through its stated horizon.

The simultaneous bound on \(\|F(t)-F_*\|_2+\|F(t)-F_*\|_\infty\) is a constant times a decreasing term plus the time-independent error in the last column. The decreasing term is \(\delta(1+t)^{-31/25}\) for the direct launch and \(\delta e^{-b(1+t)^\gamma}\) for the prepared rows. An error floor in an upper bound gives no lower bound on the observed force. The radius measures a spherical \(W^{3,\infty}\) error in the defining energy at zero on the mass surface. Strict inequalities give relative neighborhoods in that space.

| Result | Center and preparation | Radius | Forward interval ending at | Error floor |
|---|---|---|---|---|
| [Theorem 4](paper/main.pdf#page=4) | \(E-H\), annular invariant \(H^{13}\) direction of norm at most \(\delta\), zero orbit mean | \(\delta^2\) | \(c/\delta\) | \(\delta^{5/3}\) |
| [Theorem 12](paper/main.pdf#page=18) | Fixed interior packet, finite backward solve of length \(L=(A\log(1/\delta))^{1/\gamma}\) | \(\delta^4\) | \(c\log(1/\delta)/\delta\) | \(\delta^{61/24}\) |
| [Corollary 14](paper/main.pdf#page=23) | Same packet, \(L=(AN)^{1/\gamma}\), \(\delta(1+L)^{1-\gamma}\le c_0\) | \(e^{-4N}\) | \(cN/\delta\) | \(e^{-61N/24}\) |
| [Theorem 15](paper/main.pdf#page=25) | Smoothed packets with a common nonzero limiting direction, \(L=AN\log(e+N)\), \(\delta\log(e+N)\le c_1\) | \(e^{-4N}\) | \(cN/\delta\) | \(e^{-61N/24}\) |

In the first row the terms balance at \(1+t=\delta^{-50/93}\). The simpler envelopes \(C\delta(1+t)^{-\alpha}\) absorb the constant error on the stated finite interval. One can take \(\alpha=2/3\) for the direct row and \(3/2\) for the others. For Theorem 12 any fixed \(0<\alpha<37/24\) works.

In the last two rows \(N\ge\log(1/\delta)\). For any fixed \(m>1\), take \(1-1/m<\gamma<1\) and \(N=\delta^{1-m}\) in Corollary 14. Then \(L=o(\delta^{-m})\) at radius \(\exp(-4\delta^{1-m})\). For Theorem 15 take the integer ceiling of \(e^{\eta/\delta}\) with \(\eta>0\) sufficiently small. The tolerance is doubly exponentially small and the preparation can take a fixed small fraction of the full interval. These thin balls have centers and radii that depend on the size and horizon. They give no generic class of small launches. The comparison after \(L\) is freely transported, and the true solution sees its entire self-field. There is no imposed final condition on the tested solution.

[Chaturvedi and Luk, Theorem 1.4](https://arxiv.org/pdf/2409.14626v2) use an external Kepler mass, a small gas, observables including the time derivative of the potential and a time scale \(\varepsilon^{-1}\log^{-2}(1/\varepsilon)\). At equal numerical size parameters and fixed auxiliary constants, the ratios for the first two rows grow as \(\log^2\) and \(\log^3\), respectively. This is solely a comparison of time scales. The equations, data restrictions and observed quantities differ.

## Regularity, spectral inputs and outstanding work

* [Proposition 13](paper/main.pdf#page=19) gives local \(W^{3,\infty}\) defining-function regularity on every finite interval and continuous dependence in \(C^1\). The high Sobolev norm in Theorem 4 is imposed on the leading launch only. The undeformed \(7/2\) spatial power does not imply the same boundary smoothness at later times. The annular direction can displace the interface at first order. Interior tags with fixed slack stay interior through the direct window, while collective polarization can reach the surface.
* Theorem 4 gives linear \(L^2\) decay of order \((1+t)^{-5/2}\) and uniform decay of order \((1+t)^{-31/25}\). The nonlinear correction has weighted phase norm \(\|q/\sqrt{\Lambda}\|_2=O(\delta^2)\) and uniform phase height \(O(\delta)\). Equation (2.4) keeps the two force errors separate. The prepared tangent has stretched exponential linear decay. No uniform nonlinear \(t^{-5/2}\) supremum estimate is claimed.
* [Smooth linear Theorem A](../../../paper_smooth_rates/main.tex) discusses certification only at \(k=3/2\). Section 2.2 matches the period comparison, edge form bound and kernel exclusion of [the provisional radial certificate](../radial_embedded_exclusion/STATUS.md) to (H-Per) and (H-BS) at \(k=2\). The causal inverse uses (R) and the analytic arguments in [Shot 12A](../frontier_c_pure_star_launch_to_relaxation/STATUS.md) and [Shot 7 v2](../frontier_c_delayed_echo_closure_v2/STATUS.md). Hashes identify these inputs. This package does not reproduce the computer-assisted proof.
* [Proposition 16](paper/main.pdf#page=27) identifies the limiting potential and obtains a common future box and stationary weak phase law if (4.1) and (4.2) hold before first support contact. Neither estimate has been derived on the indicated neighborhoods. The time loss is a limitation of the bounds. There is no demonstration of a physical instability, an optimal horizon or a global selection theorem.

Run `sh verify/reproduce.sh --with-inputs` from this directory. The local checks are diagnostics only. Independent mathematical review remains pending. The [milestone](milestone.json) is local and unfiled.
