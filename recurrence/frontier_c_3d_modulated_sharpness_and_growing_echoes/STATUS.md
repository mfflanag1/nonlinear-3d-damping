---
unfiled: true
review:
  status: "pending"
---

# 24C · Growing echoes and equilibrium selection in three dimensions

20 December 2026 · Frontier C · Research draft · **Rung 7 open**

[Manuscript](paper/main.pdf) · [TeX](paper/main.tex) · [Reentry notes](HANDOFF.md) · [Internal audit](verify/AUDIT.md) · [Local milestone](milestone.json)

The strongest static obstruction is a pair of slow-time windows on one smooth launch direction. Even after fitting translations and rotations independently, **every pair of times across the windows has a force gap of order \(\delta\)**. The example has a nonzero orbital mean. A different obstruction on the mean-free ball already defeats the finite moment calibration in spherical symmetry.

All claims below are proposed analytic results awaiting review. The file `milestone.json` records `unfiled: true` and `review.status: "pending"`. It carries no submission or publication authority.

## Results and qualifications

| Question | Result in this draft | Limit |
|---|---|---|
| Growing nonradial echoes | Theorem 2, pp. 4–14. For each fixed even phase degree \(d\ge2\), including two alone, the autonomous solution has \(\asymp\log L\) returns and polynomial divergence of the fitted decay ratio for \(1-\zeta\le\beta\le q\). | A fixed small \(\zeta>0\) comes from the rough field saving. The rest of \(0<\beta<1\) is open. The actual 22A Theorem 9 starts at one. |
| Degree and comparison | The main pulse defeats every single static field, every instantaneous axisymmetric field with any axis, and moving comparisons satisfying (3.9). There is a separate axisymmetric chain. Odd degrees can carry asymptotically all the launch norm and the only spatial multipole at launch. | A pure odd **phase** degree remains open. The odd spatial construction retains an even phase wave. An arbitrary non-axisymmetric path of frozen equilibria without variation control is outside the proof. |
| Full mean-free ball | Theorem 4, pp. 14–16. Second-order radial limiting fields have infinite-dimensional span. For each fixed finite 17C prescription (1.1), a smooth direction leaves an order-\(\delta^2\) residual. Its uniform horizon is at most \(O(\delta^{-1/\beta})\) for \(1\le\beta\le2\). | This rules out the proposed full-ball improvement for that calibration, even at zero torque. It does not rule out a richer selector or one unrestricted static equilibrium. |
| Positive lower times | Theorem 5 and Section 5.4, pp. 16–21. Around a high-order spherical ball one can allow general \(C^1\) errors of size \(\delta^{1+\beta}\) through \(\delta^{-1}\log^{-60}(2/\delta)\) with the instantaneous radial selection and a single static choice. For \(1<\beta\le2\) this beats the fixed-star virial power. | The radius in nonspherical directions is smaller. On a separate all-angle class defined by the small free field test (5.9), both instantaneous choices and one static choice reach \(c\delta^{-1}\log(2/\delta)\). The very same class contains the growing upper examples, giving power one for \(1\le\beta\le\min(q,2)\). |
| General smooth means | Theorem 7, pp. 21–26. For each fixed Gevrey order \(s>1\) and radius there is a fixed pure quadrupole with trivial orthogonal stabilizer and zero total angular momentum. Any static fit with vanishing relative error has horizon \(O(\delta^{-1})\). The obstruction persists near the direction. | This result needs the static gap and regular geometry only. The distinct unprepared limit from 17C gives a conditional \(o(\delta^{-1})\) necessity for another direction. No matching full-ball lower bound follows. A lone angular pattern or a common axis has zero leading torque. |
| Global continuation | Theorem 8, pp. 26–28. Unweighted spatial force \(L^2\) block decay with \(\rho>2\) suffices. At \(\rho>1\) use either angular weights or the local squared-force integrals (7.2) along a finite path net per block. The corresponding pointwise time exponents are \(5/2\) and \(3/2\), both strict. | The extra test at \(\rho>1\) is genuine. Proposition 9 defeats one field-only estimate for unweighted \(1<\rho\le2\). It is not a Vlasov counterexample. No stopped hypothesis has been proved on an open class for all times. |

The echo scale is \(L=\delta^{-1}\log^{p_X+\eta}(1/\delta)\) for every fixed \(\eta>0\), with \(p_X=\max(5,2+2q)\) in \(H^q\) and \(\max(5,3+2q)\) in the supremum and Hölder norms. The ball carries the classical cap. The spectral exclusion for occupied real modes in **every** angular degree and the project estimates identified in Section 1 enter the echo and stability proofs. The radial results require their additional spherical premises. These imports remain conditional. The Gevrey norm concerns the interior difference from the fixed star.

A successful tracking path on the slow example must change shape by order \(\delta\) in the rigid quotient. Neither the existence of a universal moving Jeans equilibrium nor damping beyond this time follows. Spherical symmetry annuls the plane bracket. A spherical Gevrey lower horizon with time power strictly greater than one has not been established.

## Reproduction

From this directory in a terminal run

```sh
./verify/reproduce.sh --with-inputs
```

The offline procedure checks closed inventories, the receipt, both hash lists, the three verbatim lines, nine explicit diagnostic mutations, and two independent three-pass PDF builds. Use the toolchain in [the audit](verify/AUDIT.md). This verifies the artifact and finite computations. Independent mathematical review remains pending.

## Contract line 3, verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

## Seven clauses

1. **Met for the solution claims.** The system is classical attractive Vlasov–Poisson in three spatial dimensions without an external point mass.
2. **Met.** One pure compact isotropic Lane–Emden reference has kinetic index \(k=2\).
3. **Met.** Stellar mass and the two first moments are fixed in the inertial frame. A separate angular momentum constraint does not freeze the plane distribution.
4. **Met.** The constructed initial differences tend to zero in phase \(C^1\).
5. **Met.** Compact interior perturbations preserve the connected stellar positivity set at launch. Classical transport preserves connectedness.
6. **Open for the entire future.** Echo and comparison boxes cover finite prefixes. The slow argument allows tails. The stopped criterion would give the all-future box if its hypotheses held.
7. **Open on both routes.** Neither two unbounded time sequences on each small orbit with an absolute positive rigidly fitted gap nor convergence to an identified equilibrium on a stated open set has been established. The two finite slow windows give a gap shrinking with the launch amplitude.

