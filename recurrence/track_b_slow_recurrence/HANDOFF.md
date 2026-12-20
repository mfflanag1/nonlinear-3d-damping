# Reentry for the shape-oscillation package

18 December 2026 · Analytic draft · Review pending

Read [STATUS.md](STATUS.md), then [the paper](paper/main.pdf) and [the proof audit](verify/AUDIT.md). The local draft uses only analytic input from the earlier all-time and slow-drift manuscripts. Their statements used here are collected in §§2 and 4.

## Main steps

1. In §3 the full static Green operator on a compact regular label rectangle has rank at least two by distinct outer turns. Positivity on the small rectangle makes its top eigenvalue simple. Two positive frequencies exist with overlapping label support.
2. Linearization about \(Jn_3\) on the rectangle is skew. Inserting both rotating quadrupoles gives a cubic torque proportional to the difference frequency times its sine. The bounded odd primitive removes the order-\(\varepsilon^2\) residual. The remaining error grows at most like \(\varepsilon^3|\tau|\exp(C\varepsilon|\tau|)\).
3. Two equivariant linear extractions of the field recover the leading quadrupoles. The norm of their sum is rotation invariant, so the argument permits a different rigid rotation at every observation.
4. For the physical proof the key new test in §5 follows the actual smoothed projection on successive blocks of length \(\delta^{-1/2}\). Its area-preserved norm and near-constant pairing with the physical phase error force a power approximation by the energy budget. The test can be chosen using the physical trajectory because the imported block bound is uniform in the test norm.
5. Section 6 closes the estimates twice. Bounded angular transport and comparison in angular \(H^{-1}\) suffice for fixed profiles. For the beating family the skew term and the bounded odd primitive give the longer interval, since the actual projected velocity then has only order-\(\varepsilon\) strain.

## Review priorities and open decision

- Verify the imported analytic block estimate and the all-time clipping and tail bounds. Then check the action and angular smoothing scales in §5, including the one-sided negative-time block argument.
- The arbitrary finite train does not imply persistent recurrence on a single slow orbit. To improve the result one must control the nonlinear phase and transfer to higher harmonics beyond the current comparison time, or construct another invariant family. The two-profile dipole and quadrupole system cannot close exactly in a nonrigid way.
- A power-law tracking result for one fixed nonrigid slow solution is a separate problem. The larger physical horizon proved here is for a shrinking visible component relative to the dipole.

## A precise route to a periodic orbit

Appendix A shows why allowing smooth odd harmonics cannot save the two overlapping eigenprofiles in §3 if no higher even degree develops. Its final construction uses just three projective directions, below the four needed for polynomial interpolation. For each of three disjoint active sets, the other two profiles must produce the same response there, with a nonvanishing difference from the active response and a bounded quotient. See the displayed conditions in §A.1. They use the full dressed inverse from §2. Establishing these pointwise conditions or ruling them out is the key unresolved step in this construction.

## Replay

Run in this directory.

~~~sh
shasum -a 256 -c PACKAGE.sha256
sh verify/reproduce.sh
~~~

The replay checks recorded outputs, recompiles with shell escape disabled and renders every page in disposable local storage. The optional --pdf flag omits the diagnostic runs. All work is isolated to this package. The result carries no submission or release authorization.

The [local receipt](milestone.json) uses the historical base in the earlier Track B record. It remains unfiled and would require a current revision check before use.
