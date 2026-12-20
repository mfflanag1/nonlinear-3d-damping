# 19A · A periodic change of shape in orbital-plane transport

19 December 2026 · Local analytic research draft · **Rung 7 remains open**

[Manuscript](paper/main.pdf) · [TeX](paper/main.tex) · [Proof guide](HANDOFF.md) · [Audit](verify/AUDIT.md) · [Inventory](PACKAGE.sha256)

## Results and limits

Fix a pure compact isotropic Lane–Emden star with \(1<k<7/2\). The field norm is spatial \(L^2\), with arbitrary translations and rotations fitted independently to the two observations. The parameter \(\delta\) sets the clock \(\tau=\delta t\).

| Setting | What the draft establishes | Limitation |
|---|---|---|
| [Polarized transport, pp. 3–7](paper/main.pdf#page=3) | An exact \(\pi\)-periodic solution with rotation-fitted force distance at least \(c_0\lvert\cos 2\tau-\cos 2\tau'\rvert\). The interior quadrupole rotates relative to a stationary axisymmetric exterior field. Each potential vanishes on the other's active orbits. | This solution uses an enlarged negative band. Purely interior nonrigid periodic transport on compact regular labels remains open. |
| [Actual repeated separation, Theorem 1](paper/main.pdf#page=1) | One common compact box and a fitted force gap between \(c\delta\) and \(C\delta\) for **every pair** of designated windows through \(T_\delta=\pi N(\delta)/\delta\), \(N(\delta)\to\infty\). The force error relative to the periodic pattern about a nearby radial equilibrium is uniformly \(o(\delta)\). | The number of periods has no specified growth rate. The radial atmosphere is chosen first. The total phase \(C^1\) distance \(\theta_\delta\) to the pure star tends to zero separately. No claim of \(\theta_\delta=O(\delta)\) is made. |
| [Pure interior, Corollary 13](paper/main.pdf#page=20) | One fitted change of size \(c\delta\) after a slow delay \(S_\delta\to\infty\). Here the phase supremum is comparable to \(\delta\) and the phase \(C^1\) distance is at most \(\delta\log^d(1/\delta)\) for any fixed \(d>\max(1,2(2-k)/k)\). | The initial means are time translates of a single angular solution. This places one excursion late on different launches. |
| [Individual actions, pp. 17–20](paper/main.pdf#page=17) | There are changes of order \(\sqrt\delta\) in both \(J\) and the radial action on the time scale \(\delta^{-1/2}\). The limiting equation has a conserved energy. For each sufficiently accurate **fixed** auxiliary preparation a radial label has at least \(c\log(1/\delta)\) such changes and returns. | No inference from a single particle to force recurrence. The longer action bound still ends at \(\delta t=o(1)\). No all-time drift or radiation rate is derived. |

## What the comparison needs

[17C's status](../frontier_c_nonradial_3d_echo_and_modulation/STATUS.md) and [Theorem 14](../frontier_c_nonradial_3d_echo_and_modulation/paper/moving.tex) explicitly use fixed-star linear inputs including occupied nonzero-frequency mode exclusion at index two. Corollary 15 carries the same premise. **This draft does not invoke that dynamical theorem.** It uses the static polarization and gives a separate proof for prepared data. Its energy estimate would not control the initial fast component of arbitrary unprepared launches.

[Theorem 8](paper/main.pdf#page=10) tracks the phase coefficient and force uniformly on each fixed slow interval. It estimates one fast primitive, controls the angular direction near \(J=0\) with a logarithm and bounds work on every particle. [Section 7](paper/transfer.tex) transfers the periodic pattern by choosing compact regular approximations on stars with a positive atmosphere out to the marker. No equidistribution on a Kepler ellipse, dynamic mode exclusion, numerical bound or previous nonlinear tracking theorem is used.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Finding |
|---|---|
| 1. Isolated classical gravity | Yes. The initial atmosphere in Theorem 1 is part of the self-gravitating distribution. |
| 2. Fixed pure reference | Yes, chosen before all approximations. |
| 3. Mass and drift | Yes, by scaling, an interior correction and simultaneous inversion. |
| 4. Phase \(C^1\) smallness | Yes, with the two scale qualifications above. |
| 5. Connected positivity | Yes, by the energy sublevel and its classical transport. |
| 6. One compact box for the entire future | Open past the proved horizons. |
| 7. Absolute positive late gap on each fixed orbit | Open. Increasing the number of periods changes the data. |

There is no convergence result on an open set. Independent mathematical review is pending. Run `sh verify/reproduce.sh --with-inputs` from this package. All [input pins](verify/INPUTS.sha256) are read only. The [local receipt](milestone.json) is unfiled.
