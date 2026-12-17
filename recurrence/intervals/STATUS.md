# Independently visible oscillations in a dilute stellar envelope

14 December 2026 · Author proof and diagnostics · Independent verification pending

[Five-page extension](paper/main.pdf) · [Input manuscript](../annular/paper/main.pdf) · [Author audit](verify/AUDIT.md) · [Reentry](HANDOFF.md)

For any fixed finite m ≥ 2, Theorem 1 constructs smooth data near each compact isotropic polytrope with 1 < k < 7/2 in phase C¹, H¹ and L¹. The force approaches the reference force in C² and L². These smallness statements hold uniformly in time across a sequence. In every single example, the limiting set of force shapes modulo translations and rotations contains a copy of the closed m-dimensional cube. At every actual time its density has trivial stabilizer in SO(3).

The positive phase set is connected, every nonempty velocity fiber is connected and the spatial positive set is one fixed ball along each solution. The solution has the stellar mass and energy with zero center and both momenta. The spatial radius tends to infinity across the examples. **This construction leaves open the combination of uniform spatial localization across data and smallness in phase C¹.** No claim is made about genericity, shape-gap size across the family or infinitely many clocks in a single solution.

The only theorem input from this project is [An oscillating outer layer](../annular/paper/main.tex). The ingredient added here is a pair of local controls matching the potential and enclosed mass exactly between neighboring harmonic intervals. The inner profile is a small dilation of the stationary primary. In each transition the old angular law is adjusted without opening a velocity gap. A direct formula recovers the relative positions from disjoint parts of the density gradient.

Run `sh verify/reproduce.sh` here for the local checks. The control calculation imports the pinned band diagnostic from the companion packet. The complete review archive includes both manuscripts, both scripts for reproduction and the seven numerical tests. This is a local research record, with no release or independent audit of either paper.
