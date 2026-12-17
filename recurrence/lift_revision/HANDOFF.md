# Focused review of the revised proofs

Review the [paper](folds/main.pdf) at pp. 18–19 and 22–23 together with the block estimates of §3, the fixed prefix of §8 and the shift bound on p. 17. The [diff](folds/from-audit.diff) starts from the original audited source. The exact [companion source](visits/main.tex) is included for dependence checks.

1. Try to produce a jump in the endpoint lift $D$ when a trajectory crosses the circular point. Separate winding along the family of **endpoints** from winding in **time**. Check the sign of the tilt at both ends using $S'=\sigma(j_0-J)$, also for negative twist.
2. At a switch, consider all tied minimizers, including sequences approaching the angle from opposite directions. Verify that the common terminal lift can be fixed by simultaneous full turns. Check compactness for each finite partition before using local constancy. No continuous choice of minimizing trajectory is required.
3. Attack the comparison on disconnected sets of staying starts. A small difference of primitive values bounds real cost excess only after the two lattice values have been identified. Check the improved tube margin on that subset and the order of the choices of threshold and $\alpha$. For Theorem 11 include a rapidly varying terminal shift near a turn.
4. For Theorem 14 use the original comparison angle throughout the appended steps. Check the cases of a terminal boundary crossing, degree different from one and degree one separately. In the winding estimate try a curve with backtracking and a full terminal circle. Track the sign of the positively oriented launch oval removed from the cycle.
5. Distinguish a proof failure from an unexamined dependency. No fresh independent verdict is claimed for the new source. The rate in Corollary 15 remains launch dependent.

From a fresh extraction run `sh verify/reproduce.sh`. All builds and patch operations use a disposable sibling work directory. The archive has its own digest. Preserve the original single-orbit ZIP, both earlier correction archives and the independent audit. No external contact or registry change is needed.
