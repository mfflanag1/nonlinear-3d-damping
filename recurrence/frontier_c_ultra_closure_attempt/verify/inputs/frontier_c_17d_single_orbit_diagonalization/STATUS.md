# 19B · Countably many annular pulses on one stellar orbit

19 December 2026 · Local analytic research draft · **Rung 7 remains open**

[Manuscript](paper/main.pdf) · [TeX](paper/main.tex) · [Terminal construction](paper/scattering.tex) · [Proof guide](HANDOFF.md) · [Audit](verify/AUDIT.md) · [Inventory](PACKAGE.sha256)

## Proposed result

Theorem 1 gives a **single launch for each small tolerance** and two sequences of comparison times tending to infinity. All particles, including the positive bridge, stay in the same compact phase box throughout the future. The fitted gaps are positive and **tend to zero**. This family converges in force to a specified nearby equilibrium.

Fix the pure compact Lane–Emden star first, with any \(1<k<7/2\). For any fixed \(6/7\le\gamma<1\) let
\[
 a=1-\gamma,\qquad W(t)=e^{-t^\gamma},\qquad
 S(T)=T+16T^a\log T.
\]
For each sufficiently small \(\delta>0\) the proposed spherical classical solution has launch distance at most \(\delta\) in phase \(C^1\). It has matched mass, zero first moments and zero total angular momentum. The proof constructs a sequence \(T_n\to\infty\), a nearby equilibrium \(Q\) with a positive atmosphere, and constants \(c,C,\eta>0\) fixed for that orbit. For every sufficiently large \(n\) there is a time \(u_n\in[T_n,S(T_n)]\) with
\[
 \begin{aligned}
 d_{\rm fit}(F_f(u_n),F_f(s))&\ge c\eta W(T_n)
                   &&(s\ge S(T_n)),\\
 \|F_f(t)-F_Q\|_2&\le C\eta(1+t)^a W(t)
                   &&(t\ge0).
 \end{aligned}
\]
There are also times \(v_n\in[T_n,S(T_n)]\) for which
\[
 d_{\rm fit}(F_f(v_n),F_f(v_n+\pi/\delta))\ge c\eta W(T_n).
\]
This comparison keeps the time lag fixed on the entire orbit. The two maximizing times \(u_n,v_n\) can differ.

For the first comparison \(s_n=S(T_n)\) works, and the logarithm of the gap divided by \(T_n^\gamma\) tends to \(-1\). Comparisons are absolute spatial \(L^2\) force distances with independent translations and rotations. The later times are low readings. No assertion of adjacent local extrema or a positive lower bound independent of the index is made.

## How the construction differs from 17D

The [finite-duration predecessor](../frontier_c_smooth_target_3d_beats_past_delta2/STATUS.md) launches nonaxisymmetric angular harmonics for a prescribed horizon. This paper uses the **radial first harmonic** of eccentric exterior orbits and prescribes its phases in scattering coordinates. It solves backward from finite terminal times and passes to a compact classical limit. The resulting launch includes the deformation of the annular data and of the background by the same self-consistent force. No external mass is introduced.

* The pair centers differ in mean motion by \(\delta\). All members have disjoint windows of **conserved angular momentum magnitude**. Disjoint frequency windows are specified for the limiting free flow. In physical launch coordinates the profiles are deformed by the scattering map.
* The bands are nonnegative after allocating a part of the equilibrium atmosphere to them. The sum of their launch \(C^1\) norms is at most \(\delta\). The remaining positive distribution fills a connected enlarged energy sublevel in the scattering coordinates. The full launch and transported bands are proved \(C^1\). Smoothness of the free packet amplitudes does not imply uniform high regularity of the launch.
* The backward response estimate uses the time spent near a degeneracy of a radial orbit derivative. No mode exclusion, earlier tracking theorem or numerical input is assumed. A separate integrable response estimate for a distant spatial test recovers the displayed lower bound while allowing the core and atmosphere to respond.
* The times can be extremely sparse. The construction realizes an exact logarithmic decay exponent for these orbits. The threshold \(6/7\) belongs to the estimates. Optimality among all possible solutions is unknown.

## What the direct tail cannot do

Section 6 also treats nonradial bands. For a nonnegative transported tail of mass \(m\), phase height \(k_0\) and kinetic moment \(K\), the direct force is at most \(C k_0^{1/6}m^{7/12}K^{1/4}\) in spatial \(L^2\), uniformly in time using the total kinetic bound. The mass exponent becomes \(5/6\) with a common velocity bound. The estimate is linear in mass for radial matter separated from the origin. Thus a summable tail cannot itself carry an absolute late gap. Any fixed gap requires a response visible on some **fixed finite prefix plus the older population**, transported by the actual complete solution. This leaves open the indirect effect on that older matter. A fixed nonzero mass beyond the annulus also produces a monopole error at launch against the original stellar field, precluding indefinite reuse of 17D's shrinking force budget.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Finding for this family |
|---|---|
| 1. Isolated classical gravity | Yes, in the spherical invariant class of three-dimensional Vlasov–Poisson. |
| 2. Fixed pure star | Yes, fixed before the tolerance. The eventual field is that of a nearby equilibrium. |
| 3. Mass and drift | Yes, by exact scaling and rotational symmetry. |
| 4. Phase \(C^1\) smallness | Yes, first choosing the atmosphere and then the packet coefficient. |
| 5. Connected positivity | Yes, by the inverse image of the enlarged energy sublevel under the scattering map. |
| 6. Common compact box | Yes, all times and all launch parameters in the family, inside one negative reference sublevel. |
| 7. Fixed positive late gap | No on this family. Positive gaps on two unbounded sequences shrink to zero. |

There is also no convergence result on an open set. Independent mathematical review is pending. From this package run `sh verify/reproduce.sh --with-inputs`. The [input list](verify/INPUTS.sha256) identifies read-only sources. All diagnostics supply zero proof inputs, and the [local receipt](milestone.json) is unfiled.
