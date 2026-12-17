# Reentry for the exact second reflection

Use [the question](STATUS.md), then read the [paper](paper/main.pdf) in this order.

1. Pages 13–15, especially Theorem 8 and (26), give an obstruction and the specific nonlinear equation that remains. Check composition order with $M=R_0B$ and $U_Mh=h\circ M$. The terminal test vectors are pulled back by the actual map. The even projection of a pulled-back odd test is small. Compactness applies to the finite-time gravitational contribution. No nonlinear Fréchet differentiability claim in $L^2$ is used.
2. Pages 3–8 give the finite-width construction. Check the evaluation representers and all four columns in (9), the use of zero-spin variations, the conditioning on one coordinate for multiple roots and the large-degree operator bound. In the fixed-time version, check specifically the cross terms when changing a stream while keeping the original basis. An inverse at the adjusted stream would require a new proof. Only the original operator is inverted.
3. Pages 8–11 give the physical transfer. Try to break the weak pairings in (20), the strong phase upgrade, the time order in the support argument and the small Brouwer ball. For the dense list test whether a linear combination annihilates every lift. The list is chosen to avoid this. Keep the dependencies in [the audit record](verify/AUDIT.md) distinct.
4. Pages 12–13 give the slow twist computation. Check the sign of the transformed kinetic term and the cancellation of the mixed frequencies. In the spherical comparison on pages 15–16, the real primitive has a $2\pi J$ increment. The intervening particle path need not have a well-defined global stellar angle.

## Next attack

Keep a **single** physical amplitude and the two reflection planes fixed. Fix an approximate shot from the construction. Write $h=\widetilde f-f$, with both launches even at zero. On the uncorrected flow define $K_h$ as in (26). The signed gravity error must belong to the range of $1-U_M$. The raw phase defect is already in this range.

First test the sum of $K_h-K_h\circ B$ along actual closed and nearly closed $M$ chains. On a closed chain the sum must vanish, even if the defect of the base launch is nonzero. On a near closure keep the $C^1$ endpoint error proportional to the closing displacement. For a prescribed source, uniform boundedness of its Abel sums in $L^2$ is an exact linear range criterion. The criterion is silent about self-consistency and the size of the $C^1$ solution.

A useful advance would be a bound for this **specific source**, or a mechanism cancelling its resonant part. Test whether the approximate invariance of the launch itself suppresses the long-chain contributions of the gravitational response. A general same-norm right inverse with finitely many extra controls is ruled out by Theorem 8. On the secular side, a second approach is to detect or exclude the splitting of a rational circle in Proposition 7. Computing just the mean twist cannot decide splitting.

For a decisive construction retain an absolute force gap in one common box while the complete terminal defect goes to zero in a compact class of initial data at bounded positive physical times. Alternatively find another invariant mechanism with the same all-time conclusion. Bounds allowing different amplitudes at each horizon still leave the question open.

## Integrity

The two prior freezes and all 29 baseline manifests are checked by the project handoff. The starting hashes are in [the baseline log](notes/BASELINE.log). The dependency copies are byte-identical sources for reading. Their original relative links refer to the larger project. Use `sh verify/reproduce.sh` from this packet root. Preserve this packet when making further research changes. No external model review was initiated.
