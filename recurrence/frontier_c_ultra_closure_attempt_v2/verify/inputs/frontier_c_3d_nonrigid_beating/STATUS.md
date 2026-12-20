# Beating quadrupoles in a compact star

Research draft of 18 December 2026. Independent review pending. The fixed-launch decision remains open.

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Proof and replay audit](verify/AUDIT.md) · [Handoff](HANDOFF.md)

## Findings

* Theorem 1 takes the provisional finite tracking estimate of Release 32 as input. It confines **all particles** in one box on the entire growing finite train. For suitable radial profiles the actual central inertia eigenvalue spread alternates and the force gap survives independent translations and rotations. The interval has length of order \(\delta^{-1-b}\log(1/\delta)\), the gap has size \(\delta^{1+b}\), and the number of beats grows as \(\delta^{-b}\log(1/\delta)\). Every launch still has a finite proved horizon.
* Theorems 4 and 7, Corollary 5 and Proposition 6 give a necessary limiting transport equation on \(J\asymp\sqrt{\delta}\), an unavoidable phase error of at least order \(\delta^{3/2}\) for compact-action outer targets, a smooth frozen quadrupole correction, and an obstruction to that correction under smooth scaled convergence through \(Y=0\). Here \(\delta\) denotes the field scale on its own inverse clock. Applying these tests to a train with a separate dipole scale requires a separate rescaling.
* Theorem 8 forces the radial mean at each energy to rotate under Cartesian \(C^1\) convergence of the normalized interior profile. A pair of planar speeds with overlapping radial means fails this test. The contract asks for much less regularity.
* Theorem 9 and Corollary 11 determine the low-frequency self-consistent linear quadrupole response for every compact index. A fixed nonzero interior quadrupole drive has a strictly positive energy growth rate of order \(\omega^3\) in the driven linear equation. This rate does not measure loss in an unforced nonlinear solution. The nonlinear resonant bracket and the self-consistent field must cancel in a classical periodic phase solution.

## Operative contract, verbatim

> The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

## Seven checks on the same family

| Requirement | Finding under the stated tracking input |
| --- | --- |
| Classical 3D self-gravity, no point mass | Yes. The launches are nonspherical. |
| Fixed pure star, equal mass, zero center and momentum | Yes. |
| Arbitrarily small Cartesian phase \(C^1\) launch | Yes. |
| Connected positivity and compact launch | Yes. Initial positive set equals the stellar one. |
| One box for the sequence and all future times | Open beyond the finite train. |
| One fixed launch with unbounded observation pairs | Open. Only finitely many separated pairs are guaranteed per launch. |
| Absolute positive spatial \(L^2\) gap after independent translations and rotations at the unbounded pairs | Open. The fitted force gap is absolute on each finite train. |

A future heteroclinic limit modulo rigid motions would have zero late diameter. No open basin of convergence is identified.

## Replay

Run `sh verify/reproduce.sh` in the package. Use `sh verify/reproduce.sh --with-inputs` in the original tree to verify the six pinned, read-only inputs and compare the contract text. The default replay is self-contained given the local tools described in [the audit](verify/AUDIT.md). The evidence receipt is local, unfiled and pending.
