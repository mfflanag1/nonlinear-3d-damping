# Forward XXIV · Shifted resonances and radial endpoints

13 December 2026 · [Paper](paper/main.pdf) · [Source](paper/main.tex) · [Author checks](verify/AUDIT.md) · [Reentry](HANDOFF.md)

**Rung 7 remains open.** The draft narrows the forms a hypothetical excursion could take. It gives neither a recurrent star nor a convergence theorem for an open set of initial data. All statements below are manuscript results pending independent review, including the inherited arguments they use.

## Scope

We consider nonnegative classical solutions of three-dimensional attractive Vlasov–Poisson with no point mass. The specified incoming equilibrium adds a small smooth interior stream of zero net spin to a compact Lane–Emden star, \(1<k<7/2\). Section 1 specifies past convergence, a negative-energy support margin and a two-sided exponential envelope of amplitude \(B\) for the field error, its angular \(C^{1,\alpha}\) norm and a radially weighted first spatial derivative. The decay parameter is \(\delta\asymp\varepsilon^3\), with \(\varepsilon\) the stream amplitude. We take \(B\le K\delta^{2+\theta}\) for a fixed \(0\le\theta\le1/3\). Smaller amplitudes are included. The square scale means \(\theta=0\).

Write \(F\) for force error and \(P_{lq}\) for spherical projection of the potential. Power means the energy of \(\nabla P_{lq}W\) in time and space, multiplied by \(\delta/(4\pi B^2)\). The frequency in Theorem 1 is physical frequency.

| Result | Any \(0<\alpha<1\) | Improved range for \(\alpha\ge1/2\) | Future phase visits |
| --- | --- | --- | --- |
| Thm 1. Vanishing power on compact regular nonzero frequency sets in every fixed degree and order | \(\theta>1/11\) | \(\theta>1/21\) | None |
| Thm 2. Vanishing total monopole power at the square scale | \(k>51/22\) | \(k>42/19\) | None |
| Thm 3. \(\sup_t\|F(t)\|_2=o(B)\) and vanishing total normalized power | \(\theta>7/33\) | \(\theta>4/21\) | (V) |

(V) requires subsequential strong phase \(L^1\) visits on all compact regular subbands sufficiently close to radial orbits over each interior energy interval. The limit is unspecified. Exact phase return suffices. These strict inequalities are sufficient. No endpoint or optimality claim is made.

For lower indices Proposition 6 replaces \(k\) in the monopole test by \(k+\tau\) at a single nonzero frequency. Equation (23) bounds the turn-ratio measure of levels meeting the surface from the exterior side. The theorem uses \(\tau=0\) unconditionally. A positive exponent requires a geometric argument at the frequency in question. No numerical order-of-contact assumption enters the proof.

## What changed

[XXIII](../extension/STATUS.md) located possible first streaming shifts and excluded the order-zero regular case at the square scale. It also ruled out comparable peaks at \(\theta=1/4\) under (V). Here the proof takes three further steps.

* Section 2 bounds the transported phase error by pairing each earlier short interval with the entire later work integral. It also uses the improved angular tail available for half-Hölder derivatives. This extends the full peak range.
* Sections 3–5 eliminate regular shifted packets in the stated range, including repeated first shifts. A real second shift forces the corrected adjoint test to vanish to first order at the shifted resonance. This pays for the nonlinear source at the remaining frequency width.
* Section 6 handles the monopole independently, using monotonicity of radial frequency at fixed turn ratio. The test separates occupied roots from roots on or beyond the vacuum. On thin shells it uses the transported distribution pointwise. It permits tangencies and does not assume slope along the surface.

These results use the unrefereed dependencies [XXI](../../fast/STATUS.md), [XXII](../STATUS.md) and [XXIII](../extension/STATUS.md). No new spectral exclusion hypothesis, certified numerical bound, external review or global sign of the apsidal derivative at fixed energy is used. The fast estimates do not control a general trajectory without the prescribed envelope.
