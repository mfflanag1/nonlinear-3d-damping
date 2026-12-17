# Sharp all-time bound for the orbital force error

14 December 2026 · [Paper](paper/main.pdf) · [Source](paper/main.tex) · [Author checks](verify/AUDIT.md) · [Guide](HANDOFF.md)

Proposed result, pending independent review. Fix the stellar mass and energy, the volumes of all phase superlevels above a decreasing threshold a, and any finite list of power integrals with exponents p > 1 excluding 1 + 1/k. The [Casimir paper](../casimirs/paper/main.tex) gives a sharp asymptotic bound on exterior mass. Here Theorem 1 adds a second term for the global force error relative to the polytrope, modulo translations. Rotation has no further effect since the star is radial.

The force error is at most a constant times a^(1/2+1/k), uniformly for all time. The paper identifies the optimal coefficient in terms of the largest transverse eigenvalue of the compact response and the one-dimensional constrained minimum. Both coefficients of the joint inequality are sharp. This is a bound as the level varies, with no assertion of decay in time.

The mass endpoint uses the periodic outer family, with a radius depending on the datum. The force endpoint is attained asymptotically by data converging in C¹ with a common compact phase bound through any prescribed finite observation time, choosing the threshold sufficiently small after choosing that time. These latter data need not recur, and their support after the observation interval is uncontrolled. The argument for the force endpoint uses the low-profile approximation in the Casimir paper and is independent of the periodic construction.

Run `sh verify/reproduce.sh` with the adjacent casimirs folder present. This is a research draft with two new controlled tests.
