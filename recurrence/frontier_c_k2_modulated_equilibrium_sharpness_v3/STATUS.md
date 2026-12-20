# Frontier C 22A v3 · Damping after equilibrium selection at index two

20 December 2026 · Conditional analytic draft · Independent v3 review pending · **Rung 7 OPEN**

[Manuscript](paper/main.pdf) · [LaTeX](paper/main.tex) · [Proof guide](HANDOFF.md) · [Audit](verify/AUDIT.md) · [Source pins](verify/INPUTS.sha256) · [Closed manifest](PACKAGE.sha256)

The [v2-to-v3 ledger](verify/AUDIT.md#v2-to-v3-repair-ledger) covers all 16 findings from the v2 audit. Theorem 9 uses a construction delay \(L_{\rm c}=(1-h_0)L/2\) so that both observations lie strictly before the deadline \(L\). All 13 results retain their numbering.

## Decision

**Both forms of equilibrium selection beat the fixed-star horizon at every tested rate.** For finite order \(q\ge13\), the proposed uniform time power is exactly one for \(1\le\beta\le3/2\). The optimal logarithms remain unknown. At \(\beta=2,5/2\) the estimates leave power gaps \(1/7,1/3\) respectively. We have no general Gevrey upper time.

The positive result is [Theorem 1](paper/main.pdf#page=2), with [Proposition 5](paper/main.pdf#page=9) giving the nonlinear error estimate. The negative result below the regularity order uses the new growing sequence of echoes in [Theorem 9](paper/main.pdf#page=21). It depends on a uniform weighted estimate with its leading constant retained. All these conclusions use provisional analytic inputs.

## Comparison on the same balls

The observation is spatial \(L^2\) force with envelope \(C\delta(1+t)^{-\beta}\) for a sufficiently large fixed \(C\). Use the regular spherical interior ball of 20A v2 with \(\Pi h=0\), including its eccentric test patch, classical cap and mass constraints. Write \(D=\delta^{-1}\), \(n=\log D\), and let \(D^{a-}\) in the table mean \(D^a/n^{C_0}\) for a sufficiently large fixed \(C_0\). Constants multiplying the times are suppressed. The fixed star column gives the exact order. The two middle columns are lower times, and the last column bounds both horizons from above.

| Rate \(\beta\) | Unmodified star, 20A v2 | One launch-dependent static law | Instantaneous well | Autonomous echo upper time |
|---|---|---|---|---|
| \(1\) | \(D\) | \(Dn^2\) | \(Dn^2\) | \(Dn^{p_X+\eta}\) |
| \(3/2\) | \(D^{2/3}\) | \(D^{1-}\) | \(D^{1-}\) | \(Dn^{p_X+\eta}\) |
| \(2\) | \(D^{1/2}\) | \(D^{6/7-}\) | \(D^{6/7-}\) | \(Dn^{p_X+\eta}\) |
| \(5/2\) | \(D^{2/5}\) | \(D^{2/3-}\) | \(D^{2/3-}\) | \(Dn^{p_X+\eta}\) |

The first three time columns apply to phase \(H^q,W^{q,\infty}\) at order at least thirteen and fixed Gevrey radius of order \(\sigma>1\). The last uses **finite** order, \(p_X=2q+2\) in \(H^q\) and \(2q+3\) in the supremum norms here, with any \(\eta>0\). The initial high-order increment leaves the interface unchanged. Evolution uses the full material vacuum surface. This does not assume persistence of high regularity of the phase difference across the moving edge.

For all intermediate rates below \(3/2\) the two lower times are \(c_\beta Dn^2\). For \(3/2\le\beta\le5/2\) their power is
\[
 g(\beta)=\min\{1/(\beta-1),\,3/(\beta+3/2)\}
\]
up to the stated logarithms. The transition occurs at \(9/4\). The estimates do not close the polynomial gap at \(5/2\).

## What is subtracted

Use \(\|Z\|_{\mathcal H}=\|\nabla Z\|_2/\sqrt{4\pi}\). [Theorem 6](paper/main.pdf#page=16) gives \(P(0)=U_*\), \(G_t=\Pi_{P(t)} f(t)\) and the exact identity
\[
 \mathscr E(f)=\mathscr E(G_t)-\tfrac12\|U_f-P\|_{\mathcal H}^2 .
\]
For some fixed directions the well moves by order \(\delta^2 t\) near zero and by order \(\delta^2\) from a large fixed time through the proved prefix. Let \(L=U_g\) be the field of the linearization from \(h\). With \(N=1-\Pi\), \(p=-\varphi'(E)\) and \(\mathcal M_0 Z=U_{-pNZ}\), the quadratic field coefficient is
\[
 C_2^\infty=(1-\mathcal M_0)^{-1}
 U_{\int_0^\infty\Pi[L'\partial_w g]\,ds}.
\]
For \(d=\|h\|_X>0\), freeze \(G_{d^{-2/3}}\) once and rescale it by the mass-preserving homology with factor \(\mathscr E(G_{d^{-2/3}})/\mathscr E(f)\). This gives a stationary law of exactly the launch energy, with \(U_{Q_h}=U_*+C_2^\infty+O_{\mathcal H}(d^3)\). Formula (4.5) uses a finite nonlinear solve. Formula (4.4) computes the quadratic coefficient from the linearized history alone. Section 4 also gives a cubic-error weak expansion of the phase law.

[Proposition 7](paper/main.pdf#page=19) rules out simultaneous cubic matching of the projected law and all fine-grained Casimirs. The square Casimir drops by \(\|f-G_t\|_2^2\asymp\delta^2\) along a fixed nonzero direction. For a nearby compact spherical equilibrium in the local well regime, matching the launch projection in that well to cubic error would also contradict energy matching when the launch field is nonzero. The projected action law at the observation time and the launch action law must be distinguished.

## Upper tests for every finite order

| Regime | Conclusion for static and moving fits |
|---|---|
| \(\beta>q\) | Exact time order one from a focused wave and a quiet observation. |
| \(\beta=q\) | Upper \(O_\eta(Dn^{q+\eta})\) by [Proposition 8](paper/main.pdf#page=19). First failure is located on the prescribed chains of fixed length \(d\ge2\) for sufficiently large fixed \(C\). |
| \(1\le\beta<q\) | Upper \(O_\eta(Dn^{p_X+\eta})\) with \(p_X=\max(5,2q+2)\) for \(H^q\), \(2q+3\) for \(W^{q,\infty}\). The growing chain has \(O(\log L)\) steps and amplifies by a power of the delay. |

For \(q<13\) and \(1\le\beta\le q\) the only uniform lower time claimed here is a fixed short interval. The echo data vary with delay, and absolute signals vanish. The moving correction is negligible on these examples. Neither the fixed-length nor growing chain locates the earliest failure on a whole ball. No new universal cubic energy obstruction is claimed.

## Transferring the estimate and continuing the solution

[Proposition 12](paper/main.pdf#page=30) proves a two-way comparison for \(\beta\ge0\) and sufficiently small \(\delta>0\) under the local well assumptions while the height is \(O(\delta)\) with band margins. A static estimate gives the moving estimate through half the time. Freezing the moving well at the end gives an energy-matched static fit with a factor \(O(1+\delta T)\). Hence an obstruction at a time power strictly below one must affect both tests, allowing fixed changes of prefactor.

[Theorem 13](paper/main.pdf#page=30) gives a conditional global criterion using spatial force \(L^2\) alone. It suffices to have \(\|R\|_{L^2([m,2m];\mathcal H)}\le C\delta m^{-\rho}\), \(\rho>1\), on **every** dyadic interval truncated at any time before the support or height stop, plus the first unit bound. A stopped pointwise rate \(\beta>3/2\) suffices. The proof sums the work on true trajectories by freezing wells on unit intervals and using the central residence bound. The dyadic condition for \(1<\rho<3/2\) holds directly through \(c Dn^2\) on the high-order balls. The growing echo violates it uniformly at finite order by the upper time in the table. No all-time estimate on an open Gevrey class follows.

## Inputs and limits

- The direct argument uses the static gap, occupied radial exclusion (R), paired and central period signs, bottom-edge form bound and the conditional smooth linear theorem as transferred by Stream B v2. It uses the fixed-well inverse, free current and geometric estimates, Stream B v2 Theorem 4, the estimates of 15A v2 and the weighted estimate and closure of 16A.
- The 20A v2 transfer retains the radial restrictions of its 16D and 17C premises. The growing construction uses the radial causal and free estimates, static gap, local well and regular interior geometry specified in Section 6. It does not assume uniform errors in the lengths of the earlier finite recursions.
- No spectral certificate was validated. Diagnostics have zero weight in the proofs. Corollary 4 of 15A v2 still needs a stopped integrable bound in the joint energy and uniform force norm on every prefix. The improved \(L^2\) bound on a finite prefix does not imply it.

## Contract line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment |
|---|---|
| 1. Equation | Isolated classical gravitational Vlasov–Poisson in three dimensions, spherical solutions, no point mass. |
| 2. Reference | One fixed pure compact isotropic star at kinetic index two. Comparison laws may be anisotropic in velocity. |
| 3. Mass and drift | Exact mass, zero center and momentum by symmetry. Projection and homology preserve mass. |
| 4. Phase smallness | A shrinking \(C^1\) error for the displayed counterexamples. Exact fixed-radius tests have separate quantifiers. |
| 5. Positivity | Interior changes keep the stellar positive set connected. |
| 6. Common box | Every support label on the finite intervals in the theorems. The entire future remains open. |
| 7. Forward decision | Open. No two infinite sequences on a single orbit with an absolute positive fitted gap and no identified limit on an open class. |

Run **sh verify/reproduce.sh --with-inputs** in a copy of this directory alone. The 39 source files are bundled under [verify/inputs](verify/inputs/). The [local receipt](milestone.json) is unfiled. No shared records were changed.
