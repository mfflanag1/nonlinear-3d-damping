# Outer radial orbits and the mass of a stellar shell

13 December 2026 · Proposed proof · Author checks only

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Reentry](HANDOFF.md) · [Audit](verify/AUDIT.md)

This is a one-sided initial value result. The force may be fully three-dimensional. There is no hypothesis of convergence in phase space.

Fix a target polytrope and write a for the radial limit of the angular frequency of precession divided by angular momentum at the outer energy. Assume aR² > 1, proved in §9 for indices sufficiently close to 7/2. At time zero suppose a multiple of the stellar profile is a lower bound locally near every outer diameter. Under the force hypotheses in §1 the multiplier cannot exceed one. At one, the scattering map on this whole family must have a single rotation of all directions and a phase translation on each diameter.

For initial support in a fixed enclosing negative energy sublevel the force hypotheses are small unweighted sup norm impulse and a finite first time moment with an extra log in spatial C¹ on an enclosing ball. This includes decay faster than inverse square by any positive power with small impulse. For unrestricted support see the other two versions in §1.

Corollary 2 gives arbitrarily small nonsymmetric C¹ perturbations with the same occupied set, mass and energy, and zero center, momentum and angular momentum, that cannot satisfy these hypotheses. The sign assumption matters. There is no claim of a specific transition index.

## Limits

The target is the specified stellar field. A different limiting field, slower convergence or a large integrated error remain possible. Confinement of the examples for all future times without the force assumption is open. The result does not give an absolute recurrent force gap. Rung 7 remains open.

Run `sh verify/reproduce.sh` here. The main text cites the external graph selector theorem it uses. The numerical integrator is shared with the earlier twist checks. No previous project theorem is needed for the proof.
