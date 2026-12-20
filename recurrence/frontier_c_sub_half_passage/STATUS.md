# Frontier C · Shot 9

19 December 2026 · [Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Checks](verify/AUDIT.md) · [Handoff](HANDOFF.md) · [Contract](../angle_time/notes/CONTRACT.md)

**Rung 7 remains OPEN.** This is an analytic draft pending independent review. It reaches the half power on regular patches. It does not establish a smaller power for Vlasov–Poisson or collapse every weak limiting continuum. There is no late phase-derivative assumption or numerical proof input.

## Main results

For a small spherical launch near the compact isotropic star with \(1<k<7/2\), no point mass and a common future box, use the filtered field energy \(\mathcal E_n\) of (1.2). The weighted hypothesis integrates \((1+t)^\gamma\log^b(2+t)\mathcal E_n\). Each row gives a separate restriction on possible changes of the action law. The union uses only fields along the passage.

| Allowed transfers | \(q\) | \(\gamma\) | Strict lower threshold for \(b\) | Log power in the crossing denominator |
|---|---|---|---|---|
| [Shot 8 v2](../frontier_c_complete_cubic_echo_v2/STATUS.md) · critical union | \(139/120\) | \(139/259\) | \(4915/259\) | \(4776/259\) |
| [Shot 9, Proposition 9](paper/main.pdf#page=15) · critical union | \(1\) | \(1/2\) | \(4\) | \(7/2\) |
| [Shot 9, Proposition 12](paper/main.pdf#page=19) · union of harmonic sweeps | \(3/2\) | \(3/5\) | \(27/5\) | \(24/5\) |

[Theorem 1](paper/main.pdf#page=2) gives convergence of fields and long phase averages if almost every angular momentum section of the indicated union contains no action interval. In the second row of the theorem a transfer requires an actual orbit on which some intermediate potential equals \(Ar^2+B+C/r^2\). No exceptional angular momentum set is taken separately for uncountably many potentials. Under decay of the measurement alone, the corresponding fixed-gap lower bound uses the actual crossing, with no enlarged interval, under the same no-interval hypothesis.

[Theorem 2](paper/main.pdf#page=2) compares **differences of weak limiting pairs**. Uniform force distance is comparable to the largest direct enclosed-mass force change outside their common harmonic intervals. No tangent of either law is used. With the harmonic-sweep row, [Corollary 14](paper/main.pdf#page=25) gives a field singleton for a locally fixed harmonic locus or edges satisfying the stated quantitative condition. In a passage of diameter \(d_F\), components of length at most \(h_0\) and relative endpoint trims \(h_1\) give \(d_F\lesssim h_0^3+h_1^{3/2}\). The relative inner trim is \(h_1 a/b\) on a component \((a,b)\). Absolute inner trims near zero have a weaker exponent. Arbitrary creation, coalescence and motion of intervals are unresolved.

## Three limits of the conclusions

* [Proposition 16](paper/main.pdf#page=28) constructs nearby mass-matched equilibria whose critical sets are null on a common regular patch while their union has interior. This family need not share the launch marginals or be visited by one trajectory.
* [Proposition 17](paper/main.pdf#page=29) exhibits distinct stationary mean laws in a fixed field compatible with the same joint height and angular momentum marginal, including a launch realizing that marginal. Their weak conditional height distributions satisfy the active support tests. A dynamical realization is open.
* [Theorem 18](paper/main.pdf#page=30) rules out every \(q<1\) in the uniform bounded-weight transport inequality (10.1) for **externally prescribed** smooth radial pulses on the star. The pulse interval, transported coefficient and fine structure can vary. The estimate leaves room for additional Poisson information or trajectory-dependent bounds. This is neither a self-consistent lower barrier nor a late crossing on one solution.

The hypotheses on the future box, weighted cost and remaining geometry are not deduced from an open set of launches. No negative witness satisfying the contract has been constructed.

## Reproduction

Run `sh verify/reproduce.sh --with-inputs` from this directory. The replay checks 15 package hashes, 21 read-only inputs, eight shared proof passages, 230 paired rational checks and 70 adversarial pairs including source checks. It rebuilds a 35-page PDF, checks 19 results and 64 labeled equations, requires a clean final TeX pass and compares bytes. The [local receipt](milestone.json) is unfiled. The old report on Shot 8 v2 supplies no independent review of this manuscript.
