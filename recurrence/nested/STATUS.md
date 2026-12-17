# Quasiperiodic gravitational fields in one compact star

14 December 2026, Eastern time · Proposed proof · Independent verification pending

[Companion manuscript](paper/main.pdf) · [Periodic construction](../inward/paper/main.pdf) · [Author checks](verify/AUDIT.md) · [Review guide](HANDOFF.md)

**Theorem 1.** Fix any finite integer m ≥ 2. For each compact isotropic polytrope with 1 < k < 7/2 the proposed construction produces one smooth, connected and uniformly confined star per smallness tolerance. Even after translations and rotations, its set of limiting force shapes contains a homeomorphic copy of the m-dimensional cube. Its spatial density has trivial rotational stabilizer at every finite time. This last assertion need not hold at every point in the closure.

The conclusion is for smallness in phase H¹ and every fixed finite Lᵖ, with force convergence in spatial C², uniformly in time. Each solution has stellar mass and energy, zero spin, center and momentum, and a connected positive phase region with connected nonempty velocity fibers. Uniform phase smallness remains open. Increasing the number of nested populations worsens the small scales. No infinite-dimensional cube, common shape separation across the sequence, or open set of recurrent data is claimed.

**Dependence.** The result uses the stationary construction, harmonic lift, estimates and single motion in [the first paper](../inward/paper/main.tex). Proposition 2 of this companion is the additional matching step. It replaces a confined population by an inner confined population with a slightly different clock and an outer one which misses the child. Two angular inversions and a local signed harmonic lift restore the density exactly outside a small ball. The reserve for the last signed term belongs to the entire star. Repeating finitely many times gives disjoint transitions whose spatial centers recover the phases on a closed cube.

Run `sh verify/reproduce.sh` here to verify the three new diagnostics, the companion manuscript and both pinned papers as inputs. The companion has no dependence on the earlier two-sided return arguments, on any spectral exclusion, on the central-force limit or on numerical certification. No public release or external review of these two new papers has occurred.
