# Frontier C · Shot 4 v2 · A radial gap in the pure Lane–Emden star

18 December 2026 · Research draft · Independent mathematical review pending

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Reentry](HANDOFF.md) · [Author audit](verify/AUDIT.md) · [Inventory](PACKAGE.sha256)

**The pure-star crossing is proved in the draft. Rung 7 remains open.** The proof gives an explicit interval of kinetic indices. The coupled second-harmonic sign, all-future confinement of the outgoing branch, and a recurring absolute force gap on a fixed launch remain unresolved. There is no open-set convergence theorem.

## 1 · Pure-star crossing

[Theorem 1 and its proof, pp. 1–8](paper/main.pdf#page=2) give a simple lowest positive radial eigenfrequency in the gap for every \(1<k\le 1+1/10000\). With central binding one and \(4\pi\rho=y^{k+3/2}\),

\[
 \frac{8}{125}<\omega_0^2<\frac{12}{125}<
 \frac{97}{1000}<\Sigma^2,\qquad
 \max_{E=E_0}\Omega^2<\frac{71}{500}.
\]

The same estimates include the one-sided weighted problem at \(k=1\), outside the contract. The trial uses \(g=(x\cdot v)(1+r^2/29-u)\) with \(u=E_0-E\). Choosing the fixed squared length 29 lets a rational upper primitive bound the entire moment integral without a numerical stellar radius. The lower bound for \(\Sigma^2\) holds at every angular momentum. The argument does not identify the maximizing period orbit or give an exact value for the frequency ratio.

The actual \(2\omega_0\) resonance is entirely inside the energy cutoff, from the radial to the circular end. Only the first orbital harmonic resonates there. The comparison, including all polynomial sign identities on [pp. 7–8](paper/main.pdf#page=7), is analytic. Neither a sampled profile nor a certified numerical bound is a proof input.

## 2 · The coupled sign at twice the frequency

* [Proposition 5](paper/main.pdf#page=11) and [Theorem 6](paper/main.pdf#page=12) show that the principal-value response \(K_{\rm pv}\) has both signs on \(\ker T\), and construct a real compactly supported \(C^1\) spatial field \(W_c\) cancelling \(B_1\) on the **whole** arc. This solves the trace equation.
* [Proposition 7](paper/main.pdf#page=14) gives \((c,V)_X=-\|h\|_X^2/2\) for the zero-trace virial field. A trace-cancelling field can match this row exactly.
* [Proposition 8](paper/main.pdf#page=15) and [Proposition 9](paper/main.pdf#page=16) give real and complex determinant tests. Splitting field gradients at the outermost resonant radius gives \(P_{oo}\ge (23/588)I\) for \(P=I-K_{\rm pv}\). In the field energy space every interior trace lift has a unique completion solving all exterior Poisson rows. The full real border has the sign of the interior Schur border. The virial and exterior completions were constructed separately.
* The exact unresolved condition for compatible cancellation is \(c_s-P_s(W_c)_i\in P_s(\ker T_i)\). A nonzero real border proves both compatibility and strict positivity. **No such continuum border is certified.** The [grid tests](verify/response.log) include the constant and two higher polynomials. Their nonzero values have no continuum error bound. The [audit](verify/AUDIT.md) reports the sensitivity to changing the spatial basis.
* With the provisional forced-law results from [Shot 3](../frontier_c_outgoing_and_fgr/paper/main.tex), separation from the cutoff removes the grazing case. Compatible forcing gives limiting corrected squared norm divided by time \(2\lambda\Gamma(h)\), with \(\lambda=2\omega_0\). Cancellation gives bounded response. Incompatibility gives quadratic growth. These alternatives concern a prescribed quadratic forcing. No nonlinear radiation law or periodic branch is established.

## 3 · One outgoing launch

[Theorem 10, pp. 18–22](paper/main.pdf#page=18) bounds signed work on good frequency bands before a putative first support exit. With the phase \(L^2\) error budget \(\delta\) and duration \(T\), the bound is
\(C(\delta^{7/9}+\delta^{10/9}\sqrt{\log(2/\delta)}\,T)\).
It uses a smooth comparison star and the compact sublevel only up to first exit.

[Corollary 13](paper/main.pdf#page=23) uses the provisional [Shot 1 history](../frontier_c_connected_oscillation/paper/main.tex) and [Shot 3 budget](../frontier_c_outgoing_and_fgr/paper/main.tex). At each fixed trim \(d\), let the population height \(\kappa\) decrease sufficiently. One common box works through at least
\(c_d\kappa^{-5/9}/\sqrt{\log(2/\kappa)}\).
Its size is independent of \(d,\kappa\). The constant in the time estimate can depend on \(d\). The signed-work bound accumulates in time.

[Proposition 14](paper/main.pdf#page=24) starts at the deeply bound equilibrium. Continuous canonical rearrangements of identical energy can reach first contact with arbitrarily little occupied volume in a fixed small ball around contact. These paths test an argument from invariants. They give no ejection solution on the growing branch. [Proposition 15](paper/main.pdf#page=25) gives a triangular time-integral test for excursions conditional on confinement. A positive late lower bound for this test has not been proved.

## Contract audit

The operative text of [line 3](../angle_time/notes/CONTRACT.md#L3) appears on [p. 1](paper/main.pdf#page=1). The following entries all refer to the same outgoing launch under the cited project inputs.

| Requirement | Finding |
|---|---|
| Classical attractive 3D Vlasov–Poisson with no point mass | Yes, by spherical classical continuation |
| Fixed pure compact isotropic Lane–Emden reference, \(1<k<7/2\) | Yes for any fixed contract index in the outgoing construction. The pure-star spectral result uses the smaller interval above |
| Matched mass, no center or momentum drift | Exact by scaling, transport and spherical symmetry |
| Phase \(C^1\) launch error below any prescribed tolerance | Yes by choosing the trim, layer and then an early time on the growing history |
| Connected positivity and compact support at every finite time | Yes by diffeomorphic transport. The launch lies in \(E\le E_0-d/3\) |
| One compact phase box for the sequence and all future times | **Open.** The common box lasts through the stated finite time. The all-future speed bound leaves positions unresolved |
| Two sequences tending to infinity on that launch with an absolute positive spatial \(L^2\) force gap after independent translations and rotations | **Open.** The optimum is attained by centered forces. No positive late diameter has been proved |

The time-reversed incoming solutions have a common box and zero late diameter, as stated in [Shot 3, lines 93–94](../frontier_c_outgoing_and_fgr/paper/main.tex#L93). The pure linear mode, the exterior completion, the invariant-preserving paths and the growing history cannot be combined into a witness.

## Changes from v1 to v2

The [Shot 4 review](../independent_audit_frontier_c_shot4_20261218/REVIEW_FRONTIER_C_SHOT4.md) covers [v1](../frontier_c_fgr_and_crossing/paper/main.tex). Ranges below refer to the TeX sources unless a file is named.

| Finding | v1 | v2 |
|---|---|---|
| L-1 | 400–457, compactness and simplicity | [§4.1, 401–544](paper/main.tex#L401). The free resolvent reduces the phase problem to a compact analytic field family. Exterior derivatives give zero after projection. The positive kernel on interior derivatives yields a simple maximum. The scalar Schur derivative gives a rank-one pole. |
| L-2, regularity | 562–607 | [651–766](paper/main.tex#L651). For \(0<\gamma<\min(k-1,1/2)\) the period and flow estimates justify two Poisson regularity steps. The second works on interior sets and gives \(h,S\in C^{4,\gamma}\) near resonance. |
| L-2, trace | 634–656 | [795–863](paper/main.tex#L795). The angular cutoff at \(\eta^{1/8}\) gives exponent \(1/16\). The vanishing slice weight permits extension by zero. Pole subtraction gives the trace-norm limit \(K_{\rm pv}+iT^*T\) and the corresponding source in \(X\). |
| L-3 | 738–764, factorization (7.1) | [945–998](paper/main.tex#L945). The three-term recurrence bounds the absolute coefficient sum of \(U_n\) by \(3^n\). The resulting two-variable series converges for \(3t<\rho\), with positive factor at the corner. |
| L-4, Lemma 11 | 1206–1242 | [1446–1519](paper/main.tex#L1446). The slice has trace-norm supremum \(O(m^{-2})\) and Hölder seminorm \([F_m]_{1/8}\le C(1+\lvert m\rvert)\). Subtract on radius \((1+\lvert m\rvert)^{-24}\). |
| L-4, Theorem 10 | 1411–1426 | [1687–1749](paper/main.tex#L1687). Bound the derivatives of the two turns, reduce time by a fixed number of periods and pass to \(J=0\) using the extended flow at \(s_1=0\). The window error stays \(O(\delta L^2)\). |
| ES-1 | Overlapping symbols in §§2–10 | [§2](paper/main.tex#L141), [§4](paper/main.tex#L269), [§6](paper/main.tex#L635), [§7](paper/main.tex#L1069), [§8](paper/main.tex#L1186), [§9](paper/main.tex#L1638) and [§10](paper/main.tex#L1982) separate the residual, circle, cutoff, trim, polynomial, field and time notation. The author audit gives the symbol changes. |
| ES-2 | 953–966, polynomial tests | [1186–1211](paper/main.tex#L1186). Shifted Legendre tests are orthogonal for \(ds\). Gram–Schmidt for the pushforward of (6.1) gives the \(Y_\lambda\) orthonormal family in (8.4). |
| ES-3 | STATUS.md 57, incoming solution | The contract audit in STATUS.md now cites [Shot 3, lines 93–94](../frontier_c_outgoing_and_fgr/paper/main.tex#L93) for the common box and zero late gap. |
| Replay | 22 pages, 17 context hashes | 26 pages, 20 context hashes including the v1 source, manifest and review. All three diagnostic programs and logs are unchanged. The replay checks the 15 result and 39 equation labels and matches all 17 Bernstein rows to the printed table. |

Run `sh verify/reproduce.sh` for standalone offline replay. Add `--with-inputs` for the read-only contextual comparison in this workspace. The [evidence receipt](milestone.json) is local, pending and unfiled. No shared registry or earlier project directory was edited.
