# Successor copy for Track A

The source packet and the independent report remain frozen. This copy includes the corrected shell proof of chains Lemma 6, using one-dimensional radial Hölder after integration on each spherical shell. The critical condition is p > 3. Use the [revision instructions](../README.md) in place of historical build paths and review status below.

## Archived entry follows

# Reentry after the two falsification tests

Read [the status table](STATUS.md), [Theorem 13](paper/main.pdf#page=19), [Proposition 14](paper/main.pdf#page=23), then [the physical chain test](paper/main.pdf#page=2). The goal is one uniformly confined classical star per initial tolerance with repeated force separation modulo fresh rigid motions, or a proof of relaxation in the specified class. Long finite intervals reached by changing launches do not suffice.

## First live calculation

The order-two quadrupoles now have equal and opposite speeds on a fixed smooth stream by Lemma 11. At angle π/4, the first new resonant odd reading is (44). Theorem 13 rules out its cancellation by any scalar zonal adjustment in (36), any change of the dipole at that order, any bounded cubic correction and the full neighborhood (37).

1. Solve or obstruct (45) on the smooth action patches, keeping the exact spin constraint and polarized response. Use the full radial Gram kernel. The two-point model makes a good positive control. The two independent coefficients multiplying D in that model are about −1.491 and −15.545 for unit mode amplitudes. They are ratios H/D. The common-coefficient control fails.
2. For a negative test, with the operator on H denoted by L, seek bounded action tests w for which the absolute pairing with the known right side divided by the L¹ norm of the adjoint applied to w diverges. Use the stellar action measure. Include the action-dependent radial averages x,y and the two different resolvents. Conversely a uniform bound on this quotient for all L² tests gives a bounded H by extension from the image of the adjoint in L¹ and duality. A small residual from an unconstrained matrix inversion alone has little value. Check the norm of H as the action width is kept fixed and the resolution increases.
3. The remaining second-order freedom includes an order-four azimuthal component. If (45) fails, compute its contribution to the cubic orders two and six before rejecting the rational construction. If (45) holds, the polynomial in Proposition 14 matches to fourth order. Exact continuation at fixed nonzero amplitude is still needed. The unavoidable spread of return angles in [the predecessor](notes/inputs/two-reversals.tex) also motivates testing other rational circles.
4. A plane solution still needs a physical correction. Apply (1) on a fixed approximate shot. Pair cycles first. On asymmetric near-cycles retain the endpoint difference. Theorem 2 controls selected finite lists at the star. Track the constants, repeated encounters and projection of the recomputed force along much longer chains before inferring any inverse. A separate rejection certificate is the nonzero local degree test on p. 2.
 
## Check before relying on a result

- Physical Theorems 2–3 use compact classical solutions, the central twist and short-interval transport. They do not invoke secular averaging.
- Results 5–14 concern the plane equation. The functions there are transported populations, with all angular velocities computed with the polarization term. At the edge the linearized waves need not be continuous functions of Cartesian phase coordinates.
- Corollary 15 takes the invariant-test limit from [Forward XIV](notes/inputs/forward-xiv.tex). The order is fixed M, sufficiently small fixed η, then sufficiently small ε. A proof of the quoted limit is outside the scope of the present self-check.
- To reproduce locally, run `sh verify/reproduce.sh` at the packet root. It checks the manifests, compares all logs bytewise and compares the text of a separate three-pass PDF build. It uses low-priority single-threaded commands and a new scratch directory in the sibling work tree. The Python override is `CHAINS_PYTHON`. The two included dependency copies are source snapshots. Their original relative paths refer to the larger project.

Preserve the source packet and the older pins. Record any new research or review in a separate successor. No external reviewer has been contacted.
