# Reading and reproduction guide

Start with [the table of statements](STATUS.md). The [paper](paper/main.pdf) is organized so a referee interested only in force statistics can skip the proof about the moving probe. Read Sections 1–2, the material correction in Section 7, then Section 8. For the examples continue to Sections 9–11 and refer to Section 6 for the thin frequency strip.

## Checks most likely to affect the conclusions

1. In Lemmas 4–6 check exactly which estimate tolerates a diameter, the spatial measure of the primitive, and the nonzero harmonic truncation. In the angle clock the generator error is the scalar clock change times **the whole** streaming derivative. Check the summation over harmonics against the interval endpoints.
2. In Theorem 2 keep the selected orbit and the band fixed before choosing the strip. Distinguish a lower bound for an integrated launch term from a lower bound on actual nonlinear work. The feedback, off-resonant contributions, and the cutoff of the time integral all need estimates.
3. For Theorem 7 differentiate the folded test at fixed height and squared angular momentum. The period in the numerator exponential changes as well as the one in the denominator. In Lemma 9 check the moving lower endpoint, complex conjugation, and the order of removing the small angular momentum cutoff. The logarithmic loss paid by all probes differs from the loss paid away from zero angular momentum.
4. For Theorem 10 verify constancy of the chosen correction within the error even on translated intervals. Audit Lemmas 13–14 in both orders of angular and frequency integration. In particular the spectral shift is inserted **before** velocity integration. For large windows the smooth multiplier must be commuted past each time cutoff. There is no unrestricted Plancherel estimate across an exceptional frequency.
5. For Theorem 15 scrutinize the alignment with an arbitrary template including large translations. For Theorem 16 audit the sign and scaling of the central coefficient and the duration on which its errors can be bounded. Neither example proves recurrent late motion.
6. If using the particular index \(3/2\), follow Proposition 18 to the boundary of the certified region and Corollary 19 to operator norm continuity. Distinguish spectral exclusion, the endpoint argument and openness. The archive gives the [earlier paper](inputs/linear/main.pdf) without its certificate runner.

## Local reproduction

From this directory run `sh verify/reproduce.sh` on the reference machine. For a different machine with Python 3 on the path, use the two lines below in bash or zsh after a fresh extraction.

    set -o pipefail
    sed 's|^py=.*|py=python3|' verify/reproduce.sh | sh

The runner checks all three manifest levels, reruns seven tests with strict warnings, compares their logs byte for byte, rebuilds the paper in a fresh scratch directory under the sibling work tree and compares extracted PDF text. It does not build or test the older manuscripts. Numerical library differences can change the last digits. For exact dependencies see [the inventory](DEPENDENCIES.md).

## Next question

To extend confinement, bound the signed sum of successive work increments on the same particle. The estimate for an individual short increment is already attained. For the force, remove or realize the time-independent remainder in the fluctuation bound after identifying a nonlinear stationary component. A fixed correction of the mean cannot decide that question.
