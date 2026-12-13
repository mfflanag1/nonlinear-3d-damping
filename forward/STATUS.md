# Rung 7 — a proposed obstruction on the inverse-amplitude time scale

12 December 2026 · Author self-audit only · Priority and independent review pending

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Checks](verify/AUDIT.md) · [Review guide](HANDOFF.md)

## What the manuscript claims

At every isotropic no-point-mass Lane–Emden star with \(1<k<7/2\), there exist smooth, compact interior perturbation directions \(d\) preserving mass, center, momentum and total angular momentum for which the global classical flow from \(f_0+\epsilon d\) satisfies, for every fixed \(T>0\) and sufficiently small \(\epsilon>0\),

\[
 \inf_{B\in L^2_x}\int_0^{T/\epsilon}
 \|\nabla U_{f^\epsilon(t)}-\nabla U_0-B\|_2^2\,dt\ \ge c_T\epsilon .
\]

The corresponding root mean square error relative to the best fixed field stays at least of order \(\epsilon\). Any estimate of the form \(C\epsilon a(t)\) with locally square integrable \(a(t)\to0\) would give \(o(\epsilon)\) for the integral. This rules out the usual amplitude-linear formulation of uniform forward damping on any full neighborhood containing the ray. It allows a different fixed equilibrium for every member of the family.

1. Theorem 1 uses a smooth quadrupole and a velocity-odd degree-three component supported away from radial and circular orbits. The latter contributes zero initial density and zero total angular momentum.
2. Theorem 4 uses a smooth velocity-even perturbation entirely of rotation degree two. A second, invisible quadrupole is obtained by two fractional integrations and differentiation. It reaches the radial set and is smooth there in Cartesian variables.

A hypothesized small error implies a static field on a slow time scale. Its torque rotates the distribution of orbital planes, creating a density component incompatible with the same static field. The slow equation is derived under the contradiction hypothesis. It does not describe the unconditional long-time limit of general solutions.

## Remaining boundary

A field may still relax for each fixed small datum after an amplitude-dependent delay. Time-dependent modulation, a class with restrictions on the orbital populations, and the radial forward problem remain open. A common bound for both the approach of a moving reference to a final field and the error about that reference would imply a bound relative to the final field by the triangle inequality. The theorem obstructs that combined statement.

No scattering-side theorem, CAP, spectral assumption, frequency inverse or numerical computation is used in the proof. The two numerical programs check specific formulas. The [independent audit of Supplement X](../explicit/audit/REVIEW.md) predates this new argument.
