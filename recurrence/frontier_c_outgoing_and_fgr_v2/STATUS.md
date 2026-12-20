# Frontier C · Shot 3 v2 · Outgoing orbits and the second harmonic

18 December 2026 · Research draft · Independent v2 review pending

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Reentry](HANDOFF.md) · [Author audit](verify/AUDIT.md) · [Inventory](PACKAGE.sha256)

**Rung 7 remains open.** The outgoing trajectory has a uniform speed bound and a small mass budget for possible escape. I have no all-future position bound for its last occupied particle and no proof of repeated force excursions with a fixed positive gap. The pure-star calculation removes the need to assume an invertible boundary field operator in the forced quadratic law. The sign at the actual gap mode and the analytic endpoint crossing remain undecided. There is no proof of an open basin of convergence.

## Changes from v1

The [independent report](../independent_audit_frontier_c_shot3_20261218/REVIEW_FRONTIER_C_SHOT3.md#4-findings) concerns [v1](../frontier_c_outgoing_and_fgr/paper/main.pdf) only. It recorded 0 F, 0 SG, 1 LRG, 0 FS and 7 ES. This revision addresses all eight items. The 12 results and 51 equations retain their labels and numbers. No new independent score is claimed.

| v1 finding | Resolution in v2 |
|---|---|
| L-1 · Principal-value trace class | [§8.1, pp. 17–18](paper/main.pdf#page=17) constructs the measurable rank-one field, proves the uniform trace-norm modulus through both moving endpoints, and bounds the Bochner integral removed by a symmetric truncation by \(2C'R^2\varepsilon^\sigma/\sigma\). |
| ES-1 · Imported hypotheses | The abstract, the statements using the outgoing trajectory and results 7–12 identify their inputs. Theorem 4 specifies its separate equilibrium assumption. |
| ES-2 · Quantifier | Theorem 3 fixes \(E_0<E'<0\) before (3.6). |
| ES-3 · Symbols | §1.1, §§6–7 and §8.1 identify local meanings at changes of subject. |
| ES-4 · Quadratic coefficient | Theorem 4 uses half the second derivative (4.1) and gives both endpoint expansions before the energy match. |
| ES-5 · Sequence index | Theorem 5 states and concludes the implication for all indices beyond a threshold. |
| ES-6 · Two estimates | Theorem 1 derives the divided \(L^2\) bound from (2.6) and bounds the period by \(2\pi/\sqrt{c_*}\) from (6.1). |
| ES-7 · Diagnostics | [identities.py](verify/identities.py) removes the flat-edge and atom comparisons, checks the flight relation against a unit-speed extrapolation and adds a rational matrix principal-value test with two deliberate omissions. |

## Which orbit satisfies which requirement

The scope is [line 3 of the original contract](../angle_time/notes/CONTRACT.md#L3), reproduced from “The forward decision” on [p. 1](paper/main.pdf#page=1). The table is for **one outgoing launch** from [Shot 1, Proposition 13](../frontier_c_connected_oscillation/paper/main.tex), taken as a provisional construction. The earlier forward solution used time reversal.

| Requirement | Outgoing launch |
|---|---|
| Classical attractive 3D Vlasov–Poisson, no external point mass | Yes, by spherical continuation |
| One fixed pure isotropic Lane–Emden star with \(1<k<7/2\) | Yes, the intermediate equilibrium may depend on the tolerance |
| Matched mass and zero center and momentum drift | Exact, by the wave map, mass scaling and symmetry |
| Phase \(C^1\) launch error below any tolerance | Yes, choose the equilibrium first and a sufficiently early launch second |
| Connected positive set and compact support at each finite time | Yes, by diffeomorphic transport |
| A single compact phase box for all tolerances and all future times | **Open.** A speed bound and a time-dependent radius bound are proved |
| On this same launch, two sequences going to infinity with an absolute positive spatial \(L^2\) force gap after independent translations and rotations | **Open.** The optimum is attained by the centered fields. The lower bound (3.7) needs a nonvanishing late deviation on this orbit |

Shot 1's time-reversed solution has a common box and its late diameter is zero. The escaping data in Theorem 4 below violate the future box. Their ejection cannot be combined with other properties of the growing branch.

## Outgoing dynamics

* [Theorem 1](paper/main.pdf#page=3) separates a transported decreasing core, a decreasing dilute population and the added population \(\kappa P\). At fixed trim \(d\), the charge \(\int(H-E_g)_+ f(t)\) is at most its past value to leading order in \(\kappa\), uniformly in future time. The available energy is measured from the core cutoff \(E_g\). Charges can be small on thin parts of the support.
* [Theorems 2–3](paper/main.pdf#page=5) give a per-passage particle energy bound \(O(\delta)\), where \(\delta=C_d\sqrt\kappa\), and time at least \(c\delta^{-3/2}\) to reach \(H\ge-\delta\). Any positive escape speed is \(O(\sqrt\delta)\). The exact long-time mean of the squared field norm includes the escaping kinetic energy. A recurring deviation from that mean gives a lower bound on the optimized diameter. There is no positive lower bound on that deviation here.
* [Theorem 4](paper/main.pdf#page=7) constructs actual escaping solutions arbitrarily \(C^1\)-close to a fixed smooth unstable equilibrium, with identical Hamiltonian and joint level volumes with angular momentum. Every initial particle has strictly negative instantaneous energy, with a margin depending on the datum. A brief outward shift gives positive work to a thin group of particles. **The tip starts close to zero energy, outside the original stellar sublevel.** This tests an inference from invariants and per-datum binding. Ejection on the deeply bound outgoing branch remains undecided.
* [Theorem 5](paper/main.pdf#page=9) is conditional. In a common box, with a common modulus for the advected original binding depth and no open constant-period region of a limiting potential, zero late force diameter implies uniform return to the very same equilibrium for sufficiently small members. A homoclinic return remains possible. The modulus and confinement are additional hypotheses.

## The pure star

* [Proposition 6](paper/main.pdf#page=12) gives a spatial Rayleigh trial at the endpoint \(p=5/2\), or \(k=1\). Its three-parameter comparison uses only radial moments and the true band edge. Even equality in (6.4) with \(\Sigma^2\) would suffice for a strict crossing. Strict improvement over homology is proved. Comparison with \(\Sigma^2\) is open. The endpoint is a limiting test outside the open contract interval.
* Assuming a gap mode, [Theorem 7 and Proposition 8](paper/main.pdf#page=13) give an exact real formula for \(\Gamma\), a sharp dual supremum, and density of the range of the spatial trace. The trace alone has no nontrivial continuous linear annihilator. The coupled Poisson condition remains essential. [Proposition 10](paper/main.pdf#page=18) reduces a sufficient sign test to a bordered determinant of stellar data with an analytic remainder bound.
* [Theorem 11 and Corollary 12](paper/main.pdf#page=19) address the **forced quadratic equation**. Put \(\lambda=2\omega\). For compatible forcing the squared corrected norm divided by time tends to \(2\lambda\Gamma\), including a singular boundary operator. If \(\Gamma=0\), the squared norm is \(O((1+t)^{1-\sigma})\) for \(0<\sigma<1,\ \sigma\le k-1\). Incompatibility gives a positive limsup after division by \(t^{1+\sigma}\). A point-spectrum formula identifies the quadratic growth term. With transverse cutoff intersections or \(k>2\), cancellation gives bounded response and incompatibility gives quadratic growth.
* **Neither strict positivity nor exact cancellation is proved for a self-consistent stellar mode.** There is no tuned breather or nonlinear Fermi golden rule theorem. The periodic exclusion would additionally use the specified field and launch assumptions on [p. 22](paper/main.pdf#page=22).

## Evidence

The arguments are analytic. [The diagnostics](verify/AUDIT.md) have no role in the proofs. Run `sh verify/reproduce.sh` from this directory, or add `--with-inputs` to check the pinned neighboring context read-only. The [local milestone](milestone.json) remains pending and unfiled. The v2 work used no external model and made no shared registry change.
