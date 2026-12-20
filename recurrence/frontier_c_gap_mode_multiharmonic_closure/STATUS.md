# Frontier C 14A · Resonant layers of a stellar gap mode

19 December 2026 · Analytic research draft · Independent review pending · **Rung 7 OPEN**

[Paper](paper/main.pdf) · [TeX](paper/main.tex) · [Audit](verify/AUDIT.md) · [Reentry](HANDOFF.md)

## Decision

Fix one spherical pure star at \(1<k\le1+10^{-4}\). Releases 45 and 50, Shots 11B and 13A and the remaining cited project papers are provisional. No computation or computer-assisted proof supplies any estimate. The outgoing convention is

\[
 (P-iT^*T)W=c+iT^*b_*,\qquad r_*=TW+b_*,\qquad
 G(h)=\|r_*\|^2,\qquad \Gamma=\lambda G(h)/N,\qquad
 \lambda=2\omega,\quad N=2\lambda^2 .
\]

Compatibility means solvability. Strict radiation requires the extra hypothesis \(G(h)>0\). Neither is certified here. No estimate of a numerical value of \(\Gamma\) is used.

## Results and boundaries

**Orbital geometry.** The radial clock satisfies \(-\partial_E\Omega|_J\ge c>0\) and the cutoff satisfies \(\partial_{J^2}\Omega(E_0,J)>0\), including their endpoint limits. The minimum frequency is the radial cutoff value \(\Sigma\). For a point frequency \(n\Sigma\), \(n\ge2\), a nonvanishing radial numerator would produce a fractional central density term detected by the interior harmonic \(n-1\). Thus that numerator vanishes. The argument does not divide by a putative bounded inverse on the continuous spectrum.

**Matched model.** Keep every integer line \(p\omega=j\Omega\), grouping each reduced ratio into a single cylinder. Under compatibility the causal trace equations have a unique local analytic germ in \(s^2=(\varepsilon t)^2\) with an exponential weight in temporal harmonic. Odd lines vanish for these initial data. If \(G>0\), every driven overtone \(n\lambda\), \(n\ge2\), produces a nonzero field at order \(s^{2n+2}\). The ordered path constant is

\[
 C_n=\frac{\binom{2n}{n-1}}{2^{n+1}(2n+2)!}.
\]

The direct work of the generated rows cancels after summing their own slices. Their feedback on the forced row remains. A summable time-variation bound on the cylinder waves would give physical cost \(O(\varepsilon^3)\) uniformly in duration. The causal result provides this only locally in slow time. A separate stationary construction adjusts the passing populations and flattens trapped regions. It does not impose transport of the launch law or prove dynamical selection.

**Actual autonomous orbit.** With outgoing compatibility and no imposed time spectrum, let \(z\) be the projected coordinate of 11B, \(\mathscr I=|z|^2\), and \(Z\) the phase error after removing the leading canonical motion. The estimates below apply to preparation (1.2) in this paper.

| Time | Result |
|---|---|
| \(T\to\infty,\ \varepsilon T\le s_1\) | Theorem 16 gives \((\mathscr I(0)-\mathscr I(T))/(\varepsilon^4 T)=2\Gamma+O(\sqrt{\varepsilon T})+o(1)\). The coefficient is asymptotically sharp when \(\varepsilon T\to0\). For \(G>0\), loss at small fixed \(s=\varepsilon T>0\) is comparable to \(s\varepsilon^3\). |
| \(0\le t\le C/\varepsilon\), any fixed \(C\) | The moving energy and absolute change of \(\mathscr I\) are \(O_C(\varepsilon^3)\). Theorem 16 bounds their sum by \(C'\varepsilon^3(1+\varepsilon t)^3\) all the way to \(c\varepsilon^{-6/5}\). |
| \(0\le t\le C_0\varepsilon^{-1-\gamma}\), \(0<\gamma<1/5\) | Theorem 12 gives \(\|Z\|_2+|z-\varepsilon e^{-i\omega t}|=O_{C_0}(\varepsilon^{(3-3\gamma)/2})\) and \(|\mathscr I-\varepsilon^2|=O_{C_0}(\varepsilon^{3-3\gamma})\). |
| \(0\le t\le c\varepsilon^{-6/5}\) | The same estimates hold at \(\gamma=1/5\) for some small fixed \(c>0\). Every peak and quarter-period time in the interval differ in spatial \(L^2\) force by at least \(c'\varepsilon\) after independent rigid fits. At distances \(\gtrsim\varepsilon\) from both carrier frequencies the averaged Fourier coefficient is \(O(\varepsilon^{6/5})\) on intervals of comparable length. |
| \(0\le t\le c\varepsilon^{-9/7}\log^{-4}(2/\varepsilon)\) | A single compact support box from `angle_time` Theorem 7, independent of outgoing compatibility. |

Corollary 15 also supplies smooth spherical launches converging in phase \(C^1\), preserving the box and fitted gap on their respective finite intervals. Smoothing is chosen anew for each launch. There is no uniform higher derivative estimate.

**Breathers.** A flattened trapped law across an interior action interval of any positive width costs an order-one gradient error. This excludes such exact periodic distributions arbitrarily close in either \(W^{1,\infty}\) or phase \(C^1\). The canonical launch error is \(O(\varepsilon)\) on compact interior subsets and \(O(\varepsilon^{k-1})\) globally in phase \(C^1\). The return map on regular interior levels of a nearby exact periodic distribution must be conjugate to rotations. For mode-like periodic families Theorems 19 and 20 give two further exclusions under positive outgoing trace, with the period, support, launch and field conditions in Section 8. Arbitrary unflattened periodic solutions and force periodicity alone remain undecided.

## What the work does not decide

The square error at \(c\varepsilon^{-6/5}\) is \(O(\varepsilon^{12/5})\), larger than the predicted \(O(\varepsilon^{14/5})\) loss. The sideband estimate allows waves of size \(\varepsilon^2\). A global causal solution of the matching problem, its validity at second order on the actual flow, saturation or restoration of radiation at \(c\varepsilon^{-2}\), and all-time confinement and oscillation remain open. No stability or instability conclusion for the trapped layer is inferred from the stationary cylinders.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment |
|---|---|
| 1. Classical isolated Vlasov–Poisson | Three-dimensional spherical flow with no point mass. |
| 2. Fixed pure star | Fix one star in the given range before taking the launch limit. |
| 3. Mass and drift | Mass preserved by the canonical map and by smoothing. Symmetry gives zero first moments. |
| 4. Phase topology | Convergence in \(C^1\), including the smoothed sequence. |
| 5. Connected positivity | Transport of a connected open set, with connected enlargement for smoothing. |
| 6. Common box | Established only through the finite support horizon. |
| 7. Infinite-time decision | Finitely many fitted cycles per launch. No two late sequences on one orbit and no open basin of convergence. |

Run `sh verify/reproduce.sh --with-inputs` here. The milestone is local and unfiled.
