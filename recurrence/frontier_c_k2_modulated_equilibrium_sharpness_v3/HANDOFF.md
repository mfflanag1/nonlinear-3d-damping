# 22A v3 · Reading and resumption guide

20 December 2026 · Local research draft · Independent v3 review pending · Rung 7 OPEN

[Start with the comparison on page 33](paper/main.pdf#page=33) and the [scope in STATUS.md](STATUS.md). The core distinction is between the spatial field of a projected law and the preservation of phase heights by transport. A static target is allowed one choice per launch. All launch classes here are spherical. The high-order perturbation is supported in a fixed regular interior patch. The evolved cutoff is material and may move.

The [repair ledger](verify/AUDIT.md#v2-to-v3-repair-ledger) maps the 16 v2 findings to the revised arguments. For the growing chain, check the frequency reduction on page 24 and the sum over Taylor orders on pages 25–26.

## What can be used separately

| Pages | Statement | Key point to check |
|---|---|---|
| [1–3](paper/main.pdf#page=1) | Theorem 1 and direct premises | The constant in the decay estimate is fixed independently of the ball radius. The inverse excludes occupied radial modes. |
| [3–8](paper/main.pdf#page=3) | Proposition 2 and Lemmas 3–4 | One time moment for a free source with a nonzero interior trace. Integrate in the inner turn before estimating the differentiated Hilbert–Schmidt kernel. |
| [9–16](paper/main.pdf#page=9) | Proposition 5 | The source \(L'\partial_w q\) needs the true collar and its surface term. The dynamic force uses (3.18) at fixed lag. The static force uses different angular cutoffs in the time norm and at one observation. |
| [16–19](paper/main.pdf#page=16) | Theorem 6 and Proposition 7 | The energy identity is exact under the local well assumptions. The predictor to cubic error needs the direct estimates. The phase expansion uses dual \(C^1\) tests. |
| [19–20](paper/main.pdf#page=19) | Proposition 8 | A time integral against the stellar projected test controls the moving correction even on delayed data. |
| [20–30](paper/main.pdf#page=20) | Theorem 9 and Lemmas 10–11 | Keep the leading constant in the weighted bound. Verify the error comparison in the final window after normalizing each packet. |
| [30–32](paper/main.pdf#page=30) | Proposition 12 and Theorem 13 | Freeze \(U_f(t)\) to test a static fit. Freeze \(P(i)\) on units to sum the work in the conditional criterion. |
| [33–34](paper/main.pdf#page=33) | Comparison and contract | The sharp powers do not yield matching logarithms. Individual global behavior remains undecided. |

### Choosing one equilibrium

For a nonzero launch of actual size \(d\), compute the solution to \(s=d^{-2/3}\) just once. Solve the local fixed point there and let \(G_s=\Pi_{P(s)}f(s)\). In (4.5) use \(\lambda=\mathscr E(G_s)/\mathscr E(f)\) and \(Q_h(x,v)=\lambda^{-3/2}G_s(x/\lambda,\sqrt\lambda v)\). This law is weakly stationary, nonnegative and mass- and energy-matched. Its distribution of actions agrees with the one at \(s\) up to the explicitly small scaling in Lipschitz tests. It may be anisotropic. The zero launch selects the star.

One can instead compute the quadratic coefficient alone from (1.6) or (4.4) by a linear solve. A truncated expansion need not be nonnegative. At \(t=0\) the actual projection gives exactly the star. Using that projected launch in place of the later law leaves an energy discrepancy already at quadratic order. The Casimir obstruction in Proposition 7 applies to matching the projected law in the stated strong sense. It does not exclude every possible alternative phase distribution with the same spatial field.

### Reading the horizon

Put \(D=1/\delta\). Up to logarithms, the three ratios controlling the direct rate are
\[
  \delta\langle t\rangle^{\beta-1},\qquad
  \delta^2\langle t\rangle^\beta,\qquad
  \delta^3\langle t\rangle^{\beta+3/2}.
\]
For \(3/2\le\beta\le5/2\) this gives the smaller of \(1/(\beta-1)\) and \(3/(\beta+3/2)\) as a **lower power**. For \(1\le\beta<3/2\) the estimates reach \(cD\log^2 D\). A fixed nonzero direction can have drift of size \(\delta^2\) at fixed times. In the growing echo example the well instead moves negligibly relative to the last signal.

The echo proof chooses a harmonic \(N\asymp\log L_{\rm c}\) at construction delay \(L_{\rm c}=(1-h_0)L/2\). The latest window ends by \(L/2+o(L)<L\). The low packet is pre-aged and has action widths \(N^{-1-a}\). The reduction to lowering branches, contraction in the decreasing weight and the negligible free past are all needed. A fixed number of previously known returns would lose the comparison to \(\delta L^{-\beta}\) for \(1\le\beta<q\). With a growing number of returns the final signal dominates even the full linear field in a time window. The absolute gap still tends to zero and the launch varies with delay.

## What to check next

1. Independently audit (2.9), the fixed-lag bound (3.18), and the distinction between high harmonics of a source and high harmonics of its entire unobserved phase integral. Recheck all uniformity claims at the moving edge.
2. Audit Lemma 10 on short prefixes, including the discarded mean, the dyadic high-mode tail and the high-frequency causal response. Check the closing margins in Lemma 11 independently of any finite-chain constants.
3. To raise the power at \(5/2\), improve both the quadratic tail and the rough source in (3.2), or exhibit an earlier dynamical obstruction. Proposition 12 rules out a separation of the two powers below one in the direct regime. A universal cubic static obstruction is still unproved.
4. For a possible global result on fixed-radius Gevrey data, try to continue (7.1) beyond the direct interval. The condition requires every truncated dyadic block. The finite-order packets violate it uniformly. Their frequency cost excludes reusing them unchanged in the Gevrey norm.
5. Recheck the radial spectral, period and smooth-linear imports before promoting any claims. The [source pins](verify/INPUTS.sha256) record the versions used. The [audit](verify/AUDIT.md) distinguishes proof dependencies from executable tests.

## Contract line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

All work is local to this package. Reproduce with **sh verify/reproduce.sh --with-inputs** from its root. The [receipt](milestone.json) is unfiled and review remains pending.
