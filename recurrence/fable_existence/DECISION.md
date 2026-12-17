# Phase 1 decision record

**Rung 7 is open. Nothing in this folder decides it.** Phase 1 ran on 16 December 2026 from 22:17 to about 00:30 EST. Floating point screens are marked FP. "Heuristic" means argued on paper but not proved.

## Decision

None of the three doors gives an all-time persistent motion, or an all-time relaxation theorem, that satisfies the whole contract. The work therefore went to the second kind of allowed result, an unconditional structural obstruction.
Phase 2 question: which equilibria in one fixed ball are linearly unstable, and what does this exclude about relaxation? Answer in `paper/main.tex`.

| Door | Verdict | Main reason |
|---|---|---|
| 1. Breathing modes of the star | Not pursued | Every available mode overlaps the continuum at its second harmonic (FP). A nonlinear persistence proof would need all resonances excluded |
| 2. Periodic motion in a fixed box | Blocked for the known constructions | Four separate walls below (heuristic) |
| 3. All-time spherical relaxation | Not pursued | No all-time confinement. By the new theorem any such result must be nonuniform (with the caveat in the paper for classes defined by all-time confinement) |

## Door 1

* Radial gap mode of the polytrope: exists exactly for sampled k below k_c = 1.24253548 (17 indices, three grids, FP).
* **Correction to the brief.** It recalled c = 0.999966 at k = 3/2. The computed value is 0.79990. The earlier linear paper of this project has 0.80 and a certified bound 0.8509.
* Second harmonic of the gap mode lies inside the continuum for every sampled k < k_c. Whether the coupling is nonzero was **not** computed.
* Quadrupole (degree two): no interior gap of the continuum for sampled k in [1.05, 3.4] (FP), so no isolated mode to start from. A first version of this screen missed one branch and reported a gap for k <= 1.5. That was an error and is corrected.
* The minimum of the squared radial frequency is not always at the corner of the orbit triangle: offsets -7e-10 (k=3.35), -2.8e-6 (3.45), -3.1e-5 (3.49).

## Door 2 (all heuristic)

* **W1.** If a component that carries the star moves relative to other matter and some matter feels both, the common potential must be quadratic along the motion. The mean density inside the overlap layer is then about M/D^3 at distance D. This is not small in C1 unless D grows. It is the wall already met by `periodic_revision`.
* **W2.** Matter in an isochronous potential around the star needs phase density about 1/thickness.
* **W3.** A C1 time periodic spherical solution is constant near each nondegenerate periodic orbit of the period map. So it needs an open set of exactly integrable orbits for an open set of angular momenta. The only such potentials found are phi^-2 V(x/phi) - phi''|x|^2/(2 phi), and Poisson's equation then forces uniform density. No general theorem.
  The first step is now a short proof in Section 10 of the paper: for a periodic C1 solution near the star every periodic point of the period map in the interior of the star, away from circular orbits, must be degenerate.
* **W4.** Two patterns with different speeds must not feel each other. A rotating body whose density is a function of its Jacobi energy and whose exterior field is spherical is axisymmetric, by unique continuation. Integrable static shells around one focus have a nonspherical exterior field.
* **Uniform core.** A C1 small change of the star gives a core with an exactly harmonic potential. Core particles can then move periodically with zero density change. This gives persistent motion of the distribution with a static force, and it is already in Forward X (`pulses/paper`, Theorem `kin`).
  It does not help for the force. Any change of the core field is felt by the fast particles that cross the core, whose distribution has a nonzero gradient.
* **Lead.** A light spherical shell outside the star does not act on the star, so the walls at the star's own resonances do not apply to it. Its linearized equation can have an undamped oscillation in a fixed box (Theorem 7 of the paper). See `HANDOFF.md` for what is missing in the nonlinear problem.
* A self-bound light body in a fixed box has phase density at least of order one, so it is not small in C1.
* Compactness helps only if one has, for every n, a launch with force gap at least c in n prescribed windows with the same c. Baire category fails because the excursion near an unstable state tends to zero with the size of the neighborhood.

## Door 3

* No all-time bound for the support is known without symmetry, and no decay rate is available near a general equilibrium.
* The oscillation of an unstable radial mode appears to saturate instead of decaying (numerical, `verify/c1_shell_nonlinear_long.log`, t up to 3000, oscillating field between 4.0e-4 and 5.1e-4 after t = 800 at the finest time step). A second shell with half the growth rate behaves the same way up to t = 6000 (`verify/c1_shell_nonlinear_second.log`), with one caveat: it was run at one time step only, and a slow drift of its mean field ends 2.5 times larger than the oscillation. In the first shell that drift is a time step error. This suggests that persistent motion exists. It proves nothing about infinite time.
