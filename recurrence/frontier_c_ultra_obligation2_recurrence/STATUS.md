# Stationary competitors for screened stellar launches

20 December 2026 · C4-U · Analytic draft, independent review pending

[Paper](paper/main.pdf) · [TeX](paper/main.tex) · [Working verdict](../work_c4u_obligation2/VERDICT.md) · [Proof checks](verify/AUDIT.md) · [Replay](verify/REPLAY.txt) · [Manifest](PACKAGE.sha256)

**Route C gives an obstruction to stationary exclusion by the stated invariants. Clause 7 remains open for the screened orbit.** A conserved quantity that is insensitive to the initial placement of the exterior cloud cannot distinguish a launch from a stationary phase with the same value of that quantity. Here one can retain the entire height distribution, mass, energy, center, momentum and spin simultaneously.

| Result | Statement |
|---|---|
| [Theorem A](paper/main.pdf#page=2) | Every compact nonnegative continuous input of negative energy with the required zero moments admits a spherical stationary representative under all convex height inequalities. For nonstationary inputs or centered nonspherical densities there is a classical choice strictly below every nontrivial positive-part threshold. |
| [Theorem B](paper/main.pdf#page=2) | Near the given compact Lane–Emden star, at the same mass and with a common initial box, a continuous spherical equilibrium matches all heights exactly. The common support bound for the candidate family follows from the construction. |
| [Theorem C](paper/main.pdf#page=3) | For either screened construction both choices can lie at fitted distance \(\asymp\sqrt\delta\) from the family including independent rotations. The integral on every \(S/\delta\) window is \(\asymp S/\sqrt\delta\) at all start times, while the stationary orbit has zero diameter. The strict classical choice tends to the reference in phase \(C^1\). |
| [Theorem D](paper/main.pdf#page=10) | For axisymmetric inputs a separate weak representative preserves mass at each signed axial angular momentum and all conditional convex inequalities. For aligned dipoles its force is at least \(c\delta\) away. No conditional exact-height or square-root claim. |
| [Section 10](paper/main.pdf#page=13) | Fixed-orbit reduction under symmetry, stationary distributions for all finite lists of advected component labels, and weak closure of exact measurable rearrangements with the right force, energy and moments. |

## Scope

The [contract](../angle_time/notes/CONTRACT.md#L3) requires a positive late fitted diameter on a single screened orbit for each member of a small-data sequence. For the [second-edition launches](../frontier_c_ultra_closure_attempt/paper/main.tex#L347), the stationary representatives are different initial states. Distances are measured against the screened family throughout. The proof shows exactly why the conserved constraints and the departure bound together leave a stationary possibility. There is no claim of accessibility, of future confinement for the launch, of recurrence, or of convergence on any open set. The proof requires no positive verdict on the earlier departure theorem. Its final conditional return implication assumes that bound.

## Check the package

From this directory run

~~~sh
shasum -a 256 -c PACKAGE.sha256
shasum -a 256 -c verify/INPUTS.sha256
python3 -I -B verify/reproduce.py
~~~

The second command checks the neighboring local inputs read-only. Replay uses this package only. It requires Python with NumPy and ReportLab, pdfLaTeX with the packages in the preamble, and Poppler. The recorded environment used Python 3.12.16, NumPy 2.3.5, ReportLab 4.4.10, and TeX Live 2026. Use a matching environment for byte comparison. On the project machine the interpreter was `/Users/maxf/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3`. The [local receipt](milestone.json) is pending and unfiled.
