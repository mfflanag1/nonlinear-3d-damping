# Forward XI · Reading and reproduction guide

Start with [STATUS](STATUS.md), [paper](paper/main.pdf) and [audit notes](verify/AUDIT.md). All mathematical results are drafts. No formal or independent verification is claimed.

## Order of attack for a referee

1. Try to disprove the recovery of the orbital mean in Lemma 6. The background is the potential of the average over the whole interval. The sign in the branch selection can depend on phase time and angular momentum but must stay fixed across energies. Test a displaced circular minimum very near the support boundary.
2. Audit the conversion to a weighted eigenmode in Section 5.2. Unweighted compactness alone loses one power of distance to the energy edge. The radial corner, circular end and a transverse crossing have different arguments. Check the extension of the earlier closed-box result to the energy edge independently.
3. Check the period family in Lemma 7. In particular, verify that the limiting potential is zero outside the unit star before applying the Abel equation. Reversing this order would leave an uncontrolled outer integral.
4. Test Lemmas 8 and 9 as angular momentum tends to zero. A bound on sublevel area increments must be uniform up to the circular minimum. In the contradiction step, no norm equivalence at the edge can be assumed.
5. In Theorem 10 check the difference quotient with no transverse derivative of the unknown, including the central cutoff and volume derivative. In Theorem 11 audit the operator-valued Cauchy integral in the radial potential space, the countable exceptional set, the Hardy argument and the choice of dense test space.
6. In Theorem 12 distinguish the signed harmonic from the positive time frequency. Check the limiting trace's injectivity on a gap eigenpotential, the uniform norm of the free forced outer potential and the upper bound on the observed spectral measure. The band is fixed inside the original gap.
7. In Corollary 13 verify the true characteristic bootstrap on the transported collar in both time directions. The small power of amplitude in the nonlinear error is essential. Attempt to break the comparison after translations or rotations.

## Dependencies and scope

The source is self-contained for the reductions and the class II rigidity argument, modulo standard results named in the paper. The prior local reference for the numerical inputs is the 6 December draft in the sibling paper_full directory. Its main TeX source SHA-256 is 298ce43591bedffe071f519ba6794c43d4c894e135576d99bc049e5d966e55c7. The earlier pointwise benchmark is in paper_rung3. No numerical premise concerning apsidal precession is used. The proof is spherical and uses conservation of squared angular momentum.

There is a nonuniform limit as the outer population is removed. Its particles cover energies a fixed distance above the pure cutoff. Their mass tends to zero. The transported scalar used in the proof retains order-one support. Passing to a pure compact star by setting its coefficient to zero would invalidate the inference on those orbits.

## Reproduce

From this directory run `sh verify/reproduce.sh`. It verifies the release hashes, replays five computations serially, compares exact logs, builds the TeX source three times in a private subdirectory of work, rejects LaTeX warnings and bad boxes, and compares the extracted PDF text. The scripts use the requested Miniforge interpreter and single-threaded low-priority settings. No repository-wide write, network call or external model is required.

