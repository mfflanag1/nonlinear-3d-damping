# Frontier C · Shot 10B · Nonlinear beat clocks in a compact collisionless star

19 December 2026 · Analytic research draft · Independent mathematical review pending

[Manuscript](paper/main.pdf) · [TeX](paper/main.tex) · [Handoff](HANDOFF.md) · [Audit](verify/AUDIT.md) · [Checksums](PACKAGE.sha256)

**Rung 7 remains OPEN.** This draft extends the finite train and rules out some continuations. There is no all-time negative witness, no universal obstruction to one, and no identified open basin of convergence.

## Main result

[Theorem 1](paper/main.pdf#page=1) constructs classical, nonspherical launches for each fixed \(1<k<7/2\). For small fixed \(b>0\), the dipole scale is \(\delta\), the relative quadrupole size is \(\varepsilon=\delta^b\), and the force contrast is at least \(c\delta^{1+b}\). All labels remain in one phase box on the stated interval.

| Quantity | Earlier finite result in [Release 44](../frontier_c_3d_nonrigid_beating/STATUS.md) | This preparation |
|---|---|---|
| Physical time under control | \(c_b\delta^{-1-b}\log(1/\delta)\) | \(c_b\delta^{-1-2b}\log(1/\delta)\) |
| Number of separated beats, up to fixed factors | \(\delta^{-b}\log(1/\delta)\) | \(\delta^{-2b}\log(1/\delta)\) |
| Force gap after new translations and rotations | Order \(\delta^{1+b}\) | Order \(\delta^{1+b}\) |
| Number guaranteed on each launch | Finite | Finite |

The new data use two small patches of occupied orbital labels and a specified zero-mean odd second-order correction. The full star responds. The corrected relative speed in slow time is \((\lambda_1-\lambda_2)(1+\kappa\varepsilon^2)\), with \(\kappa>0\) given by (5.2). Even a fresh rigid fit of the original linear prediction fails by order \(\delta^{1+b}\) at a time of order \(\delta^{-1-2b}\) on these data. This is a dephasing result. It supplies no lifetime upper bound. The admissible range of \(b\) is existential. No numerical constants or computer-assisted exclusions are assumed.

## Other all-time tests

* **A · Planar trapping.** [Theorem 11](paper/main.pdf#page=18) forces the corrected phase height to be constant over the whole range of swept pendulum actions. The speeds in Theorem 1 do have overlapping radial means. A real-analytic, subquadratic scaled profile cannot pass the test. A smooth plateau can pass both limiting equations. The required derivative of order square root of field amplitude is consistent with vanishing phase error. The convergence and symmetry hypotheses exceed the contract.
* **B · Standing waves.** [Theorem 12](paper/main.pdf#page=20) gives positive orbital band coverage in all degrees at least two, for all compact indices, including fixed magnetic orders. There is no discrete open-gap route there. A principal dipole gap, embedded cancellations and nonlinear periodicity remain separate questions. [Proposition 13](paper/main.pdf#page=21) gives a necessary lower bound on the nonlinear bracket contribution for a nonzero even slow field line. The driven cubic absorption law alone cannot give autonomous damping. The [local radial v5 status](../frontier_c_fgr_gamma_positive_v5/STATUS.md) labels the unconditional radial sign open. No radial sign is imported.
* **C · Visits to a folded arc.** [Theorem 14 and Corollary 15](paper/main.pdf#page=23) apply to distinct regular shifted action profiles of [Shot 7 v2](../frontier_c_delayed_echo_closure_v2/STATUS.md). They force concentration of angular derivatives if the same spherical trajectory visits both arbitrarily closely in phase \(L^2\). Weak visits on the launch leaf suffice via equality of squared heights. For visit errors \(d_1,d_2\), at least one phase gradient has \(L^p\) norm at least \(c_p(d_1^2+d_2^2)^{-(1-1/p)}\), \(1<p\le\infty\). There is no restriction on intermediate visits. Force convergence alone need not identify a phase profile, and late derivatives can grow.

## Contract line 3, verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

## Seven checks on Theorem 1 alone

| Clause | Status | Reason |
|---|---|---|
| 1. Classical attractive three-dimensional VP, no point mass | Met | Equation (1.1) and the global classical Cauchy theorem |
| 2. Fixed pure compact isotropic reference | Met | Star chosen once, before the profiles and launch scales |
| 3. Mass, center and momentum | Met | Angular means, inversion and conservation |
| 4. Arbitrarily small Cartesian phase \(C^1\) launch | Met | Invariant cutoffs in (7.1) with a positive power margin |
| 5. Connected positivity | Met | Initially the full stellar positive set, transported by a diffeomorphism |
| 6. One common box for the entire future | **Open** | All particles in the same box up to \(T_\delta\). No control here after it |
| 7. One orbit, two unbounded time sequences, absolute fitted gap | **Open** | Uniform fitted gap between the displayed high and low times within the finite train only |

It is invalid to send \(\delta\) to zero along the observation index. The force-convergent example in [Connected oscillations v2](../frontier_c_connected_oscillation_v2/STATUS.md) cannot supply the missing clause on this orbit.

## Replay and provenance

Run `sh verify/reproduce.sh --with-inputs` here. The command checks the local package, 19 read-only inputs and the original contract line, repeats both diagnostic logs, rebuilds and compares the PDF bytes, and renders all pages. Omit `--with-inputs` for a standalone replay with the tools listed in the [audit](verify/AUDIT.md). No diagnostic is a proof input.

The two requested slow directories occur under the names `track_b_slow_drift_v2` and `track_b_slow_recurrence` in this tree. The [local receipt](milestone.json) is pending and unfiled. No external review, filing, publication, shared update or submission is authorized or claimed.
