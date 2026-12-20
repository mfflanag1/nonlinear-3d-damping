# 17C · Jeans equilibria, orbital planes and finite echo chains

19 December 2026 · Analytic research draft · **Rung 7 remains open.**

[Paper](paper/main.pdf) · [TeX](paper/main.tex) · [Proof guide](HANDOFF.md) · [Verification](verify/AUDIT.md) · [Inventory](PACKAGE.sha256)

The star is a fixed pure compact isotropic Lane–Emden equilibrium with kinetic index \(k=2\). All dynamics use the autonomous attractive three-dimensional Vlasov–Poisson equation. **The decay, finite echo chains and slow evolution theorem assume occupied mode exclusion in every degree at every nonzero real frequency**, together with the fixed-star analytic inputs on [p. 2](paper/main.pdf#page=2). Those local manuscripts are provisional. The projection, stopped criterion and torque obstruction in Section 2 require no dynamic mode premise. Independent mathematical review is pending. All rational and numerical tests supply zero proof inputs.

## What a moving equilibrium can represent

[Theorem 1 and Corollary 2, pp. 2–4](paper/main.pdf#page=2) remove center and momentum drift and project a general phase law onto a specified finite family of axisymmetric Jeans equilibria. The axis and tests are chosen in advance. The family admits nonspherical and streaming members. Odd functions of the angular momentum vector also supply stationary laws with no continuous rotational symmetry in spherical wells.

For the calibrated potential \(P(t)\), a stopped residual bound of size \(C\delta(1+t)^{-\beta}\) in both force norms with \(\beta>1\) would imply a common all-time box and convergence to the force of an identified equilibrium. The bound to that limit is \(O(\delta(1+t)^{-\beta}+\delta^2(1+t)^{1-\beta})\). **This sufficient hypothesis is unproved.**

[Proposition 3 and Section 2.2, pp. 4–6](paper/main.pdf#page=4) give a smooth obstruction to preserving arbitrary orbital means along a differentiable branch of stationary laws. A fixed calibration cannot have a uniform positive-power residual on unrestricted smooth directions through \(c/\delta\) under the stated stops. Even allowing arbitrary axisymmetric fields with moving axes and translations fails on a triaxial quadrupole.

[Theorem 14 and Corollary 15, pp. 31–36](paper/main.pdf#page=31) derive a time-dependent limiting transport of plane normals for regular interior orbital means. The translated force expansion is strong in space and in mean square on each fixed slow interval, with \(\tau=\delta t\). No common support assumption enters this limit. A fixed smooth **pure quadrupole** gives a fitted change at least \(c\delta\) between two slow windows. Its first slow derivative has zero field and its second has a degree-four component. This obstructs uniform decay to a single force up to arbitrary rigid motions on that class. The limit controls no maximum excursion of individual labels.

## Pointwise damping

The entries bound the force by \(C\delta(1+t)^{-\alpha}\) relative to the star and to any one chosen calibration. Each entry has a common compact phase box through its indicated horizon. The radius is measured in the defining energy, with fixed slack at the cutoff and exact mass and first moments. The mean \(\Pi\) averages both fast angles at fixed energy, angular momentum magnitude and plane normal.

| Tested launch | Spatial force norm | Exponent | Horizon |
|---|---|---|---|
| [Theorem 11](paper/main.pdf#page=25), any fixed smooth leading direction of zero mean on the star, quadratic radius | \(L^2\) | \(\alpha_0>0\) | \(\delta^{-1/2-\xi_0}\) |
| [Theorem 13](paper/main.pdf#page=29), a selected first direction in each degree, unrestricted quadratic radius | \(L^2,L^\infty\) | \(3/5\) | \(\delta^{-2/3}\) |
| Same data | \(L^2,L^\infty\) | \(2/5\) | \(\delta^{-4/5-\xi_1}\) |
| Same radius plus the mean condition (L) | \(L^2,L^\infty\) | \(3/5\) | \(c\delta^{-1}\log^2(1/\delta)\) |
| [16D cubic test](../frontier_c_nonradial_3d_damping_k2/paper/cubic.tex) for that packet, fourth-order radius | \(L^2,L^\infty\) | \(2\) | \(c\delta^{-1}\log^2(1/\delta)\) |

Here \(\xi_0,\xi_1>0\). Test (L) imposes \(\|\Pi(f(0)-f_{\rm ref})\|_2<C_0\delta^{5/2}\) with \(f_{\rm ref}\) calculated from two fixed coefficients. For the selected packets the cutoff actually moves. The longest interval for arbitrary mean-free directions, and that interval without the mean test on the packets, remain open.

## Finite echoes and rates

[Theorem 6, pp. 13–24](paper/main.pdf#page=13) gives \(d\) windows for any fixed \(d\ge2\), consisting of an incoming pulse and \(d-1\) delayed returns. The azimuthal indices decrease from \((0,d\ell)\) to \((0,\ell)\) for every \(\ell\ge1\). The launches use degrees \(\ell,d\ell\). A separate radial-index construction starts entirely in degree two. Both retain the true stellar response. The window norms are comparable to \(b\kappa^j\) for \(0\le j<d\), with the same delayed orders after subtracting the full linear response. The gain \(\kappa\) may be chosen arbitrarily large before sending the focusing time to infinity. Each window has a fitted force gap from a common quiet time.

[Corollary 10, pp. 24–25](paper/main.pdf#page=24) rules out uniform bounds with an initial-norm prefactor and exponents \(\beta\ge1\) for phase \(C^1\), or \(\beta\ge s\) for the phase \(H^s\) norm of the smooth perturbation, \(s\ge1\). The counterexamples have zero fast mean and include pure quadrupoles. They can concentrate asymptotically in any one degree. For **exactly degree one** the proof excludes only \(\beta>1\) or \(\beta>s\). The first proportional transfer is blocked there. Equality for that subclass is open. There is no claim of spontaneous seeding, an infinite cascade or an infinite sequence on one orbit.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Finding |
|---|---|
| 1. Isolated classical gravity | Yes, with no external field. |
| 2. Fixed pure reference | Yes, at index two. |
| 3. Mass and drift | Exact launch constraints. A local center for Theorem 14 tracks possible displacement if a small tail leaves the core. |
| 4. Small phase \(C^1\) launch | Yes. |
| 5. Connected positivity | Yes, by the defining energy or by compact interior perturbation, then transport. |
| 6. All-future common box | Open. Finite confinement holds for the damping tests and echo chains. The stopped criterion would imply future confinement. |
| 7. Late fitted separation | Open. The observation windows are finite and the data vary with the delay or amplitude. |

No convergence theorem on an open set follows. Run `sh verify/reproduce.sh --with-inputs` from this directory. The [source pins](verify/INPUTS.sha256) are read only and the [receipt](milestone.json) is unfiled.
