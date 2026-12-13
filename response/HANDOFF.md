# Review guide for Supplement X

The [seven-page paper](paper/main.pdf) is the proposed new result. The earlier review predates it. The [nineteen-page IX reading copy](referee/main.pdf) incorporates the earlier review's exposition requests in a separate file. The [diff](referee/clarifications.diff) is relative to the frozen IX source.

## Suggested prompt for a fresh independent review

Act as a skeptical specialist referee for the new Supplement X, “The field at the zeros of the free signal.” Read response/paper/main.tex on its own first. Record your preliminary verdict before looking at response/verify/AUDIT.md or earlier reviews. Treat the research workspace as read-only. Run calculations only in a separate fresh directory under nonlinear_3d_damping with low priority and single-threaded BLAS. No external model calls, repository operations or registry writes.

1. Assume the prescribed free field in equation (1) and the stated admissibility conditions. Can you break Theorem 1 without challenging the high-frequency inverse? Give separate verdicts for existence, scattering, the second term, the lower limit and the exact logarithmic rate.
2. In Proposition 2 check terminal compactness, the pointwise-first uniqueness argument in the time-dependent flow, and every exponent in the iteration from energy to uniform density. Try inputs obeying the upper bound but having no nonzero leading oscillation. Check which claims need a free weak limit.
3. Derive the signed second term independently starting with the attractive Vlasov equation. Track the Poisson constant, backward time, the projection onto gradients and the future moment. Check uniformity in t with a filamenting distribution and arbitrary unit energy test. Try a sequence concentrating at spatial scales much shorter than the future time step.
4. Establish or refute strict linear independence of the two spatial directions including the exterior region. Check whether the claimed liminf must use the perpendicular component. Separate exact free zeros, zeros of the nonlinear projection, and minima of the total norm. Check the uniform-norm lower bound without assuming the field is compactly supported.
5. Only after your standalone verdict, verify that the actual IX construction supplies all of equation (1) and the mixing, support and sign hypotheses. State clearly which results from IX are imported. Check the changes in response/referee/clarifications.diff for accidental new assumptions. Reproduce the diagnostics in a copy and design at least one independent falsification test.

Give file and line references for every issue, a concrete counterexample or repair where possible, the strongest statement you would defend, and a list of imports and unverified points. Keep claims about selected final states separate from the forward problem.

## Local checks

Run `sh verify/reproduce.sh` from this directory. It verifies the release hashes, runs two Python programs sequentially and rebuilds both papers on fresh copies under work/. The expected outputs are two identical numerical logs, no TeX warnings, and identical extracted PDF text for each paper. The local manifest covers the release files. It excludes scratch products and itself.
