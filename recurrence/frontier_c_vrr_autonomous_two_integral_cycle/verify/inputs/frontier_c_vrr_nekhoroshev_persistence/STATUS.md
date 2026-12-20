# 20B · Nutation, force tracking and the radial resonance

19 December 2026 · Analytic draft for review · **Rung 7 and smooth all-time persistence remain open**

[Manuscript](paper/main.pdf) · [Main source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Audit](verify/AUDIT.md) · [Source hashes](verify/INPUTS.sha256) · [Closed manifest](PACKAGE.sha256)

## Decision

The three-population Hamiltonian has exact periodic shape changes and positive reduced period derivative. The full stellar equation admits an increasing number of fitted changes of order \(\delta\) for prepared smooth increments depending on \(\delta\), under the stated geometric and static inputs. **The growing count uses many angular degrees.** For a pure initial quadrupole the draft obtains a decreasing squared quadrupole norm and a fitted two-time gap. It does not prove periodicity of that smooth slow solution.

Set \(L=\log(1/\delta)\), \(W=\log L\), \(\tau=\delta t\). Here \(\delta\) is the coefficient in the preparation. The fixed reference is the pure kinetic-index-two star. The phase increment can be smooth or Gevrey of order above one with amplitude-dependent norm. The reference itself has a \(C^{1,1}\) cutoff.

| Statement | Quantitative scope | Limitation |
|---|---|---|
| [Hamiltonian and Proposition 1](paper/main.pdf#page=2) | \(\mathscr H(a)=\frac12\int a\mathcal C a\,d\lambda\), \(\mathcal C=C_*\mathcal V\) with the entire occupied response. The quadrupole coefficient of the positive pair kernel is \(5K_2/4\). | An even distribution staying even must be stationary. Smooth nutation must generate more angular components. |
| [Theorem 3](paper/main.pdf#page=3) | Three separated regular actions, directed normals of equal spin, \(T'(0)>0\), all three squared inclinations vary. Holds for the quadrupole truncation and all even degrees. | Atomic signed law with a symmetrized weak interpretation. Two spins give rigid motion. Reduced twist alone cannot imply kinetic KAM. |
| [Theorem 4 and Corollary 5](paper/main.pdf#page=7) | Smooth bumps of width \(\eta\) give slow force error at most \(Ce^{CS}\eta^{1/16}\). With dynamic inputs a bare mean gives any fixed finite number of stellar observations for sufficiently small amplitude. | The launch cost increases with the count. The bare comparison uses slow time mean square. |
| [Theorem 6 and Corollary 11](paper/main.pdf#page=8) | With \(P\ge2\) bounding the initial mean in \(C^2\), \(P^{D_0}(1+S)=o(W)\) suffices for pointwise errors \(\le\delta^{1+c_0}\) in physical phase \(L^2\) and force energy through \(S/\delta\), with a common support box. Fixed \(P\) permits \(S=\sqrt W\). | Uses a specifically polarized launch smoothed away from the radial axis and the vacuum edge. No open set or optimal time is asserted. |
| [Corollary 9](paper/main.pdf#page=14) | Set \(\eta=W^{-b}\) for small fixed \(b>0\). At least \(\lfloor c\log W\rfloor\) cycles have absolute peak-to-trough fitted spatial \(L^2\) force gap \(\ge c'\delta\) through \(t\asymp\delta^{-1}\log W\). | Phase \(C^1\) cost \(O(\delta^{7/8}\eta^{-C})\). No uniform lower ratio to that norm. The number is finite on each launch. |
| [Proposition 12](paper/main.pdf#page=16) | A pure initial degree-two increment has a fitted gap \(\ge c\delta\) between two fixed slow times. The observable is the squared norm of a shell quadrupole. | The first-order mean is fixed. The physical polarization cutoff changes with \(\delta\). Only the initial decrease is proved. |
| [Proposition 14 and Theorem 15](paper/main.pdf#page=18) | A nonspherical slow field forces a singular second coefficient at \(J=0\). On sliding windows of length \(T\) in the visible patch the physical phase error has mean \(L^1\) at least \(c\delta^2\log T\) and rms \(L^2\) at least \(c\delta^2\min(T,\delta^{-1/2})\). | These are phase lower bounds relative to \(f_*+\delta q_a\). There is no resulting lower bound for radiative energy loss. |
| [Proposition 16](paper/main.pdf#page=20) | With the extra local bounds there, the \(\sqrt\delta\) layer has a Hamiltonian limit on \(T^*\mathbb{RP}^2\). | No outer matching or sign of the flux across a slow cycle is established. |

The short-interval confinement proof uses true characteristics and a two-visit volume estimate. The constants in the preparation and comparison use the static energy gap, regular chart bounds, frequency geometry and slow transport construction specified in 17C. The prepared result does not require dynamic mode exclusion. The bare transfer uses 17C's occupied nonzero mode exclusion in every degree and the other linear inputs. The radial chart uses 17D. All project inputs are provisional. No spectral validation or proof by diagnostic is claimed.

## Persistence beyond the estimates

The regular Taylor expansion with leading phase coefficient \(q_a=a-p(1-\Pi)\mathcal V a\) fails even if the second coefficient may be a finite measure. For a comparison using that uncorrected phase target, the separate budget \(\delta T_{\rm end} e_{\rm ph}=o(1)\) forces \(T_{\rm end}=o(\delta^{-3/2})\) once a nonspherical interval is included. That restriction is on the chosen budget. No sharp physical radiation time is known here. Exponential Nekhoroshev stability, arbitrary fixed powers of inverse amplitude for this signal, a smooth invariant torus and a fixed-orbit all-time witness all remain unresolved.

## Contract line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment |
|---|---|
| 1. Isolated gravity | Classical three-dimensional attractive Vlasov–Poisson, no point mass. |
| 2. Pure reference | One fixed compact star at \(k=2\). |
| 3. Mass and drift | Rotational mean zero at launch and simultaneous inversion give exact mass and zero first moments. |
| 4. Launch smallness | Phase \(C^1\) tends to zero, including the concentrating family. |
| 5. Connected positivity | Initial positive set equals the stellar one. Transport preserves connectedness. |
| 6. Common support | One box through the growing prepared intervals. The entire future remains open. |
| 7. Infinite fitted sequences | Open. Absolute gaps within each finite train survive full translations and rotations. The number grows across different data. |

No convergence theorem on an open set is inferred. Run `sh verify/reproduce.sh --with-inputs` here. The [receipt](milestone.json) is local and unfiled. Independent mathematical review remains pending.
