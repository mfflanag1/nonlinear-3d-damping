# Frontier C 15B · A stellar gap mode on the bounce scale

19 December 2026 · Analytic research draft · Independent review pending · **Rung 7 OPEN**

[Paper](paper/main.pdf) · [Main source](paper/main.tex) · [Slice estimates](paper/slices.tex) · [Longer times](paper/power.tex) · [Proof guide](HANDOFF.md) · [Audit](verify/AUDIT.md)

## Decision

For the canonical autonomous launch, the draft derives the leading nonlinear work at **small fixed slow times** \(0\le s=\varepsilon t\le S\), including the second-order physical resonant trace in sliding averages. The bound on the error of the squared mode is \(O(\varepsilon^{27/8})\), strictly below the fixed-\(s\) work scale \(\varepsilon^3\). The interval lies inside the local analytic matching germ and before failure of the inverse graph. It need not include a complete bounce.

**Saturation versus Fermi golden rule damping at \(t=c\varepsilon^{-2}\) remains open.** Two longer force estimates require separate additional hypotheses. Neither controls the loss to the accuracy required at its own endpoint.

## Premises

Fix one spherical pure Lane–Emden star with \(1<k\le1+10^{-4}\). Use the gap and crossing, energy space, normalizations, moving frame, analytic germ, linear response, endpoint identity and finite support estimates of the provisional project papers identified on pages 1–3 and in [the input manifest](verify/INPUTS.sha256). Take the launch \(f(0)=T_0 f_0\) of 13A. Write \(\omega\) for the lowest positive gap frequency. The outgoing convention is
\[
 \lambda=2\omega,\quad N=2\lambda^2,\qquad
 (P_2-iT^*T)W=c+iT^*b_*,\qquad
 r_*=TW+b_*,\quad G=\|r_*\|^2,\qquad \Gamma=\lambda G/N .
\]
Compatibility means solvability of this equation. Strict radiation adds \(G>0\). Neither is certified here. No numerical value or sign of a stellar coefficient is used, and there is no computer-assisted proof.

## Observables on the actual orbit

- [Theorem 1](paper/main.pdf#page=3) gives \(\sup_t\|T_t^{-1} f-g_{\rm a}\|_2\le C\varepsilon^{15/8}\) and
  \[
    |z(t)|^2=\varepsilon^2-\varepsilon^3\mathcal H(s)/N+O(\varepsilon^{27/8}).
  \]
  The coefficient \(\mathcal H\) is the integrated quadratic displacement in all reduced resonant cylinders in (1.7).
- For each fixed \(p>0\), subtract \(U_0+\varepsilon h_t\) from the physical potential. Average against \(e^{ip\omega t}\) on **any** interval of length \(\varepsilon^{-2/5}\) inside this window and divide by \(\varepsilon^2\). The distance from \(W_p(s)\) in field energy after projection off \(\mathcal N_p\) is \(O_p(\varepsilon^{3/40})\). The full trace converges at that rate in \(Y_p\) because \(T_p\mathcal N_p=0\). For \(p=2\) add \(b_*\) to the field trace to obtain the drive. The static line has no kernel. The theorem leaves instantaneous transients unresolved.
- [Corollary 8](paper/main.pdf#page=14) gives strong convergence of the rescaled distribution on compact regular subarcs in a co-rotating strip. [Theorem 11](paper/main.pdf#page=17) gives the complex shift \(e^{i\omega t}z(t)=\varepsilon+\varepsilon^2 a(s)+o(\varepsilon^2)\) with \(2\operatorname{Re}a=-\mathcal H/N\). [Corollary 12](paper/main.pdf#page=19) gives smooth realizations with smoothing chosen for each finite interval.

[Corollary 9 and Proposition 10](paper/main.pdf#page=15) give
\[
 \mathcal H(s)/N=2\Gamma s-\lambda D_5s^5/(120N)
                     -4\lambda D_9s^9/(9N)+O(s^{11}).
\]
Here \(D_5=\operatorname{Re}\int\nu^2|r_*|^2r_*^2\,d\sigma_\lambda\). The ninth-order test includes overtone feedback. A first nonzero term would contradict the reciprocal prediction at resolution \(\varepsilon^3\) for small fixed \(s>0\). Its sign for the star remains unknown. A two-channel algebraic example has \(G=2\) and both tests zero. It is not a stellar solution. Under strict radiation infinitely many higher measured resonant traces have nonzero leading coefficients, each on its own short interval.

## Longer force separation

Write \(\Sigma=\min\Omega\) and \(L_0=\log(2/\varepsilon)\). In addition to compatibility the two new longer estimates use the hypotheses in the table. Each gives an absolute spatial \(L^2\) force gap of at least \(c'\varepsilon\) after independent rigid fits between a peak and a quarter period on the indicated orbit.

| Horizon | Additional condition | Bound on absolute change from launch square |
|---|---|---|
| \(c\varepsilon^{-6/5}\), 14A | None | \(O(\varepsilon^{12/5})\) |
| \(c\varepsilon^{-1.201}\), [Theorem 15](paper/main.pdf#page=26) | No point frequency at \(n\Sigma\) for positive integers \(n\). Couplings allowed. | \(O(\varepsilon^{2.397})\) |
| \(c\varepsilon^{-9/7}L_0^{-4}\), [Theorem 13](paper/main.pdf#page=19) | Small time integral of designated material projections. Automatic with no active discrete pairs separated by \(\omega\). | \(O(\varepsilon^{15/7}L_0^{-12})\) |

The two extra hypotheses have not been established for these stars. The last square error exceeds the predicted loss scale \(\varepsilon^{19/7}L_0^{-4}\). The support box through the last horizon follows separately from `angle_time` Theorem 7, irrespective of compatibility or the extra conditions.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment |
|---|---|
| 1. Isolated classical equation | Three spatial dimensions and no external point mass. |
| 2. Pure reference | One fixed star in the specified range. |
| 3. Mass and drift | Canonical transport and spherical symmetry, also preserved under smoothing. |
| 4. Launch topology | Phase \(C^1\) convergence, with a smooth approximation sequence available. |
| 5. Positivity | Connected by transport and by connected enlargement for smoothing. |
| 6. Common box | Finite support horizon only. |
| 7. Forward decision | Finite cycles per launch. No infinite sequences on one orbit and no open convergence basin. |

Run `sh verify/reproduce.sh --with-inputs` here. The [receipt](milestone.json) is local and unfiled.
