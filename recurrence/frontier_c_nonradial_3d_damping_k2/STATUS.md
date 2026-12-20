# 16D · Nonradial force decay at a moving stellar boundary

19 December 2026 · Conditional analytic research draft · **Global damping and Rung 7 remain OPEN**

[Manuscript](paper/main.pdf) · [TeX](paper/main.tex) · [Proof guide](HANDOFF.md) · [Checks](verify/AUDIT.md) · [Build](verify/build.log) · [Inventory](PACKAGE.sha256)

## Direct result proposed for review

At \(k=2\), fix a compact pure isotropic star with no central mass. For **each fixed spatial degree \(\ell\ge1\)**, [Theorem 10](paper/main.pdf#page=18) gives three fixed coefficients from one regular packet, products, free transport and linear response. No perturbed trajectories enter this test. Launch by
\[
 f(0)=a_*(e_c-\mathcal E(0))_+^2,\qquad
 \mathcal E(0)=E+\delta u_1(0)+\delta^2u_2(0)+\delta^3u_3(0)+u,
 \qquad \|u\|_{C^1}<C_0\delta^4
\]
with fixed sufficiently large \(C_0\), fixed negative support margins, stellar mass and zero first spatial moment and momentum. This is a nonempty relatively open set in the constrained defining-energy space at each small \(\delta\). There is no symmetry restriction on the error. Both the degree-\(\ell\) initial force and the displacement of an open patch of the phase boundary have size comparable to \(\delta\). The entire spatial force obeys

\[
 \|F_f(t)-F_*\|_2+\|F_f(t)-F_*\|_\infty
 \le C(\delta e^{-b\sqrt{1+t}}+\delta^{21/8})
 \le C'\delta(1+t)^{-3/2},\qquad
 0\le t\le c\delta^{-1}\log(1/\delta).
\]

All labels in the closed support stay inside a common compact phase box up to this endpoint. The exact transported energy defines the moving interface. General first-order directions, including distributions of orbital planes with nonzero static field, are outside the theorem. The cubic coefficient includes the velocity-sphere trace in (7.2).

## Other launch tests

The same observables and support conclusion hold in these classes. The last column gives the exponent in \(C\delta(1+t)^{-\alpha}\).

| Result | Center and \(C^1\) defining-energy tolerance | Horizon | \(\alpha\) |
|---|---|---|---|
| [Theorem 1](paper/main.pdf#page=2) | Twenty linear response corrections with prescribed forward trajectories, \(\delta^8\) | \(c\delta^{-1}\log(1/\delta)\) | 3 |
| [Corollary 8](paper/main.pdf#page=14) | Same center, \(\delta^4\) | \(c\delta^{-1}\log(1/\delta)\) | \(3/2\) |
| [Corollary 9](paper/main.pdf#page=17) | \(E+\delta\eta\) with one fixed linear direction, \(C_0\delta^2\) | \(\delta^{-1/2}\) | \(21/32\) |

The long-interval proof uses a finite comparison transported from a chosen packet in prescribed fields. The test in Theorem 10 replaces it by fixed coefficients at launch. No tested solution has a future constraint. No log-interval assertion for the entire second-order error ball in Corollary 9 is made.

## Two-frequency echo decision

For the central frozen well, (8.1)–(8.4) give the projected 3D operator and its lag term in radial and corrected azimuthal angles. With \(B=D^2_{(I_r,J)}H\) the symbol includes
\[
 (t-s)m^{\mathsf T}Bn\,Q_{n-m}(V_s)_m\,\overline{Z_n}\,
 e^{i(sm-tn)\cdot\Omega}.
\]
On compact smooth twist patches, fixed-width pulses around \(L,2L\) suppress all pairs \(m\ne2n\) faster than any inverse power of \(L\). **The proportional pairs survive.** A radial input couples through the \((2,0),(1,0)\) pair to every even output degree, with quadrupole factor \(-1/10\) in the plane-dependent packet example. An odd output is suppressed for a radial pump at doubling. Incoming degree \(2\ell\) realizes the azimuthal pair \((0,2\ell),(0,\ell)\) in every degree \(\ell\ge1\), including the centered dipole.

[Theorem 11](paper/main.pdf#page=24) uses a single freely transported distribution with its own Newton field, including both orders of interaction. The tested quadratic response has magnitude at least \(cL\) near \(2L+R_0\). The profiles depend on \(L\), their derivative can cost \(O(L)\), and scaling the profile by \(d\) scales this output by \(d^2\). Cancellation after the full collective response and nonlinear feedback remains unresolved. There is no claimed instability of a physical solution.

## Conditional inputs

The occupied \(L^2(p^{-1}dz)\) generator, with \(p=-\varphi'(E)\), is assumed to have no nonzero real frequency in any degree. The four proposed exclusions are [radial](../radial_embedded_exclusion/STATUS.md), [dipole](../dipole_embedded_exclusion_v2/STATUS.md), [quadrupole](../quadrupole_embedded_exclusion/STATUS.md) and [higher degrees](../high_degree_cutoff_sharpening/STATUS.md). The analytic argument uses [Release 28 v2](../general_k_analytic_stability_v2/STATUS.md) for geometry, response and static gaps, [Shot 7 v2](../frontier_c_delayed_echo_closure_v2/STATUS.md) for the radial vacuum endpoint, and the free flow estimate of [15D](../frontier_c_k2_surface_kernel_test/STATUS.md). Section 2 proves the boundary-root implication and removes the double translation pole at the output. The hypotheses on the stellar spectrum are separate from the local echo calculation. No certificate is revalidated here. Independent mathematical review is pending.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Status |
|---|---|
| 1. Classical isolated three-dimensional gravity | The true evolution uses the full attractive Newton field. |
| 2. Fixed pure reference | Index two with fixed coefficient and cutoff. |
| 3. Mass, center and momentum | Exact constraints using seven interior corrections. |
| 4. Phase \(C^1\) launch | Size comparable to \(\delta\). |
| 5. Connected positivity | Transverse initial level and transport. |
| 6. One compact box | Proved on each stated interval. Open on the entire future. |
| 7. Forward decision | No identified infinite-time limit on an open class and no fixed-orbit pair of infinite separated sequences. |

Run `sh verify/reproduce.sh --with-inputs` here. The [milestone](milestone.json) is unfiled. No numerical diagnostic is a proof input.
