# Review and reentry

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Claim boundaries](STATUS.md) · [Inputs](DEPENDENCIES.md) · [Checks](verify/AUDIT.md) · [Starting question](notes/CONTRACT.md)

## Independent review order

1. **Start with the shorter statement in Theorem 8.** Read §§1–2 for the stop, the exterior calculation and the norms. Check the snapshot argument in §7, then §8. Take a time interval cut during a pulse. A static field restricted to this interval has nonzero temporal transform. Recompute the endpoint cost and the power \(R_0^{5/2}\sqrt{dY^M}\) in the restricted norm. In the compactness argument check why a limit law is invariant under its own field, why the energy marginal alone would be insufficient, and why the joint law of energy and squared angular momentum suffices for spherical stationary measures with bounded density. Check the time average claim on arbitrary drifting intervals.
2. **Try to disprove the central comparison.** Follow Proposition 2 with \(d=N^{-1/2}\) and \(L=2+\log N+N D_I\), letting the smallness exponent go to infinity. A polynomial loss in \(L\) cannot absorb any inverse power of \(d\). In Lemma 3 allow steep central density changes. Bound the turn derivatives of first divided differences near coincident nodes using the small angular measure there. In Lemma 4 differentiate in energy before freezing frequency. Verify the two integrations by parts on each dyadic piece, the \(R^{-1}\) in the adjoint kernel and its cancellation in the row integral. In Lemma 5 check that only energy and angle enter the maximal inequality. Both compared maps preserve the same angular momentum. Sum the short levels using both bounds, including arbitrarily small times.
3. **Audit the label count.** A parent bad set can contain every child exception. There is no independence. Check the square of the free count for clustered sampling times, its pullback to the true left endpoint, the terminal labels and the weighted sum (26). A lost factor of \(d^{-1/2}\) here would destroy the proof. Include holes in the transported set. Move the energy convolution to the indicator and include both endpoint strips and the \(1/\Omega\) factor. Check that the shifted grid can be selected after averaging (27) without costing an additional time factor.
4. **Check the quantifiers.** One snapshot per overlapping interval is used, including the last short interval. The comparison distribution at switches is \(G(E_N)\), with changes to the stellar law only at the two ends. The exponent \(c\) is chosen after \(K\). The finite horizon and the infinite implication are different statements. Proposition 7 involves no Duhamel term. Proposition 9 prescribes the mass and cannot furnish a Vlasov example. §10 inherits the old launch assumptions.

## Next mathematical target

For a hypothetical escape under the critical comparison to the star, §8 shows that **both** (5) and (32) have to be large on one and the same scale. Try to rule out their coexistence without estimating all phase derivatives. The sharp variable in (5) is \(\xi\), dual to energy in a fixed potential. For the free problem the signal crosses the energy window according to Proposition 7 even for arbitrary bounded input. The challenge is the nonlinear source. In stellar coordinates, at fixed positive \(\ell\) the conservative equation on a regular chart is

\[
 \partial_t(f/\Omega_*)+\partial_\theta f
 =-\partial_E(w b f/\Omega_*)-
   \partial_\theta(b\,\partial_w\theta\, f/\Omega_*),\qquad b=F-F_* .
\]

Test it first on interior energies. A cutoff in energy introduces a flux term. The radial momentum limit and the circular endpoints require their own estimates. A crude Cauchy–Schwarz estimate on the energy flux loses the factor \(|\xi|\) near \(N\). The free time Plancherel argument at fixed \(\ell\) cannot be used with a coefficient depending on the observation time. On blocks of length near \(\sqrt N\), a single central pulse of size \(d\) for time \(d\) can change energy by \(d^2\). This is already the resolution \(1/N\). Test whether the part of that flux with the right angular and temporal phase to re-enter the energy window can carry a positive fraction of the observed signal.

Another route is to exploit Poisson self-consistency directly at the frequencies in (32). Estimate propagation of a concentrated signed mass perturbation into larger radii over many periods. The positivity, continuity and force bounds by themselves allow Proposition 9. The new step needs information about the evolving phase law.

Even an unconditional exclusion of the joint concentration under the critical comparison would solve a confinement problem conditional on that comparison. The full Rung 7 question still requires deriving decay and selecting an equilibrium from an open class of initial data, or producing two unbounded time sequences with a fixed positive force gap for one uniformly confined small datum. Preserve the fixed mass, removed center and drift, connected population and common compact support requirements. A different pulse preparation at each delay cannot establish that conclusion.

## Reproduce locally

Run `sh verify/reproduce.sh` from the packet root. Set `PASSAGE_WORK_PYTHON` if the reference interpreter is elsewhere. Scratch space is a fresh subdirectory of the adjacent work/passage_work directory. Input pins are checked before and after, seven logs are compared byte for byte, and seven rebuilt PDFs are checked for TeX warnings and compared by extracted text. A final build tests the optional Relay patch on the scratch copy. No external review, registry write or public release is part of this procedure.
