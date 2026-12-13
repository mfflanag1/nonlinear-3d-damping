# Review guide for the universal necessity counterexample

Start with [Supplement VIII](paper/main.pdf), Theorem 1 and Sections 7–8. The fixed degree is chosen after the tail threshold. Frequency patches vary after that choice. The outgoing density at \(t=0\) is nonzero, so a single successful construction refutes the universal implication. No infinite angular sum appears.

## Proof dependencies

| Question | Exact location | What the step supplies |
| --- | --- | --- |
| Does the free profile give a nonlinear solution? | [Main Theorem 1](../paper/main.pdf) | Compact classical scattering and \(C^1\) force return for admissible profiles |
| Can vanishing of the bounded annihilator produce actual lifts? | [V, Sections 2–4](../range/paper/main.pdf) | A path construction, an inverse modulo finitely many smooth tests, analytic continuation of tests and one frequency derivative |
| Can the inverse costs grow arbitrarily fast? | [V, Lemma 9 and Section 7](../range/paper/main.pdf) | A full-support scalar envelope, divergent weight and exact phase-volume normalization |
| Can a period test cross the center? | [VI, Proposition 3 and Lemma 6](../crossing/paper/main.pdf) | A complex tube of fixed width, then divisibility by squared radius to power two for the signed \(m=\pm4\) crossing |
| Is a finite degree enough on a bounded band? | [VII, Theorems 1–2](../surface/paper/main.pdf) | Full rank off zero, a single simple moment at zero, a finite band-dependent cutoff |
| What happens on the unbounded tail? | [VIII, Sections 2–7](paper/main.pdf) | Analytic continuation to the surface, complete two-dimensional period space, then no bounded annihilator |
| How is positivity kept near the boundary? | [VIII, Section 8](paper/main.pdf) | Weighted shell bounds and absolute convergence after zero extension |

## Recommended order of adversarial review

1. Check Lemma 5 in Section 4 from a bounded test. In particular check every remainder after the moving slope is inserted, and try to produce a logarithm or an unaccounted half power. No assumption of analytic extension through the surface is available for the test.
2. Check the grouping by half-integer offset in Proposition 6. At the first fractional index, a parity gap removes the next unknown polynomial coefficient. At an ordinary index, the same three values of the slope must solve a quadratic with a strictly positive leading coefficient after division by the leading test coefficient.
3. Check the fixed-outer-turn argument of Lemma 7. Analyticity is used in the slope with the terminal segment of integration held real. The quotient estimate at the collapsing chord needs its factor \(1/t\).
4. Check the path cover as the annulus widens and the finite residual system of V. The only permitted physical inputs come from occupied transverse charts. The negative inner turn in the comparison is a continuation of identities.
5. Check VII independently, including the complex azimuth strip, simultaneous integer progression and the derivative of the missing moment. The compact-band and tail arguments are both essential.
6. Check the profile norms and apply the main theorem in its stated direction. Review Corollary 8 separately. Its parameter-uniform geometry is an additional claim.

## Further questions

A specified rate, for example \(L(x)=1+\log x\), would require a new quantitative argument. The scalar envelope of V is adapted to the costs after the frequency patches are chosen. For rational indices, coincident powers and possible logarithms require a different comparison at the surface. At odd degrees the high-frequency proof lacks the \(m=0\) period family.

## Reproduction

Run from this directory. The script creates comparison files in `work/` and leaves the pinned outputs unchanged.

```sh
sh verify/reproduce.sh
nice -n 10 shasum -a 256 -c verify/SHA256SUMS
for directory in .. ../threshold ../chords ../apsis ../junction ../range ../crossing ../surface
do
    (cd "$directory" && nice -n 10 shasum -a 256 -c verify/SHA256SUMS)
done
```
