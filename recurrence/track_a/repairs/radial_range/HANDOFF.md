# Successor copy for Track A

The source packet and the independent report remain frozen. This copy includes the corrected shell proof of chains Lemma 6, using one-dimensional radial Hölder after integration on each spherical shell. The critical condition is p > 3. Use the [revision instructions](../README.md) in place of historical build paths and review status below.

Theorem 7 uses the proof of the Forward XIII shell estimate at radius aε and the stated inputs of XII and XIV. Its finite list of returns cannot be iterated at fixed amplitude by this theorem.

## Archived entry follows

# Reentry after the detuned construction

Start with [Theorem 7](paper/main.pdf#page=15), [the angular construction](paper/main.pdf#page=9), and [the one-winding test](paper/main.pdf#page=18). The physical goal is a uniformly confined, connected, arbitrarily phase-C¹-small star with repeated positive force separation on one fixed solution. The alternative is forward relaxation on a stated open class. Both remain open.

## Decision for the next attack

The arbitrary zonal function in the old equation (45) generically fails. The extra nonzonal launch term at the exact angle also fails in the class of Theorem 5. The new angle and nonzonal correction together survive every algebraic solvability condition we derive. Another fixed-order power series test on that branch is unlikely to decide exact recurrence.

1. **Work at one fixed η and on one action patch first.** On the common angular strip, compute the actual period map for the detuned field, with the moving frame included. The period used in §9 is eight observation steps. Pick a latitude with nonzero twist and a regular initial population. Solve the lifted longitude equation for one winding. Trace minus two at a closed point equals the latitude derivative of the longitude output times the longitude derivative of the graph residual. Individual closed points always exist. An exact invariant with strictly monotone latitude requires the entire graph to close.
2. **Calibrate resolution before trusting any zero.** The scale in (48) is at most exponential in the number of map iterates. Compare the kicked cylinder and the conjugate twist in the winding test. Keep errors in the time dependence, the action integrals, the field, the angular tail and the graph inversion separate. Extract a nonzero Fourier coefficient or a trace difference with error below its magnitude. Track constants in Corollary 9 before trying to extend a result from a comparison field to an analytic neighborhood. The projected force difference of a trial population and the true solution need not be bounded on a common complex strip by an L² estimate.
3. **Distinguish the two outcomes.** A rigorous splitting on the recomputed field rules out that exact candidate. Exclusion of a whole corrected branch needs uniform control of the admissible adjustments. A zero at one phase or finitely many actions is insufficient for an exact solution. In the positive direction seek a single-valued angular invariant across all resonant latitudes that reproduces its own polarized field.
4. **Keep the physical problem separate.** Even exact angular closure needs cancellation along the actual six-dimensional characteristics. See the finite-chain calculations in the [prior source](notes/inputs/chains.tex). Theorem 7 passes prescribed finite tests by an order of limits that cannot be iterated at fixed amplitude. For an exact second physical reflection the solution would repeat up to a fixed rotation by uniqueness, so confinement over one period and a genuine force gap inside it would suffice.

## Suggested independent review

Use a disposable extraction. Compare PACKAGE.sha256 before and after. Start with the strongest claim a reader might overinterpret, namely Theorem 7. Verify the prepared-input assumptions, the uniform convex tangent on the vacuum, the extension of the positive shell bound to $a\varepsilon$, signed work for the complement, the quantifier selecting one smooth launch, and the odd projection in the translation argument. Verify in the attached sources how much of Forward XIII and XIV this uses.

For Theorem 6 derive the pulled-back equation independently. Test the resonant and spin rows, the static restriction, the loss of two powers per order in η², and the three error inequalities in §7. For the obstruction, try to break the uniform radial regularity near the reflected cutoff, the weak reduced-inverse remainder, and the two separate open-set arguments of §4. Allow the witnesses and the wave ratio to vary with the perturbed stream. In Theorem 5 check the endpoint projection with no cubic bound on the unknown. For §9 check the complex domain for r iterates, both cap orientations, the derivative identity and what an observed splitting can actually reject.

## Local checks

From the packet root run **sh verify/reproduce.sh**. It compares each diagnostic log bytewise, checks the hashes and compares the extracted text of the PDF to a three-pass local rebuild. The Python override is RADIAL_RANGE_PYTHON. All temporary builds go to a new subdirectory under the sibling work/radial_range. The four sources in notes/inputs are pinned copies for reading. Relative paths inside them refer to the larger project. Use [the audit notes](verify/AUDIT.md) for the limits of the checks. No external review is implied.
