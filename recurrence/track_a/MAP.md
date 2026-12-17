# Decision map for one classical star

## The quantifiers

Fix an isotropic Lane–Emden star, \(1<k<7/2\), no point mass, fixed stellar mass, zero barycenter and momentum. The strict negative target requires, for every prescribed Cartesian \(C^1\) tolerance, **one launch** with connected positivity and an all-time compact phase box common across tolerances. There must be a constant \(c>0\) for that launch and two sequences tending to infinity with
\[
 \inf_{Q\in SO(3),y\in\mathbb R^3}
 \|F_{t_n}-QF_{s_n}(Q^{-1}(\cdot-y))\|_{L^2_x}\ge c .
\]
The gap can depend on that launch. Spin is an additional constraint when requested. A positive theorem needs an open class in a specified launch topology, confinement, one selected shape, and an equilibrium carrying it. The simple stationary targets in the new criteria are bounded distributional solutions. A demand for a classical equilibrium would need a further regularity argument. Rates pose another question.

## Shortest path through the new work

1. **Keep a common box.** Use one sufficient condition in the next table, or prove the box separately. A finite list of observations proves none of the infinite budgets. The tests run up to a proposed first loss, including the needed last partial interval or a separately controlled remainder.
2. **Test one shape.** For \(q\ge p\) define \(A(p,q)=\min_Q\int\rho_p(QU_q-U_p)\) with \(QU(x)=U(Q^{-1}x)\). [Decision Theorem 1](decision/main.pdf) shows that \(\lim_{P\to\infty}\sup_{q\ge p\ge P} A(p,q)\) is zero exactly when one shape is selected. Positive values in that limit give the requested separation on this orbit. This is an exact identity and compactness argument. The hard part is obtaining the sign from dynamics.
3. **Identify the shape.** If the field settles in one fixed frame, averaging produces a stationary realization. Otherwise [Decision Theorems 2 and 5](decision/main.pdf#page=2) answer whether a cluster potential admits a bounded equilibrium of a chosen height, with an optional stronger test using all convex mixing inequalities. Failure at one height does not exclude higher ones. A failure can force continuing motion through orientations without a shape gap. [Theorem 7](decision/main.pdf#page=7) gives a finite exclusion alternative for realizability by *any* whole-time bounded weak motion with the prescribed shape. The motion may have a different launch.
4. **Shortcut for a negative result.** For a centered cluster and a smooth vector test \(b(x)=\chi(|x|)x\), set \(c=\int b\rho\), \(p=\int Db\,F\rho\), \(D=\int\|D^2b\|\rho\). A strict inequality \(c\cdot p>4R\|F\|_\infty |c|D\) with spatial support radius \(R\) forces departure in bounded time, even with fresh rotations. [Decision Theorem 6 and Proposition 8](decision/main.pdf#page=6) reduce this route to unbounded visits to **one** such neighborhood by one confined solution. The exhibited initial data have exactly the stellar positive set. They supply one visit at time zero.

## Five ways to close implications

The constants, definitions of stopped times and observation ranges in each linked paper control. Smaller tolerances may depend on the fixed prefix length. A condition measured along the actual solution is an extra hypothesis.

| Available input | Conclusion | Missing implication |
|---|---|---|
| [Low temporal frequencies, Theorem 1 and Corollary 2](gap/main.pdf) use an upper stellar energy ceiling below \(e_0/2\), and compare the integrated filtered radial and dipole force to the full force error. | On every eligible interval the filtered field costs \(C\sqrt\varepsilon+C\varepsilon^{1/6}\int\|F-F_*\|_2\). A fixed positive relative contribution controls the full integral. The stronger relative condition with spatial supremum prevents first escape. | No fixed fraction follows for arbitrary launches. The constant radial component, higher degrees, and frequencies outside the filter can carry the error. |
| [Overlapping snapshots, Theorems 3–4](snapshots/main.pdf#page=4) assume a small signed budget. Theorem 4 uses a launch collar and one signed frozen-trajectory impulse supremum per actual integer snapshot, measured on all occupied labels and partial times. | Confinement and, in Theorem 4, uniform convergence of all particle energies and of the field. Theorem 3's weaker positive budget gives confinement and leaves a shape test. | Frozen snapshots must come from the same true orbit. Iterating the free surrogate is unjustified. The required impulse sum is unknown from launch size. |
| [Signed work, Theorems 1, 2 and 7](paper/main.pdf) assume a box and measure the spatial mass excess \(H\) on instantaneous energy shells labeled by equal phase volume. | Signed work with the terminal energy weight is comparable to squared force displacement. A rotation correction gives the rigid-motion version. Finite \(p\)-variation with \(p<2\), or a fixed pattern error in \(L^{7/4}_t\) in the stated norm, suffices for selection in the original frame. | A small persistent pattern need not have either path bound. Selection alone does not prove convergence of the phase population. |
| [Signed work, Theorem 12 and Corollary 13](paper/main.pdf#page=15) use \(D_t=\rho_t-\rho_{\mathrm{redistributed},t}\), keeping the energy histogram. Mean deviation from a fresh pattern on every doubling interval before loss is \(O(T^{-p})\) in spatial \(L^r\), with \(p>1\) for \(r\ge3\) or \(p>3/r\) for \(1<r<3\). | All labels confined, field and energies converge. Patterns can be nonspherical. The local comparison controls changes of the force from changes in this density. | The decay concerns the self-consistent density after redistribution. A bound for free phase mixing does not imply it. |
| [Surface oscillations, Theorem 1 and §5](carriers/main.pdf) give two different routes. One tests signed work along chains of frozen paths joined by velocity changes. The other measures a relative share of the error in a thin surface annulus, at fixed angular cutoff and away from the radial resonance lattice. | The stated budgets prevent first loss. In the second route the true force error is integrable in the spatial supremum norm. A fixed leading carrier with nonsummable slowly varying power and integrable remainder is excluded there. | The chain bound requires all lengths and allowed jumps. The annulus observation can miss interior, high-degree or resonant signals. The higher order calculation for prescribed histories is separate. |

## Why the earlier successes do not decide this sign

| Earlier result | What remains |
|---|---|
| [Delayed response](repairs/context/clockwork/rate/main.pdf), Theorem 1, with its stated inputs | One box and connected positivity, arbitrarily late large scaled responses, each solution eventually relaxes. This rules out a uniform inverse-square envelope on that class. The delay changes the launch. |
| [Periodic constructions](../periodic_revision/paper/main.pdf) | Exact returns with a radius growing across tolerances miss the common box. |
| [Branch and transmission reviews](audits/COVERAGE.md), rows 01–04 | A long visit and a local exit supply no repeatable global return. The expanded [transmission argument](../transmission/paper/main.tex) replaces the short transfer paragraph. The long chain remains unevenly reviewed. |
| [Spherical costs and slow dynamics](audits/COVERAGE.md), rows 10–16 | Several estimates apply to the spherical problem, to a special phase law, or to finite slow times. A spherical positive theorem alone would not give an open 3D class. |
| [Chains](repairs/chains/paper/main.pdf), [radial range](repairs/radial_range/paper/main.pdf) and [fixed angle](repairs/fixed_angle/paper/main.pdf) | The detuned finite-list construction chooses the count before the launch. A restricted mirror exclusion does not exclude all recurrent solutions. An orbital-plane solution is still a reduced model. |

## Review standard

A reviewed premise is used only in its stated scope. The [coverage register](audits/COVERAGE.md) records exclusions and related repairs. The five new texts use no historical recurrence theorem for their main implications. [External inputs](audits/SOURCES.md) and [author verification](verify/AUDIT.md) are listed separately. For a focused independent audit use [this prompt](REVIEW.md).
