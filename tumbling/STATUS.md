# Forward XVI · Instability of counterrotating stellar equilibria

13 December 2026 · Proposed analytic proofs and author checks · Independent review pending

[Manuscript](paper/main.pdf) · [LaTeX](paper/main.tex) · [Audit](verify/AUDIT.md) · [Review guide](HANDOFF.md) · [Manifest](verify/SHA256SUMS)

**Rung 7 has a negative uniform result and an unresolved individual limit.** There is no common decay function tending to zero on full neighborhoods of small initial perturbations, even allowing a different limiting shape for each datum and arbitrary changes of origin and orientation. The examples are confined through arbitrarily late observations. Whether every single small solution that stays uniformly confined for all future time converges in force to some fixed shape is still open.

## The mechanism

Fix any compact isotropic Lane–Emden star of kinetic index \(1<k<7/2\) without a point mass. Write \(E\) for stellar energy, \(L=x\times v\) and \(j=|L|\). The new nearby equilibria are

\[
 \bar f_\varepsilon=f_*+\varepsilon w(E,j)L_3,\qquad
 \int wj^2\,8\pi^2j\mathcal T(E,j)\,dE\,dj=0 .
\]

Here \(w\) is a nonzero real smooth weight compactly supported on regular interior actions and \(\mathcal T\) is the radial period. Opposite currents cancel total spin. The density, potential, all even velocity moments, mass, energy and occupied set are exactly the stellar ones. Even the energy derivative at fixed \(L\) stays negative. The equilibria converge to the original star in every finite additive derivative norm. The unstable modes belong to these **nearby streaming equilibria**. No instability of the original isotropic star is claimed.

* **Theorems 1 and 9.** Every such weight yields a growing quadrupole for sufficiently small positive \(\varepsilon\). With time factor \(e^{-i\zeta t}\) a fixed branch has real frequency \(a\varepsilon+2a^3 b\varepsilon^3\log(1/\varepsilon)+O(\varepsilon^3)\) and growth rate \(\pi a^3 b\varepsilon^3+o(\varepsilon^3)\), with \(a,b>0\). Two disjoint populations of opposite signs give **infinitely many distinct growing frequencies accumulating at zero at each fixed sufficiently small streaming amplitude**, for each order \(m=\pm2\). There is no uniform branch expansion.
* **Theorem 2.** At a fixed such equilibrium a single smooth direction \(d\) suffices. For every large \(n\) choose exponentially small \(\alpha_n>0\). The data \(\bar f_\varepsilon+\alpha_n d\) retain exactly the density, all even moments and the stellar conservation constraints. They give global classical solutions staying as close in \(C^1\) to the equilibrium as prescribed through \(n+1\). On the last fixed-length window the root mean square error in global force \(L^2_x\) has a positive lower bound independent of \(n\), even after optimizing over a single spatial field and separately translating and rotating it at each time. The bound depends on the chosen neighborhood and equilibrium. The initial perturbations can be Gevrey of any fixed order above one. Corollary 5 gives instability also at equilibria without an axis of rotation.
* **Theorems 3 and 4.** Exact solutions converge in the past to the streaming equilibrium. Each selected growing quadrupole can be prescribed as the leading term even if there are faster modes. Velocity and time reversal yield all-future confined solutions relaxing exponentially to \(\bar f_{-\varepsilon}\) at the predicted rate.
* **Theorem 6.** Fix the separated populations and one small nonzero streaming amplitude. For each chosen locally bounded \(\omega\ge0\) with \(\omega(t)=o(t)\), there is one confined solution tending to that same reversed equilibrium in phase \(C^1\) at least as fast as \(e^{-\omega(t)}\). Its force distance to the star modulo rigid motions violates **every exponential bound**. For example choose \(t/\log(2+t)\). The datum can depend on the weight. One can also embed closed balls of every finite dimension into the set of initial data returning exponentially to this single equilibrium.
* **Theorem 12.** For a uniformly confined solution converging in phase \(L^1\) to that target, exponential force return implies exponential phase \(C^1\) return. Every nonstationary such return has a unit-interval force error comparable to \((1+T)^q e^{-\lambda T}\) in root mean square. The possible exponents are precisely the log moduli of the exterior time-one spectrum at the velocity-reversed equilibrium. The exponential class is a countable union of compact sets parametrized by finite-dimensional closed balls. No symmetry assumption enters this converse. Weak phase \(L^2\) convergence with equality of the conserved and limiting norms suffices.

## Reading the claims together

Forward XV gave a vanishing delayed lower bound. The new delayed lower bound is fixed once the equilibrium and observation tolerance are fixed. Each delay uses different initial data. There is no proof of a common support bound **after** the observation for these data. In contrast, the returning solutions of Theorems 4 and 6 are confined for the whole forward half-line. Their unscaled force errors vanish.

The streaming limit has the stellar field and a different phase distribution. Earlier wave-operator uniqueness for a specified isotropic weak phase limit does not apply. The nonuniqueness here concerns prescribing a streaming limit alone. The result neither proves convergence from general Cauchy data nor excludes a datum-dependent onset of relaxation.

No global apsidal derivative inequality, spectral exclusion, numerical certificate or point mass enters the proofs. The earlier work of [Allen, Palmer and Papaloizou](https://doi.org/10.1093/mnras/256.4.695) and [Rozier and collaborators](https://academic.oup.com/mnras/article/487/1/711/5485660) is relevant to the physical instability. No priority claim is made.
