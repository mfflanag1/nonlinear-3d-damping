# Successor copy for Track A

The source packet and the independent report remain frozen. This copy includes the corrected shell proof of chains Lemma 6, using one-dimensional radial Hölder after integration on each spherical shell. The critical condition is p > 3. Use the [revision instructions](../README.md) in place of historical build paths and review status below.

Theorem 7 uses the proof of the Forward XIII shell estimate at radius aε and the stated inputs of XII and XIV. Its finite list of returns cannot be iterated at fixed amplitude by this theorem.

## Archived entry follows

# Radial averages and resonant returns

16 December 2026 · Local research manuscript · Independent proof review pending

**Rung 7 remains open.** The new physical statement is an arbitrarily long finite list on one launch per list. It gives no single launch with a nonvanishing force gap infinitely often. No open set of full three-dimensional data has been shown here to select an equilibrium.

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Reentry and review](HANDOFF.md) · [Checks](verify/AUDIT.md) · [Starting problem](notes/CONTRACT.md)

## What the manuscript establishes, subject to review

| Where | Claim | Scope |
|---|---|---|
| [Theorem 1](paper/main.pdf#page=2) | Equation (45) of *Particle chains and orbital planes* has no action-dependent zonal correction even in L², for a residual set of tuned smooth streams. This holds simultaneously for nonzero mixtures of both waves. | Genericity is in the stream in a fixed support class with spin and frequency constraints. No individual numerical stream is certified. The two-point model does admit cancellation. |
| [Theorem 5](paper/main.pdf#page=8) | At the rational plane π/4 a fourth-order obstruction persists even with fixed nonzonal odd corrections at second order. | Fixed step-two profile with all angular derivatives bounded, bounded height, small second-order neighborhood, return time within order η². The angle is within a sufficiently small profile-dependent multiple of η². This leaves other even corrections and rough sequences open. |
| [Theorem 6](paper/main.pdf#page=9) | Moving the second plane by δη²T₀, for large fixed absolute δ, allows a formal construction to every order. Exact plane transport follows an analytic comparison up to time c₀η⁻² with error at most C exp(−c/η). | Fixed finite-width stream with the strict spectral gap (3). The gap is constructed on each star. There is no limit at a fixed nonzero η in the truncation argument. |
| [Theorem 7](paper/main.pdf#page=15) | For each sufficiently large N a smooth perturbation of a compact star gives N successive changes of force shape of at least cε/√N. Even visits return within Cε exp(−c√N) of launch modulo a specified rotation, in phase and force L². All particles stay in a common negative energy sublevel during the visits. | The proof uses the prepared-data limit of Forward XIV and the block estimate inside Forward XIII, with the free flow bound from XII. N is chosen first, then the direction, then ε sufficiently small. Neither the allowed ε nor a derivative bound on the direction is quantitative in N. |
| [Proposition 8 and Corollary 9](paper/main.pdf#page=18) | On a twist annulus, solve the lifted one-turn longitude equation. The residual in latitude has mean zero, at least r zeros unless identically zero, and C¹ norm bounded by C exp(−c/η²) for r of order η⁻². A nonunit return multiplier obstructs exact reflection for a regular launch at the tested field. | A diagnostic for the self-consistent field of a proposed exact solution. Exponential sensitivity bounds require a common complex domain. A calculation on the truncation by itself cannot exclude an adjusted solution. |

## What changes in the physical problem

The star is isotropic Lane–Emden with $1<k<7/2$, without a point mass. The new direction is supported on the occupied interior in Cartesian phase coordinates. Its perturbation preserves mass, center, momentum and spin, the initial positive set is connected, and the launch can be arbitrarily small in phase C¹. It has simultaneous inversion and one reversing symmetry. There is no spherical or axial symmetry assumption on the force. Force comparisons minimize over fresh translations and rotations. The physical time between successive observations is $T_0/\varepsilon$.

The main extra steps in §8 are strong **unweighted** phase convergence for prepared sequences, a signed work argument giving confinement over any fixed slow interval for these sequences, and selection of one smooth direction per requested observation list. The instantaneous comparison is recomputed along the true solution. No step replaces the launch after a visit.

The all-time problem requires one fixed solution, two sequences tending to infinity with a positive absolute force separation modulo rigid motions, and a common box for every occupied particle for all time. A proof of relaxation on a specified open class is a separate way forward. A family whose observation length diverges while its amplitude and separation go to zero decides neither question.

## Evidence

Six reproducible checks include a full polarized Galerkin solve and a separate integration of its nonlinear evolution. The corrected cubic launch shows a fourth harmonic defect of order six in the time-domain test. Removing its nonzonal term and re-solving the other conditions gives order four. These finite calculations do not establish continuum statements. The local packet is **unreviewed**. No external reviewer was contacted, no publication action taken and no predecessor file revised.
