# Frontier C 24A · Material contours and stellar filamentation

20 December 2026 · Analytic research draft · Independent review pending

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Internal audit](verify/AUDIT.md) · [Build](verify/build.log) · [Inputs](verify/INPUTS.sha256) · [Package](PACKAGE.sha256)

**Rung 7 remains open.** The strongest whole-star implication goes in a useful direction for both branches. For a nonzero small raw perturbation in a common future box, **force relaxation requires filamentation**. A bounded gradient on a tail would instead produce a positive fitted force gap in every sufficiently long block of that same orbit. The existence of such bounded orbits remains unknown.

## Whole-star result without a spectral assumption

Fix one star with \(1<k<7/2\). A raw perturbation \(h_0\) is spherical, has zero mean on every stellar orbit and is supported on a fixed compact regular interior patch. Write \(p=-\varphi'(E)\) and \(\eta^2=\int h_0^2/p>0\). The evolution includes all of the star, the changing support and its self-consistent force.

[Theorem 6](paper/main.pdf#page=9) finds an actual frozen orbit at every time with angular oscillation at least \(c\eta^{2k/(k+1)}\). [Theorem 7](paper/main.pdf#page=10) uses the root mean square error \(\nu_J\) of the field from its time mean in \(\mathcal H\), where \(\|Z\|_{\mathcal H}=\|\nabla Z\|_2/\sqrt{4\pi}\). For all sufficiently large \(T\), on \(J=[s,s+T]\),

\[
 \nu_J\le \frac{c_\eta}{T^3\log(2+T)}
 \quad\Longrightarrow\quad
 \|\nabla f(s)\|_\infty+\|\nabla f(s+T)\|_\infty\ge c_\eta T .
\]

Constants can depend on the box and the launch scale. No bound on an intermediate gradient is needed. [Corollary 8](paper/main.pdf#page=12) implies that every fixed gradient bound holds on a set of upper Banach density zero if the force converges, even without a specified rate. [Corollary 11](paper/main.pdf#page=16) strengthens this to divergence on the full tail when the energy in the limiting well also has uniformly vanishing changes on late segments. This stronger condition follows from either stopped summability test below.

## Whole-star escape from a fixed Hölder bound at index two

[Theorem 16](paper/main.pdf#page=22) removes the patch retention, evolved height and future box assumptions for a finite launch test. It uses the linear estimates (8.1) and the energy approximation of the angle-time manuscript. It applies to every sufficiently small nonzero raw launch. For \(1/2<\alpha\le1\), set \(b_\alpha=(15+6\alpha)/(20+14\alpha)\). Then

\[
 \left(T^{-1}\int_0^T [\nabla(f-f_*)]_{C^\alpha}^2\,dt\right)^{1/2}
 \ge c_\alpha\eta T^{1+\alpha},\qquad T_0\le T\le\eta^{-b_\alpha}.
\]

In particular a fixed \(C^{1,\alpha}\) bound for \(f\) lasts at most \(C\eta^{-1/(1+\alpha)}\). Its required size by the end of the tested prefix tends to infinity as the launch size tends to zero. This excludes a family with one common bound under the stated inputs. It leaves open a finite bound depending arbitrarily on each individual orbit. At \(\alpha=1/2\) the strict power gain disappears.

## First derivative commutator

[Theorem 3](paper/main.pdf#page=6) uses the material area and angle of a height contour. Its angular projection can fold. The derivative of the action primitive produces two positive terms and a field cost without differentiating the transported density twice. A fixed regular patch with negative action derivative of the stellar frequency and an evolved height margin are essential to this proof. Under radial mode exclusion (R) a forward correction leaves an arbitrarily small multiple of \(\eta^2\), with the launch threshold chosen after that multiple.

If a fixed interior patch retains at least \(\kappa T\eta^2\) in the space-time integral of \(|f-f_*|^2\), [Corollary 4](paper/main.pdf#page=7) gives the following upper times. The height margin and confinement hold throughout. The derivative bounds are needed only at the two endpoints.

| Fixed bound on the phase error | Upper time |
|---|---|
| Bounded first derivative | \(C/\eta\) |
| \(C^{1,\alpha}\) for any \(0<\alpha\le1\) | \(C_\alpha\eta^{-1/(1+\alpha)}\) |
| Gradient modulus \(C[\log(\mathrm e+1/l)]^{-b}\) for any \(b>0\) | \(C_b/(\eta\log^b(1/\eta))\) |

On long prefixes retaining that share the right endpoint gradient grows at least on the scale \(\sqrt{\eta T}\), up to fixed additive costs. The lifetimes have matching powers for prescribed free shear. Sharpness for nonlinear gradients is open. For the all-time estimate the missing step is control of the fraction in the patch. A uniform \(C^1\) or \(C^{1,\alpha}\) bound alone has not been shown to imply it. This is a different trade from 18B, whose global estimate assumed higher derivatives in a moving chart.

## Rate-free positive criteria

[Theorem 10](paper/main.pdf#page=14) uses the instantaneous equilibrium \(P=U_{\Pi_P f}\). With margins and small height assumed, time integrability of \(\|U-P\|_{\mathcal H}\) suffices. A stronger stopped unit sum also supplies the common box.

[Theorem 12](paper/main.pdf#page=17) gives a version using **only measured force differences**. Start with a small equal-mass spherical launch and fixed slack below a negative stellar support ceiling. On every prefix ending at \(S\) before first contact, let \(B_i(S)\) be the time \(L^2\mathcal H\) error about the mean on \([i,\min(i+2,S)]\) for each integer \(0\le i<S\). It suffices that

\[
 \sum_{i<S}\big[B_i(S)\log(\mathrm e+1/B_i(S))\big]^{2/3}\le\varepsilon_*
\]

with zero contribution at zero and a sufficiently small fixed threshold. No height stop or prescribed decay envelope is used. The limiting distribution of energies and angular momenta, spread over orbital phase and rotations in the limiting well, determines one stationary law. The actual force converges in spatial \(L^2\) and uniformly, the projected laws converge weakly, and the true phase laws select this law in long time averages uniformly over origins. Instantaneous unprojected phase convergence is unproved. Equation (7.10) gives the converse comparison of costs on small-height bands.

## Launch tests and limits

- [Theorem 13](paper/main.pdf#page=19) gives \(\int_0^{c\eta^{-2/3}}\|\nabla(f-f_*)\|_\infty^2\,dt\ge c_1>0\) on every small nonzero raw launch under the stated linear and approximation estimates at index two. In particular the gradient of the error reaches \(c'\eta^{1/3}\).
- [Corollary 14](paper/main.pdf#page=20) gives a lower bound \(c_a\delta t\) in local gradient \(L^1\) on fixed nonzero smooth directions through the 22A prefix. Its endpoint forces at least \(c'_a\log^2(1/\delta)\) in physical gradient supremum across launches. It imports the provisional phase budget and smooth linear bound.
- The quiet-window density of Shot 12A is a joint small-size conclusion. The scalar identity of 22A does not select the direction of the limiting field. Shot 7 v2 permits distinct folded equilibria on one joint leaf. No general exclusion of wandering follows. The logarithmic exponent in 4B v3 is specifically \(100000\). Earlier echo tests have target and exponent restrictions.

## Contract line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment in 24A |
|---|---|
| 1. Dynamics | Classical isolated three-dimensional gravitational Vlasov–Poisson restricted to spherical solutions. No point mass. |
| 2. Reference | One fixed pure compact isotropic Lane–Emden star. The whole-star quiet test and selection criteria allow every \(1<k<7/2\). The direct prefix tests use \(k=2\). |
| 3. Normalizations | Orbital mean zero gives equal mass on raw data. Equal mass is imposed in the broader criteria. Spherical symmetry fixes center and momentum. |
| 4. Initial size | Raw data admit arbitrarily small Cartesian phase \(C^1\) errors. The smooth-direction estimate has additional hypotheses. |
| 5. Positivity | The raw perturbation leaves the positive set unchanged. Characteristics preserve connectedness. It can also be imposed in the broader tests. |
| 6. Common future box | Assumed in the all-time raw alternatives. Proved conditionally under the stopped sum in (7.5) or (7.9). The direct tests prove only finite prefixes. |
| 7. Decision | Open. No launch-open class is proved to satisfy a sufficient budget. No actual sequence of nonzero confined raw orbits with bounded late gradients or a persistent fitted gap is constructed. |

Run `sh verify/reproduce.sh --with-inputs` in a standalone copy. The [receipt](milestone.json) is local, pending and unfiled.
