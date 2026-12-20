# 20A v2 · Force decay to the fixed star and first stellar echoes

20 December 2026 · Analytic draft for review · **Rung 7 remains open**

[Manuscript](paper/main.pdf) · [Main source](paper/main.tex) · [Echo proof](paper/echo.tex) · [Proof guide](HANDOFF.md) · [Audit](verify/AUDIT.md) · [Input hashes](verify/INPUTS.sha256) · [Closed manifest](PACKAGE.sha256)

## Changes in v2

[Corollary 9](paper/main.pdf#page=14) now gives the quiet-window tolerance in terms of both window lengths and the fitting constant. The single-pulse bounds apply uniformly for \(L\ge1\) after the radius cap is fixed. [Proposition 10](paper/main.pdf#page=14) allows the perturbed height to reach zero on the interior patch and separates the two exponent choices. The [comparison table](paper/main.pdf#page=18) restricts its upper bounds to nontrivial spaces. These changes preserve the conditional inputs and the distinction between a packet family and a whole ball.

## Decision

**There is no universal damping versus echo exponent on the requested balls.** The energy of the initial law already obstructs decay to the original star. [Theorem 1 and Corollary 2](paper/main.pdf#page=2) need no mode exclusion. For the negative energy variation used there, every physical unit interval contains an observation with a force gap at least a constant times the energy deficit, up to saturation. This holds even with arbitrary translations and rotations of the reference, in spatial \(L^2,L^\infty,H^1\). The argument allows escaping tails.

All radii below are for \(h=f(0)-f_*\) on the fixed compact launch band. Require classical data, the stated fixed small \(C^1\) cap, nonnegativity, connected positivity, exact mass and zero first moments. The counterexamples as the radius shrinks also have \(C^1\) error \(O(\delta)\). Write \(q=s\) for \(H^s\), \(q=m\) for \(W^{m,\infty}\), and \(q=1\) for \(C^1\). The Gevrey norm has fixed radius \(\lambda>0\) and weight \(e^{\lambda\langle\xi\rangle^{1/\sigma}}\). Nontrivial compact data require \(\sigma>1\).

## Which horizons match?

Fix the rate \(C\delta(1+t)^{-\beta}\), a sufficiently large fixed \(C\), and the unmodified star, with or without rigid fits. Equivalently the positive estimates below allow the actual launch norm on their prefixes. Powers in the table refer to \(T=\delta^{-\gamma}\), up to constants unless logs are indicated. Regular mean-free data have support in the fixed interior action patch of Section 1 and \(\Pi h=0\). The proofs of longer positive times and the dynamical pulse statements use provisional inputs.

| Ball or family | Force and rate | Lower and upper times |
|---|---|---|
| Full ball in each nontrivial \(X\), spherical or general 3D | All three norms, every \(\beta>0\) | **Exact \(\gamma=0\)**. The deficit can be linear in \(\delta\). |
| Regular mean-free ball, all finite \(q\ge1\), either symmetry | All three, \(\beta>q\) | **Exact \(\gamma=0\)** even for the best single static fit, by [Corollary 9](paper/main.pdf#page=14). |
| Regular mean-free spherical ball, \(q\ge13\) or fixed Gevrey order \(>1\) | \(L^2\), \(1\le\beta\le5/2\) | **Exact \(\gamma=1/\beta\)**, by [Theorem 3](paper/main.pdf#page=4) and the quadratic deficit. |
| Same | \(H^1\), \(\beta=1\) | **Exact \(\gamma=1\)**. |
| Same | \(L^2,H^1\), \(0<\beta<1\) | Powers 1 to \(1/\beta\). Gap \(1/\beta-1\). |
| Same | \(L^\infty\), \(0<\beta\le31/25\) | Powers \(\min(1,2/(3\beta))\) to \(1/\beta\). Gap \(1/3\) at \(\beta=1\). |
| Regular mean-free ball, both symmetries, all nontrivial \(X\) | \(L^2\), \(0<\beta\le\alpha_0\) | [Proposition 10](paper/main.pdf#page=14) gives \(1/2+\xi\) versus \(1/\beta\). The gap is \(1/\beta-1/2-\xi\) unless a better row applies. Both small constants are existential. |
| Regular mean-free ball, other positive exponents | Fixed star | At least a fixed interval, at most power \(1/\beta\) from the deficit. These are bounds only. At \(\beta=q\) they leave up to \(1/q\) in power. |
| Constructed interior chains only, spherical or pure degree two, finite \(q\ge1\) | \(L^2\), \(\beta=q\), including best single static fit | **First failure on the family** at \((dL+M)/(d-1)+o(L)\), \(L\asymp\delta^{-1}\log^{q+\epsilon}(1/\delta)\), with polylogarithmic uncertainty in time. |

The spherical matches in Theorem 3 also hold on the separate defining-energy class (3.1), with \(H^{13}\) invariant leading direction and quadratic \(W^{3,\infty}\) error. Its negative example moves the interface at order \(d\). A transverse shift of a positive-part square excludes \(H^{5/2}\) and \(W^{3,\infty}\) regularity of the phase difference on that patch. In the high phase norms the interior comparison keeps the initial surface unchanged. Both use the true free-boundary evolution.

## Quantifiers and competing mechanisms

* [Theorem 4](paper/main.pdf#page=7) fixes \(q\), \(\epsilon>0\) and any desired logarithmic gain power \(P>0\) first. With fixed profiles, length \(d\) and rational window offsets, **every sufficiently small exact radius** has an autonomous launch. At the last observation the fitted gap from a quiet time, the star and the complete linear prediction is at least \(c\delta(1+t)^{-q}\log^P(1/\delta)\) in all three force norms. One explicit sequence takes \(L_n=e^n\), \(M_n=n^p\), \(\delta_n\asymp e^{-n}n^{q+\epsilon}\), \(t_n=d e^n+(d-1)n^p+y_{d-1}\). The absolute force signals tend to zero. The gain concerns the decay-weighted norm and successive returns.
* No \(C\|h\|_X(1+t)^{-\beta}\) bound survives at \(\beta\ge q\) even with an arbitrary single static target per launch. With that target, [Theorem 8](paper/main.pdf#page=12) defeats every finite \(C(r)\) at each small fixed exact norm \(r\) for \(\beta>q\), also at equality for \(q\ge2-\zeta_*\). Equality for lower \(q\) and arbitrary finite moduli against arbitrary static fits stays open. **Against the specified star**, every positive power and every finite modulus fails at each fixed radius for all classes by the virial argument, even on mean-free data.
* [Proposition 11](paper/main.pdf#page=16) gives the scalar ordered Hardy term's crossing power \(r/(r-3+\beta)\) when the denominator is positive. At \(\beta=q=1,2\) that power exceeds one for every eligible fixed order. At three it equals one. Above three the imposed tail itself already defeats that rate. No ordering of two autonomous cascades follows. The joint nonlinear contribution and its cancellation remain open. In fixed-radius Gevrey the shifted interior seed becomes exponentially costly. No autonomous Gevrey onset is located.
* The two high-harmonic times with powers 2 and 3 use a phase \(C^1\) parameter. Their respective order-three and order-two center norms scale as \(\log^{-2}(1/d)\) and one. Their tolerances are exponentially small in a power of the frequency. Comparing either to a norm ball of radius \(d\) changes the question.

The direct estimates import the spherical cutoff paper's specified radial spectral and geometric premises. The chains and the general three-dimensional lower interval import 16D and 17C analytic estimates, with occupied mode exclusion in all degrees for nonradial evolution. No spectral certificate was rerun. A sharp threshold for a moving equilibrium residual on a common open ball and an earliest autonomous corner echo are unresolved.

## Contract line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment |
|---|---|
| 1. Isolated gravity | Classical 3D attractive Vlasov–Poisson, no point mass. |
| 2. Fixed pure star | Index two throughout. |
| 3. Mass and drift | Exact stellar mass and zero first moments. |
| 4. Phase smallness | \(C^1\) tends to zero in the shrinking examples. Fixed-radius tests have separate quantifiers. |
| 5. Connected positivity | Interior changes preserve the stellar positive set. Transverse defining-energy levels preserve connectedness. |
| 6. One common box | Finite positive intervals and stated pulse prefixes only. The virial bound uses no future box. All future times remain open. |
| 7. Forward decision | Open. Distance to one star need not imply a change between two late times. Pulse data vary with delay. No identified limit on an open set. |

Run `sh verify/reproduce.sh --with-inputs` here. The [receipt](milestone.json) is unfiled. The 18-page [build record](verify/build.log) binds the revised PDF. The same command works after relocation with the 47 pinned files at their listed relative paths. The prior blind review concerns v1. Independent review of the full v2 manuscript is pending.
