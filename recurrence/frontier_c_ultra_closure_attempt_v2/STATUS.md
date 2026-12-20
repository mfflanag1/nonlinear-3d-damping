# Departure from screened Kepler clouds on arbitrary late intervals

20 December 2026 · Edition 2 · Package v2 · Independent v2 review pending · **Frontier C and Rung 7 remain OPEN**

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Triage and proof guide](HANDOFF.md) · [Internal review](verify/AUDIT.md) · [Replay](verify/reproduce.sh) · [Manifest](PACKAGE.sha256) · [First edition](verify/inputs/edition1/paper/main.pdf)

The [v1-to-v2 ledger](verify/AUDIT.md#v1-to-v2-repair-ledger) covers all ten findings on the active paper. The sealed first edition is unchanged.

## Decision

The new result concerns actual classical solutions at arbitrarily late times. For two explicit families of small connected launches, the force must depart from the entire family of screened launch shapes on every sufficiently long interval. This includes fits with arbitrary translations and independent rotations of the two exterior bands. A solution approaching a different shape could pass this test forever. A second sequence of late observations separated from the first remains missing.

## Contract.md line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

## What is proved

Let \(D_\delta(t)\) be the spatial \(L^2\) distance of the true force to the stated comparison family. The cloud mass is asymptotic to \(m\delta\). For each fixed \(S>0\) there are \(c_S,\delta_S>0\) with

\[
 \inf_{t_0\ge0}\int_{t_0}^{t_0+S/\delta}D_\delta(t)\,dt\ \ge c_S
 \qquad (0<\delta<\delta_S).
\]

Thus every such interval has mean distance at least \(c_S\delta/S\). There is no assumption of a small perturbation, a compact support bound, a gradient bound or a truncation of angular modes at late times. The estimate gives neither an explicit constant nor a fraction of the window spent away from the family.

* **[Theorem 1](paper/main.pdf#page=2) and [Corollary 11](paper/main.pdf#page=12)** use two separately screened dipole pairs. A bound on allowed orientations near the maximum turning radius contradicts the spatial mass in that layer. The limiting radial layer mass can have any exponent \(1<\beta<2\). All actual initial clouds are smooth. A fixed smooth cutoff can be chosen for each prescribed \(S\).
* **[Theorem 12](paper/main.pdf#page=13)** gives \(\int_0^T D_\delta\,dt\ge c(\delta T)^2\) for \(T_*\le T\le s_*/\delta\) for smooth dipoles with a specified velocity-odd component. It applies also to the smooth launches of the [first edition](verify/inputs/edition1/paper/main.pdf#page=12). Its time origin is fixed at launch.
* **[Theorem 13](paper/main.pdf#page=15)** uses one fixed smooth pair of bands for every \(S>0\). Each has a pure cubic angular field in a gap up to radial terms, with all nonspherical fields vanishing on both sides of the band. The closed support in the gap would force an entire sphere of circular orbits. The cubic permits only fourteen oriented normals at that instant. Here the launch size is \(O(\delta)\) in phase \(C^1\).
* **[Corollary 14](paper/main.pdf#page=17)** gives robustness for initial \(L^1\) variations below \(\eta_S\delta\) within a fixed initial box and height bound at matched mass and zero momentum. The cubic construction works with large finite truncations and their own comparison fields. The threshold depends through \(\eta,c\) on \(S\), the launch box and the initial height bound. The perturbed solutions need not satisfy every contract condition to obey this exclusion.

## Seven clauses on the same data

The table concerns the exact solutions from the constructed launches in Theorems 1 and 13. The comparison fields serve as instantaneous tests.

| Clause | Result |
|---|---|
| 1. Classical isolated gravity | Yes. Global classical gravitational Vlasov–Poisson with no imposed source. Kepler motion occurs only in the reference exterior and in the inferred limit. |
| 2. One fixed pure isotropic reference | Yes. Arbitrary fixed compact star with \(1<k<7/2\). |
| 3. Mass, center and momentum | Yes. Mass \(M\), zero center, momentum and spin by the launch cancellations and conservation. |
| 4. Phase \(C^1\) initial smallness | Yes. In the basic dipole construction the edge smoothing costs \(O(\delta^{3/8})\). For the fixed cubic laws the cost is \(O(\delta)\). |
| 5. Connected positivity | Yes. Initially exactly \(E_*<e_b\) from the positive bridge. Transport preserves connectivity. |
| 6. One common compact box over the entire future | **Open.** A common launch box and compact support on each finite interval do not prove uniform confinement. |
| 7. Two late sequences on each orbit with an absolute fitted force gap | **Open.** For each sufficiently small fixed amplitude there are arbitrarily late observations separated from launch after all rigid fits. Launch is a single time. Neither a late return nor another separated sequence is proved. |

There is **no C-POS conclusion**. Exclusion of one family of possible limits, even on a relative neighborhood, permits convergence to other shapes. The results do not rule out other recurrent motions or other screened configurations.

## Verification and provenance

Run `sh verify/reproduce.sh --with-inputs` in this directory. All inputs travel with it, including the closed first edition. The two fresh serial three-pass builds must have clean final logs, stable references and byte-identical PDFs matching the stored one. The 38 rational and 26 numerical checks each include an altered control. None is a proof input. The [receipt](milestone.json) is pending and unfiled.
