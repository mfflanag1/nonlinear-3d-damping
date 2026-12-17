# Track A · Two frozen review packets

17 December 2026 · Local drafts · Independent mathematical review pending

**Read [The slow field of a confined star in all angular degrees](quadrupole/averages/main.pdf) first.** The most consequential new question is whether the correlation in its equation (11) vanishes. Theorem 5 shows why this matters. If that equation holds without an extra term, the limiting projected distribution cannot emerge from zero. The result applies on the inverse-amplitude time scale under the stated energy ceiling. It leaves the all-time problem open.

The [decision map](MAP.md) is for the actual single-orbit question. The [two new papers](quadrupole/STATUS.md) advance the research recommendation at the start of [the main handoff](HANDOFF.md). The filtered quadrupole result isolates the signed contribution of nearly radial particles, with a remaining time integral. It does not supply an infinite-time bound on that integral.

## Review order for a specialist

Audit the two archives below on disposable copies. Check the archive digests at start and end and verify each internal manifest. Derive estimates before reading the author's diagnostic code. Preserve the originals. Report the exact scope, any counterexample, conditional dependencies and what you left unchecked. A numerical pass is not a mathematical verdict.

1. [Full field, §§2–3](quadrupole/averages/main.pdf#page=2). Try to break the crossing-orbit argument, the invariant subspace, the centered projection, the weak sign and the finite approximation with fixed derivatives. Check the common stability input against [the companion](gap/main.pdf).
2. [Full field, §§4–6](quadrupole/averages/main.pdf#page=4). Try to build a nonzero weak solution with zero initial projection under the defect-free equation. Verify the 1/J factor, disintegration including the initial trace, angular regularity and the local commutator. Distinguish zero projected initial data from small physical launch size.
3. [Degree two](quadrupole/paper/main.pdf) and [specific checks](quadrupole/STATUS.md). Verify the fixed-time rotating derivative and μ powers. Then use the [main review prompt](REVIEW.md) for the other claims. Return individual verdicts by paper and theorem.
4. Run the supplied reproduction scripts. Preserve the distinction between checked inputs, numerical experiments and the [coverage of the 18 historical reports](audits/COVERAGE.md).

## Archive SHA-256

* [Main](track-a-review.zip) · `f7ac90c7aff31c94b7a6e03668ce041b0de0f0d0128baf68133e8b195814f88c` · [replay](verify/REPLAY.log)
* [Supplement with both new papers](quadrupole-review.zip) · `7b7e184c4d1904afb4290c777b869c7d4d5037df69cd50edc62ecbf504ec46fb` · [replay](verify/QUAD.log)

The two copies of the low-frequency companion are identical. Each extraction is self-contained for the default replay with the stated dependencies. Run `sh verify/reproduce.sh` inside each extracted directory. No external review was initiated.
