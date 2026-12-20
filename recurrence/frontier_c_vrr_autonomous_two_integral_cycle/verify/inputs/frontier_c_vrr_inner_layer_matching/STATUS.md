# Frontier C 22B · Radial matching and cycle work

20 December 2026 · Conditional analytic draft · **Rung 7 OPEN**

[Paper](paper/main.pdf) · [TeX](paper/main.tex) · [Proof guide](HANDOFF.md) · [Author checks](verify/AUDIT.md) · [Pinned sources](verify/INPUTS.sha256) · [Inventory](PACKAGE.sha256)

## Decision

The frozen quadrupole admits an exact anisotropic match across \(J=0\). A prepared stellar orbit achieves physical phase error \(O(\delta^{(3+c)/2})\), for some small \(c>0\), on \(0\le t\le\delta^{-(1+c)/2}\). **The self-consistent comparison ends before a full slow cycle.** A second test shows why even a good frozen profile can fail when its parameters change. Using both invariants gives a different match that solves the full projected equation. It returns at leading order for a smooth prescribed cycle, including changes of the quadrupole eigenvalues. The one-cycle work coefficients below are for prescribed fields. Neither a maximum lifetime nor a universal nonlinear rate for autonomous stellar nutation has been obtained.

Put \(h=\sqrt\delta\), \(u=ht\), \(\tau=\delta t\), \(Y=(x\times v)/h\), \(R=|Y|\), and use the radial line \(e\sim-e\). The first comparison freezes the self-consistent polarization at a pure quadrupolar launch and retains the first slow derivative of the mean. The eigenvalue test assumes a quadrupolar radial average on a whole interval. Evolution from a quadrupole can generate additional angular degrees.

## Results by dynamics

| Dynamics and reference | Quantitative result | Scope |
|---|---|---|
| [Frozen layer, Proposition 1](paper/main.pdf#page=3) | For \(W=e^tAe,\ \alpha=\Gamma/P\) at \(J=0\), the energy \(K=\alpha R^2/2+W\) and \(B=Y^tAY-2e^t\operatorname{adj}(A)e/\alpha\) are both conserved. A smooth cutoff of \(\operatorname{tr}(A)/2-\alpha B/(4K)\) matches the outer trace. | The difference has a square-integrable \(R^{-2}\) tail and logarithmically divergent absolute integral for nonscalar \(A\). Low-energy occupation is free. |
| [True flow, Theorem 2](paper/main.pdf#page=4) | A flight integral corrects the oscillatory torque. The normalized phase and field errors are \(O(h^{1+c})\) through \(h^{-1-c}\). The squared phase error relative to the uncorrected first jet, divided by \(\delta^3\), has an explicit positive band limit when the quadrupole is visible. | Conditional on the static and geometric assumptions of §1. This improves precision on the radial clock. The slow interval has length \(h^{1-c}\). |
| [True flow, Theorem 4](paper/main.pdf#page=8) | The projected excess satisfies \(\partial_\tau M+\partial_k J_K=0\). The signed current through \(K=k\) integrated over a cycle equals the initial excess below \(k\) minus the final excess there. It vanishes if the population and the field return. | Requires the local layer and field convergence specified there. A closed field cycle alone does not specify the final occupation. The physical test measures work against a given radial average. |
| [Rigidity, Theorem 5](paper/main.pdf#page=10) | On the trace-free high-energy tail the bare balance defect is \(-7\dot S_2/(60k)-\dot S_3/(63k^2)\), \(S_j=\operatorname{tr} A^j\). Even adding an arbitrary decaying \(F(\tau,E,K)\) requires constant eigenvalues by the second integral test. | For this class the indicated changing traces and field bounds force a physical rms floor of order \(\delta^{3/2}\) on a fixed slow interval. The match in §7 avoids this restriction. |
| [Prescribed rotating field, Theorem 6](paper/main.pdf#page=12) | For the tag in (5.1), mean power is \(8\pi\Omega^3(1-\ell)\delta^5\int P_0 w_0\mathcal J\,dE+o(\delta^5)\). The explicit moment \(\mathcal J\) is positive. | This is nonlinear particle transport in a rigid rotor. The whole population and its field are not solved simultaneously. |
| [Prescribed changing shape, Theorem 8](paper/main.pdf#page=16) | A trace-free quadrupole with periodic strength has mean tagged power \((8\pi^2/\mathcal T)(1-\ell)\mathcal C\delta^5+o(\delta^5)\), \(\mathcal C>0\). | The tag lies on regular polar annuli. The driver changes eigenvalues on the sampled band. No separatrix-crossing law is assumed. |
| [Two-integral action, Proposition 9 and Theorem 10](paper/main.pdf#page=18) | A contour integral \(\mathscr J\) has periodic Hamiltonian flow and stays smooth through the high-energy angular separatrix. The high-action marginal of \(m/p-K\) is constant. The profile \(m/p=K-\Psi(E,\mathscr J)\), with \(\Psi=\alpha\mathscr J^2/2\) at large action, solves all projected tests. | This gives zero leading current of that signed population through high action levels under the projected hypotheses. It does not fix the whole angular distribution. |
| [Strong return, Theorem 11 and Corollary 12](paper/main.pdf#page=20) | Passive compact functions of the fast action follow the changing profile in scaled \(L^2\) if the field error is \(o(h)\). For the smooth imposed quadrupolar cycle, prepared phase coefficients return on every fixed bounded tube. The integrated leading \(K\) current and its order-\(\delta^3\) radially weighted work coefficient are zero. | The imposed-field preparation sets \(\Psi\) constant at low action. A different observable, excess work in a moving energy window against the full spatial potential, can have either sign by (7.7). |

For both tagged cycles the same leading match permits positive, zero or negative leading power by taking \(\ell=0,1,2\). For \(\ell=1\) only the reduced rigid-rotor identity gives exact zero for the entire integral. These calculations explain why 21A's positive coefficient for a retarded **linear** preparation does not select the autonomous coefficient. The power and the total work differ by a period of order \(\delta^{-1}\).

The separate budget in 20B would require an \(o(h)\) normalized phase error at \(t=\delta^{-3/2}\). Theorem 2 attains that accuracy earlier. Theorem 5 excludes the scalar class under its hypotheses. There is no proof of persistence or of breakdown at that time for a general self-consistent solution.

## Contract line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment on the autonomous construction |
|---|---|
| 1. Isolated classical gravity | Theorem 2 uses three-dimensional gravitational Vlasov–Poisson with no point mass. The prescribed experiments in §§5–6 cannot supply this clause. |
| 2. Fixed reference | One compact pure Lane–Emden star of kinetic index two. |
| 3. Mass and drift | A fixed interior bump corrects mass. Simultaneous inversion gives zero first moments. |
| 4. Phase smallness | The matched launch has phase \(C^1\) cost \(O(h)\). |
| 5. Connected positivity | A regular graph near the stellar cutoff and an interior mass correction preserve connected positivity. Transport preserves it on the evolution. |
| 6. Uniform compact box | Established through the comparison time. The entire future remains open. |
| 7. Infinite-time decision | No two arbitrarily late sequences on one orbit with an absolute fitted force gap. No convergence to an identified equilibrium on an open basin. **Rung 7 OPEN.** |

Run `sh verify/reproduce.sh --with-inputs` from this directory. The [receipt](milestone.json) is local and unfiled. All predecessor results are provisional. Independent mathematical review remains pending.
