# Frontier C · Gevrey-gliding obstructions, edge-to-interior echoes, and direct forward horizons at $k=2$

19 December 2026 · Independent Gevrey–edge research draft (Gemini Neon XHigh) · Independent review pending · **Global C-POS-HIGH and Rung 7 remain OPEN**

[Paper](paper/main.pdf) · [Main source](paper/main.tex) · [Interior no-go](paper/interior.tex) · [Edge-to-interior barrier](paper/edge.tex) · [Direct horizons](paper/horizons.tex) · [Proof guide](HANDOFF.md) · [Self-audit](verify/AUDIT.md) · [Manifest](PACKAGE.sha256)

## Verdict

We tested whether a Mouhot–Villani / Bedrossian–Masmoudi–Mouhot time-dependent Gevrey-gliding bootstrap combined with the split interior–edge decomposition \(f = f_{\mathrm{eq}}(P) + g_{\mathrm{int}} + g_{\mathrm{edge}}\) can close global \(t\in[0,\infty)\) damping around the pure compact isotropic \(k=2\) Lane–Emden star \(f_* = a_*(e_c-E)_+^2\).

1. **Global closure via homogeneous Gevrey-gliding norms fails rigorously at two independent structural levels:**
   - **Interior curved-orbit barrier (even without the vacuum edge or radial orbits):** On any compact regular interior action patch \(\mathcal{P}_{\mathrm{int}}\), 3D spherical angular-momentum twist averaging genuinely improves the formal echo critical exponent from flat-torus \(s_{\mathrm{crit}}=3\) to \(s_{\mathrm{crit}}=4\) ([Proposition 1](paper/main.pdf#page=4)). Yet [Theorem 2](paper/main.pdf#page=4) proves that **no** degree-one homogeneous gliding Gevrey-\(s\) norm (\(s\ge 1\)) can close even on the decoupled interior subsystem: pericenter focusing of a pure \(k=1\) datum produces an instantaneous \(O(T)\) multiplicative glided frequency amplification \(\xi = c_0 T \xi_r + O(\xi_r)\), blowing up the potential pullback, the linearized propagator, and the pure quadratic iterate even when \(\chi_{\mathrm{int}}\equiv 0\). [Proposition 4](paper/main.pdf#page=6) adds frequency-ratio, \(|\nabla r|\), \(O(l)\) kernel-shift, polynomial Volterra-tail (\(t^{-7/2}\)), and fixed-well static-harmonic obstructions.
   - **Full-star edge-to-interior barriers at \(k=2\):** Under (H-Per) and (H-BS), [Theorem 5](paper/main.pdf#page=7) proves that self-gravitational coupling to the rank-one vacuum entrance corner \((E,\ell)=(e_c,0)\) imprints an exact one-sided Hardy singularity \(-\delta^2\log|\delta| + i\pi\delta_+^2 \notin C^{1,1}_{\mathrm{loc}}\cup H^{5/2}_{\mathrm{loc}}\) onto the interior linear scattering limit \(h_{\mathrm{lin}}(\infty)\), forcing stretched-exponential blowup of every interior Gevrey-gliding norm for all large \(t\). If \(g_{\mathrm{int}}\) is decoupled from \(A_{\mathrm{edge}}\), [Theorem 6](paper/main.pdf#page=9) proves a sharp dichotomy for the delayed echo operator \(\mathcal{J}_Q^0\): the standing vacuum-corner tail \((1+s)^{-3}\cos(p_0\Omega_0 s)\) drives a non-oscillatory echo cascade of size \(c_r\delta^{r+1} t^{r-3}\) (\(c_r\ne 0\)) for \(1\le r\le K-1\) (non-decaying \(O(\delta^4)\) at \(r=3, K\ge 4\); linearly growing \(c_4\delta^5 t\) at \(r=4, K\ge 5\)), whereas the slower radial-apocenter dispersive wave (\(t^{-5/2}\) force) gains \(t^{-2}\) decay in \(\mathcal{H}\) and decays stretched-exponentially weakly.
2. **Direct unprepared forward horizons strictly past 15A:** Exploiting the spherical twist estimate and a new turning-point oscillatory Schur bound ([Lemma 9](paper/main.pdf#page=13)), an explicit high-harmonic interior Gevrey-\(s\) packet \(Q(t)=(\delta/K)\operatorname{Re}[A_1(x,\ell)e^{iK(\theta-(t+T_*)x)}]\) with **zero backward PDE solve** contracts \(\mathcal{J}_Q\) by \(K^{-2}\sqrt{\log(2+K)}\log(2+T)\) ([Theorem 10](paper/main.pdf#page=14)). Under (R) alone, [Theorem 11](paper/main.pdf#page=15) proves confinement in a common compact box and simultaneous \(L^2\)/uniform force decay through \(T=c\delta^{-2}(\log(1/\delta))^{-7/2}\) in a \(W^{3,\infty}\)-small neighborhood (beating 15A's \(\delta^{-4/3}\)), \(T=c\delta^{-3}(\log(1/\delta))^{-3/2}\) at bounded \(W^{2,\infty}\), and arbitrary polynomial \(T=c\delta^{-\gamma}\) or stretched-exponential \(T=c\exp(\beta\delta^{-a})\) horizons at phase \(C^1\) size \(\delta\). [Theorem 13](paper/main.pdf#page=17) adds a visible probe \(\rho_p p H_1\) tracked in \(\mathcal{F}\)-norm up to \(T_{\mathcal{F}}=c\delta^{-1}K^{1-\varepsilon}\) and in \(\mathcal{H}\)-norm up to \(T_{\mathcal{H}}=c\delta^{-1}K^{4/3}\) (reaching \(\delta^{-5/3}\) up to logs in the \(W^{3,\infty}\)-small regime).

**Global C-POS-HIGH and Rung 7 remain OPEN.** The finite-time centers depend on \(K\), the tolerances shrink stretched- or double-exponentially in \(K\), and the no-go theorems rule out homogeneous Gevrey-gliding and perturbative Born closures without proving physical instability of the autonomous solution.

## Forward horizon comparison at \(k=2\)

| Result | Preparation | Center regularity | Radius \(\|u\|_{W^{3,\infty}}\) | Horizon \(T\) | Force norm |
|---|---|---|---|---|---|
| [15A Thm. 1](../frontier_c_modulated_well_global_damping/paper/main.pdf#page=2) | Direct fixed \(H^{13}\) annulus | \(W^{3,\infty}\) small | \(\delta^2\) | \(c\delta^{-1}\log(1/\delta)\) | \(\mathcal{F}\) |
| [15A Thm. 10](../frontier_c_modulated_well_global_damping/paper/main.pdf#page=14) | Direct \(\ell\)-osc. (\(M=\delta^{-1/4}\)) | \(W^{3,\infty}\) small | \(\delta^{20}\) | \(\delta^{-4/3}\) | \(\mathcal{F}\) |
| [Stream B Cor. 14](../frontier_c_spherical_cutoff_damping/paper/main.pdf#page=23) | Backward solve (\(L=o(\delta^{-m})\)) | \(W^{3,\infty}\) small | \(e^{-4\delta^{1-m}}\) | \(c\delta^{-m}\) | \(\mathcal{F}\) |
| [Theorem 11(1)](paper/main.pdf#page=15) | Direct Gevrey-\(s\), \(K\asymp\delta^{-1/2}/\log\) | \(W^{3,\infty}\) small | \(\exp(-c_1 K^{1/s})\) | \(c\delta^{-2}(\log(1/\delta))^{-7/2}\) | \(\mathcal{F}\) |
| [Theorem 11(2)](paper/main.pdf#page=15) | Direct Gevrey-\(s\), \(K=\lfloor\delta^{-1}\rfloor\) | \(W^{2,\infty}\) bounded | \(\exp(-c_1 K^{1/s})\) | \(c\delta^{-3}(\log(1/\delta))^{-3/2}\) | \(\mathcal{F}\) |
| [Theorem 11(3)](paper/main.pdf#page=15) | Direct Gevrey-\(s\), \(K\asymp\delta^{-(\gamma-1)/2}\log\) | \(C^1\) size \(\delta\) | \(\exp(-c_1 K^{1/s})\) | \(c\delta^{-\gamma}\) (\(\forall\gamma>1\)) | \(\mathcal{F}\) |
| [Theorem 11(4)](paper/main.pdf#page=15) | Direct Gevrey-\(s\), \(K=\lfloor e^{\beta\delta^{-a}}\rfloor\) | \(C^1\) size \(\delta\) | \(\exp(-c_1 K^{1/s})\) | \(c\exp(\beta\delta^{-a})\) | \(\mathcal{F}\) |
| [Theorem 13(a)](paper/main.pdf#page=17) | Direct + probe \(\rho_p p H_1\) | \(C^1\) size \(\delta\) | \(\rho_p^2\) | \(c\delta^{-1}K^{1-\varepsilon}\) | \(\mathcal{F}\) |
| [Theorem 13(b)](paper/main.pdf#page=17) | Direct + probe \(\rho_p p H_1\) | \(W^{3,\infty}\) / \(C^1\) | \(\rho_p^2\) | \(c\delta^{-1}K^{4/3}\) (\(\delta^{-5/3}\) in \(W^{3,\infty}\)) | \(\mathcal{H}\) |

## Scope and premises

- **Unconditional:** Propositions 1, 4, 8; Lemma 9; Theorems 2, 6 (raw \(\mathcal{J}_Q^0\)), 10.
- **Conditional on (R):** Theorem 11 (no-probe direct horizons via causal inverse).
- **Conditional on (H-Per) and (H-BS) at \(k=2\):** Theorem 5, dressed remark of Theorem 6, and Theorem 13 (visible probe).
- All prior project manuscripts and spectral certificates remain provisional and are not rerun here. Local diagnostics supply zero proof inputs.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment |
|---|---|
| 1. Isolated classical equation | Spherical 3D gravitational Vlasov–Poisson, zero external point mass. |
| 2. Pure reference | Fixed compact isotropic Lane–Emden star at \(k=2\). |
| 3. Mass and drift | Exact stellar mass; zero center of mass and momentum by symmetry. |
| 4. Launch topology | Phase \(C^1\) error comparable to \(\delta\to 0\). |
| 5. Positivity | Connected positivity via strictly interior packet and small boundary deformation. |
| 6. Common box | Proved through the stated finite horizons \(T(\delta)\); entire future \([0,\infty)\) remains open. |
| 7. Forward decision | **OPEN.** Neither all-time convergence on a fixed open set nor an all-time negative witness is established. |

Run `sh verify/reproduce.sh --with-inputs` from this directory. The [receipt](milestone.json) is local and unfiled.
