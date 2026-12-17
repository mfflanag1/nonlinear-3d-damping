# Handoff · Track B Positive

17 December 2026 · Local research draft for independent mathematical review

Start with [the two theorems on page 2](paper/main.pdf#page=2), [the contract table](STATUS.md) and [the attempted falsifications](verify/AUDIT.md). The proofs are self-contained apart from the cited classical existence, projected Hessian, qualitative orbital stability and standard mathematical tools. The earlier Track A manuscripts are read-only context. Nothing here addresses perturbed equilibria or periodic shell construction.

## Priority review

1. **Try to break the defect cancellation on pages 4–5 and 9.** Check the generator sign from (14), the real multiplier on the complement of its pole, the separate commutations for energy and torque, and the common zero set of the compactified residuals. Test a packet concentrating at frequency zero with bounded phase norm and drifting angular content. Equation (9) must use a fixed finite family before Plancherel. Check (20) and its zero-trace extension if the reduction survives.
2. **Try to break the launch theorem on pages 3–4, 6–7 and 10–12.** Vary the inner turning radius at fixed outer radius through a surface crossing and test the uniform derivative order. Audit the Hessian normalization (13) with and without the transported exterior tag. Check the moving endpoint potential in (21), the two-time phase-volume bound (25), and the estimate on every last partial interval before first attainment.
3. **Check the distinction between local and global tests.** Verify the cutoff derivative, center velocity and compact shell bound (16). A very small mass may have a large first moment. Check the unconfined quadrupole argument in (26)–(28) and keep the radial term on page 14. The improved bound at the old bandwidth is restricted to Corollary 11.

## Reproduce in isolation

Run `sh verify/reproduce.sh` from this directory or a disposable copy. The runner uses only these files and creates a temporary directory inside its own packet. No prior project tree or network is needed. It defaults to the project interpreter when available. Set `TRACK_PYTHON` to another interpreter with the [listed dependencies](verify/requirements.txt) if needed. Recorded tools were Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3, SymPy 1.14.0, pdfTeX 1.40.29 from TeX Live 2026 and Poppler 26.02.0. The [replay log](verify/REPLAY.log) records mechanical checks. [PACKAGE.sha256](PACKAGE.sha256) covers all delivered members except itself.

## Reentry after review

The main remaining forward question is whether the tag and impulse budgets can be restarted without a fresh launch assumption. Even at first exit the original tag keeps its height but the energetic cost of the remaining phase error has grown. Track its actual work across successive intervals and the change of the star-relative budget. A new positive result would need a summable estimate or a different control of repeated excursions. For all-time translated observations determine whether the cumulative momentum outside the centering ball is integrable. Neither small instantaneous speed nor total momentum zero supplies that conclusion.

The local milestone uses the lane identification and provisional base in the previous Track A receipt. No live registry revision was queried. Reconcile it before any later filing. The packet has no independent proof review, submission approval or release authorization.
