# Circular concentrations and the cost of reversing a growing branch

13 December 2026 · [Frequency paper](paper/main.pdf) · [Branch paper](paper/branch.pdf) · [Author audit](verify/AUDIT.md) · [Reentry](HANDOFF.md)

**Conditional manuscript result.** For the prescribed weakly counterrotating star with the two-sided trapping-scale force bound, an open circular tangency at nonzero frequency cannot support limiting normalized power unless an exceptional endpoint of another type occurs at the same level in the same degree. This includes an outward first harmonic overlapping regular channels, and a multiple shift with mixed second spectrum. Independent verification is pending.

## Frequency result

[Theorem 1](paper/main.tex) uses δ comparable with ε³, B ≤ Kδ², the past law, compact margin and derivative assumptions in §1. The quantity is the time integral of squared force in one degree and axial order, scaled by δ/(4πB²) and localized in physical frequency. No future visits, simplicity, degree cutoff, monotonicity assumption beyond the cited geometry, or prior directional exclusion are needed.

The proof uses XXV Proposition 3, the stellar charts, signed response, XXVI and the contact regularity and jet calculation of §2 of [the circular paper](../circular_return/paper/main.tex). It does not rely on the nonlinear projection and higher-order elimination steps of that paper. A short average of the force under free stellar flow, an action tube of harmonic-dependent width, and localization to physical length O(ε^(2+1/32)) give the extra gain for the actual adjoint row.

Combining with the earlier finite list still leaves central and corner values and stationary points on the open vacuum edge. A simultaneous endpoint at a circular level is excluded from this new theorem's hypotheses. Slow power without visits and short force peaks remain separate questions.

## Self-consistent branch

[The companion note](paper/branch.tex) evaluates the two-action determinant on the actual growing branch from XVIII §9, conditional on that construction. Two detunings differing by one growth rate give a positive normalized limiting determinant. The limit is sequential, first far back on each branch and then small streaming. The localized phase mismatch at the starting time has lower bound of order A₀ ε^(4/p−2) in Lᵖ. A₀ is the extrapolated branch amplitude at that time.

Theorem 2 bounds the cost of erasing this mismatch over any later classical interval. It is a necessary cost. No upper bound here keeps the actual trajectory below that cost through a large excursion. The phase gap is distinct from an absolute force gap after translations and rotations.

**Rung 7 is open.** We have neither an orbit with infinitely many absolute force gaps and uniform future confinement, nor convergence to a selected equilibrium for an open class. Both drafts and all tests are local. No registry, release or submission change was made.

Run `sh verify/reproduce.sh` in this directory to check the package, compare six new and eight inherited logs and build both manuscripts in isolated scratch.
