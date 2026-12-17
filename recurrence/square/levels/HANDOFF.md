# Reentry after Forward XXV

Read [the original decision problem](../../../handoff/CODEX.md), [status](STATUS.md), [author checks](verify/AUDIT.md), [XXV](paper/main.tex), [XXIV](../packets/paper/main.tex) §§3–6 and [XXII](../paper/main.tex) §§8–11. Reproduce from this directory with `sh verify/reproduce.sh`. Preserve all packages in a successor. Keep scratch under recurrence/work, use the project Miniforge Python with reduced priority and one numerical thread, and leave the registry and frozen trees intact. No automatic external review or pushes.

## First target after regular levels

At fixed degree the next obstruction to a vanishing averaged field is **one geometric exceptional value at a time**. Start at a nonzero level with a single isolated nondegenerate interior critical point and all other branches regular. Work with the spectral density in the signed form at positive height. Check both an extremum and a saddle. In two action dimensions even a nondegenerate critical point need not give a continuous operator boundary value. An extremum can produce a jump, and a saddle a logarithmic density. XXV Proposition 8 alone gives no inverse at such a point.

1. Separate the local evaluation functional at the critical orbit from its difference at neighboring orbits. Preserve the operator coefficients on the normals. Show precisely which term has a singular scalar Cauchy transform and what remains continuous in operator norm. Test the trace conclusion of XXII Proposition 11 on the regular branches of the same level.
2. In the differentiated source keep the factor \(\nabla\omega\) at the critical point. A bound for the integral of \(|\nabla\omega|^2\) against the squared double denominator is more relevant than an unweighted density bound. Try a shrinking action ball and an exterior finite-type estimate from XXV. Retain derivatives of the input coefficient separately.
3. Establish an appropriate replacement for the divided kernel row. Vanishing at an isolated extremum is weaker than linear divisibility by frequency. A coefficient vanishing to first order in radius can still give a logarithmically divergent squared quotient. Check the signed Schur complement before inferring any real eigenvector. The power gain in XXV is available on compact regular pieces only.

For a different concrete target at lower monopole indices, prove a one-sided surface contact exponent \(\tau\) strong enough for \(k+\tau>15/7\). Neither the circular determinant nor the fixed-turn-ratio radial derivative alone implies this.

## Limits on iteration

The endpoint phase result uses no visit except in (5). To reach a comparable full peak at the square scale one still needs a gain in the integrated dual estimate of [XXIII](../extension/paper/main.tex) (6), or a different argument controlling short pulses. If visits fail, the slow even degrees still require a separate mechanism. The end goal remains one fixed uniformly confined star with connected positivity and two late sequences separated by an absolute force gap after optimizing rigid motions, or convergence to a selected equilibrium on a precise open initial class. No result in this packet supplies that step.

The milestone is a local pending research record. A referee should read the signed response and its adjoint correction in XXIV alongside the new estimates. The earlier independent review of XVI–XVII did not cover them.
