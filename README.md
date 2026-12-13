# Nonlinear gravitational Landau damping in three dimensions

**Research snapshot, 13 December 2026.** The qualitative forward problem for a single confined star remains open. The latest arguments are proposed manuscript proofs awaiting independent review.

We study the attractive Vlasov–Poisson system near a compact isotropic Lane–Emden star with kinetic index $1<k<7/2$, without a central point mass. For the current problem, allow translations and rotations at each observation. Does the gravitational field of every sufficiently small classical solution with a connected occupied region and one compact phase bound for all future times approach a limiting equilibrium shape?

## Where to start

| Read | Main question | Limitation |
|---|---|---|
| [Forward XVII](passage/paper/main.pdf) · [status](passage/STATUS.md) | Can a solution enter a neighborhood of a counterrotating equilibrium and leave along a prescribed tail? What would a rapid return preserve for each particle? | The long visits use different initial data. For one confined solution the repeated shape changes shrink in absolute size. |
| [Forward XVI](tumbling/paper/main.pdf) · [status](tumbling/STATUS.md) | Can nearby equilibria with the same density have unstable quadrupoles and arbitrarily delayed departures? | The instability is at streaming equilibria. The delayed family has a confinement bound through the observations only. |
| [Forward XIII–XIV](beyond/STATUS.md) · [XV](beats/STATUS.md) | What happens on long intervals as the initial amplitude tends to zero? | Slow evolution and delayed lower bounds do not decide the fixed-datum limit. |
| [Forward VI](core/STATUS.md) · [X](pulses/STATUS.md) · [XI](rigidity/STATUS.md) | Which oscillations, rate obstructions and rigidity results survive in a confined star? | Phase oscillations can be invisible in the field. Check the data class and support hypotheses separately. |
| [3D wave operator](STATUS.md) · [revised necessity analysis](tail_v2/STATUS.md) · [quantitative inverse](quantitative/STATUS.md) · [nonlinear response](response/STATUS.md) · [explicit parameters](explicit/STATUS.md) | Which prescribed outgoing profiles give rapid return? | This direction starts from selected scattering data. Older status files record the questions as of each version. |

Earlier forward work is in [I](forward/STATUS.md), [II](slow/STATUS.md), [III](rotating/STATUS.md), [IV](separation/STATUS.md), [V](satellites/STATUS.md), [VII](transfer/STATUS.md), [VIII](envelope/STATUS.md), [IX](rim/STATUS.md) and [XII](windows/STATUS.md). The original [handoff](HANDOFF.md) covers the first 3D manuscript. For the live question read [the recurrence handoff](handoff/CODEX.md).

## Review and reproduction

The tag `forward-xvii-audit-20261213` points to `8a08350edbb137d532c1f3ef08351d71f1d4c939`. This is the research baseline. Follow the [independent audit instructions](handoff/AUDIT.md) to work on an exact copy and the [review intake instructions](handoff/INTAKE.md) when the report arrives. No independent verdict for XVI or XVII is recorded here.

From the repository root, verify the tracked manuscripts, release files and two earlier review snapshots with a POSIX shell, Git and shasum.

```sh
nice -n 10 sh handoff/check.sh
```

On the project Mac the two latest builds use the designated Miniforge Python with NumPy and SciPy, pdfLaTeX and Poppler. The scripts compare the saved logs exactly, scan for warnings and compare extracted PDF text. Run them on an isolated export as in the audit instructions. Other platforms may need a different interpreter path in a disposable copy and can differ in last digits. These checks establish reproducibility only.

The archive includes 29 release manifests, historical frozen snapshots, earlier review reports and test material. It omits temporary build trees, redundant reproduction copies, the radial revision workspace and sibling projects. The older freeze scripts also check `ORIGINALS.sha256` against the entire historical machine workspace, including scratch files. That last step is local to the original machine. The portable check verifies the frozen packet and snapshot separately. Earlier [universal](independent_audit_universal_20261212/REVIEW.md), [quantitative](independent_audit_quantitative_20261212/REVIEW.md) and [response](explicit/audit/REVIEW.md) reviews have their own scopes.
