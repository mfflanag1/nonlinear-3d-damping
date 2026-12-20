# Frontier C 23B · Stellar beats and separatrix splitting in the radial layer

20 December 2026 · Local analytic research draft · **Rung 7 OPEN** · Review pending

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Internal audit](verify/AUDIT.md) · [Inputs](verify/INPUTS.sha256) · [Manifest](PACKAGE.sha256)

## Decision

**The 22B action need not survive its own star's field.** The draft constructs matched launches on one pure \(k=2\) star. The true self-gravitating force follows arbitrarily many prescribed finite beat windows. For the same launches, no fixed smooth continuation of the initial two-integral phase coefficient can track the whole radial tube with \(o(\delta)\) physical rms error even through the first beat. This counterexample allows the trial profile to use every generated harmonic. Special fields and less regular limits remain possible.

The angular calculation detects a separation between branches of opposite rotations in the frozen Hamiltonian. The link to the true equation is a weak test on the shrinking tube. Nothing here establishes secular drift of a particular star or a sharp end to its force signal.

## Results and their scales

Write \(h=\sqrt\delta\), \(Y=(x\times v)/h\), \(\tau=\delta t\), \(g=(f-f_*)/\delta\). The launch has a pure quadrupolar **even** orbital mean. For the finite train it also has an odd dipole \(Jd n_3\) with zero launch density. A fixed contrast \(\varepsilon\) multiplies the quadrupole before choosing \(\delta\).

| Test | Result | Limitation |
|---|---|---|
| [Theorems 3 and 5](paper/main.pdf#page=6) | On each fixed \(0\le t\le S/\delta\), the untruncated polarized transport predicts the full scaled field and global phase in \(L^2\) with error \(O_S(\delta^\beta)\), some \(\beta>0\). [Two modes](paper/main.pdf#page=12) give \(N\) pairs of windows with rotation- and translation-fitted force gap \(c\varepsilon\delta\). | Fix \(N\), approximate the two modes and choose \(\varepsilon\) sufficiently small, then take \(\delta\) small. The exact nonlinear slow solution need not be periodic. |
| [Theorem 4](paper/main.pdf#page=9) | Strong inner match on true autonomous solutions through \(t\le\delta^{-3/4+\eta}\) for \(0<\eta<1/4\). The global matched phase error is \(o(\delta^{3/2})\) and the bounded-tube rms error is \(o(\delta)\). | This slow interval shrinks. The time exponent has no optimality claim. |
| [Theorem 2](paper/main.pdf#page=5) | The physical launch potential has a nonzero degree-four term \(\delta^2\log(1/h)L_4\) for every nonzero launch quadrupole in (2.8). The density's angular coefficient before radial weighting is \(-25\,\mathsf P_4(W_0^2)/256\). | The exact coefficient in (2.10) uses ordinary Poisson inversion for the specified initial density. Other second-order preparations can change it. |
| [Theorems 7 and 8](paper/main.pdf#page=15) | The frozen angular separatrix splits at arbitrarily high fixed energies for selected data. The launch field and the slow transport field give separate branch differences with nonzero coefficients of \(h^2\log(1/h)\) and \(\tau^2\), respectively. Equations (7.3) and (7.4) give both. | Two separate limits. No joint expansion on a moving time scale. No assertion of transverse intersections or stochasticity. Both examples of splitting can also be arranged with zero odd dipole. |
| [Theorem 9](paper/main.pdf#page=21) | Over a subinterval of the first beat the physical phase error is at least \(c\delta\) in tube rms, hence \(c\delta^{3/2}\) in ordinary phase volume for every fixed smooth continuation. For twice time-differentiable continuations a lower bound \(c\delta s^2\) holds on \([s,2s]\) in slow time for small fixed \(s\) and certain shrinking \(s\). | The 20B budget \(\delta T e_{\rm ph}=o(1)\) with uniform normalized phase error still requires \(T=o(\delta^{-3/2})\) in this class. There is no general lifetime bound or proof past this horizon. |
| [Proposition 6](paper/main.pdf#page=14) | For particle work against the partial time derivative of the self-generated degree-four potential, \(\mathcal W_4=-\tfrac12[\|U_4\|_{\mathcal H}^2]\) exactly. The first beat gives \(-\delta^2\|\mathsf P_4V(T)\|_{\mathcal H}^2/2+o(\delta^2)\), with nonzero cubic response (5.2) for suitable data. | Reversible field exchange. The 21A retarded linear and 22B tagged powers of order \(\delta^5\) refer to other observables. No autonomous tagged coefficient or universal \(\ell_{\rm eff}\) is selected. |

## Contract line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment |
|---|---|
| 1. Isolated classical gravity | Yes for the actual gravitational Vlasov–Poisson launches. The angular calculation alone would be insufficient. |
| 2. Fixed pure reference | Yes. The same compact isotropic index-two star is used throughout. |
| 3. Mass and drift | Yes. An interior bump matches mass and simultaneous inversion fixes both first moments. |
| 4. Phase smallness | Yes. At fixed train choices the launch cost is \(O_N(\sqrt\delta)\) in phase \(C^1\). |
| 5. Connected positivity | Yes. The positive set starts unchanged and is transported by the classical flow. |
| 6. Common compact box | Yes on the proved finite comparisons. All-future uniform support remains open. |
| 7. Infinite-time decision | Open. No two infinite time sequences on a single orbit with an absolute fitted gap, and no convergence on an open basin. |

Run **sh verify/reproduce.sh --with-inputs** from the package root. The [receipt](milestone.json) is unfiled and pending. No filing, submission or independent review is implied.
