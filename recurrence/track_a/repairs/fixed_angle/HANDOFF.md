# Successor copy for Track A

The source packet and the independent report remain frozen. This copy includes the corrected shell proof of chains Lemma 6, using one-dimensional radial Hölder after integration on each spherical shell. The critical condition is p > 3. Use the [revision instructions](../README.md) in place of historical build paths and review status below.

The two-population interval test concerns the fitted table. It does not rule out the perturbative branch of radial_range Theorem 6. The table requires the third population for zero spin. The revised verifier charges both velocity terms, checks both mismatch radii separately and rejects disabled assertions. The initial zero coefficient at degree five, order zero is explicit.

## Archived entry follows

# Reentry after the fixed-angle exclusion

The goal remains one uniformly confined, connected, arbitrarily phase-C¹-small classical star with a genuine force-shape gap at arbitrarily late times after allowing rigid motions. Exact double reflection is one possible route. This packet works only on orbital planes.

Read [the launch and theorem](paper/main.pdf#page=3), [the patch comparison](paper/main.pdf#page=5), [the inverse obstruction](paper/main.pdf#page=9), [the new correction test](paper/main.pdf#page=11) and [the numerical controls](paper/main.pdf#page=13). The previous [detuned construction](notes/inputs/radial-range.tex) and [particle-chain framework](notes/inputs/chains.tex) are pinned for context. Relative paths inside those sources refer to their original packets.

## What failed

The two-wave launch at η = 1/√18 with α = π/3 has a strong resonance of denominator three. Solving a truncated reflection equation to machine precision misses the failure of exact transport. At the first longitude φ = π/12 a single coefficient can hide the mismatch. At other phases the trace remains separated from two. Theorem 1 excludes a specified family of corrected **averages** on sufficiently narrow positive-width patches. Merely redistributing that family over the actions or adding arbitrarily fine oscillations while preserving its tested averages cannot work. The theorem does not identify any finite-radius numerical fit with an exact continuum input.

## Next attack

1. **Use the residual produced by transport.** Work outside the excluded moment neighborhood. Freeze the paths of the candidate on a regular rectangle of turning radii. Proposition 8 proves that the candidate's own residual sums to exactly zero on its closed chains even when reflection fails. Those chains constrain the field response homogeneously. Use genuinely nearly closed chains for a nonzero left side in (18), retaining the difference of h at the two endpoints. The exact identity on page 12 handles the changed transport without replacing the frozen paths by updated ones.
2. **Test whether the residual has the required radial structure.** Modulate a compact test by exp(iN(a+d)), and use one-turn modulations as controls. Compute the dual norm γ in (18) for signed combinations of several phases using the same linearized transport. Keep upper bounds on the omitted angular tail, closing distance and quadratic remainder. A small singular value of a projected matrix alone supplies no such bound. If the mixed components of the actual defect violate a quantified necessary bound after admitting the launch freedom, seek a family exclusion. Theorem 7 constructs external targets and does not by itself give that violation. If the source factors through the compatible range, solve on that restricted target with estimates in both radii. An inverse treating arbitrary smooth action errors with angular regularity alone conflicts with Theorem 7.
3. **Keep one nonzero amplitude.** A positive result must transport one population exactly and recompute its own polarized field. Require the entire relevant graph to close at every tested action. A zero at one phase, a vanishing projected residual or an extrapolated trace is insufficient. The paired map uses the first interval and reflection. The directly integrated eight-step map uses eight successive intervals of the nonlinear field. Their algebraic identification requires exact reflection. Repeating an eight-step history after a failed shot does not give the actual subsequent evolution.
4. **Keep the physical target separate.** Even exact plane closure would leave the six-dimensional chain equations, confinement and a force gap modulo rigid motions. A proof for successively smaller amplitudes over longer finite lists does not supply one all-time orbit.

## Reproduction and review

From a disposable extraction, enter the fixed_angle directory and run `sh verify/reproduce.sh`. The script checks the hashes and nine primary logs, rebuilds the paper in three passes and compares the PDF text. The Python override is FIXED_ANGLE_PYTHON. For a separate real-sphere stress test run `sh notes/sphere.sh`. Both write temporary results under the sibling work/fixed_angle. Start with [the audit record](verify/AUDIT.md) for the dependency split and controls.

Review priority is the passage from weak patch averages to all individual velocities in Lemma 4, the full residual with no projection in Lemma 5, the degree-two strain constant and lifted coordinate bookkeeping in Lemma 6, then the mixed derivative estimate (17) and precise quantifiers of Theorem 7. An independent calculation can use the four decimal files without the generator.
